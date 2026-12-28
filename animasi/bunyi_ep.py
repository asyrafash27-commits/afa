"""Muzik + narasi. python bunyi_ep.py EPISOD DIR_SUARA OUT.wav"""
import sys, os, numpy as np, scipy.io.wavfile as W
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bunyi.py')).read()
import importlib
T = importlib.import_module(f'ep{sys.argv.pop(1)}_teks'); MULA = T.MULA
src = src.replace(src[src.index('MULA = ['):src.index(']', src.index('MULA = ['))+1], 'MULA = '+repr(MULA)).replace(' if i == 9 else 1', f' if i in {T.PERLAHAN} else 1')
i = src.index('bahagian(0, 11.1'); j = src.index('def piano'); k = src.index('# penutup sebak'); b0 = src.index('def boop'); b1 = src.index('for t in (6.9'); r0 = src.index('rng = '); r1 = src.index('for x in np.concatenate'); m0 = src.index('ir = rng')
exec(src[:i]+src[j:k]+src[b0:b1]+src[r0:r1])
def sayu(t0, t1, prog, bar, g=.12, p=.055):
    t = t0; n = 0
    while t < t1-.2:
        ch = prog[n % len(prog)]; put(t, pad(ch, min(bar, t1-t)+.6), 0, p); put(t, piano(ch[0]-12), -.2, g)
        for q, x in enumerate((ch[1], ch[2], ch[0]+12, ch[2])): 
            if t+(q+1)*bar/5 < t1: put(t+(q+1)*bar/5, piano(x, 2.4), .2, g*.7)
        t += bar; n += 1
T.muzik(globals())
exec(src[m0:])
