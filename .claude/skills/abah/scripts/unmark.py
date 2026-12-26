"""Buang tera air TikTok (milik akaun sendiri) sebelum relight: python unmark.py <cut.mp4> <cut_fg.webm> <out.mp4>"""
import cv2,numpy as np,subprocess,sys
from multiprocessing import Pool
W,H,SW=576,1024,142   # SW: bingkai tera air berpindah dari kiri ke kanan
BOX={0:(5,472,240,548),1:(340,708,572,790)}; ICON={0:(15,470,60,515),1:(422,708,470,756)}
def frames(p):
    q=subprocess.Popen(["ffmpeg","-v","error","-i",p,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
    while len(d:=q.stdout.read(W*H*3))==W*H*3: yield np.frombuffer(d,np.uint8).reshape(H,W,3)
def ell(k): return cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))
def mask(lo,k):
    x0,y0,x1,y1=BOX[k]; m=np.zeros((H,W),np.uint8); m[y0:y1,x0:x1]=(lo[y0:y1,x0:x1].min(2)>180)*255
    m=cv2.dilate(m,ell(5)) if k==0 else cv2.morphologyEx(cv2.dilate(m,ell(9)),cv2.MORPH_CLOSE,ell(15)); x0,y0,x1,y1=ICON[k]; m[y0:y1,x0:x1]=255
    return cv2.dilate(m,ell(3 if k==0 else 5))
C=(300,620,576,900)  # kawasan penjajaran plat (meja + buku)
REF=REFA=RM=None
def init(r,ra,m1):
    global REF,REFA,RM; REF,REFA,RM=r,ra,m1; cv2.setNumThreads(1)
def gray(f): return cv2.GaussianBlur(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(0,0),1.2)
def job(z):
    n,f,a,m,k=z; g=f.copy(); hole=m.copy()
    if k==1:
        a=cv2.inpaint(a,m,3,cv2.INPAINT_TELEA)           # mask subjek tanpa kesan logo
        x0,y0,x1,y1=C; cur=f[y0:y1,x0:x1]; ok=((cv2.dilate(a,ell(9))<30)&(m==0)&(REFA<30)).astype(np.uint8)[y0:y1,x0:x1]*255
        M=np.eye(2,3,dtype=np.float32)
        T=gray(REF[798:872,470:560]); sr=gray(f[740:930,430:576]); _,_,_,(px,py)=cv2.minMaxLoc(cv2.matchTemplate(sr,T,cv2.TM_CCOEFF_NORMED)); M[:,2]=(470-(430+px),798-(740+py))
        try: _,M=cv2.findTransformECC(gray(cur),gray(REF[y0:y1,x0:x1]),M,cv2.MOTION_AFFINE,(3,60,1e-4),ok,5); good=abs(M[:,2]).max()<60
        except cv2.error: good=False
        if good:
            wp=lambda i,b: cv2.warpAffine(i[y0:y1,x0:x1],M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_CONSTANT,borderValue=b)
            pl=wp(REF,(0,0,0)).astype(np.float32); pa=wp(REFA,255); mm=m[y0:y1,x0:x1]
            use=(mm>0)&(pa<20)&(cv2.dilate(a,ell(5))[y0:y1,x0:x1]<40)
            ring=(cv2.dilate(mm,ell(21))>0)&(mm==0)&(pa<20)&(ok>0)
            if ring.sum()>200:
                w=ring.astype(np.float32); d=(cur.astype(np.float32)-pl)*w[...,None]      # padankan cahaya setempat
                pl+=cv2.GaussianBlur(d,(0,0),14)/(cv2.GaussianBlur(w,(0,0),14)[...,None]+1e-3)
            g[y0:y1,x0:x1][use]=np.clip(pl,0,255)[use]; hole[y0:y1,x0:x1][use]=0
    if hole.any(): g=cv2.inpaint(g,hole,5,cv2.INPAINT_TELEA)
    w=cv2.GaussianBlur(cv2.dilate(m,ell(3)),(0,0),1.0)[...,None]/255.
    return np.clip(f*(1-w)+g*w,0,255).astype(np.uint8)
def alphas(p):
    q=subprocess.Popen(["ffmpeg","-v","error","-c:v","libvpx-vp9","-i",p,"-vf","alphaextract","-f","rawvideo","-pix_fmt","gray","-"],stdout=subprocess.PIPE)
    while len(d:=q.stdout.read(W*H))==W*H: yield np.frombuffer(d,np.uint8).reshape(H,W)
if __name__=="__main__":
    src,fg,out=sys.argv[1:4]; only=[int(x) for x in sys.argv[4:]]; lo=[None,None]; R=[]
    for n,(f,a) in enumerate(zip(frames(src),alphas(fg))):
        k=int(n>=SW)
        if n%4==0: lo[k]=f.copy() if lo[k] is None else np.minimum(lo[k],f)
        if n<SW: R.append((int((a[700:800,340:576]>20).sum()),n,f.copy(),a.copy()))
        if only and n>300: break
    M=[mask(lo[k],k) for k in(0,1)]; r=min(R,key=lambda t:t[0]); print("plat: bingkai",r[1]); [cv2.imwrite(f"{out}.mask{k}.png",M[k]) for k in(0,1)]
    it=((n,f,a,M[int(n>=SW)],int(n>=SW)) for n,(f,a) in enumerate(zip(frames(src),alphas(fg))) if not only or n in only)
    with Pool(4,init,(r[2],r[3],M[1])) as p:
        if only:
            for n,g in zip(only,p.imap(job,it)): cv2.imwrite(f"{out}{n}.png",g)
        else:
            e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-crf","8","-preset","fast","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
            for g in p.imap(job,it,chunksize=8): e.stdin.write(g.tobytes())
            e.stdin.close(); e.wait()
