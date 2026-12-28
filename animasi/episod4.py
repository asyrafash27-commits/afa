"""Dunia Adam, Episod 4: Adam jumpa doktor, kriteria DSM-5 (menegak 9:16, 50 s). Guna: sama seperti episod2.py"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import episod2 as E
from episod2 import *
PT = mat('FFFFFF', .5, emit=.25); GL = mat('2B2F4A', .7); HJ = mat('3FB56B', .45, emit=.3)
CEK = [(-.5, .05), (-.33, .22), (-.12, .0), (.36, .52), (.52, .34), (-.12, -.34)]
A.GROUP = 'tunggu'
box((7, .1, 5), mat('F7D9C4', .9), None, (0, 2.1, 2.5), bev=0); box((8, 7, .1), mat('D9C3A5', .5), None, (0, 0, -.05), bev=0); box((7, .06, .16), mat('FFFFFF', .7), None, (0, 2.03, .08), bev=.01)
box((2.2, .62, .10), mat('2FA79B', .6), None, (.1, 1.47, .45), bev=.04); box((2.2, .10, .5), mat('2FA79B', .6), None, (.1, 1.80, .82), bev=.04)
for q in (-.9, .1, 1.1): cyl(.03, .03, .4, mat('8A93A6', .3), None, (q, 1.47, .2), seg=12)
for x, z, c, s_ in ((-.72, 1.95, 'FF8AC0', HEART), (.92, 1.98, 'FFB51F', STAR)): box((.42, .04, .5), wh, None, (x, 2.03, z)); poly(s_, .03, mat(c, .6), None, (x, 2.0, z), scale=.14, bev=.05)
cyl(.27, .27, .05, wh, None, (.1, 2.02, 2.25), (pi/2, 0, 0)); JM = [box((.022, .02, l), GL, None, (.1, 1.985, 2.25), bev=.004) for l in (.30, .40)]
A.GROUP = 'studio'
SKR = lathe([(0, 0), (6, 0)], mat('F9C7D8', .9), None) if False else None
LT = [box((14, .1, 9), mat('F9C7D8', .95), None, (0, 3.0, 3.5), bev=0), box((14, 12, .1), mat('F9C7D8', .95), None, (0, -1.5, -.05), bev=0)]
WRN = [mat(c, .95) for c in ('FFC9DA', 'BFE3FF', 'FFE3A3', 'C9EFC6', 'D9CCFF')]
CKR = cyl(1.0, 1.02, .06, PT, None, (0, .3, .03), seg=64)
NOM = []   # nombor besar 1-5
for i, c in enumerate(('E0558A', '2F8FD8', 'E8891E', '3FA55A', '7C5CBF')):
    e = empty('nom'); ball(.27, mat(c, .45, emit=.15), e, scale=(1, .25, 1), seg=40); text(str(i+1), .36, PT, e, (0, -.08, -.01), ext=.02); NOM.append(e)
A.GROUP = 'kad'
KAD = []
def kad(c):
    e = empty('kad'); box((.34, .05, .34), PT, e, bev=.04); box((.29, .05, .29), mat(c, .6), e, (0, -.012, 0), bev=.03)
    q = empty('tk', e, (.14, -.06, -.13)); ball(.075, HJ, q, scale=(1, .4, 1), seg=20); poly(CEK, .25, PT, q, (0, -.035, 0), scale=.075, bev=.02); return e, q
for c in ('FF9EC2', 'FFC04A', '8AC8FF', 'B79BF0', '7FD6A4', 'FF8E72'): KAD.append(kad(c))
k = [x[0] for x in KAD]
poly(STAR, .03, PT, k[0], (0, -.05, 0), scale=.09)                                                  # terganggu
box((.03, .02, .15), GL, k[1], (0, -.05, 0), (0, .7, 0), bev=.004); cyl(.022, .001, .05, GL, k[1], (-.065, -.05, -.077), (0, .7+pi, 0), seg=8)  # pensel hilang
torus(.075, .014, PT, k[2], (0, -.05, 0), (pi/2, 0, 0)); box((.012, .02, .06), PT, k[2], (0, -.055, .025), bev=0); box((.045, .02, .012), PT, k[2], (.02, -.055, 0), bev=0)  # masa
poly([(-.05, .5), (.35, .5), (.1, .1), (.35, .1), (-.2, -.6), (0, -.05), (-.25, -.05)], .2, mat('FFE27A', .4, emit=.6), k[3], (0, -.05, 0), scale=.19, bev=.03)  # tenaga
box((.035, .03, .11), PT, k[4], (0, -.05, .03), bev=.012); ball(.022, PT, k[4], (0, -.05, -.065), seg=16)
ball(.075, PT, k[5], (0, -.05, .015), scale=(1.15, .3, .8), seg=20); ball(.02, PT, k[5], (-.05, -.05, -.065), scale=(1, .4, 1), seg=10)  # mencelah
for x in (-.035, 0, .035): ball(.011, GL, k[5], (x, -.075, .015), seg=10)
A.GROUP = 'kalendar'
KL = empty('kl', None, (.30, .55, 1.05)); box((.86, .07, .92), mat('2F7FA8', .6), KL, (0, .05, -.02), bev=.03); box((.80, .05, .84), PT, KL, (0, 0, -.03), bev=.01)
for x in (-.25, .25): torus(.045, .012, mat('C9D0D8', .25, metal=.8), KL, (x, -.02, .43), (0, pi/2, 0))
MKA = []
for i in range(6):
    e = empty('mk', KL, (0, -.03-.016*(6-i), .39)); box((.78, .006, .78), PT, e, (0, 0, -.41), bev=0); box((.78, .010, .17), mat(('E0558A', 'E8891E', '3FA55A', '2F8FD8', '7C5CBF', 'E8443A')[i], .6), e, (0, 0, -.09), bev=0)
    text('BULAN', .12, PT, e, (0, -.006, -.095), ext=.002); text(str(i+1), .50, GL, e, (0, -.004, -.47), ext=.002); MKA.append(e)
A.GROUP = 'kek'
KE = empty('kek', None, (.38, .05, 0)); cyl(.30, .26, .5, mat('B98A5A', .6), KE, (0, 0, .25)); cyl(.29, .29, .17, mat('F2B8CF', .6), KE, (0, 0, .59)); cyl(.30, .30, .05, PT, KE, (0, 0, .69)); cyl(.17, .17, .13, mat('FFE3B8', .6), KE, (0, 0, .77)); cyl(.18, .18, .04, PT, KE, (0, 0, .84))
for i in range(12): ball(.035, PT, KE, (.29*cos(i*pi/6), .29*sin(i*pi/6), .52), seg=12)
API = []
for i in range(6):
    x, y = .12*cos(i*pi/3), .12*sin(i*pi/3); cyl(.013, .013, .12, mat(('E8443A', '4DB6E8', 'FFB51F')[i % 3], .5), KE, (x, y, .92), seg=10); API.append(ball(.022, mat('FFB040', 1, emit=6), KE, (x, y, 1.01), scale=(1, 1, 1.6), seg=12))
DB = empty('12', None, (.0, .9, 1.85)); text('12', .62, mat('E8891E', .45, emit=.2), DB, ext=.07); text('SEBELUM UMUR', .125, mat('9A5410', .5), DB, (0, 0, .36), ext=.02)
A.GROUP = 'dua'
RMH = empty('rmh', None, (-.62, 1.0, 0)); box((.72, .55, .62), mat('FFE9C9', .7), RMH, (0, 0, .31)); poly([(-.50, 0), (.50, 0), (0, .42)], .7, mat('E8443A', .6), RMH, (0, 0, .62), bev=.02); box((.17, .03, .34), mat('8A5A34', .6), RMH, (0, -.28, .17)); ball(.014, mat('FFC02E', .3), RMH, (.05, -.30, .17), seg=10)
for q in (-1, 1): box((.15, .03, .15), mat('8FD0FF', .3, emit=.3), RMH, (q*.23, -.28, .38), bev=.01)
SKL = empty('skl', None, (.62, 1.0, 0)); box((.86, .5, .50), mat('9FD3F5', .7), SKL, (0, 0, .25)); box((.34, .56, .78), mat('4DB6E8', .7), SKL, (0, 0, .39)); poly([(-.24, 0), (.24, 0), (0, .2)], .6, mat('2F6FC0', .6), SKL, (0, 0, .78), bev=.02); box((.15, .03, .30), mat('8A5A34', .6), SKL, (0, -.29, .15))
cyl(.09, .09, .03, PT, SKL, (0, -.29, .60), (pi/2, 0, 0)); cyl(.01, .01, .34, GL, SKL, (0, 0, 1.12), seg=8); BND = box((.20, .012, .12), mat('E8443A', .6), SKL, (.11, 0, 1.22), bev=.004)
for q in (-1, 1): box((.14, .03, .14), PT, SKL, (q*.29, -.255, .30), bev=.01)
DTK = [empty('dt') for _ in range(2)]
for e in DTK: ball(.12, HJ, e, scale=(1, .35, 1), seg=28); poly(CEK, .25, PT, e, (0, -.045, 0), scale=.12, bev=.02)
A.GROUP = 'senarai'
SN = empty('sn', None, (-.36, .45, 1.22)); box((.86, .05, 1.16), mat('B98A5A', .6), SN, bev=.03); box((.78, .05, 1.04), PT, SN, (0, -.012, -.02), bev=.01); box((.30, .05, .09), mat('8A93A6', .3, metal=.7), SN, (0, -.03, .55), bev=.02)
SNT = []
for i, c in enumerate(('E0558A', '2F8FD8', 'E8891E', '3FA55A', '7C5CBF')):
    z = .34-i*.185; ball(.062, mat(c, .5), SN, (-.27, -.045, z), scale=(1, .3, 1), seg=20); text(str(i+1), .09, PT, SN, (-.27, -.068, z), ext=.004); box((.34, .012, .026), GL, SN, (.02, -.045, z+.02), bev=.003); box((.24, .012, .02), mat('B8BFCC', .8), SN, (-.03, -.045, z-.03), bev=.003)
    q = empty('sq', SN, (.29, -.05, z)); poly(CEK, .3, HJ, q, scale=.09, bev=.03); SNT.append(q)
A.show.last = None
E_LUAR = lambda *v: [w.pose(x=0, y=0, z=-60) for w in v]
CUT = [0, 5.4, 9.3, 15.2, 19.9, 24.4, 31.0, 36.9, 43.0, 50]
DD = lambda c, x: dict(x=x, y=1.42, hip=-c.hip+.60, lf=(-.12, -.43, .055), rf=(.12, -.43, .055), knee=(0, -.6, 1), legL=1.25)
def klinik_cahaya():
    world('E9F4FF', .6); setl(KEY, 210, 'FFF3E2', (-2.4, -3.2, 4)); setl(FILL, 80, 'DDEBFF', (3.4, -3.3, 2.6)); setl(RIM, 40, 'FFFFFF', (1, 1.5, 3.4)); setl(LAMP, 0); setl(SL, 0)
def studio(i, *g):
    show('watak', 'studio', *g); u = E.T-CUT[2+i]; world('FFFFFF', .62); setl(KEY, 230, 'FFF3E2', (-2.4, -3.4, 4)); setl(FILL, 90, 'FFFFFF', (3.4, -3.3, 2.6)); setl(RIM, 60, 'FFFFFF', (1, 2.2, 3.4)); setl(LAMP, 0); setl(SL, 0)
    for o in LT: o.active_material = WRN[i]
    for k_, e in enumerate(NOM): letak(e, (-.46, -.1, 1.86) if k_ == i else (0, 0, -60), (0, .1*sin(u*2), 0), pop(.05, u)*.8 if k_ == i else 1)
    E_LUAR(ayah, ibu); return u
def g1(t):   # ruang menunggu
    show('watak', 'tunggu'); klinik_cahaya(); u = t; d = sm(2.6, 3.3, u)
    JM[0].rotation_euler = (0, 1+u*.05, 0); JM[1].rotation_euler = (0, u*.6, 0); JM[0].location = (.1+.12*sin(1+u*.05), 1.985, 2.25+.12*cos(1+u*.05)); JM[1].location = (.1+.17*sin(u*.6), 1.98, 2.25+.17*cos(u*.6))
    adam.pose(.08, 1.42, .11, hy=.5*sin(u*1.3), hr=.10*sin(u*2), lh=(-.20, -.22, .46), rh=(.20, -.22, .46), smile=.7, op=.2, brow=.6, t=t, **{**DUDUK, 'lf': (-.09, -.42-.10*sin(u*7), .14+.05*sin(u*7)), 'rf': (.09, -.42+.10*sin(u*7), .14-.05*sin(u*7))})
    ibu.pose(yaw=.1, hy=mix(.1, .45, d), hp=.14, lh=(-.05, -.30, .62+.008*sin(u*13)), rh=(.05, -.30, .62), smile=-.4, brow=.5, ang=-1, t=t, **DD(ibu, -.46)); ibu.skirt.hide_render = True
    ayah.pose(yaw=-.1, hy=mix(-.1, -.45, d), hp=.10, lh=(-.14, -.40, .56), rh=(.13, -.40, .56+.035*abs(sin(u*9))), smile=-.3, brow=.7, ang=-.8, t=t, **DD(ayah, .62))
    cam((mix(-.15, .10, sm(0, 5.4, u)), mix(-2.55, -2.1, sm(0, 5.4, u)), 1.35), (.08, 1.3, 1.10), 42)
def g2(t):   # doktor senyum
    show('watak', 'klinik', 'doktor'); klinik_cahaya(); u = t-CUT[1]; E_LUAR(adam, ayah, ibu); w = sm(.3, .8, u)-sm(1.8, 2.3, u)
    doktor.pose(.02, .0, 0, yaw=.02, hy=.08*sin(u*2), hr=-.08*w, hp=.04, rh=(mix(.18, .38, w), -.20, mix(.95, 1.42, w)+.0), lh=(-.12, -.30, 1.0), smile=1, op=.45*max(0, sin(u*10)), brow=.8, t=t); doktor.skirt.hide_render = False
    cam((mix(-.15, .05, sm(0, 3.8, u)), mix(-2.6, -2.1, sm(0, 3.8, u)), 1.45), (.02, 0, 1.27), 46)
def g3(t):   # 1: enam tanda
    E.T = t; u = studio(0, 'kad')
    adam.pose(0, .3, .06+.05*abs(sin(u*4)), hy=.6*sin(u*1.4), hp=-.10, hr=.08*sin(u*2), gx=sin(u*1.4), gz=.4, lh=(-.22, -.18, .80+.05*sin(u*5)), rh=(.22, -.18, .80-.05*sin(u*5)), smile=.6, op=.35, brow=.9, t=t)
    for i, (e, q) in enumerate(KAD):
        a = .9+i*.42; x, z = ((-.47, 1.40), (.47, 1.52), (-.50, .98), (.50, 1.08), (-.47, .56), (.47, .64))[i]
        letak(e, (x, .15, z+.02*sin(u*2.5+i)), (0, .10*sin(u*2+i*2), 0), pop(a, u)*.98); q.scale = (pop(3.6+i*.28, u)*1.15+1e-4,)*3
    cam((mix(-.1, .1, sm(0, 6.8, u)), mix(-3.75, -3.4, sm(0, 6.8, u)), 1.25), (0, .3, 1.12), 44)
def g4(t):   # 2: enam bulan
    E.T = t; u = studio(1, 'kalendar')
    adam.pose(-.42, .10, .06, yaw=.5, hy=.35, hp=-.08, gx=.4, gz=.2, rh=(.24, -.22, .92+.03*sin(u*8)), lh=(-.22, -.10, .5), smile=.3, op=.3, brow=.9, t=t)
    for i, e in enumerate(MKA):
        k_ = 0 if i == 5 else sm(.55+i*.46, .95+i*.46, u); e.rotation_euler = (-2.9*k_, 0, 0); e.scale = (1, 1, 1) if k_ < .98 else (.001,)*3
    cam((mix(-.05, .1, sm(0, 4.2, u)), mix(-3.2, -2.9, sm(0, 4.2, u)), 1.3), (0, .4, 1.08), 44)
def g5(t):   # 3: sebelum umur 12
    E.T = t; u = studio(2, 'kek'); j = abs(sin(u*5))
    DB.scale = (pop(.7, u),)*3; DB.rotation_euler = (0, .05*sin(u*2.5), 0); DB.location = (.20, .9, 1.62)
    for i, f in enumerate(API): f.scale = (.022, .022, .022*(1.6+.4*sin(u*17+i*2)))
    adam.pose(-.30, .05, .06+.06*j, yaw=.4, scale=.84, hy=.15, hp=.05, lh=(-.12, -.28, .78+.08*sin(u*10)), rh=(.12, -.28, .78-.08*sin(u*10)), smile=1, op=.6, brow=.9, t=t)
    cam((mix(.1, -.05, sm(0, 4.2, u)), mix(-3.55, -3.25, sm(0, 4.2, u)), 1.25), (0, .3, 1.08), 44)
def g6(t):   # 4: dua tempat
    E.T = t; u = studio(3, 'dua'); k_ = sm(4.5, 5.3, u); h = sin(pi*k_); BND.rotation_euler = (0, 0, .2*sin(u*7))
    x = mix(-.42, .42, k_); j = abs(sin(u*6))*.07
    adam.pose(x, -.02, .06+.42*h+j, yaw=.5*h-.0, side=.15*sin(u*6), hy=mix(-.25, .25, k_), lh=(-.28, -.08, .72+.25*abs(sin(u*6))), rh=(.28, -.08, .72+.25*abs(cos(u*6))), lf=(-.08-.08*h, -.02, .055), rf=(.08+.08*h, -.02, .055), smile=.9, op=.7, brow=.9, t=t)
    letak(DTK[0], (-.62, .5, 1.34), (0, .08*sin(u*3), 0), pop(4.2, u)); letak(DTK[1], (.62, .5, 1.62), (0, .08*sin(u*3+1), 0), pop(5.5, u))
    cam((mix(-.12, .12, sm(0, 6, u)), mix(-3.7, -3.4, sm(0, 6, u)), 1.35), (0, .5, 1.02), 44)
def g7(t):   # 5: senarai lengkap
    E.T = t; u = studio(4, 'senarai', 'doktor'); NOM[4].location = (.36, .3, 1.98); E_LUAR(adam); p = sm(1.0, 1.6, u)
    for i, q in enumerate(SNT): q.scale = (1,)*3 if i < 4 else (pop(1.9, u)*1.1+1e-4,)*3
    SN.rotation_euler = (0, .02*sin(u*2), .10)
    doktor.pose(.40, .25, .06, yaw=-.25, hy=mix(.15, -.3, p)+.35*sm(3.2, 3.8, u), hp=.06, lh=(mix(-.2, -.30, p), -.24, mix(1.0, .92, p)+.02*sin(u*4)), rh=(.17, -.28, .98), smile=.8, op=.5*max(0, sin(u*10)), brow=.7, t=t); doktor.skirt.hide_render = False
    cam((mix(.15, -.05, sm(0, 6, u)), mix(-3.45, -3.2, sm(0, 6, u)), 1.35), (-.04, .35, 1.12), 44)
def g8(t):   # diagnosis, ibu sebak
    show('watak', 'klinik', 'sedih'); klinik_cahaya(); u = t-CUT[7]; k_ = sm(2.4, 3.4, u); CORET.o.hide_render = True
    for o in KRT: o[0].location = (0, 0, -60)
    for o in AIR[2:]: o.location = (0, 0, -60)
    ibu.pose(-.12, .15, 0, yaw=.10, hy=.15, hp=mix(.05, .24, k_), hr=.12*k_, lh=(-.12, -.27, mix(1.0, .92, k_)), rh=(mix(.10, .09, k_), mix(-.30, -.27, k_), mix(.98, 1.18, k_)), smile=mix(-.1, -.65, k_), brow=.5, ang=-1.1*k_, lid=.35*k_+.2, gz=-.3*k_, t=t); ibu.skirt.hide_render = False
    ayah.pose(.40, .34, 0, yaw=-.45, hy=-.15, hp=.14, hr=-.08, lhw=(mix(.22, .06, k_), .02, 1.0), rh=(.24, -.16, .82), smile=.05, brow=.6, ang=-.8, t=t)
    adam.pose(-.52, -.12, 0, yaw=.75, hy=.15, hp=-.26, gz=.6, gx=.3, rhw=(-.30, -.10, .70), lh=(-.20, -.05, .46), smile=-.05, brow=.9, ang=-.5, t=t)
    for i, o in enumerate(AIR[:2]):
        a = (u*.42+i*.5) % 1; o.location = ibu.H.matrix_world @ V(((-1)**i*.10, -.225, -.03-.15*a)); o.scale = [.019*s*sm(2.6, 3.2, u)+1e-5 for s in (1, .8, 1.35)]
    cam((mix(.12, -.04, sm(0, 6.4, u)), mix(-3.5, -2.9, sm(0, 6.4, u)), 1.3), (-.08, .1, mix(1.08, 1.12, sm(0, 6, u))), 44)
def g9(t):   # peluk bertiga
    show('watak', 'taman', 'hati'); u = t-CUT[8]; g = gz(0, 0); h = sm(.2, 1.4, u); sw = .03*sin(u*1.5)*h
    world('FFD8C0', .7); setl(KEY, 200, 'FFE2C0', (-3, -4, 3.8)); setl(FILL, 60, 'FFD0D8', (4, -4, 2.5)); setl(RIM, 0); setl(LAMP, 0); setl(SL, 3.2, 'FFC07A', (4, 9, 6), (0, 0, 0))
    adam.pose(0, .02, g, side=sw, hy=.10*sin(u), hp=-.10, lhw=(mix(-.26, -.22, h), -.16, g+mix(.5, .66, h)), rhw=(mix(.26, .22, h), -.16, g+mix(.5, .66, h)), smile=1, op=.35*(1-sm(3, 4, u)), lid=.97*sm(3.2, 3.9, u), brow=.7, t=t)
    ibu.pose(mix(-.62, -.40, h), .16, gz(-.4, .16), yaw=.75, side=sw, hy=-.05, hr=.16*h, hp=.08, rhw=(mix(-.2, .10, h), -.21, g+.55), lhw=(mix(-.5, -.16, h), -.22, g+.62), smile=.9, lid=.95*sm(2.0, 2.7, u), brow=.5, ang=-.2, t=t, **KNEEL(ibu)); ibu.skirt.hide_render = False
    ayah.pose(mix(.64, .42, h), .20, gz(.42, .2), yaw=-.75, side=sw, hy=.05, hr=-.14*h, hp=.10, lhw=(mix(.3, -.02, h), -.20, g+.45), rhw=(mix(.5, .2, h), -.14, g+.70), smile=1, brow=.5, t=t, **KNEEL(ayah))
    for i, o in enumerate(HT):
        a = u-1.6-i*.7; letak(o, ((-.45, .4, -.1, .55, -.6)[i]+.08*sin(a*2+i), .2, g+1.45+max(0, a)*.2), (0, 0, .5*sin(a*2)), .08*pop(0, a)*(1-sm(3.4, 4.2, a))+1e-4)
    cam((mix(.2, 0, sm(0, 7, u)), mix(-3.0, -3.7, sm(0, 7, u)), g+.95), (0, .1, g+mix(.80, .98, sm(0, 7, u))), 45)
E.SC2 = [g1, g2, g3, g4, g5, g6, g7, g8, g9]; E.CUT = CUT
_f = E.frame
def frame(f):
    _f(f)
    if 0 <= f/FPS < CUT[1]: ibu.skirt.hide_render = True
    A.SKY.active_material = mat('8FD0FF', 1, emit=1.6); A.MOON.hide_render = True
E.frame = frame
if __name__ == '__main__': E.main(sys.argv[1:])
