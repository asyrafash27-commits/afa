"""Pembetulan lighting: subjek dan latar dirawat berasingan guna mask alfa.
python relight.py <cut.mp4> <cut_fg.webm> <out.mp4> [mula tamat out_cutout.webm]..."""
import cv2,numpy as np,subprocess,sys
from multiprocessing import Pool
W,H=576,1024; OW,OH=1080,1920
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def smooth(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
TABLE=smooth(700,760,yy)[...,None]                 # kawasan meja
KEY=np.exp(-(((xx-262)/120)**2+((yy-385)/150)**2))[...,None]  # cahaya utama pada muka
NECK=(smooth(370,390,yy)*smooth(0,20,480-yy))[...,None]
MK=[None,None]  # mask tera air: alfa di situ diisi semula daripada sekeliling
def init(b):
    MK[:]=[cv2.imread(f'{b}.mask{k}.png',0) for k in(0,1)]
def treat(f,a):
    x=f.astype(np.float32)/255; m=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3),np.uint8)).astype(np.float32)/255,(0,0),1.3)[...,None]; m=np.clip((m-.38)/.6,0,1)
    edge=(cv2.erode(a,np.ones((25,25),np.uint8))<128).astype(np.float32); br=smooth(.40,.52,x.min(2))
    m=m*(1-cv2.GaussianBlur(cv2.dilate(edge*br,np.ones((3,3),np.uint8)),(0,0),1.0)[...,None]*NECK)
    # latar: kabur lembut (atas meja), gelap, sejuk, highlight ditahan
    inv=(cv2.dilate(a,np.ones((7,7),np.uint8))<40).astype(np.float32)[...,None]; w=cv2.GaussianBlur(inv,(0,0),5)[...,None]+1e-3
    bl=cv2.GaussianBlur(x*inv,(0,0),5)/w
    near=np.clip(1-cv2.GaussianBlur(inv,(0,0),2)[...,None],0,1); b=bl*(1-TABLE)+(x*(1-.7*near*(1-m))+bl*.7*near*(1-m))*TABLE
    b=b/(1+0.5*b)*1.06
    b=np.power(np.clip(b,0,1),1.07)
    b=b*np.array([1.07,1.0,.95],np.float32)*(1-TABLE)+b*np.array([.92,.93,.95],np.float32)*(1.0-0.45*smooth(740,1000,yy)[...,None])*TABLE
    g=b.mean(2,keepdims=True); b=g+(b-g)*.8
    # subjek: buang warna jingga, angkat muka, kontras lembut
    s=cv2.bilateralFilter(x,5,.05,3)
    s=s*np.array([1.16,1.02,.93],np.float32)
    s=s*(1+.07*KEY); s=np.where(s>.72,.72+(s-.72)/(1+1.6*np.maximum(s-.72,0)),s)
    g=s.mean(2,keepdims=True); s=g+(s-g)*.84
    s=np.clip(s,0,1); s=s+.03*np.sin(2*np.pi*(s-.5))*np.where(s<.5,.45,1)
    return np.clip(s*m+b*(1-m),0,1),m
def up(o):
    u=cv2.resize(o,(OW,OH),interpolation=cv2.INTER_LANCZOS4)
    return np.clip(u+.45*(u-cv2.GaussianBlur(u,(0,0),1.8)),0,1)
def job(z):
    n,f,a=z; k=MK[1] if n>=142 else None; a=cv2.inpaint(a,k,3,cv2.INPAINT_TELEA) if k is not None else a; o,m=treat(f,a); u=(up(o)*255+.5).astype(np.uint8)
    return u.tobytes(),(np.clip(cv2.resize(m,(OW,OH),interpolation=cv2.INTER_CUBIC),0,1)*255).astype(np.uint8)
def rd(p,fmt,ch,pre=[]):
    q=subprocess.Popen(["ffmpeg","-v","error",*pre,"-i",p,*(["-vf","alphaextract"] if ch==1 else []),"-f","rawvideo","-pix_fmt",fmt,"-"],stdout=subprocess.PIPE)
    while True:
        d=q.stdout.read(W*H*ch)
        if len(d)<W*H*ch: return
        yield np.frombuffer(d,np.uint8).reshape((H,W,3) if ch==3 else (H,W))
if __name__=="__main__":
    src,fg,out,*r=sys.argv[1:]; cv2.setNumThreads(1)
    wins=[(round(float(r[i])*30),round(float(r[i+1])*30),r[i+2]) for i in range(0,len(r),3)]
    enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{OW}x{OH}","-r","30","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv","-c:v","libx264","-preset","veryfast","-crf","17","-g","15","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-movflags","+faststart",out],stdin=subprocess.PIPE)
    ew={w:subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgra","-s",f"{OW}x{OH}","-r","30","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv","-c:v","libvpx-vp9","-pix_fmt","yuva420p","-crf","22","-b:v","0","-deadline","realtime","-cpu-used","6","-g","15","-row-mt","1","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",w[2]],stdin=subprocess.PIPE) for w in wins}
    n=0
    with Pool(4,init,(src,)) as p:
        for u,m in p.imap(job,zip(range(10**6),rd(src,"bgr24",3),rd(fg,"gray",1,["-c:v","libvpx-vp9"])),chunksize=4):
            enc.stdin.write(u)
            for w,e in ew.items():
                if w[0]<=n<w[1]: e.stdin.write(np.dstack([np.frombuffer(u,np.uint8).reshape(OH,OW,3),m]).tobytes())
            n+=1
    for e in [enc,*ew.values()]: e.stdin.close(); e.wait()
    print("frames",n)
