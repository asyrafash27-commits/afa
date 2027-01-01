"""Muzik wira asli + kesan bunyi + suara. python bunyi_u.py SUARA.wav T.json OUT.wav"""
import sys, json, numpy as np, scipy.io.wavfile as WF
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; T = json.load(open(sys.argv[2])); N = int(T['akhir']*SR); v = WF.read(sys.argv[1])[1].astype('f8'); V = np.zeros(N); V[:len(v)] = v[:N]
M = np.zeros((N, 2)); F = np.zeros((N, 2)); rng = np.random.default_rng(3); hz = lambda n: 440*2**((n-69)/12); tt = lambda d: np.arange(int(d*SR))/SR
def put(B, t, x, g=1, pan=0):
    s = int(t*SR); e = min(N, s+len(x))
    if 0 <= s < e: B[s:e, 0] += x[:e-s]*g*(1-pan); B[s:e, 1] += x[:e-s]*g*(1+pan)
bp = lambda x, a, b: sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x); lp = lambda x, a: sosfilt(butter(2, a, 'low', fs=SR, output='sos'), x)
def brass(n, d): t = tt(d); return lp(sum(np.sin(2*np.pi*hz(n)*k*t*(1+.0015*j)+j)/k for k in range(1, 9) for j in (-1, 1)), 1700)*np.minimum(1, t/.05)*np.minimum(1, (d-t)/.12)*.14
def strg(n, d): t = tt(d); return lp(sum(np.sin(2*np.pi*hz(n)*k*t*(1+.003*j)+j)/k for k in range(1, 7) for j in (-1, 0, 1)), 1400)*np.minimum(1, t/.35)*np.minimum(1, (d-t)/.4)*.06
def stac(n): t = tt(.24); return lp(sum(np.sin(2*np.pi*hz(n)*k*t)/k for k in range(1, 9)), 2400)*np.exp(-t*15)*np.minimum(1, t/.006)*.22
def dram(d=.7): t = tt(d); return np.sin(2*np.pi*np.cumsum(50+70*np.exp(-t*28))/SR)*np.exp(-t*6)*.9
def snr(): t = tt(.16); return bp(rng.normal(size=len(t)), 1500, 7000)*np.exp(-t*32)*.35
def hat(): t = tt(.05); return bp(rng.normal(size=len(t)), 7000, 14000)*np.exp(-t*90)*.3
def wus(d=.45, a=400, b=5000): t = tt(d); x = rng.normal(size=len(t)); w = np.sin(np.pi*t/d)**2; return (bp(x, a, a*3)*(1-t/d)+bp(x, b/2, b)*t/d)*w*.5
def boom(): t = tt(1.5); return np.sin(2*np.pi*np.cumsum(36+60*np.exp(-t*9))/SR)*np.exp(-t*2.6)+.4*lp(rng.normal(size=len(t)), 500)*np.exp(-t*7)
def pop(a=420, b=980): t = tt(.11); return np.sin(2*np.pi*np.cumsum(a+(b-a)*t/.11)/SR)*np.sin(np.pi*t/.11)*.5
def ding(n=88): t = tt(1.1); return (np.sin(2*np.pi*hz(n)*t)+.4*np.sin(2*np.pi*hz(n)*2.76*t)*np.exp(-t*6))*np.exp(-t*4.5)*.3
def klik(): t = tt(.03); return bp(rng.normal(size=len(t)), 1500, 6000)*np.exp(-t*200)
# irama: 104 bpm; Dm - Bb - F - C, riang dan wira
b = 60/104; P = [(50, 57, 62, 65), (46, 53, 58, 62), (53, 57, 60, 65), (48, 55, 60, 64)]; t = 0; k = 0; end = T['tamat']
while t < end-.1:
    c = P[k % 4]; penuh = T['ia'] <= t < T['dan'] or T['jadi'] <= t < T['eps'] or t > T['sama']
    for n in c[1:]: put(M, t, strg(n, min(4*b+.3, end-t+.2)), .9)
    for q in range(8): put(M, t+q*b/2, stac(c[(0, 2, 1, 2, 3, 2, 1, 2)[q]]+12), .55, .3*(-1)**q)
    put(M, t, dram(), .5); put(M, t+2.5*b, dram(.5), .32)
    if penuh:
        put(M, t+b, snr(), .5); put(M, t+3*b, snr(), .5)
        for q in range(8): put(M, t+q*b/2, hat(), .28, .4)
    t += 4*b; k += 1
