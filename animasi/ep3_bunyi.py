"""Muzik + narasi Episod 3. python ep3_bunyi.py DIR_SUARA OUT.wav"""
import sys, os, numpy as np, scipy.io.wavfile as W
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bunyi.py')).read()
from ep3_teks import MULA
src = src.replace(src[src.index('MULA = ['):src.index(']', src.index('MULA = ['))+1], 'MULA = '+repr(MULA)).replace(' if i == 9 else 1', ' if i in (5, 8) else 1')
i = src.index('bahagian(0, 11.1'); j = src.index('def piano'); k = src.index('# penutup sebak'); b0 = src.index('def boop'); b1 = src.index('for t in (6.9'); r0 = src.index('rng = '); r1 = src.index('for x in np.concatenate'); m0 = src.index('ir = rng')
exec(src[:i]+src[j:k]+src[b0:b1]+src[r0:r1])
def sayu(t0, t1, prog, bar, g=.12, p=.055):
    t = t0; n = 0
    while t < t1-.2:
        ch = prog[n % len(prog)]; put(t, pad(ch, min(bar, t1-t)+.6), 0, p); put(t, piano(ch[0]-12), -.2, g)
        for q, x in enumerate((ch[1], ch[2], ch[0]+12, ch[2])): 
            if t+(q+1)*bar/5 < t1: put(t+(q+1)*bar/5, piano(x, 2.4), .2, g*.7)
        t += bar; n += 1
bahagian(0, 9.0, [C, F, G], .75, .14, [0, None, 1, 2, None, 3, 2, 1], .07)
bahagian(9.0, 15.8, [F, G, A, C], .425, .13, [0, 2, 3, 2, 4, 3, 2, 1]); bahagian(15.8, 21.8, [C, G, F, G], .375, .15, [0, 3, 1, 3, 2, 3, 4, 3])
bahagian(21.8, 27.4, [A, F, G, C], .35, .14, [0, 1, 3, 1, 2, 4, 2, 1]); sayu(27.4, 33.2, [A, F, C], 1.93)
bahagian(33.2, 39.6, [F, C, G, C], .4, .13, [0, 2, 1, 2, 3, 2, 1, 2], .06); bahagian(39.6, 48.2, [C, G, A, F], .5375, .12, [0, 2, 1, 3, 2, 3, 1, 2], .07)
put(48.2, pad(C, 1.8), 0, .1)
for q, n in enumerate((60, 67, 72, 76)): put(48.2+q*.1, piano(n, 1.8), 0, .13)
put(3.2, boop(300, 900, .35), 0, .13)
for q in range(4): put(12.0+q*.75, boop(900, 300, .22), .3*(-1)**q, .13)
for x in np.arange(15.9, 21.6, .42): put(x, boop(220, 480, .2), 0, .12)
for q in range(3): put(23.7+.15*q, boop(600, 1100, .1), 0, .14)
for q, n in enumerate((84, 88, 91, 96)): put(45.7+q*.06, pluck(n, .9), .3, .07); put(35.7+q*.06, pluck(n-5, .8), -.3, .06)
exec(src[m0:])
