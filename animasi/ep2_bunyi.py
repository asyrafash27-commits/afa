"""Muzik + narasi Episod 2. python ep2_bunyi.py DIR_SUARA OUT.wav"""
import sys, os, numpy as np, scipy.io.wavfile as W
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bunyi.py')).read()
from ep2_teks import MULA
src = src.replace(src[src.index('MULA = ['):src.index(']', src.index('MULA = ['))+1], 'MULA = '+repr(MULA)).replace(' if i == 9 else 1', ' if i in (1, 9) else 1')
i = src.index('bahagian(0, 11.1'); j = src.index('def piano'); k = src.index('# penutup sebak'); b0 = src.index('def boop'); b1 = src.index('for t in (6.9'); r0 = src.index('rng = '); r1 = src.index('for x in np.concatenate'); m0 = src.index('ir = rng')
exec(src[:i]+src[j:k]+src[b0:b1]+src[r0:r1])
def sayu(t0, t1, prog, bar, g=.12, p=.055):
    t = t0; n = 0
    while t < t1-.2:
        ch = prog[n % len(prog)]; put(t, pad(ch, min(bar, t1-t)+.6), 0, p); put(t, piano(ch[0]-12), -.2, g)
        for q, x in enumerate((ch[1], ch[2], ch[0]+12, ch[2])): 
            if t+(q+1)*bar/5 < t1: put(t+(q+1)*bar/5, piano(x, 2.4), .2, g*.7)
        t += bar; n += 1
bahagian(0, 6.6, [A, D, E, A], .413, .12, [0, 1, 0, 2, 0, 1, 0, 2], .06)
sayu(6.6, 11.9, [A, F], 2.65); sayu(11.9, 18.6, [F, C, G], 2.23, .13)
sayu(18.6, 25.2, [A, F, C], 2.2, .10); bahagian(25.2, 28.9, [C, G], .4625, .13, [0, 2, 1, 2, 3, 2, 1, 2])
bahagian(28.9, 40.6, [F, G, A, C, F], .585, .10, [0, None, 1, 2, None, 1, 3, None], .06); sayu(40.6, 48.2, [F, G, C, A], 1.9, .14, .07)
put(48.2, pad(C, 1.8), 0, .1)
for q, n in enumerate((60, 67, 72, 76)): put(48.2+q*.1, piano(n, 1.8), 0, .13)
for x in np.arange(.5, 6, .9): put(x, sosfilt(butter(2, [1500, 6000], 'band', fs=SR, output='sos'), rng.normal(size=int(.25*SR))*np.hanning(int(.25*SR))), rng.uniform(-.6, .6), .05)
put(9.0, boop(400, 700), 0, .1)
for q in range(5): put(18.6+1.4+q, boop(700, 950, .08), .2, .08)
for x in (34.9, 36.3, 37.8): put(x, boop(400, 900), 0, .13); put(x+.08, pluck(84, .8), .2, .06)
exec(src[m0:])
