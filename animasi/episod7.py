"""Dunia Adam, Episod 7: Kelebihan Adam, penutup (menegak 9:16, 50 s). Guna: sama seperti episod2.py"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import episod2 as E
from episod2 import *
PT = mat('FFFFFF', .5, emit=.25); GL = mat('2B2F4A', .7)
A.GROUP = 'siti'
siti = Char('ibu'); warna(siti, 'siti', {'E0698A': mat('7FC4F0', .8), '7C5CBF': mat('F7F9FB', .85), 'A33F63': mat('3D6FB5', .8)})
for q in (-1, 1):
    a_, sl_, hd_, fn_, th_, sh_, l_, f_ = siti.limbs[q]
    for tb in (a_, sl_, l_): tb.c.bevel_depth *= .68
    for o in (hd_, th_, sh_): o.scale = [v*.72 for v in o.scale]
    f_.data = f_.data.copy()
    for v in f_.data.vertices: v.co *= .78
KS = .70
A.GROUP = 'angkasa'
angk = Char('adam'); warna(angk, 'angkasa', {'FFB51F': mat('F4F6FF', .6, sheen=.2), '2E5FC2': mat('E3E8F5', .6), 'E8443A': mat('FF8E3C', .5)})
ball(A.adam.R*1.36, mat('F7F9FF', .35), angk.H, (0, .02, .02), keep=lambda c: not (c.y < 0 and (c.x/.80)**2+((c.z+.02)/.74)**2 < 1), thick=.06, seg=64)
torus(.20, .035, mat('FF8E3C', .4), angk.T, (0, 0, .37)); box((.13, .03, .08), mat('4DB6E8', .4, emit=.3), angk.T, (0, -.115, .13), bev=.012)
for i, c in enumerate(('E8443A', 'FFC02E')): ball(.014, mat(c, .4, emit=.6), angk.T, (-.03+.06*i, -.135, .13), seg=10)
box((.24, .12, .30), mat('DDE3F0', .5), angk.T, (0, .17, .18), bev=.04)
LGT7 = box((30, .1, 30), mat('1A1550', 1, emit=.7), None, (0, 9, 2), bev=0)
random.seed(8); BT7 = [ball(random.uniform(.012, .035), mat('FFFFFF', 1, emit=3), None, (random.uniform(-3, 3), 7, random.uniform(-2.5, 6.5)), seg=8) for _ in range(90)]
BMI = ball(1.5, mat('3E9BE0', .7, emit=.15), None, (-.5, 3.2, -1.05), seg=64)
for a, b, s_ in ((.3, .9, .55), (-.7, .75, .42), (.0, .35, .38), (.85, .5, .3)): ball(s_, mat('5CC46C', .8, emit=.1), BMI, (a, -1.05+.1*abs(a), b), scale=(1, .32, .62), seg=32)
PL7 = ball(.34, mat('FF9E5E', .6, emit=.25), None, (1.0, 4.5, 3.35), seg=40); torus(.50, .045, mat('FFE27A', .5, emit=.4), None, (1.0, 4.5, 3.35), (1.15, .35, 0))
A.GROUP = 'roket7'; RK7 = rocket(empty('r7')); RK7P = RK7.parent
A.GROUP = 'studio7'
LT7 = [box((14, .1, 9), wh, None, (0, 3.0, 3.5), bev=0), box((14, 12, .1), wh, None, (0, -1.5, -.05), bev=0)]
KLB = mat('8D97AD', .95); CRH = mat('FFD98A', .95); cyl(1.0, 1.02, .06, PT, None, (0, .3, .03), seg=64)
SIL, BTG = [], []
for i in range(5):
    e = empty('x')
    for r_ in (-1, 1): box((.055, .05, .27), mat('E8443A', .5, emit=.2), e, (0, 0, 0), (0, r_*pi/4, 0), bev=.02)
    SIL.append(e); BTG.append(poly(STAR, .08, mat(('FFC02E', 'FF8AC0', '4DB6E8', '7FD6A4', 'B79BF0')[i], .35, emit=.45), None, scale=.15, bev=.06))
A.GROUP = 'kotak'
KT = empty('kt'); kc = mat('C99A63', .9)
for x, y, w, d in ((0, -.24, .62, .03), (0, .24, .62, .03), (-.30, 0, .03, .48), (.30, 0, .03, .48)): box((w, d, .46), kc, KT, (x, y, .23), bev=.006)
box((.60, .48, .03), kc, KT, (0, 0, .02), bev=0)
for q in (-1, 1): poly([(0, .30), (.24, -.12), (.24, -.22), (0, -.05)], .04, mat('E8443A', .7), KT, (q*.31, 0, .16), scale=(q*1.0, 1, 1), bev=.01); cyl(.09, .13, .14, mat('8A93A6', .4), KT, (q*.15, 0, -.06), seg=24)
cyl(.10, .10, .03, PT, KT, (0, -.26, .25), (pi/2, 0, 0)); cyl(.075, .075, .03, mat('4DB6E8', .3, emit=.3), KT, (0, -.27, .25), (pi/2, 0, 0)); poly(STAR, .03, mat('FFC02E', .5), KT, (-.19, -.26, .25), scale=.055, bev=.05); poly(STAR, .03, mat('FFC02E', .5), KT, (.19, -.26, .25), scale=.055, bev=.05)
API7 = [lathe([(0, -1), (.35, -.55), (.80, .05), (.95, .45), (.70, .85), (0, 1)], mat('FF5A0A', .8, emit=1.0), KT) for q in (-1, 1)]
for q, o in zip((-1, 1), API7): o.location = (q*.15, 0, -.22); ball(.55, mat('FFD02E', .8, emit=1.3), o, (0, -.55, .25), scale=(1, .8, 1.1), seg=20)
ASP = [ball(.13, mat('FFFFFF', .95, emit=.15), seg=16) for _ in range(8)]
TOPI = lathe([(0, .27), (.05, .20), (.12, .05), (.16, -.03), (.165, -.05)], mat('E8443A', .6), adam.H); TOPI.location = (0, 0, adam.R*1.02)
A.GROUP = 'garis'
TG = [cyl(.03, .03, 1.95, PT, None, (q*.74, .15, gz(q*.74, .15)+.95), seg=12) for q in (-1, 1)]
SPD = box((1.55, .05, .24), mat('E0558A', .6), None, (0, .15, gz(0, .15)+1.84), bev=.02); text('TAMAT', .15, PT, None, (0, .115, gz(0, .15)+1.84), ext=.004)
RBN = [box((.74, .012, .07), mat('FFC02E', .5, emit=.2), empty('rb', None, (q*.74, .13, gz(0, .15)+.52)), (-q*.37, 0, 0), bev=.003) for q in (-1, 1)]
A.GROUP = 'bunga'
BG = empty('bg'); cyl(.008, .008, .22, mat('3FA55A', .7), BG, (0, 0, -.11), seg=8); ball(.028, mat('FFC02E', .6), BG, (0, -.01, .02), seg=14)
for i in range(6): ball(.032, mat('FF8AC0', .7), BG, (.045*cos(i*pi/3), 0, .02+.045*sin(i*pi/3)), scale=(1, .4, 1), seg=14)
A.show.last = None
CUT = [0, 9.2, 14.6, 20.4, 25.8, 32.0, 37.4, 50]
def hilang(*w): [c.pose(x=0, y=0, z=-60) for c in w]
def senja():
    world('FFD8C0', .7); setl(KEY, 200, 'FFE2C0', (-3, -4, 3.8)); setl(FILL, 60, 'FFD0D8', (4, -4, 2.5)); setl(RIM, 0); setl(LAMP, 0); setl(SL, 3.2, 'FFC07A', (4, 9, 6), (0, 0, 0))
def m1(t):   # pangkah jadi bintang
    show('watak', 'studio7'); u = t; c = sm(4.9, 5.9, u); hilang(ayah); T7 = 5.0
    for o in LT7: o.active_material = CRH if u > 5.35 else KLB
    world('FFFFFF', mix(.42, .66, c)); setl(KEY, mix(120, 240, c), 'FFF3E2', (-2.4, -3.4, 4)); setl(FILL, mix(50, 90, c), 'FFFFFF', (3.4, -3.3, 2.6)); setl(RIM, 60, 'FFFFFF', (1, 2.2, 3.4)); setl(LAMP, 0); setl(SL, 0)
    adam.pose(mix(0, .22, c), .20, .06, yaw=mix(0, -.45, c), hp=mix(.32, -.12, c), hr=.05*sin(u*1.6), gz=mix(-.6, .3, c), lh=(-.11, -.19, mix(.50, .62, c)), rh=(.11, -.19, mix(.50, .62, c)), smile=mix(-.8, 1, c), op=.4*c, brow=.6, ang=-1*(1-c), lid=.3*(1-c), t=t)
    if c > .01: ibu.pose(mix(-1.3, -.38, c), .28, .06, yaw=.65, hy=0, hp=.08, rhw=(mix(-.9, .12, c), mix(.2, .12, c), .66), lh=(-.12, -.28, .60), smile=1, brow=.6, t=t, **KNEEL(ibu)); ibu.skirt.hide_render = False
    else: hilang(ibu)
    P = ((-.42, 1.42), (.44, 1.50), (0, 1.72), (-.54, 1.02), (.54, 1.08))
    for i, (x, z) in enumerate(P):
        z += .02*sin(u*2.5+i); s_ = pop(.7+i*.45, u)*(1-sm(T7+i*.12, T7+.25+i*.12, u)); letak(SIL[i], (x, .55, z), (0, .08*sin(u*3+i), 0), s_+1e-4)
        letak(BTG[i], (x, .55, z), BTG[i].rotation_euler, 1); BTG[i].rotation_euler = (0, .25*sin(u*2+i), 0); BTG[i].scale = (.15*pop(T7+.25+i*.12, u)+1e-4,)*3
    cam((mix(-.1, .1, sm(0, 9, u)), mix(-3.5, -3.0, sm(0, 9, u)), 1.25), (0, .3, 1.02), 44)
def m2(t):   # kreatif: kotak jadi kapal angkasa
    show(*RUANG, 'sofa', 'kotak', 'mainan'); hari(1.05); hilang(ibu, ayah); u = t-CUT[1]; toys(*[(0, 0, -60, 0, 1)]*6)
    L = sm(2.4, 5.2, u); g = .018*sin(u*45)*sm(1.6, 2.3, u); z = .16+.78*L**1.6; sw = .08*sin(u*2.6)*L
    letak(KT, (sw+g, .25, z), (0, .10*sin(u*2.6)*L+g, 0), 1.05)
    adam.pose(sw+g, .25, z+.04, side=.10*sin(u*2.6)*L, hy=.2*sin(u*1.8), hp=-.10, lh=(-.32, -.14, .66+.24*L), rh=(.32, -.14, .66+.24*L+.04*sin(u*9)*L), smile=1, op=.85, brow=1, t=t, lf=(-.07, 0, .16), rf=(.07, 0, .16))
    TOPI.scale = (pop(.5, u)+1e-4,)*3
    for i, f in enumerate(API7): k_ = sm(1.7, 2.2, u)*(1+.25*sin(u*40+i*2)); f.scale = (.08*k_+1e-4, .08*k_+1e-4, .15*k_+1e-4)
    for i, o in enumerate(ASP): a = (u*.7+i/8) % 1; letak(o, (.9*a*cos(i*2.4), .25+.4*a*sin(i*2.4), .08+.12*a), s=.15*sin(pi*a)*sm(1.7, 2.3, u)*(1-.6*L)+1e-4)
    cam((mix(-.12, .1, sm(0, 5.4, u)), mix(-3.1, -3.4, sm(0, 5.4, u)), 1.25), (0, .3, mix(.88, 1.12, L)), 44)
def m3(t):   # penuh tenaga: jatuh, bangun semula
    show('watak', 'taman', 'garis', 'bintang'); senja(); hilang(ibu, ayah); u = t-CUT[2]; ST.location = (0, 0, -60); TOPI.scale = (1e-4,)*3
    dn = sm(1.7, 2.05, u)-sm(2.9, 3.4, u); w1 = 1-sm(1.6, 1.9, u); w2 = sm(3.3, 3.6, u); w = max(w1, w2)
    Y = mix(2.6, 1.3, sm(-.8, 1.9, u)); Y = mix(Y, -.35, sm(3.2, 4.7, u)); ph = u*13; wn = sm(4.3, 4.7, u)
    adam.pose(.02, Y, gz(0, Y)+.05*abs(sin(ph))*w-.28*dn, side=.05*sin(ph)*w, hy=.15*sin(u*2)*dn, hp=mix(-.08, .22, dn), lean=.12*w*(1-wn), lh=(-.26, -.10-.20*sin(ph)*w, mix(mix(.68, .50, dn), 1.0, wn)), rh=(.26, -.10+.20*sin(ph)*w, mix(mix(.68, .50, dn), 1.0, wn)),
              lf=(-.08-.04*dn, mix(-.22*sin(ph)*w, -.34, dn), mix(.055+.10*w*max(0, cos(ph)), .34, dn)), rf=(.08+.04*dn, mix(.22*sin(ph)*w, -.34, dn), mix(.055+.10*w*max(0, -cos(ph)), .34, dn)), **(dict(knee=(0, -.3, 1)) if dn > .5 else {}), smile=mix(1, -.4, dn), op=mix(.7, .3, dn), brow=.9, ang=mix(.1, -.7, dn), t=t)
    br = sm(4.2, 4.6, u)
    for q, o in zip((-1, 1), RBN): o.parent.rotation_euler = (0, 0, q*1.5*br); o.parent.location.z = gz(0, .15)+.52
    for o, x, y, d, r in CONF:
        a = u-4.3-d*.35; o.hide_render = a < 0; o.location = (x*.8, y*.6-.1, gz(0, 0)+1.9+.7*sin(min(a, 1)*1.6)-a*.6-.2*sin(a*3+r)*0); o.rotation_euler = (a*5+r, a*4, r)
    cam((mix(.18, 0, sm(0, 5, u)), -3.7, gz(0, 0)+1.05), (0, .3, gz(0, 0)+.92), 46)
def m4(t):   # penyayang
    show('watak', 'kelas', 'siti', 'bunga', 'sedih', 'hati'); hari(1.0); hilang(ibu, ayah); u = t-CUT[3]; g = sm(1.2, 1.9, u); s_ = sm(2.4, 3.4, u); MS1.location.z = -60; CORET.o.hide_render = True
    for o in KRT: o[0].location = (0, 0, -60)
    n = sm(0, 1.0, u); ph = u*12; w = 1-n
    siti.pose(.34, .30, 0, yaw=-.45*s_-.05, scale=KS, hy=-.1*s_, hp=mix(.34, .02, s_), lh=(mix(-.08, -.14, s_), -.28, mix(1.04, .84, s_)), rh=(mix(.08, .14, s_), -.28, mix(1.04, .70, s_)), smile=mix(-.9, 1, s_), brow=.5, ang=-1*(1-s_), lid=.55*(1-s_), t=t); siti.skirt.hide_render = False
    for i, o in enumerate(AIR):
        if i > 1: o.location = (0, 0, -60); continue
        a = (u*.5+i*.5) % 1; o.location = siti.H.matrix_world @ V(((-1)**i*.10, -.225, -.03-.15*a)); o.scale = [.017*s*(1-sm(2.6, 3.2, u))+1e-5 for s in (1, .8, 1.35)]
    adam.pose(mix(-1.2, -.30, n), .22, .03*abs(sin(ph))*w, yaw=mix(1.1, .60, n), hy=.05, hp=mix(0, -.04, g), rh=(.16, mix(-.12, -.33, g), mix(.5, .74, g)), lh=(-.20, -.10, .48), smile=.8, op=.35*s_, brow=.7, ang=-.3*(1-s_), t=t, lf=(-.08, -.16*sin(ph)*w, .055), rf=(.08, .16*sin(ph)*w, .055))
    q = adam.limbs[1][2].location; letak(BG, (q.x, q.y-.04, q.z+.13), (0, .06*sin(u*3), 0), 1.35*g+1e-4)
    for i, o in enumerate(HT): a = u-3.0-i*.4; letak(o, ((-.25, .25, 0, .4, -.4)[i]+.05*sin(a*2+i), .5, 1.30+max(0, a)*.24), (0, 0, .4*sin(a*2)), .07*pop(0, a)*(1-sm(2.4, 3.2, a))+1e-4)
    cam((mix(-.12, .1, sm(0, 5, u)), mix(-3.0, -2.6, sm(0, 5, u)), 1.15), (0, .3, .92), 44)
def m5(t):   # semua menyokong
    show('watak', 'taman', 'doktor', 'cikgu', 'siti'); senja(); u = t-CUT[4]; G = lambda x, y: gz(x, y); k_ = sm(2.4, 3.3, u); j = abs(sin(u*5))*k_
    adam.pose(0, -.05, G(0, 0)+.06*j, hy=.10*sin(u*1.5), hp=-.10, lh=(-.24, -.12, mix(.5, .98, k_)), rh=(.24, -.12, mix(.5, .98, k_)), smile=mix(.3, 1, k_), op=.7*k_, brow=.8, t=t)
    ibu.pose(-.36, .50, G(-.36, .5), yaw=.25, hy=.15, hp=.16, rhw=(-.16, .10, G(0, 0)+.64), lh=(-.20, -.08, .76), smile=1, brow=.6, t=t); ibu.skirt.hide_render = False
    ayah.pose(.38, .52, G(.38, .5), yaw=-.25, hy=-.15, hp=.18, lhw=(.16, .10, G(0, 0)+.64), rh=(.24, -.08, .80), smile=1, brow=.6, t=t)
    p = sm(.5, 1.5, u); w = sin(u*6)
    doktor.pose(mix(-1.8, -.62, p), 1.35, G(-.6, 1.35), yaw=.25, hy=.1, hp=.10, lh=(-.24, -.12, 1.32+.05*w), rh=(.12, -.26, 1.0), smile=1, brow=.7, t=t); doktor.skirt.hide_render = False
    cikgu.pose(mix(1.8, .66, p), 1.35, G(.6, 1.35), yaw=-.25, hy=-.1, hp=.10, rh=(.30, -.12, 1.42-.05*w), lh=(-.12, -.26, 1.0), smile=1, brow=.7, t=t)
    siti.pose(.02, 1.15, G(0, 1.15)+.38, scale=KS, hp=.05, lh=(-.24, -.06, 1.3+.05*w), rh=(.24, -.06, 1.3-.05*w), smile=1, op=.4, brow=.7, t=t); siti.skirt.hide_render = False
    cam((mix(-.15, .1, sm(0, 6, u)), mix(-3.6, -4.2, sm(0, 6, u)), G(0, 0)+1.2), (0, .5, G(0, 0)+1.02), 46)
def m6(t):   # terbang tinggi
    show('angkasa', 'roket7'); u = t-CUT[5]; world('3A3690', .55); setl(KEY, 260, 'FFF0D8', (-2.6, -3.2, 3.6)); setl(FILL, 90, '9FB4FF', (3.2, -3, 1.6)); setl(RIM, 160, 'BFA8FF', (1.6, 2.2, 3)); setl(LAMP, 0); setl(SL, 0)
    z = mix(-.4, .55, sm(-.3, 2.6, u))+.05*sin(u*1.8)
    angk.pose(.06, .10, z, yaw=.12*sin(u), side=.22*sin(u*1.1), hy=.1*sin(u*1.4), hp=-.16, lh=(-.32, -.10, .62+.08*sin(u*2)), rh=(.20, -.12, mix(.7, 1.12, sm(1.5, 2.4, u))), lf=(-.12, -.06, .10+.03*sin(u*2)), rf=(.13, .08, .13-.03*sin(u*2)), smile=1, op=.6, brow=1, t=t)
    a = u*.9-1.2; RK7P.location = (.95*sin(a), 1.6+.8*cos(a), 1.85+.35*sin(a*1.3)); RK7P.rotation_euler = (0, .9*cos(a)+.2, 0); RK7P.scale = (1.7,)*3
    BMI.rotation_euler = (0, .06*u, 0)
    cam((mix(-.2, .15, sm(0, 5.4, u)), -3.0, 1.15), (0, .3, 1.12), 44)
def m7(t):   # terima kasih, peluk, penutup
    show('watak', 'taman', 'hati', 'sedih'); u = t-CUT[6]; g = gz(0, 0); senja(); h = sm(4.4, 5.6, u); sw = .03*sin(u*1.5)*h; CORET.o.hide_render = True
    for o in KRT: o[0].location = (0, 0, -60)
    b = sm(.6, 1.3, u)*(1-h)
    adam.pose(0, .02, g, side=sw-.05*b, yaw=-.35*b, hy=mix(-.25*b, .05, h), hp=-.12, lhw=(mix(-.18, -.22, h), -.18, g+mix(.62, .66, h)), rhw=(mix(.18, .22, h), -.18, g+mix(.62, .66, h)), smile=1, op=.35*max(0, sin(u*9))*b, lid=.97*sm(5.6, 6.3, u), brow=.7, ang=-.3, t=t)
    e = sm(2.2, 3.4, u)
    ibu.pose(mix(-.52, -.40, h), .16, gz(-.4, .16), yaw=.75, side=sw, hy=-.05, hr=.16*h, hp=.08, rhw=(mix(-.24, .10, h), -.21, g+.55), lhw=(mix(-.44, -.16, h), -.22, g+.62), smile=.9, lid=.25*e+.68*sm(5.0, 5.8, u), brow=.5, ang=-.7*e, t=t, **KNEEL(ibu)); ibu.skirt.hide_render = False
    ayah.pose(mix(.54, .42, h), .20, gz(.42, .2), yaw=-.75, side=sw, hy=.05, hr=-.14*h, hp=.10, lhw=(mix(.26, -.02, h), -.20, g+.45), rhw=(mix(.46, .2, h), -.14, g+.70), smile=1, brow=.5, ang=-.6*e, lid=.25*e+.65*sm(6.4, 7.0, u), t=t, **KNEEL(ayah))
    for i, o in enumerate(AIR):
        if i > 3: o.location = (0, 0, -60); continue
        c_ = ibu if i < 2 else ayah; a = (u*.40+i*.27) % 1; o.location = c_.H.matrix_world @ V(((-1)**i*.10, -.235, -.05-.15*a)); o.scale = [.018*s*sm(2.6, 3.4, u)+1e-5 for s in (1, .8, 1.35)]
    for i, o in enumerate(HT):
        a = (u-5.4-i*.5); a2 = a % 3.4 if a > 0 else a; letak(o, ((-.45, .4, -.1, .55, -.6)[i]+.08*sin(a*2+i), .3, g+1.42+max(0, a2)*.24), (0, 0, .5*sin(a*2)), .085*pop(0, a2)*(1-sm(2.6, 3.3, a2))+1e-4)
    cam((mix(.15, 0, sm(0, 8, u)), mix(-3.3, -4.0, sm(4.5, 12, u)), g+1.0), (0, .1, g+mix(.86, 1.05, sm(4.5, 11, u))), 45)
E.SC2 = [m1, m2, m3, m4, m5, m6, m7]; E.CUT = CUT
_f = E.frame
def frame(f):
    TOPI.scale = (1e-4,)*3; _f(f)
    A.SKY.active_material = mat('8FD0FF', 1, emit=1.6); A.MOON.hide_render = True
E.frame = frame
if __name__ == '__main__': E.main(sys.argv[1:])
