"""Dunia Adam, Episod 6: Ibu ayah pun penat (menegak 9:16, 50 s). Guna: sama seperti episod2.py"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import episod2 as E
from episod2 import *
PT = mat('FFFFFF', .5, emit=.25); GL = mat('2B2F4A', .7); HJ = mat('3FB56B', .45, emit=.35)
A.GROUP = 'kawan'
kak = Char('ibu'); warna(kak, 'kawan', {'E0698A': mat('F2A93B', .8), '7C5CBF': mat('3E8E7E', .85), 'A33F63': mat('6B4A2E', .8)})
A.GROUP = 'selimut'
SLM = box((.62, .52, .16), mat('F2B8CF', .95, sheen=.5), None, (.62, 1.28, .58), (.12, 0, 0), bev=.07); box((.62, .10, .05), PT, None, (.62, 1.50, .67), (.12, 0, 0), bev=.02)
ZZ = [text('z', z_, mat('BFD0FF', .5, emit=.8), None, ext=.01) for z_ in (.12, .16, .21)]
A.GROUP = 'jam11'
JM = empty('jm', None, (-.10, 2.0, 2.12)); cyl(.21, .21, .05, wh, JM, rot=(pi/2, 0, 0)); torus(.21, .02, mat('7C5CBF', .5), JM, rot=(pi/2, 0, 0))
box((.022, .02, .11), GL, JM, (-.027, -.04, .047), (0, -pi/6, 0), bev=.004); box((.016, .02, .16), GL, JM, (0, -.045, .08), bev=.004)
A.GROUP = 'lipat'   # bakul kain
BK6 = empty('bkl', None, (.66, .15, 0)); lathe([(.0, .02), (.19, .02), (.25, .30), (.26, .30), (.26, .33)], mat('E8B87A', .8), BK6)
for i, (x, y, z, c) in enumerate(((-.08, 0, .32, '4DB6E8'), (.09, .03, .33, 'FFB51F'), (.0, -.07, .37, 'FF9EC2'), (.03, .06, .42, 'F4F1E8'))): ball(.13, mat(c, .95), BK6, (x, y, z), scale=(1.1, .9, .55), rot=(0, i*.4-.5, i), seg=24)
A.GROUP = 'bateri'
BT = empty('bt'); box((.62, .10, .30), GL, BT, bev=.05); box((.55, .08, .23), mat('F4F6FF', .5, emit=.2), BT, (0, -.02, 0), bev=.03); box((.06, .08, .13), GL, BT, (.34, 0, 0), bev=.02)
SEL = [box((.11, .05, .18), mat(c, .5, emit=.35), BT, (-.195+i*.13, -.05, 0), bev=.02) for i, c in enumerate(('E8443A', 'FFB51F', '8CCB5E', '3FB56B'))]
A.GROUP = 'teh'
CWN = empty('cwn'); lathe([(0, 0), (.045, 0), (.06, .09), (.055, .09), (.04, .012)], PT, CWN); cyl(.052, .052, .005, mat('9A5410', .3), CWN, (0, 0, .075)); torus(.028, .009, PT, CWN, (.07, 0, .045), (pi/2, 0, 0)); poly(HEART, .02, mat('E0558A', .5), CWN, (0, -.056, .045), scale=.022, bev=.05)
WAP = [ball(.02, mat('FFFFFF', .9, emit=.5), seg=10) for _ in range(3)]
A.GROUP = 'telefon'
TEL = empty('tel'); box((.085, .02, .16), GL, TEL, bev=.012); box((.073, .01, .135), mat('8AC8FF', .3, emit=.8), TEL, (0, -.012, 0), bev=.005)
B6 = [gelembung(0, 0, 1) for _ in range(3)]
poly(HEART, .06, mat('E0558A', .5), B6[0], (0, -.07, -.01), scale=.12, bev=.05)
box((.26, .04, .12), mat('4DB6E8', .5), B6[1], (0, -.06, -.05)); box((.09, .045, .2), mat('2F7FA8', .5), B6[1], (0, -.062, -.01)); cyl(.006, .006, .12, GL, B6[1], (0, -.06, .14), seg=8); box((.08, .01, .045), mat('E8443A', .5), B6[1], (.043, -.06, .175), bev=.003)
torus(.10, .018, GL, B6[2], (0, -.06, .02), (pi/2, 0, 0))      # set kepala kaunselor
ball(.075, mat('F0B98D', .6), B6[2], (0, -.05, .0), scale=(1, .4, 1.05), seg=24)
for q in (-1, 1): ball(.036, mat('2FA79B', .5), B6[2], (q*.10, -.075, .0), scale=(.8, .6, 1.2), seg=16)
box((.05, .012, .012), GL, B6[2], (.06, -.09, -.055), (0, .4, 0), bev=.003)
A.GROUP = 'kadibu'
KD = empty('kd'); box((.36, .012, .40), mat('FFF3D6', .8), KD, bev=.005); poly(HEART, .05, mat('E8443A', .5), KD, (0, -.012, .095), scale=.075, bev=.05); text('IBU', .115, mat('5B3FA0', .6), KD, (0, -.012, -.035), ext=.001); text('HEBAT', .098, mat('C8461E', .6), KD, (0, -.012, -.13), ext=.001)
A.show.last = None
CUT = [0, 5.4, 12.6, 18.4, 21.6, 27.4, 32.2, 38.6, 50]
DD = lambda c, x: dict(x=x, y=1.42, hip=-c.hip+.60, lf=(-.12, -.43, .055), rf=(.12, -.43, .055), knee=(0, -.6, 1), legL=1.25)
def hilang(*w): [c.pose(x=0, y=0, z=-60) for c in w]
def malam(k=1): world('7C8CD0', .40*k); setl(KEY, 105*k, 'FFD9A8', (-2.2, -2.6, 3.2), (.3, 1.2, .9)); setl(FILL, 45*k, '8FA8FF', (3.2, -3, 2.4)); setl(RIM, 35, '9FB4FF', (2.4, 2.2, 3)); setl(LAMP, 55); setl(SL, 0)
def airmata(ch, u, a0, n=2):
    CORET.o.hide_render = True
    for o in KRT: o[0].location = (0, 0, -60)
    for i, o in enumerate(AIR):
        if i >= n: o.location = (0, 0, -60); continue
        a = (u*.42+i*.5) % 1; o.location = ch.H.matrix_world @ V(((-1)**i*.10, -.225, -.03-.15*a)); o.scale = [.019*s*sm(a0, a0+.6, u)+1e-5 for s in (1, .8, 1.35)]
def isi(u, dari, ke, t0, t1):
    n = mix(dari, ke, sm(t0, t1, u))
    for i, s_ in enumerate(SEL): k = min(1, n-i); s_.scale = (k, 1, 1) if k > .02 else (.001,)*3
def j1(t):   # Adam tidur
    show(*RUANG, 'sofa', 'lampu', 'selimut', 'jam11'); malam(); hilang(ayah); u = t; b = sin(u*2)
    adam.pose(.62, 1.46, .17, hy=.25, hr=.40+.02*b, side=.24, hp=.12+.02*b, lid=.97, smile=.35, lh=(-.10, -.20, .40), rh=(.10, -.20, .40), t=t, **DUDUK)
    SLM.scale = (1, 1, 1+.03*b); r = .06*sin(u*2.4)
    ibu.pose(yaw=.25, hy=.42, hp=.22, hr=.08, gz=-.4, rhw=(.40+r, 1.10, 1.16+abs(r)*.3), lh=(-.12, -.32, .52), smile=.45, brow=.5, ang=-.5, lid=.22, t=t, **DD(ibu, .02)); ibu.skirt.hide_render = True
    for i, z in enumerate(ZZ): a = (u*.35+i*.33) % 1; letak(z, (.78+.18*a+.04*sin(a*9), 1.1, 1.42+.45*a), (pi/2, 0, .3*sin(a*6)), max(.001, sin(a*pi)))
    cam((mix(-.05, .25, sm(0, 5.4, u)), mix(-2.1, -1.75, sm(0, 5.4, u)), 1.6), (.28, 1.35, mix(1.18, 1.08, sm(0, 5, u))), 42)
def j2(t):   # ibu seorang diri
    show(*RUANG, 'sofa', 'lampu', 'lipat', 'mainan', 'sedih', 'bateri'); malam(.8); hilang(ayah, adam); u = t-CUT[1]
    toys((.26, -.30, .06, (0, 1.4, .5), .8), *[(0, 0, -60, 0, 1)]*5)
    s_ = sm(1.6, 2.6, u); br = .012*sin(u*7)*s_
    ibu.pose(-.12, .42, 0, yaw=.08, hy=.10-.1*s_, hp=mix(.22, .40, s_)+br, hr=.05, lh=(mix(-.12, -.075, s_), mix(-.30, -.27, s_), mix(.50, .84, s_)+br), rh=(mix(.12, .075, s_), mix(-.30, -.27, s_), mix(.50, .84, s_)+br), smile=-.8, brow=.5, ang=-1.1, lid=mix(.3, .9, sm(4, 5, u)), gz=-.4, t=t, **KNEEL(ibu)); ibu.skirt.hide_render = False
    airmata(ibu, u, .4); letak(BT, (.0, .75, 1.80+.02*sin(u*2)), (0, .03*sin(u*1.6), 0), pop(3.0, u)*.92); isi(u, 1, .25, 3.6, 6.2)
    if sin(u*8) < 0 and u > 5: SEL[0].scale = (.001,)*3
    cam((mix(.15, -.05, sm(0, 7, u)), mix(-3.3, -2.6, sm(0, 7, u)), 1.25), (.03, .4, mix(.95, 1.02, sm(2, 5, u))), 44)
def j3(t):   # ayah peluk ibu
    show(*RUANG, 'sofa', 'lampu', 'lipat', 'sedih', 'hati'); malam(.95); hilang(adam); u = t-CUT[2]; h = sm(1.3, 2.7, u); sw = .025*sin(u*1.4)*h
    ibu.pose(-.12, .42, 0, yaw=mix(.08, .55, h), side=sw, hy=.15*h, hr=.22*h, hp=mix(.38, .14, h), lh=(-.09, -.27, mix(.84, .62, h)), rhw=(mix(.0, .30, h), mix(.16, .14, h), mix(.82, .74, h)), smile=mix(-.8, .1, sm(3, 4.4, u)), brow=.4, ang=-1, lid=mix(.6, .97, h), t=t, **KNEEL(ibu)); ibu.skirt.hide_render = False
    ayah.pose(mix(1.0, .28, h), .46, 0, yaw=mix(-1.1, -.70, h), side=sw, hy=-.1*h, hr=-.16*h, hp=mix(.1, .20, h), lhw=(mix(.6, -.16, h), mix(.2, .16, h), mix(.7, .70, h)), rhw=(mix(.9, .04, h), mix(.1, .12, h), mix(.6, .56, h)), smile=.2, brow=.5, ang=-.7, lid=.9*sm(2.6, 3.3, u), t=t, **KNEEL(ayah))
    airmata(ibu, u, -2); 
    for i, o in enumerate(HT): a = u-3.0-i*.5; letak(o, ((-.35, .35, -.05, .5, -.5)[i]+.06*sin(a*2+i), .5, 1.42+max(0, a)*.2), (0, 0, .4*sin(a*2)), .07*pop(0, a)*(1-sm(2.6, 3.4, a))+1e-4)
    cam((mix(-.15, .10, sm(0, 6, u)), mix(-2.9, -2.45, sm(0, 6, u)), 1.2), (.05, .4, .96), 44)
def pagi(): hari(1.05); setl(RIM, 90, 'FFE3A8', (-3, 1.5, 3))
def j4(t):   # perlukan sokongan
    show(*RUANG, 'sofa', 'bateri'); pagi(); hilang(adam); u = t-CUT[3]
    ibu.pose(-.30, .50, 0, yaw=.18, hy=.05, hr=.10, hp=.02, side=.04, lh=(-.20, -.12, .72), rhw=(.02, .22, .80), smile=.4, brow=.6, ang=-.4, lid=.15, t=t); ibu.skirt.hide_render = False
    ayah.pose(.32, .52, 0, yaw=-.18, hy=-.05, hr=-.06, lhw=(.04, .24, .80), rh=(.24, -.12, .80), smile=.5, brow=.6, ang=-.3, t=t)
    letak(BT, (0, .4, 1.92+.02*sin(u*2)), (0, .04*sin(u*2), 0), pop(.1, u)*1.15); isi(u, .9, 1.0, 0, 1)
    if sin(u*7) < -.2: SEL[0].scale = (.001,)*3
    cam((mix(-.1, .1, sm(0, 3.2, u)), mix(-3.4, -3.1, sm(0, 3.2, u)), 1.35), (0, .4, 1.15), 44)
def j5(t):   # 1 bergilir
    show(*RUANG, 'sofa', 'bateri', 'teh', 'mainan'); pagi(); u = t-CUT[4]; j = abs(sin(u*4.5))
    s_ = .5+.5*sin(u*1.5)
    ibu.pose(yaw=-.1, hy=.12, hp=.02, hr=.06, lh=(-.05, -.32, mix(.72, .80, s_)), rh=(.07, -.32, mix(.72, .80, s_)), smile=.9, brow=.6, lid=mix(.4, .97, s_), t=t, **DD(ibu, .62)); ibu.skirt.hide_render = True
    a_, b_ = ibu.limbs[-1][2].location, ibu.limbs[1][2].location; q = a_.lerp(b_, .5); letak(CWN, (q.x, q.y-.05, q.z), s=1.25)
    for i, w in enumerate(WAP): a = (u*.5+i/3) % 1; letak(w, (q.x+.02*sin(a*8+i), q.y-.05, q.z+.13+.2*a), s=.022*sin(pi*a)+1e-4)
    ayah.pose(-.56, .60, 0, yaw=.70, hy=.05, hp=.08, lh=(-.18, -.32, .80+.10*j), rh=(.18, -.32, .80+.10*j), smile=1, op=.5, brow=.9, t=t, **KNEEL(ayah))
    adam.pose(.02, .15, .14*j, yaw=-.55, hy=-.1, hp=-.1, lh=(-.24, -.18, .80+.1*j), rh=(.24, -.18, .80+.1*j), smile=1, op=.8, brow=1, t=t)
    toys((-.28, .12, 1.30+.22*j, (0, .5*sin(u*3), 0), .85), *[(0, 0, -60, 0, 1)]*5)
    letak(BT, (.56, 1.0, 1.72+.015*sin(u*2)), (0, .03*sin(u*2), 0), .80); isi(u, 1, 4, .8, 4.6)
    cam((mix(-.12, .1, sm(0, 6, u)), mix(-3.45, -3.15, sm(0, 6, u)), 1.4), (.02, .6, 1.02), 44)
def j6(t):   # 2 kumpulan sokongan
    show(*RUANG, 'kawan', 'cikgu', 'hati', 'sofa'); pagi(); hilang(adam); u = t-CUT[5]; k_ = sm(2.2, 2.7, u)
    ibu.pose(-.30, .10, 0, yaw=.55, hy=mix(.2, .0, k_), hp=.04, rh=(.18, -.32, .74+.05*sin(u*5)), lh=(-.14, -.28, .56), smile=.5, op=.45*max(0, sin(u*9))*(1-k_), brow=.6, ang=-.4, t=t, **KNEEL(ibu)); ibu.skirt.hide_render = False
    kak.pose(.38, .14, 0, yaw=-.60, hy=-.05, hp=.08+.05*sin(u*4)*(1-k_), hr=-.06, lhw=(mix(.18, .04, k_), mix(-.12, -.06, k_), mix(.55, .62, k_)), rh=(.14, -.28, .56), smile=.9, op=.45*max(0, sin(u*9))*k_, brow=.7, ang=-.3, t=t, **KNEEL(kak)); kak.skirt.hide_render = False
    ayah.pose(-.40, .95, 0, yaw=.25, hy=.15, hp=.06, lh=(-.10, -.26, 1.0), rh=(.10, -.26, 1.0), smile=.8, brow=.6, t=t)
    cikgu.pose(.42, 1.0, 0, yaw=-.25, hy=-.15, hp=.06+.04*sin(u*5), lh=(-.18, -.28, 1.08+.04*sin(u*4)), rh=(.12, -.26, 1.0), smile=.9, brow=.7, t=t)
    for i, o in enumerate(HT): a = (u*.45+i*.2) % 1; letak(o, (-.15+.32*a*cos(i*2.5)+.12*i-.15, .5, 1.40+.55*a), (0, 0, .4*sin(a*6)), .075*sin(pi*a)+1e-4)
    cam((mix(-.12, .12, sm(0, 5, u)), mix(-3.4, -3.1, sm(0, 5, u)), 1.45), (0, .4, 1.06), 44)
def j7(t):   # 3 minta tolong
    show(*RUANG, 'sofa', 'telefon'); pagi(); hilang(adam); u = t-CUT[6]; n = sm(.3, 1.0, u)
    ibu.pose(-.08, .25, 0, yaw=.10, hy=-.05, hr=.12*n, hp=.04, rh=(mix(.12, .20, n), mix(-.28, -.16, n), mix(.92, 1.16, n)), lh=(-.12, -.28, .92+.03*sin(u*3)), smile=mix(.2, .8, sm(2, 3, u)), op=.4*max(0, sin(u*9))*(u > 1.2), brow=.7, ang=-.3, t=t); ibu.skirt.hide_render = False
    q = ibu.limbs[1][2].location; letak(TEL, (q.x+.0, q.y-.055, q.z+.06), (.1, .15, .5), 1.1)
    ayah.pose(.44, .62, 0, yaw=-.35, hy=-.1, hp=.10, lhw=(.16, .38, 1.02), rh=(.24, -.10, .82), smile=.8, brow=.6, t=t)
    for b, x, z, t0 in ((B6[0], -.42, 1.86, 2.0), (B6[1], .02, 2.08, 2.8), (B6[2], .46, 1.92, 3.5)): letak(b, (x, .2, z+.02*sin(u*2.5+x*4)), (0, .06*sin(u*2+x), 0), pop(t0, u)*.85)
    cam((mix(-.15, .1, sm(0, 6, u)), mix(-3.4, -3.1, sm(0, 6, u)), 1.4), (0, .3, 1.20), 44)
def j8(t):   # kad untuk ibu
    show(*RUANG, 'sofa', 'kadibu', 'sedih', 'hati'); pagi(); setl(KEY, 250, 'FFE6BE', (-2.6, -3.0, 3.4)); u = t-CUT[7]
    n = sm(0, 1.3, u); g = sm(3.4, 4.2, u); h = sm(6.2, 7.4, u); ph = u*9; w = 1-n; sw = .03*sin(u*1.5)*h
    adam.pose(mix(.95, .26, n), .06, .03*abs(sin(ph))*w, yaw=mix(-1.1, mix(-.55, -.72, h), n), side=sw, hy=mix(0, -.1, n), hp=-.12, lhw=(mix(mix(.72, .04, n), -.16, h), mix(-.20, -.06, h), mix(.58, .66, h)), rhw=(mix(mix(.92, .16, n), .12, h), mix(-.24, -.16, h), mix(.58, .58, h)), smile=1, op=.5*(1-h), brow=.9, lid=.96*sm(7.2, 7.8, u), t=t, lf=(-.08, -.18*sin(ph)*w, .055), rf=(.08, .18*sin(ph)*w, .055))
    ibu.pose(mix(-.42, -.22, h), .20, 0, yaw=.70, side=sw, hy=-.05, hr=.14*h, hp=mix(.14, .08, h), lhw=(mix(mix(-.38, -.30, g), .12, h), mix(-.10, -.06, h), mix(mix(.58, .74, g), .78, h)), rhw=(mix(mix(-.12, -.10, n), .30, h), mix(-.16, .0, h), mix(.62, .60, h)), smile=mix(.1, .95, sm(1.6, 2.6, u)), op=.25*sm(1.6, 2, u)*(1-g), brow=.7, ang=-.7*g, lid=.2*g+.7*sm(7.4, 8, u), t=t, **KNEEL(ibu)); ibu.skirt.hide_render = False
    ayah.pose(mix(-.62, .10, h), mix(1.15, .62, h), 0, yaw=mix(.35, 0, h), hy=.1*(1-h), hp=.20, hr=.05*h, lhw=(mix(-.72, -.30, h), mix(.88, .42, h), mix(1.0, .82, h)), rhw=(mix(-.52, .40, h), mix(.88, .36, h), mix(1.0, .70, h)), smile=1, brow=.6, lid=.9*sm(8.4, 9, u), t=t, lf=(-.1, 0, .055), rf=(.1, 0, .055), **({} if h < .01 else dict(hip=mix(0, -.22, h))))
    letak(KD, (mix(mix(.82, .06, n), -.02, h), mix(-.30, -.36, sm(1.5, 2.2, u)), mix(.62, .60, n)), (-.12, 0, mix(-.8, -.12, n)), mix(1, 1.12, sm(1.5, 2.2, u))*(1-sm(5.6, 6.3, u))+1e-4)
    airmata(ibu, u, 3.6)
    for i, o in enumerate(HT):
        a = u-7.0-i*.55; letak(o, ((-.4, .35, -.1, .5, -.5)[i]+.06*sin(a*2+i), .4, 1.45+max(0, a)*.22), (0, 0, .4*sin(a*2)), .075*pop(0, a)*(1-sm(3.0, 3.8, a))+1e-4)
    cam((mix(-.15, .08, sm(0, 10, u)), mix(-3.3, -2.75, sm(0, 6, u)), 1.25), (-.02, .3, mix(1.0, 1.02, sm(0, 8, u))), 44)
E.SC2 = [j1, j2, j3, j4, j5, j6, j7, j8]; E.CUT = CUT
_f = E.frame
def frame(f):
    _f(f); m = f/FPS < CUT[3]
    A.SKY.active_material = mat('1B2A5C', 1, emit=.6) if m else mat('FFE0A8', 1, emit=1.6); A.MOON.hide_render = not m
E.frame = frame
if __name__ == '__main__': E.main(sys.argv[1:])
