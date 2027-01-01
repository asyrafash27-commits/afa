"""Garis masa suntingan: buang jeda dan ayat berulang, petakan perkataan. Keluaran: rancang.json"""
import json, sys, re
W = json.load(open(sys.argv[1])); D = json.load(open(sys.argv[2])); out = sys.argv[3]     # perkataan, senarai senyap [[a,b],..]
BUANG = [(38.95, 46.42), (73.45, 74.70)]; HUJUNG = (.24, 82.78); G = .11; FPS = 30
seg = []; t = HUJUNG[0]
potong = sorted([(a+G, b-G) for a, b in D if b-a > 2*G+.08 and b > HUJUNG[0]+.3 and a < HUJUNG[1]-.1]+BUANG)
for a, b in potong:
    if a > t+.05: seg.append([t, a])
    t = max(t, b)
if HUJUNG[1] > t: seg.append([t, HUJUNG[1]])
r = []; o = 0                                       # bulatkan kepada bingkai
for a, b in seg:
    n = round((b-a)*FPS)
    if n < 3: continue
    r.append(dict(a=a, n=n, o=o)); o += n
def peta(x):
    for s in r:
        if x < s['a']: return s['o']/FPS
        if x < s['a']+s['n']/FPS: return s['o']/FPS+x-s['a']
    return o/FPS
B = {'berkepuluhan': 'berkeperluan', 'pendekaan': 'Pendidikan', 'Perikan': 'Pendidikan', 'Univers': 'Universe', 'universe': 'Universe'}
w = []
for x in W:
    if x[2] == 'menyertai': x[0] = 74.75
for a, b, x, p in W:
    if any(c <= (a+b)/2 <= d-.12 for c, d in BUANG): continue
    for c, d in D:
        if c-.05 <= a < d-.02: a = d
    if x.startswith('-'): w[-1][2] += x; w[-1][1] = peta(b); continue
    x = B.get(x.strip(',.'), x.strip(',.')); w.append([peta(a), peta(max(a+.1, b)), x])
for i in range(len(w)-1): w[i][1] = max(w[i][0]+.08, min(w[i][1], w[i+1][0]))
i = max(i for i, x in enumerate(w) if x[2] == 'Cikgu'); w[i][0] = w[i+2][0]-.72; w[i][1] = w[i+1][0] = w[i+2][0]-.42     # masa disahkan dengan transkrip kedua
json.dump(dict(seg=r, n=o, w=w), open(out, 'w')); print(len(r), o/FPS); print(' '.join(f'{a:.2f}:{x}' for a, b, x in w))