def fanfare(t, g=1):
    for d, n, l in ((0, 62, .2), (.2, 65, .2), (.4, 69, 1.3)):
        for h in (0, -5, -12): put(M, t+d, brass(n+h, l), .8*g)
put(F, 0, boom(), .55); put(F, 0, wus(.5), .5)
for x in (.5, 1.1): put(F, x, wus(.22, 1500, 9000), .7)
put(F, 1.6, pop(), .7); put(F, 1.65, ding(), .4)
for a, p, h, c in ((T['un'], T['pk'], T['kh'], T['cg']), (T['un2'], T['pk2'], T['kh2'], T['cg2'])):
    put(F, a-.35, wus(.45), .6); fanfare(a, .8); [put(F, x, boom(), .5) for x in (p, h)]; put(F, c, boom(), .65); put(F, c+.03, ding(86), .4)
for x in ('ia', 'dan', 'jadi', 'eps'): put(F, T[x]-.25, wus(.5), .6)
for x in ('adam', 'ali', 'abu', 'dunia', 'anak', 'sed', 'mak', 'mud', 'rin', 'pad', 'sama'): put(F, T[x], pop(), .75); put(F, T[x]+.03, ding(81), .16)
for x in ('ban', 'sok', 'input', 'idea', 'kel2'): put(F, T[x]-.05, wus(.25, 900, 7000), .5); put(F, T[x], dram(), .5)
put(F, T['idea']+.15, ding(93), .6)
A = T['jad']+1.1; L = (T['kg']-A)/3.25
for i in range(4): put(F, A+i*L, wus(.2, 900, 6000), .4); put(F, A+i*L+.55, pop(500, 1200), .7); put(F, A+i*L+.57, ding((81, 84, 88, 93)[i]), .28)
put(F, T['ny']+.45, klik(), 1.2); [put(F, T['ny']+.5+.07*i, ding(n), .3) for i, n in enumerate((81, 86, 90))]
e = T['tamat']; t = tt(.35); put(F, e, np.sin(2*np.pi*np.cumsum(700-1500*t)/SR)*np.exp(-t*5), .3); put(F, e+.12, pop(300, 600), .6)
put(F, e+1.1, wus(1.0, 300, 5000), .8); put(F, e+1.6, boom(), .9)
for d, n, l in ((1.6, 62, .22), (1.82, 65, .22), (2.04, 69, .22), (2.26, 74, 1.5)):
    for h in (0, -5, -12): put(M, e+d, brass(n+h, l), 1.1)
ir = rng.normal(size=(int(.9*SR), 2))*np.exp(-np.arange(int(.9*SR))/SR*6)[:, None]; ir /= np.sqrt((ir**2).sum(0))
B = M+F*.9; B = B*.85+np.stack([fftconvolve(B[:, c], ir[:, c])[:N] for c in (0, 1)], 1)*.18
en = np.sqrt(np.convolve(V**2, np.ones(2400)/2400, 'same')); r = np.sqrt((V[en > .25*en.max()]**2).mean()); V *= .13/r; aktif = np.convolve((en > .12*en.max()).astype(float), np.ones(9600)/9600, 'same')
# muzik turun bila cikgu bercakap
MF = np.zeros((N, 2)); MF += B*(.60-.36*aktif[:, None]); Y = V[:, None]*1.25+MF*.55; Y[-9600:] *= np.linspace(1, 0, 9600)[:, None]
Y = np.tanh(Y*1.1); WF.write(sys.argv[3], SR, (Y/max(1, np.abs(Y).max())*.92).astype('f4'))
m = MF*.55; s = aktif > .9; print('suara/muzik dB %.1f' % (20*np.log10(np.sqrt((V[s]**2).mean())*1.25/np.sqrt((m[s]**2).mean()))))
