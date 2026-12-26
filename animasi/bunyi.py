"""Narasi beremosi (Malaysian F5-TTS) + muzik & kesan bunyi disintesis. python bunyi.py DIR_VO OUT.wav"""
import sys, numpy as np, scipy.io.wavfile as W
from scipy.signal import resample_poly, fftconvolve, butter, sosfilt
SR = 48000; N = SR*50; vo, out = sys.argv[1:3]
MULA = [.9, 3.4, 5.9, 12.0, 18.0, 24.1, 30.0, 35.0, 38.3, 43.85]
V = np.zeros(N); env = np.zeros(N)
for i, t in enumerate(MULA):
    sr, a = W.read(f'{vo}/{i}.wav'); g = np.gcd(SR, sr); a = resample_poly(a/32768, SR//g, sr//g)
    a = sosfilt(butter(2, 90, 'high', fs=SR, output='sos'), a); a *= .11/np.sqrt((a[abs(a) > .02]**2).mean())
    a *= .85 if i == 9 else 1; s = int(t*SR); V[s:s+len(a)] += a; env[s:s+len(a)] = 1
env = np.convolve(env[::480], np.ones(35)/35, 'same').repeat(480)[:N]
Mx = np.zeros((N, 2))
def put(t, x, pan=0, g=1):
    s = int(t*SR); e = min(N, s+len(x))
    if e > s: Mx[s:e, 0] += x[:e-s]*g*(1-pan)*.7; Mx[s:e, 1] += x[:e-s]*g*(1+pan)*.7
f = lambda n: 440*2**((n-69)/12)
def pluck(n, d=1.4):
    t = np.arange(int(d*SR))/SR; w = f(n)
    return (np.sin(2*np.pi*w*t)*np.exp(-t*3.6)+.35*np.sin(2*np.pi*w*2*t)*np.exp(-t*6)+.12*np.sin(2*np.pi*w*5.4*t)*np.exp(-t*22))*np.minimum(1, t/.004)
def pad(ns, d):
    t = np.arange(int(d*SR))/SR; e = np.minimum(1, t/.7)*np.minimum(1, (d-t)/.8)
    return sum(np.sin(2*np.pi*f(n)*k*t+i)/k**2 for i, n in enumerate(ns) for k in (1, 1.003, 2))*e/len(ns)
C, G, A, F, E, D = [60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60], [52, 55, 59], [50, 53, 57]
def bahagian(t0, t1, prog, beat, g, pola, padg=.05):
    bar = beat*4; k = 0; t = t0
    while t < t1-.05:
        ch = prog[k % len(prog)]; d = min(bar, t1-t); put(t, pad(ch, d+.7), 0, padg); put(t, pluck(ch[0]-12, 2), 0, g*.9)
        for j, p in enumerate(pola):
            x = t+j*bar/len(pola)
            if p is not None and x < t1-.05: put(x, pluck(ch[p % 3]+12*(p//3)+12), .4*(-1)**j, g*(1 if j % 4 == 0 else .75))
        t += bar; k += 1
bahagian(0, 11.1, [C, F, G, C], .462, .15, [0, 2, 1, 2, 3, 2, 1, 2])
bahagian(11.1, 17, [A, F, D, E], .492, .12, [0, None, 1, 2, None, 1, None, 2])
bahagian(17, 23.5, [A, F, C, G], .8125, .11, [0, None, 1, None, 2, None, 1, None])
bahagian(23.5, 29.7, [F, G, A, C], .3875, .11, [0, 1, 2, 3, 4, 3, 2, 1], .08)
bahagian(29.7, 43.8, [C, G, A, F], .441, .15, [0, 2, 1, 2, 3, 2, 4, 2])
def piano(n, d=3.2):
    t = np.arange(int(d*SR))/SR; w = f(n)
    return sum(np.sin(2*np.pi*w*k*t)*np.exp(-t*(1.1+.7*k))/k**1.8 for k in (1, 2, 3, 4))*np.minimum(1, t/.012)*np.minimum(1, (d-t)/.3)
# penutup sebak: piano perlahan Am - F - G - C
for t0, ch, mel in ((43.8, A, (76, 72)), (45.25, F, (69, 72)), (46.7, G, (74, 71)), (48.2, C, (72, 76))):
    put(t0, pad(ch, 2.0), 0, .06); put(t0, piano(ch[0]-12), -.2, .13)
    for k, n in enumerate(ch[1:]): put(t0+.18*(k+1), piano(n), .15, .08)
    for k, n in enumerate(mel): put(t0+.36+.55*k, piano(n), .25, .12)
def boop(a, b, d=.16):
    t = np.arange(int(d*SR))/SR; return np.sin(2*np.pi*np.cumsum(a+(b-a)*t/d)/SR)*np.sin(np.pi*t/d)
for t in (6.9, 7.15, 7.4, 7.65, 12.6, 13.1, 20.2): put(t, boop(400, 900), 0, .13)
for i in range(4): put(27.2+i*.28, pluck(72+[0, 4, 7, 12][i]), 0, .16); put(29.9+i*.12, boop(500, 800, .09), .3, .09)
for i in range(6): put(4.5+i*.62 if i < 3 else 35.1+.72*(i-3), boop(220, 480, .22), 0, .12)
for t in (34.3, 39.6): put(t, boop(700, 500, .06), 0, .2)
for t in (20.25, 40.3):
    for j, n in enumerate((84, 88, 91, 96)): put(t+j*.06, pluck(n, .9), .3, .07)
rng = np.random.default_rng(1); t = np.arange(int(.03*SR))/SR   # tepukan
for x in np.concatenate([np.arange(40.2, 43.2, .143), np.arange(40.27, 43.2, .143), np.arange(35.3, 37.8, .2856)]):
    put(x+rng.uniform(0, .02), sosfilt(butter(2, [900, 3500], 'band', fs=SR, output='sos'), rng.normal(size=len(t))*np.exp(-t*160)), rng.uniform(-.5, .5), .16)
ir = rng.normal(size=(int(1.1*SR), 2))*np.exp(-np.arange(int(1.1*SR))/SR*5)[:, None]; ir /= np.sqrt((ir**2).sum(0))
wet = np.stack([fftconvolve(Mx[:, c], ir[:, c])[:N] for c in (0, 1)], 1)
Y = (Mx*.85+wet*.22)*(1-.6*env[:, None])*.8+V[:, None]*1.25
Y[-int(.5*SR):] *= np.linspace(1, 0, int(.5*SR))[:, None]
Y = np.tanh(Y/np.abs(Y).max()*1.3)/np.tanh(1.3)*.89
W.write(out, SR, (Y*32767).astype(np.int16))
