"""Dunia Adam, Episod 5: Rutin pagi kelam-kabut (menegak 9:16, 50 s). Guna: sama seperti episod2.py"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import episod2 as E
from episod2 import *
PT = mat('FFFFFF', .5, emit=.25); GL = mat('2B2F4A', .7); HJ = mat('3FB56B', .45, emit=.3)
CEK = [(-.5, .05), (-.33, .22), (-.12, .0), (.36, .52), (.52, .34), (-.12, -.34)]
BAJU = [(-.22, -.5), (.22, -.5), (.22, .12), (.40, .0), (.55, .22), (.25, .48), (.10, .48), (0, .38), (-.10, .48), (-.25, .48), (-.55, .22), (-.40, .0), (-.22, .12)]
STK = [(-.16, .5), (.16, .5), (.16, -.12), (.46, -.26), (.46, -.48), (.0, -.5), (-.16, -.32)]
def beg(p=None, loc=(0, 0, 0), rot=(0, 0, 0), s=1):
    e = empty('beg', p, loc, rot=rot, scale=(s,)*3); box((.24, .12, .28), mat('E8443A', .8), e, bev=.05); box((.17, .05, .12), mat('FFB51F', .8), e, (0, .07, -.05), bev=.02); torus(.045, .011, mat('B02E26', .8), e, (0, 0, .15), (pi/2, 0, 0)); return e
def berus(p=None, loc=(0, 0, 0), s=1):
    e = empty('brs', p, loc, rot=(0, .6, 0), scale=(s,)*3); box((.022, .018, .22), mat('2F8FD8', .4), e, bev=.008); box((.03, .02, .05), PT, e, (.022, 0, .085), bev=.004); return e
def kasut(p=None, loc=(0, 0, 0), s=1):
    e = empty('kst', p, loc, scale=(s,)*3); poly([(-.50, -.28), (.60, -.28), (.70, -.20), (.72, -.08), (.62, .02), (.40, .06), (.22, .14), (.06, .32), (-.06, .34), (-.20, .22), (-.34, .24), (-.46, .38), (-.54, .30)], .42, mat('E8443A', .5), e, scale=.17, bev=.06); poly([(-.56, -.42), (.68, -.42), (.78, -.34), (.76, -.22), (-.56, -.22)], .50, PT, e, scale=.17, bev=.05)
    for x in (-.012, .018, .048): box((.012, .084, .042), PT, e, (x, 0, -.008), (0, .5, 0), bev=.003)
    return e
A.GROUP = 'kecoh'
JAM = empty('jam'); cyl(.17, .17, .10, mat('E8443A', .4), JAM, (0, 0, 0), (pi/2, 0, 0)); cyl(.14, .14, .02, PT, JAM, (0, -.055, 0), (pi/2, 0, 0)); box((.016, .012, .085), GL, JAM, (-.018, -.07, -.032), (0, .52, 0), bev=.003); box((.012, .012, .12), GL, JAM, (0, -.07, .05), bev=.003)
for q in (-1, 1): ball(.065, mat('FFC02E', .3), JAM, (q*.11, 0, .16), scale=(1, .8, .7), seg=20); cyl(.014, .014, .10, GL, JAM, (q*.09, 0, -.18), (0, -q*.4, 0), seg=10)
KCH = []
e = empty('b'); poly(BAJU, .10, mat('4DB6E8', .8), e, scale=.36, bev=.02); KCH.append(e)
e = empty('s'); poly(STK, .22, mat('58B368', .8), e, scale=.20, bev=.03); KCH.append(e)
KCH += [berus(s=1.2), kasut(s=1.1), beg(s=.95)]
e = empty('t'); box((.17, .05, .22), mat('FFB51F', .6), e, bev=.01); KCH.append(e)
A.GROUP = 'begadam'; BA = beg(adam.T, (0, .165, .19), s=.95)
for q in (-1, 1): box((.03, .015, .26), mat('B02E26', .7), adam.T, (q*.083, -.112, .20), (.05, 0, 0), bev=.006)
A.GROUP = 'jadual'
JD = empty('jd'); box((.74, .05, 1.50), mat('B98A5A', .6), JD, bev=.03); box((.67, .05, 1.42), mat('FFF8E6', .8), JD, (0, -.012, 0), bev=.01); box((.60, .05, .17), mat('7C5CBF', .6), JD, (0, -.03, .59), bev=.02); text('RUTIN PAGI', .10, PT, JD, (0, -.06, .59), ext=.006)
JT = []
for i, c in enumerate(('8AC8FF', 'FFC04A', 'FF9EC2', '7FD6A4', 'B79BF0')):
    z = .385-i*.235; box((.25, .03, .205), mat(c, .6), JD, (-.13, -.04, z), bev=.02); text(str(i+1), .10, GL, JD, (-.295, -.045, z), ext=.004)
    box((.12, .02, .12), PT, JD, (.20, -.04, z), bev=.015); q = empty('q', JD, (.20, -.065, z)); poly(CEK, .3, HJ, q, scale=.10, bev=.03); JT.append(q)
k = [(-.13, -.065, .385-i*.235) for i in range(5)]
box((.17, .02, .035), mat('8A5A34', .6), JD, (k[0][0], k[0][1], k[0][2]-.035), bev=.006); box((.10, .025, .035), mat('E8443A', .7), JD, (k[0][0]+.03, k[0][1], k[0][2]), bev=.01); box((.045, .025, .03), PT, JD, (k[0][0]-.055, k[0][1], k[0][2]), bev=.01); box((.018, .02, .11), mat('8A5A34', .6), JD, (k[0][0]-.09, k[0][1], k[0][2]), bev=.004)
berus(JD, k[1], .72); poly(BAJU, .10, mat('FFFFFF', .7), JD, k[2], scale=.145, bev=.02)
cyl(.075, .05, .05, PT, JD, (k[3][0], k[3][1], k[3][2]-.03), seg=24); ball(.06, mat('FFC02E', .6), JD, (k[3][0], k[3][1], k[3][2]-.0), scale=(1, .5, .4), seg=20)
b_ = beg(JD, k[4], s=.55); b_.rotation_euler = (0, 0, pi)
A.GROUP = 'cakap'
CK = empty('ck'); ball(.30, PT, CK, scale=(1.05, .15, .85), seg=40); ball(.05, PT, CK, (-.24, 0, -.27), scale=(1, .3, 1), seg=16); kasut(CK, (0, -.07, 0), 1.35)
KS5 = kasut(s=1.0)
A.GROUP = 'bintangan'
BTG = [poly(STAR, .04, mat(c, .35, emit=.5), None, scale=.1, bev=.05) for c in ('FFC02E', 'FF8AC0', '4DB6E8', 'FFC02E', '7FD6A4', 'FFC02E', 'B79BF0', 'FF8E72')]
A.GROUP = 'terapi'
BOLA = ball(.30, mat('FF8E72', .35, sheen=.2), None, (-.42, .05, .30), seg=48)
RAK = [box((.62, .3, .05), wh, None, (-.98, 1.7, z)) for z in (.62, 1.0)]
UBT = empty('ubt', None, (.50, .42, .68)); cyl(.055, .055, .13, mat('E8891E', .3), UBT, (0, 0, .03)); cyl(.06, .06, .04, PT, UBT, (0, 0, .115)); box((.08, .03, .06), PT, UBT, (0, -.045, .03), bev=.005)
A.show.last = None
CUT = [0, 5.2, 10.6, 14.6, 20.4, 25.4, 30.2, 37.4, 50]
LARI = lambda ph, k=1: dict(lf=(-.08, -.20*sin(ph)*k, .055+.09*max(0, cos(ph))), rf=(.08, .20*sin(ph)*k, .055+.09*max(0, -cos(ph))))
def hilang(*w): [c.pose(x=0, y=0, z=-60) for c in w]
def pagi(): hari(1.05); setl(RIM, 90, 'FFE3A8', (-3, 1.5, 3))
def h1(t):   # kelam-kabut
    show(*RUANG, 'sofa', 'kecoh'); pagi(); hilang(ibu); u = t
    X = .34*sin(u*2.3); c = cos(u*2.3)
    adam.pose(X, .1, .05*abs(sin(u*9)), yaw=.95*c, side=.08*sin(u*9), hy=-.5*c+.2*sin(u*5), hp=-.05, lh=(-.26, -.12-.2*sin(u*9), .72), rh=(.26, -.12+.2*sin(u*9), .72), smile=-.2, op=.8, brow=1, ang=.4, t=t, **LARI(u*9))
    ax = -.55*sin(u*1.7+.6); ac = -cos(u*1.7+.6)
    ayah.pose(ax, 1.0, .04*abs(sin(u*8)), yaw=.8*ac, hy=-.3*ac, lh=(-.20, -.2-.15*sin(u*8), 1.35), rh=(.26, -.1+.25*sin(u*8), .95), smile=-.4, op=.5, brow=1, ang=-.6, t=t, lf=(-.10, -.26*sin(u*8), .055+.09*max(0, cos(u*8))), rf=(.10, .26*sin(u*8), .055+.09*max(0, -cos(u*8))))
    letak(JAM, (.0+.02*sin(u*50), -.35, 1.92+.05*abs(sin(u*12))), (0, .16*sin(u*42), 0), pop(.1, t)*1.25)
    for i, o in enumerate(KCH):
        a = (u*.62+i*.29) % 1.5; q = -1 if i % 2 else 1; r = i*1.3
        letak(o, (q*(.46+.16*a+.04*(i//2)), -.15+.1*i, .25+2.3*a-1.6*a*a), (a*3+r, a*5+r, a*2), 1)
    cam((.06*sin(u*3), mix(-3.5, -3.1, sm(0, 5, u)), 1.35), (0, .3, 1.08), 44)
def h2(t):   # ibu hilang sabar
    show(*RUANG, 'sofa', 'kecoh', 'mainan'); pagi(); A.KEY.data.energy *= .85; hilang(ayah); u = t-CUT[1]; JAM.location = (0, 0, -60)
    P = [(-.62, -.05, .03, 1.45, .3), (.62, .1, .04, 1.45, 1.2), (-.12, -.40, .03, 1.3, .8), (.10, .02, .06, 0, .5), (.66, -.35, .15, .25, .4), (-.55, -.45, .04, 1.45, 2)]
    for o, (x, y, z, rx, rz) in zip(KCH, P): letak(o, (x, y, z), (rx, 0, rz))
    s_ = sm(3.8, 4.6, u)
    ibu.pose(.24, .62, 0, yaw=-.1, hy=mix(.35*sin(u*2.2), -.35, s_), hp=mix(.05, .28, s_), hr=.06*sin(u*7)*(1-s_), lhw=(mix(.02, .10, s_), .40, mix(1.52, 1.18, s_)), rhw=(mix(.46, .38, s_), .40, mix(1.52, 1.18, s_)), smile=-.9, op=.45*(1-s_), brow=.9, ang=mix(.9, -1, s_), lid=.35*s_, t=t); ibu.skirt.hide_render = False
    adam.pose(-.40, .12, -.28, yaw=.2, hy=.2*sin(u*1.5), hp=.18, lh=(-.10, -.28, .62), rh=(.12, -.28, .74+.07*sin(u*4)), lf=(-.12, -.34, .34), rf=(.12, -.34, .34), knee=(0, -.3, 1), smile=.8, op=.3, brow=.5, t=t)
    q = adam.limbs[1][2].location; toys((q.x, q.y-.03, q.z+.05, (0, .3*sin(u*4), 0), .75), *[(0, 0, -60, 0, 1)]*5)
    cam((mix(-.12, .1, sm(0, 6, u)), mix(-3.35, -2.95, sm(0, 6, u)), 1.35), (.0, .3, .98), 44)
def h3(t):   # malam: buat jadual
    show(*RUANG, 'sofa', 'lampu', 'jadual'); u = t-CUT[2]; hilang(adam)
    world('7C8CD0', .42); setl(KEY, 110, 'FFD9A8', (-2.2, -2.6, 3.2), (.3, 1.2, .9)); setl(FILL, 45, '8FA8FF', (3.2, -3, 2.4)); setl(RIM, 35, '9FB4FF', (2.4, 2.2, 3)); setl(LAMP, 55); setl(SL, 0)
    D = lambda c, x: dict(x=x, y=1.42, hip=-c.hip+.60, lf=(-.12, -.43, .055), rf=(.12, -.43, .055), knee=(0, -.6, 1), legL=1.25)
    n = .05*sin(u*4)
    ibu.pose(yaw=.15, hy=mix(.1, .5, sm(2, 2.6, u)), hp=.22+n, lhw=(.02, .92, .86), rhw=(.20, .90, .72), smile=.8, op=.3*max(0, sin(u*9)), brow=.6, t=t, **D(ibu, .06)); ibu.skirt.hide_render = True
    ayah.pose(yaw=-.15, hy=mix(-.1, -.5, sm(2.2, 2.8, u)), hp=.20, lhw=(.66, .90, .72), rhw=(.88, .92, .86), smile=.8, brow=.6, t=t, **D(ayah, .84))
    letak(JD, (.45, .86, .80), (-.28, 0, 0), .52)
    for i, q in enumerate(JT): q.scale = (pop(.9+i*.45, u)+1e-4,)*3
    cam((mix(.15, .45, sm(0, 4, u)), mix(-1.75, -1.35, sm(0, 4, u)), 1.55), (.45, 1.25, .98), 42)
def h4(t):   # 1 jadual bergambar
    show(*RUANG, 'jadual'); pagi(); hilang(ayah, ibu); u = t-CUT[3]
    letak(JD, (.24, .75, 1.12), (0, 0, -.06), 1.02*pop(.0, u, .5)+1e-4)
    n = 0
    for i, q in enumerate(JT): a = 1.3+i*.75; q.scale = (pop(a, u)*1.15+1e-4,)*3; n = i if u > a-.35 else n
    z = .60+1.12*0+(.385-n*.235)
    adam.pose(-.40, .15, .04*abs(sin(u*5)), yaw=.65, hy=.25, hp=-.12+.05*n, gx=.3, gz=.5-.18*n, rh=(.26, -.22, mix(1.0, .62, n/4)), lh=(-.22, -.08, .55), smile=.9, op=.4, brow=.9, t=t)
    cam((mix(-.15, .1, sm(0, 6, u)), mix(-3.1, -2.75, sm(0, 6, u)), 1.3), (0, .5, 1.02), 44)
def h5(t):   # 2 satu arahan
    show(*RUANG, 'sofa', 'cakap'); pagi(); hilang(ayah); u = t-CUT[4]; g = sm(2.6, 3.3, u)
    ibu.pose(-.40, .30, 0, yaw=.72, hy=.05, hp=.06, rh=(.16, -.34, mix(.86, .8, g)+.03*sin(u*6)), lh=(-.14, -.26, .62), smile=.8, op=.45*max(0, sin(u*10))*(u < 2.8), brow=.7, t=t, **KNEEL(ibu)); ibu.skirt.hide_render = False
    adam.pose(.36, .22, .05*abs(sin(u*8))*g, yaw=mix(-.75, -.35, g), hy=-.1, hp=-.05, rh=(mix(.2, .24, g), -.24, mix(.45, 1.02, g)), lh=(-.2, -.12, .48), smile=mix(.2, 1, g), op=.6*g, brow=.8, t=t)
    q = adam.limbs[1][2].location; letak(KS5, (q.x, q.y-.03, q.z+.07) if g > .05 else (.62, -.05, .07), (0, .2*sin(u*6)*g, -.3), 1.0)
    letak(CK, (-.02, .15, 1.75+.02*sin(u*2.5)), (0, .04*sin(u*2), 0), pop(.5, u))
    cam((mix(-.1, .1, sm(0, 5, u)), mix(-3.0, -2.7, sm(0, 5, u)), 1.2), (0, .25, 1.02), 44)
def h6(t):   # 3 puji
    show(*RUANG, 'sofa', 'bintangan'); pagi(); hilang(ibu); u = t-CUT[5]; j = abs(sin(u*5.2)); w = sm(.5, .9, u)
    adam.pose(-.24, .15, .16*j*w, yaw=.55, hy=.1, hp=-.12, rhw=(.06, -.05, .98+.10*j*w), lh=(-.26, -.10, .55+.35*w), smile=1, op=.9, brow=1, t=t)
    ayah.pose(.42, .30, 0, yaw=-.72, hy=-.08, hp=.04, lhw=(.10, -.03, 1.00+.10*j*w), rh=(.26, -.2, .8), smile=1, op=.5, brow=.9, t=t, **KNEEL(ayah))
    for i, o in enumerate(BTG):
        a = (u*.55+i*.125) % 1; an = i*2.4; letak(o, (.05+(.25+.55*a)*cos(an), .62, 1.15+(.25+.55*a)*sin(an)+.25*a), (0, a*4, 0), .10*sin(pi*a)*w+1e-4)
    cam((mix(.12, -.05, sm(0, 5, u)), mix(-3.0, -2.65, sm(0, 5, u)), 1.2), (.04, .25, .95), 44)
def h7(t):   # terapi / ubat / doktor
    show('watak', 'klinik', 'doktor', 'terapi'); u = t-CUT[6]; hilang(ayah); world('E9F4FF', .6); setl(KEY, 210, 'FFF3E2', (-2.4, -3.2, 4)); setl(FILL, 80, 'DDEBFF', (3.4, -3.3, 2.6)); setl(RIM, 40, 'FFFFFF', (1, 1.5, 3.4)); setl(LAMP, 0); setl(SL, 0)
    b = abs(sin(u*3.4)); sw = .10*sin(u*1.7); BOLA.location = (-.42+sw*.3, -.05, .30); BOLA.scale = (.30*(1.06-.06*b), .30*(1.06-.06*b), .30*(.92+.08*b))
    adam.pose(-.42+sw*.4, -.05, .26+.06*b, side=sw, hip=-.10, hy=.25, lh=(-.32, -.05, .66+.1*sin(u*3.4)), rh=(.32, -.05, .66-.1*sin(u*3.4)), lf=(-.17, -.32, .02), rf=(.17, -.32, .02), knee=(0, -.6, 1), legL=1.1, smile=1, op=.6, brow=.8, t=t)
    m = sm(3.0, 3.6, u)
    doktor.pose(.42, .05, 0, yaw=mix(-.55, -.25, m), hy=mix(-.2, .1, m), hp=.14, lhw=(mix(-.08, .18, m), -.18, mix(.92, 1.0, m)), rh=(.20, -.28, 1.02), smile=1, op=.45*max(0, sin(u*10)), brow=.7, t=t); doktor.skirt.hide_render = False
    ibu.pose(-.05, .95, 0, yaw=.15, hy=.3, hp=.08, lh=(-.1, -.26, 1.0), rh=(.1, -.26, 1.0), smile=.7, brow=.6, t=t); ibu.skirt.hide_render = False
    cam((mix(-.15, .1, sm(0, 7.6, u)), mix(-3.5, -3.1, sm(0, 7.6, u)), 1.35), (-.0, .2, 1.05), 44)
def h8(t):   # siap sendiri, ibu bangga
    show(*RUANG, 'jadual', 'begadam', 'sedih', 'hati'); pagi(); setl(KEY, 250, 'FFE6BE', (-2.6, -3.0, 3.4)); u = t-CUT[7]; CORET.o.hide_render = True
    for o in KRT: o[0].location = (0, 0, -60)
    for o in AIR[2:]: o.location = (0, 0, -60)
    letak(JD, (.52, 1.75, 1.42), (0, 0, 0), .72)
    for q in JT: q.scale = (1.1,)*3
    n = sm(0, 1.4, u); k_ = sm(3.2, 4.2, u); h = sm(6.0, 7.2, u); ph = u*9; w = 1-n
    adam.pose(mix(.95, .24, n), .10, .03*abs(sin(ph))*w, yaw=mix(-1.1, mix(-.35, -.72, k_), n), hy=mix(0, -.1, k_), hp=-.10, side=.03*sin(u*1.5)*h, lhw=None if h < .02 else (mix(.10, -.16, h), mix(-.16, -.06, h), mix(.55, .66, h)), lh=(-.20, -.12, .58), rh=(mix(.22, .14, h), mix(-.12, -.26, h), mix(.58, .60, h)), smile=1, op=.5*(1-h), brow=.9, lid=.96*sm(7, 7.6, u), t=t, lf=(-.08, -.18*sin(ph)*w, .055), rf=(.08, .18*sin(ph)*w, .055))
    ibu.pose(mix(-.42, -.24, h), .22, 0, yaw=.70, side=.03*sin(u*1.5)*h, hy=-.05, hr=.14*h, hp=.10, lhw=(mix(-.30, .12, h), mix(-.10, -.06, h), mix(.74, .78, h)) if k_ > .02 else None, lh=(-.10, -.28, .80), rhw=(mix(-.12, .30, h), mix(-.2, .0, h), mix(.72, .60, h)), smile=.9, brow=.4, ang=-.6*k_, lid=.25*k_+.65*sm(7.2, 7.8, u), t=t, **KNEEL(ibu)); ibu.skirt.hide_render = False
    ayah.pose(-.62, 1.15, 0, yaw=.35, hy=.15, hp=.14, lh=(-.10, -.26, 1.0), rh=(.10, -.26, 1.0), smile=1, brow=.6, t=t)
    for i, o in enumerate(AIR[:2]):
        a = (u*.40+i*.5) % 1; o.location = ibu.H.matrix_world @ V(((-1)**i*.10, -.225, -.03-.15*a)); o.scale = [.018*s*sm(3.8, 4.6, u)+1e-5 for s in (1, .8, 1.35)]
    for i, o in enumerate(HT):
        a = u-7.0-i*.55; letak(o, ((-.4, .35, -.1, .5, -.5)[i]+.06*sin(a*2+i), .3, 1.30+max(0, a)*.22), (0, 0, .4*sin(a*2)), .075*pop(0, a)*(1-sm(3.0, 3.8, a))+1e-4)
    cam((mix(-.15, .08, sm(0, 10, u)), mix(-3.4, -2.7, sm(0, 8, u)), 1.2), (-.02, .3, mix(1.0, .95, sm(0, 8, u))), 44)
E.SC2 = [h1, h2, h3, h4, h5, h6, h7, h8]; E.CUT = CUT
_f = E.frame
def frame(f):
    _f(f); m = CUT[2] <= f/FPS < CUT[3]
    A.SKY.active_material = mat('1B2A5C', 1, emit=.6) if m else mat('FFE0A8', 1, emit=1.6) ; A.MOON.hide_render = not m
E.frame = frame
if __name__ == '__main__': E.main(sys.argv[1:])
