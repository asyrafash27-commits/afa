"""Cantum video + topeng + grafik. python susun.py POTONG TOPENG GDIR OUTDIR/F.jpg-dir (f1,f2,.. | A B)"""
import sys, cv2, json, os, numpy as np
vid, tp, g, out = sys.argv[1:5]; L = [int(x) for x in sys.argv[5].split(',')] if ',' in sys.argv[5] else list(range(int(sys.argv[5]), int(sys.argv[6])))
cv2.setNumThreads(1); os.makedirs(out, exist_ok=True); cv, cm = cv2.VideoCapture(vid), cv2.VideoCapture(tp); W, H = 1080, 1920; pos = -1
yy = np.linspace(0, 1, H, dtype='f4')[:, None]; xx = np.linspace(-1, 1, W, dtype='f4')[None]
bawah = np.clip((yy*H-1180)/130, 0, 1)[..., None]                       # meja kekal tajam
vig = (1-.22*np.clip(xx**2*.7+(yy*2-1)**2*.6-.25, 0, 1))[..., None]
tepi = np.clip((1345-yy*H)/25, 0, 1)[..., None]
def tampal(im, p, e=1):
    if not os.path.exists(p): return im
    a = cv2.imread(p, -1)
    if a.shape[2] < 4: return a.astype('f4')     # bingkai legap penuh
    m = a[:, :, 3:].astype('f4')/255*e; return im*(1-m)+a[:, :, :3]*m
for f in L:
    k = json.load(open(f'{g}/k/{f:04d}.json'))
    if not k['pc']:
        if f != pos+1: cv.set(1, f); cm.set(1, f)
        im = cv.read()[1].astype('f4'); m = cm.read()[1][:, :, :1]; pos = f
        m = cv2.GaussianBlur(cv2.resize(m, (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 1.2).astype('f4')[..., None]/255; m = np.clip((m-.22)/.72, 0, 1); gy = im.mean(2, keepdims=True); im = gy+(im-gy)*.80; im = 255*(im/255)**.86
        kab = cv2.resize(cv2.GaussianBlur(cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA), (0, 0), 3.5+4*k['d']), (W, H))
        lt = kab*(1-bawah)+im*bawah; gel = .90-.50*k['d']*(1-bawah[..., :1]*.6)
        lt = lt*gel+np.array([46, 16, 24], 'f4')*k['d']*.55*(1-bawah)
        lt = tampal(lt, f'{g}/b/{f:04d}.png', tepi)
        im = (lt*(1-m)+im*m)*vig
        z = k['z']; M = np.array([[z, 0, 560*(1-z)], [0, z, 700*(1-z)+640*k['s']]], 'f4'); im = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        if k['kil'] > 0: im = im*(1-k['kil'])+np.array([200, 235, 255], 'f4')*k['kil']
    else: im = np.zeros((H, W, 3), 'f4')
    cv2.imwrite(f'{out}/{f:04d}.jpg', tampal(im, f'{g}/f/{f:04d}.png').clip(0, 255).astype('u1'), [1, 95])
