"""Dunia Adam, Episod 3: Adam di sekolah (menegak 9:16, 50 s). Guna: sama seperti episod2.py"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import episod2 as E
from episod2 import *
A.GROUP = 'murid'
siti = Char('ibu'); warna(siti, 'murid', {'E0698A': mat('7FC4F0', .8), '7C5CBF': mat('F7F9FB', .85), 'A33F63': mat('3D6FB5', .8)})
ali = Char('adam'); warna(ali, 'murid', {'FFB51F': mat('8A63D2', .8), '2E5FC2': mat('5C4A3A', .8), 'E8443A': mat('2B2F4A', .5)})
for q in (-1, 1):   # tubuh kecil + rambut Ali yang berbeza
    a_, sl_, hd_, fn_, th_, sh_, l_, f_ = siti.limbs[q]
    for tb in (a_, sl_, l_): tb.c.bevel_depth *= .68
    for o in (hd_, th_, sh_): o.scale = [v*.72 for v in o.scale]
    f_.data = f_.data.copy()
    for v in f_.data.vertices: v.co *= .78
for o in list(ali.H.children):
    if o.name.startswith('ball') and o.location.z > .92*ali.R and o.scale[0] < .1: o.scale = (.0001,)*3
for o in ali.T.children:
    if o.name.startswith('pe'): o.scale = (.0001,)*3
A.GROUP = 'mimpi3'
AWAN = empty('awan')
for x, z, r in ((0, 0, .36), (-.34, -.04, .26), (.34, -.03, .27), (-.18, .2, .25), (.18, .21, .26), (-.16, -.17, .24), (.17, -.17, .24)): ball(r, mat('FFFFFF', .7, emit=.3), AWAN, (x, 0, z), scale=(1, .22, 1), seg=32)
LGT = ball(.46, mat('2A1F66', .8, emit=.5), AWAN, (0, -.05, .01), scale=(1.12, .12, .72), seg=48)
PLN = ball(.10, mat('FF9E5E', .5, emit=.3), AWAN, (.27, -.13, .14), seg=32); torus(.15, .013, mat('FFE27A', .5, emit=.4), AWAN, (.27, -.13, .14), (1.2, .3, 0))
for i in range(9): ball(.012, mat('FFFFFF', 1, emit=2), AWAN, (.40*cos(i*2.4)*(.4+.07*i), -.12, .24*sin(i*2.4)*(.4+.07*i)), seg=8)
RK3 = rocket(AWAN)
BUIH = [ball(r, mat('FFFFFF', .7, emit=.3), seg=20) for r in (.05, .035)]
A.GROUP = 'rama'
RM = empty('rama'); ball(.016, mat('3A2A22', .5), RM, scale=(.8, 3, .8), seg=12)
SY = []
for q in (-1, 1):
    e = empty('sy', RM); ball(.07, mat('FF8AC0', .5, emit=.3), e, (q*.06, -.015, 0), scale=(1, 1, .08), seg=20); ball(.05, mat('FFC233', .5, emit=.3), e, (q*.05, .055, 0), scale=(1, 1, .08), seg=20); SY.append((q, e))
A.GROUP = 'barang'
BR = []
e = empty('pensel'); cyl(.018, .018, .22, mat('FFC02E', .5), e, seg=8); cyl(.018, .002, .05, mat('F2D3AE', .7), e, (0, 0, .135), seg=8); cyl(.02, .02, .03, mat('FF8AC0', .7), e, (0, 0, -.12), seg=12); BR.append(e)
e = empty('bukub'); box((.22, .05, .28), mat('4DB6E8', .6), e, bev=.01); box((.20, .035, .26), mat('FFFDF4', .8), e, (.014, 0, 0), bev=.004); BR.append(e)
e = empty('botol'); cyl(.05, .05, .17, mat('58B368', .3), e); cyl(.03, .03, .05, mat('FFFFFF', .4), e, (0, 0, .11)); BR.append(e)
e = empty('beg'); box((.24, .12, .28), mat('E8443A', .8), e, bev=.05); box((.17, .05, .12), mat('FFB51F', .8), e, (0, -.07, -.05), bev=.02); torus(.045, .011, mat('B02E26', .8), e, (0, 0, .15), (pi/2, 0, 0)); BR.append(e)
A.GROUP = 'enjin'
def gear(r, n, c):
    P = []
    for i in range(n):
        for d, q in ((-.30, .82), (-.18, 1), (.18, 1), (.30, .82)): a = 2*pi*(i+d)/n; P.append((q*cos(a), q*sin(a)))
    e = empty('g'); g = poly(P, .25, mat(c, .4, emit=.25), e, scale=r, bev=.03); ball(r*.36, mat('FFF6DC', .5, emit=.3), e, (0, -r*.2, 0), scale=(1, .3, 1)); return e
GR = [gear(.40, 10, 'FFB51F'), gear(.27, 8, 'FF6B5E'), gear(.23, 7, '4DB6E8')]
KIL = [poly([(-.05, .5), (.35, .5), (.1, .1), (.35, .1), (-.2, -.6), (0, -.05), (-.25, -.05)], .15, mat('FFE27A', .4, emit=1.2), scale=.18, bev=.03) for _ in range(4)]
A.GROUP = 'seru'
SR3 = [text('!', .34, mat(c, .4, emit=.5), None, ext=.05) for c in ('E8443A', 'FFB51F', '4DB6E8')]
A.GROUP = 'tawa'
HA = [text('HA', .17, mat(c, .4, emit=.4), None, ext=.03) for c in ('FFB51F', 'E8443A', '4DB6E8', '58B368')]
A.GROUP = 'timbun'
TB3 = empty('timbun')
for i, c in enumerate(('E8443A', '4DB6E8', 'FFB51F', '7C5CBF')): box((.26, .19, .042), mat(c, .6), TB3, (.008*(-1)**i, 0, .044*i), (0, 0, .08*(-1)**i), bev=.008); box((.25, .182, .03), mat('FFFDF4', .8), TB3, (.008*(-1)**i+.008, -.008, .044*i), (0, 0, .08*(-1)**i), bev=.004)
A.show.last = None
CUT = [0, 9.0, 15.8, 21.8, 27.4, 33.2, 39.6, 50]
KS = .70    # skala murid perempuan
JAUH = [(0, 0, -60, 0, 1)]
def kelas(*g, k=1.05):
    MS1.location.z = 0 if g and g[0] in ('mimpi3', 'rama') else -60
    show('watak', 'kelas', 'cikgu', 'murid', *g); hari(k); sembunyi(ayah); sembunyi(ibu)
def berdiri(c, x, y, yaw, t, **k): c.pose(x, y, 0, yaw, t=t, **k)
def f1(t):   # termenung
    kelas('mimpi3'); u = t; d = sm(2.6, 3.6, u)
    cikgu.pose(.62, 1.55, yaw=mix(-.2, -.5, d), hy=-.2, rh=(.36, .02, 1.50+.04*sin(u*4)), lh=(-.22, -.24, 1.0), smile=.7, op=.3*max(0, sin(u*10)), brow=.5, t=t)
    adam.pose(-.18, .48, -.06, hr=mix(0, .20, d), hy=mix(.35, -.05, d), hp=mix(.02, -.18, d), gz=.7*d, gx=.1, side=.05*d, lh=(-.20, -.30, .60), rh=(mix(.22, .17, d), mix(-.32, -.24, d), mix(.60, .84, d)), smile=mix(.3, .9, d), brow=.5+.4*d, op=.2*d, t=t, **SEAT)
    siti.pose(x=0, y=0, z=-60); ali.pose(1.05, 1.62, -.06, hy=.1, lh=(-.2, -.3, .6), rh=(.2, -.3, .6), smile=.4, t=t, **SEAT)
    letak(AWAN, (-.02, .1, 1.72+.025*sin(t*2)), (0, .03*sin(t*1.5), 0), pop(3.2, t, .7)*.92)
    a = u*2.2; RK3.location = (-.10+.22*cos(a), -.17, .0+.13*sin(a)); RK3.rotation_euler = (0, atan2(-sin(a), cos(a)*.6), 0); RK3.scale = (.62,)*3
    for i, b in enumerate(BUIH): letak(b, ((-.10, -.14)[i], .25, (1.33, 1.24)[i]), s=pop(2.9-.2*i, t)*(.05, .035)[i])
    cam((mix(.25, .02, sm(0, 8, u)), mix(-3.3, -2.75, sm(0, 8, u)), 1.4), (.02, .5, mix(1.0, 1.16, sm(2, 5, u))), 44)
def f2(t):   # kurang tumpuan
    kelas('rama', 'barang'); u = t-9.0; sembunyi(cikgu); sembunyi(siti); sembunyi(ali)
    a = u*1.7; P = V((-.06+.36*sin(a), .02+.12*cos(a*1.3), 1.42+.14*sin(a*2.1)))
    RM.location = P; RM.rotation_euler = (.9, .3*cos(a), .8*cos(a)); RM.scale = (1.25,)*3
    for q, e in SY: e.rotation_euler = (0, q*(-.2-.75*abs(sin(u*13))), 0)
    gx = max(-1, min(1, (P.x+.18)*1.8))
    adam.pose(-.18, .48, -.06, hy=gx*.6, gx=gx, gz=.55, hp=-.16, hr=.06*sin(a), lh=(-.22, -.32, .60), rh=(.20+.06*gx, -.34, .62+.22*max(0, sin(a))), smile=.8, op=.45, brow=.9, t=t, **SEAT)
    for i, e in enumerate(BR):   # barang hilang satu demi satu
        t0 = 12.0+i*.75; k = sm(t0, t0+.7, t); x, y, z = ((-.36, -.12, .57), (.03, -.02, .69), (.24, -.10, .64), (.52, .20, .16))[i]
        letak(e, (x+(.5 if i % 2 else -.5)*k, y-.15*k, z+.9*k*(1.2-k)), ((pi/2 if i == 0 else 0)+k*3, k*2.5, (.8 if i == 0 else .1)+k*5), max(1-k*k, .001))
    cam((mix(-.15, .1, sm(0, 6.8, u)), mix(-2.75, -2.45, sm(0, 6.8, u)), 1.4), (0, .4, 1.0), 44)
def f3(t):   # hiperaktif
    kelas('enjin'); u = t-15.8; sembunyi(siti); sembunyi(ali)
    p = u*pi/.42; j = abs(sin(p)); X = -.02+.20*sin(u*2.6)
    adam.pose(X, .25, .30*j, yaw=.35*sin(u*2.6), side=.12*sin(u*5.2), hip=-.08*(1-j), lh=(-.30, -.06, .62+.32*abs(sin(u*6))), rh=(.30, -.06, .62+.32*abs(cos(u*6))), lf=(-.08-.10*j, -.06*sin(p), .055), rf=(.08+.10*j, .06*sin(p), .055), smile=1, op=.8, brow=.9, t=t)
    for g, (x, z, sp, r) in zip(GR, ((-.02, 1.52, 1, 0), (.50, 1.86, -1.5, .3), (-.52, 1.90, -1.75, .1))): letak(g, (x, 1.05, z), (0, sp*u*3.2+r, 0), pop(15.9, t, .6))
    for i, k in enumerate(KIL): letak(k, ((-.56, .56, -.50, .52)[i], .5, (.95, 1.05, .55, .6)[i]+.05*sin(u*9+i)), (0, .25*sin(u*7+i*2), 0), max(.001, .5+.5*sin(u*8+i*1.7))*.25)
    cikgu.pose(1.0, 1.7, yaw=-.6, hy=-.2, hp=.15, lh=(-.10, -.22, 1.30), rh=(.10, -.26, 1.0), smile=-.1, brow=.9, ang=-.5, t=t)
    cam((mix(.15, -.1, sm(0, 6, u)), mix(-3.1, -2.75, sm(0, 6, u)), 1.25), (0, .4, 1.08), 44)
def f4(t):   # impulsif
    kelas('seru', 'mainan'); u = t-21.8; g = sm(1.5, 2.0, u); j = abs(sin(u*7))*g
    cikgu.pose(.50, 1.05, yaw=-.40, hy=-.15, hp=.24, gz=-.3, lh=(-.14, -.36, .98), rh=(.14, -.36, .98), smile=mix(.7, .1, g), op=.2*g, brow=.5+.5*g, ang=-.3*g, t=t)
    toys((0, 0, -60, 0, 1), (0, 0, -60, 0, 1), (.36, .72, 1.05, .4*u, 1.1), *JAUH*3)
    siti.pose(.02+.10*g, .72, 0, yaw=.45, scale=KS, hy=.1-.9*g, hp=mix(-.10, .05, g), rh=(.22, -.08, mix(1.42, 1.0, g)), lh=(-.24, -.05, .72), smile=mix(.8, -.3, g), op=.35*g, brow=.7, ang=.2*g, t=t); siti.skirt.hide_render = False
    ali.pose(-.52, .95, 0, yaw=.5, hy=.1, rh=(.17, -.05, .98), smile=mix(.6, -.1, g), brow=.7, t=t)
    adam.pose(mix(-1.3, -.14, g), mix(.3, .18, g), .15*j, yaw=mix(1.2, .45, g), lh=(-.20, -.05, .98+.06*j), rh=(.20, -.05, 1.0+.06*j), hp=-.14, hy=.15, smile=1, op=.95 if sin(u*9) > -.3 else .4, brow=1, lf=(-.09, -.12*(1-g)*sin(u*15), .055), rf=(.09, .12*(1-g)*sin(u*15), .055), t=t)
    for i, q in enumerate(SR3): letak(q, ((-.42, -.14, .12)[i], .1, (1.52, 1.66, 1.56)[i]+.04*sin(t*6+i)), (pi/2, 0, (.25, 0, -.25)[i]+.1*sin(t*5+i)), pop(23.7+.15*i, t)*.9)
    cam((mix(-.15, .05, sm(0, 5.6, u)), mix(-3.2, -2.85, sm(0, 5.6, u)), 1.35), (0, .5, 1.02), 44)
def f5(t):   # ditertawakan
    kelas('tawa', 'sedih', k=.62); u = t-27.4; sembunyi(cikgu); CORET.o.hide_render = True; d = sm(1.6, 2.8, u); l = abs(sin(u*9))
    for o in AIR[1:]: o.location = (0, 0, -60)
    for o in KRT: o[0].location = (0, 0, -60)
    adam.pose(-.02, .0, 0, yaw=.05, hp=mix(.05, .42, d), hr=.06*d, lean=.08*d, gz=-.6*d, lh=(-.10, -.20, .50), rh=(.10, -.20, .50), smile=mix(.1, -.9, d), brow=.4, ang=-1.1*d, lid=.45*d, t=t)
    siti.pose(.52, 1.0, .02*l, yaw=-.35, scale=KS, hy=-.1, hp=-.1*l, lh=(-.10, -.24, 1.12), rh=(.22, -.12, .8), smile=1, op=.5+.4*l, lid=.9 if l > .5 else .3, brow=.7, t=t); siti.skirt.hide_render = False
    ali.pose(-.54, 1.0, .03*l, yaw=.35, hy=.1, hp=-.12*l, rh=(.25, -.30, .72), lh=(-.12, -.20, .50), smile=1, op=.5+.4*l, lid=.9 if l > .5 else .3, brow=.7, t=t)
    for i, h in enumerate(HA): a = (u*.55+i*.27) % 1; letak(h, ((-.62, .60, -.38, .36)[i], .8, 1.42+.5*a), (pi/2, 0, .3*sin(i*2+a*5)), max(.001, sin(a*pi))*(1-.8*sm(3.4, 4.4, u)))
    a = (u*.55) % 1; AIR[0].location = adam.H.matrix_world @ V((.10, -.245, -.02-.16*a)); AIR[0].scale = [.02*s*sm(2.6, 3, u)+1e-4 for s in (1, .8, 1.35)]
    cam((0, mix(-3.1, -2.2, sm(.5, 5.8, u)), mix(1.25, 1.05, sm(0, 5.8, u))), (0, .3, mix(.98, .92, sm(0, 5.8, u))), 44)
def f6(t):   # cikgu faham
    kelas('timbun', 'hati'); u = t-33.2; k = sm(2.7, 3.3, u); ph = u*8; X = mix(-.10, -.02, k)
    sembunyi(ali)
    wl = sin(ph)*k
    adam.pose(X, mix(.35, .0, sm(2.8, 6.4, u)), .02*abs(sin(ph))*k, yaw=mix(.75, 0, k), hy=.1, hp=mix(-.18, -.05, k), gz=.4*(1-k), lh=(mix(-.18, -.12, k), -.30, mix(.50, .58, k)), rh=(mix(.18, .12, k), -.30, mix(.50, .58, k)), lf=(-.08, -.14*wl, .055+.05*max(0, wl)), rf=(.08, .14*wl, .055+.05*max(0, -wl)), smile=mix(.3, 1, sm(1.2, 2, u)), op=.5*k, brow=.7, t=t)
    y = adam.limbs[1][2].location.lerp(adam.limbs[-1][2].location, .5); letak(TB3, (y.x, y.y-.03, y.z+.03), (0, 0, 0), pop(35.7, t))
    K = KNEEL(cikgu); cikgu.pose(.50, .52, 0, yaw=mix(-.80, -.35, k), hy=-.25, hp=.05, hr=-.08, lhw=(mix(.12, .2, k), mix(.30, .25, k), mix(.66, .55, k)), rh=(.16, -.28, .68), smile=1, op=.25*max(0, sin(u*10))*(u < 2.6), brow=.6, t=t, **K)
    siti.pose(-.62, 1.15, 0, yaw=.25, scale=KS, hy=.2, lh=(-.06, -.30, 1.05+.03*sin(u*11)), rh=(.06, -.30, 1.05-.03*sin(u*11)), smile=.9, brow=.6, t=t); siti.skirt.hide_render = False
    for i, o in enumerate(HT): a = u-3.6-i*.5; letak(o, ((-.35, .3, -.05, .5, -.5)[i]+.05*sin(a*2+i), .3, 1.35+max(0, a)*.25), (0, 0, .4*sin(a*2)), .07*pop(0, a)*(1-sm(2.2, 3, a))+1e-4)
    cam((mix(-.1, .12, sm(0, 6.4, u)), mix(-2.95, -2.7, sm(0, 6.4, u)), 1.2), (.04, .3, .93), 44)
def f7(t):   # penutup
    kelas('bintang'); u = t-39.6; w = sin(u*7); h = sm(5.8, 6.6, u); ST.location = (0, 0, -60)
    cikgu.pose(.36, 1.05, yaw=-.10, hy=-.12, hp=.16, lhw=(.16, .55, .74), rh=(.30, -.1, 1.0), smile=1, op=.25*max(0, sin(u*9))*(u < 5), brow=.6, t=t)
    adam.pose(0, .32, .09*h*abs(sin(u*6)), hy=.05*sin(u), hp=-.06, lh=(-.24, -.10, mix(.42, .94, h)), rh=(.26+.05*w*h, -.06, mix(.46, .98, h)), smile=1, op=.3+.45*h, brow=.7, t=t)
    siti.pose(-.52, .72, 0, yaw=.25, scale=KS, hy=.12, rh=(.25+.05*w, -.05, mix(.75, 1.42, h)), lh=(-.24, -.04, .72), smile=1, op=.2+.3*h, brow=.6, t=t); siti.skirt.hide_render = False
    ali.pose(.62, .50, 0, yaw=-.3, hy=-.1, lh=(-.25-.04*w, -.05, mix(.45, .95, h)), rh=(.24, -.04, .42), smile=1, op=.2+.3*h, brow=.6, t=t)
    for o, x, y, d, r in CONF:
        a = u-6-d*.9; o.hide_render = a < 0; o.location = (x*.8, y*.8+.2, 2.7-a*.65-.2*sin(a*3+r)); o.rotation_euler = (a*5+r, a*4, r)
    cam((mix(-.2, .05, sm(0, 9, u)), mix(-2.9, -3.7, sm(0, 8, u)), 1.35), (.02, .5, mix(1.0, 1.13, sm(0, 8, u))), 44)
E.SC2 = [f1, f2, f3, f4, f5, f6, f7]; E.CUT = CUT
if __name__ == '__main__': E.main(sys.argv[1:])
