"""Dunia Adam, Episod 2: Bila Adam mengamuk (menegak 9:16, 50 s).
python episod2.py OUTDIR START END [STEP] [SCALE%] [SAMPLES] [THREADS]"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import adegan as A
from adegan import *
S = A.S
def warna(ch, group, peta):
    """tukar warna pakaian satu watak"""
    for o in GROUPS[group]:
        if o.data and hasattr(o.data, 'materials'):
            for i, m in enumerate(o.data.materials):
                for lama, baru in peta.items():
                    if m and m.name.startswith(f"('{lama}'"): o.data.materials[i] = baru
A.GROUP = 'doktor'; doktor = Char('ibu')
warna(doktor, 'doktor', {'E0698A': mat('F7F9FB', .7), '7C5CBF': mat('2FA79B', .85), 'A33F63': mat('2B4C7E', .8)})
ste = mat('2B2F4A', .4); torus(.13, .011, ste, doktor.T, (0, -.05, .47), (.95, 0, 0)); ball(.035, mat('C9D0D8', .25, metal=.8), doktor.T, (.075, -.215, .20), scale=(1, .5, 1), seg=20)
box((.07, .012, .024), mat('E8443A', .5), doktor.T, (-.085, -.205, .16), bev=.004); box((.024, .014, .07), mat('E8443A', .5), doktor.T, (-.085, -.207, .16), bev=.004)
A.GROUP = 'cikgu'; cikgu = Char('ayah'); warna(cikgu, 'cikgu', {'2F7FA8': mat('4FA56A', .8)})
A.GROUP = 'sedih'
AIR = [ball(.022, mat('7FD0FF', .08, emit=.35), scale=(1, .8, 1.35), seg=16) for _ in range(10)]
KRT = []
random.seed(3)
for i in range(11):
    def f(bm, i=i):
        bmesh.ops.create_grid(bm, x_segments=6, y_segments=6, size=.5)
        for v in bm.verts: v.co.z = .06*sin(v.co.x*7+i)+.05*cos(v.co.y*6+i*2)
    o = add('krt', mesh(f), mat('FFFDF4', .8)); o.scale = (.20, .27, .3)
    for k in range(4): box((.6, .035, .01), mat('8A93A6', .8), o, (-.05, .3-k*.17, .07), bev=0)
    KRT.append((o, random.uniform(-.6, .6), random.uniform(-.55, .55), random.uniform(.8, 1.6), random.random()*6, random.uniform(.0, .8)))
CORET = Tube(40, .02, mat('E8443A', .6, emit=.5))
A.GROUP = 'nota'
NB = empty('nota'); box((.30, .40, .02), mat('FFB51F', .6), NB, bev=.008); box((.27, .37, .015), mat('FFFDF4', .8), NB, (.005, 0, .014), bev=.004)
BRS = [box((.17, .014, .004), mat('5B6AA8', .7), NB, (.025, .12-k*.055, .024), bev=0) for k in range(5)]
TK = [box((.02, .02, .004), mat('E8443A', .7), NB, (-.095, .12-k*.055, .024), bev=0) for k in range(5)]
PEN = cyl(.008, .008, .16, mat('2F7FA8', .3))
A.GROUP = 'kelas'
box((3.4, .08, 1.5), mat('B98A5A', .5), None, (0, 2.3, 1.75), bev=.03); box((3.2, .08, 1.32), mat('2F6B53', .85), None, (0, 2.27, 1.75), bev=.01)
for s_, x, z, sz in (('A B C', -.55, 2.0, .3), ('1 + 2 = 3', -.42, 1.62, .2)): text(s_, sz, mat('F4F1E8', .9), None, (x, 2.2, z), ext=.002)
box((6, .1, 5), mat('F2D9A0', .9), None, (0, 2.6, 2.5), bev=0); box((8, 7, .1), mat('C9B79A', .6), None, (0, 0, -.05), bev=0)
def meja_sek(x, y):
    e = empty('ms', None, (x, y, 0)); box((.62, .42, .04), mat('E8B87A', .4), e, (0, 0, .52))
    for a in (-1, 1):
        for b in (-1, 1): cyl(.018, .018, .5, mat('6D7686', .4), e, (a*.26, b*.16, .25), seg=12)
    return e
MS1 = meja_sek(-.18, -.05); meja_sek(-1.15, .9); meja_sek(1.05, 1.1)
A.GROUP = 'klinik'
WK = mat('CDEBF2', .9); box((7, .1, 5), WK, None, (0, 2.0, 2.5), bev=0); box((8, 7, .1), mat('E9EEF2', .35), None, (0, 0, -.05), bev=0); box((7, .06, .5), mat('6CC4C0', .7), None, (0, 1.95, .9), bev=.01)
box((.52, .05, .16), mat('E8443A', .5, emit=.3), None, (-.62, 1.92, 2.35)); box((.16, .05, .52), mat('E8443A', .5, emit=.3), None, (-.62, 1.905, 2.35))
for i, (x, z, c, sh) in enumerate(((.25, 2.45, 'FFB51F', STAR), (.75, 2.2, 'E0698A', HEART), (.3, 1.95, '7C5CBF', STAR))): poly(sh, .02, mat(c, .6), None, (x, 1.93, z), scale=.13, bev=.05)
box((.95, .5, .05), wh, None, (.62, .55, .62)); box((.9, .45, .58), mat('6CC4C0', .6), None, (.62, .57, .3))
box((.6, .55, .3), mat('FFB51F', .8, sheen=.3), None, (-.42, .35, .16), bev=.06)
plant(1.45, 1.6)
A.GROUP = 'buih'
def gelembung(x, z, s):
    e = empty('bb', None, (x, 0, z), scale=s); ball(.27, mat('FFFFFF', .5, emit=.35), e, scale=(1.15, .16, .85)); ball(.05, mat('FFFFFF', .5, emit=.35), e, (.0, 0, -.27), scale=(1, .3, 1)); return e
B1b, B2b, B3b = [gelembung(0, 0, 1) for _ in range(3)]
# ikon dalam gelembung: rumah, sekolah, mata
box((.18, .04, .14), mat('E8443A', .5), B1b, (0, -.06, -.04)); poly([(-.14, 0), (.14, 0), (0, .13)], .04, mat('7C5CBF', .5), B1b, (0, -.06, .035), bev=.008); box((.05, .05, .08), mat('FFE3B8', .5), B1b, (0, -.07, -.07), bev=.004)
box((.26, .04, .12), mat('4DB6E8', .5), B2b, (0, -.06, -.05)); box((.09, .045, .2), mat('2F7FA8', .5), B2b, (0, -.062, -.01)); cyl(.006, .006, .12, mat('2B2B33'), B2b, (0, -.06, .14), seg=8); box((.08, .01, .045), mat('E8443A', .5), B2b, (.043, -.06, .175), bev=.003)
ball(.12, mat('F4F6FF', .3), B3b, (0, -.05, 0), scale=(1.15, .3, .7)); ball(.062, mat('6B3A1E', .2), B3b, (0, -.085, 0), scale=(1, .3, 1)); ball(.032, mat('1B0F0C', .2), B3b, (0, -.105, 0), scale=(1, .3, 1))
A.show.last = None

CUT = [0, 6.6, 11.9, 18.6, 25.2, 28.9, 40.6, 50]
def hari(k=1): day(); A.KEY.data.energy *= k
def letak(o, p, r=(0, 0, 0), s=1): o.location = p; o.rotation_euler = r; o.scale = (s,)*3
def sembunyi(w): w.pose(x=0, y=0, z=-60)
DUDUK = dict(lf=(-.09, -.40, .10), rf=(.09, -.40, .10), knee=(0, -.4, 1), legL=1.35)
RUANG = ('watak', 'bilik')
def e1(t):   # mengamuk
    show(*RUANG, 'meja', 'sedih'); hari(.95); sembunyi(ayah); sembunyi(ibu); u = t
    g = sin(u*17); h = .5+.5*sin(u*8.5)
    adam.pose(0, .62, .08, side=.05*sin(u*8), hy=.22*sin(u*9), hp=-.16+.05*sin(u*8.5), hr=.07*g, lh=(-.24, -.30, mix(.62, .98, h)), rh=(.24, -.30, mix(.98, .62, h)), smile=-1, op=.75+.2*sin(u*11), brow=.2, ang=-1.1 if u % 3 < 1.6 else .8, lid=.95, t=t)
    for i, o in enumerate(AIR):
        q = -1 if i % 2 else 1; a = (u*1.3+i*.21) % 1; hd = adam.H.matrix_world @ V((q*.10, -.235, .0))
        o.location = hd+V((q*a*.20, -.05-.10*a, .10*a-.55*a*a)); o.scale = [.024*s*(1-.5*a) for s in (1, .8, 1.35)]
    for i, (o, x, y, zz, r, d) in enumerate(KRT):
        a = (u*.55+d*2.2+i*.17) % 1.6; z = .56+zz*(a*1.9-a*a*1.25)*.9
        o.location = ((.30+abs(x)*.55)*(1 if x > 0 else -1)*(.75+a*.6), -.05+y*.5-.1*a, max(.55 if a < .5 else .03, z)); o.rotation_euler = (r+a*4, a*3, r*2)
    P = []
    for n in range(40):
        a = n/39*15+u*7; rr = .09+.05*sin(n*.9+u*5); P.append(V((rr*1.6*cos(a), .62, 1.52+rr*sin(a*1.13))))
    CORET.set(P); CORET.o.hide_render = False
    cam((.10*sin(u*13)*.12, mix(-3.0, -2.45, sm(0, 6, u)), 1.35), (0, .45, .93), 46)
def e2(t):   # ibu tertanya
    show(*RUANG, 'sofa', 'sedih', 'lampu', 'tanya'); u = t-6.6; world('B9C4EE', .42); setl(KEY, 130, 'FFE3C4', (-2.4, -3, 3.4)); setl(FILL, 50, 'BFD0FF', (3, -3, 2.4)); setl(RIM, 60, 'CFE0FF', (1.5, 2.2, 3.2)); setl(LAMP, 18); setl(SL, 0)
    sembunyi(ayah); CORET.o.hide_render = True
    for o in AIR[2:]: o.location = (0, 0, -60)
    for i, (o, x, y, zz, r, d) in enumerate(KRT): o.location = (x*1.1, .05+y*.7-.35, .035); o.rotation_euler = (.12*sin(r), .1, r*2)
    adam.pose(.40, 1.42, .17, yaw=.25, hy=.35, hp=.42, lean=.25, lh=(-.12, -.27, .52), rh=(.12, -.27, .52), smile=-.9, ang=-1, lid=.6, t=t, **DUDUK)
    for i, o in enumerate(AIR[:2]):
        a = (u*.6+i*.5) % 1; o.location = adam.H.matrix_world @ V(((-1)**i*.10, -.245, -.02-.13*a)); o.scale = [.018*s for s in (1, .8, 1.35)]
    ibu.pose(-.28, .30, yaw=.12, hy=-.30+.5*sm(2.4, 3.2, u), hp=mix(.34, .10, sm(2.0, 3, u)), hr=.10, gz=-.4+.5*sm(2, 3, u), rh=(.12, -.27, .78+.01*sin(u*3)), lh=(-.12, -.30, .38), smile=-.7, brow=.6, ang=-1.1, lid=.25, t=t, **KNEEL(ibu))
    ibu.skirt.hide_render = False
    letak(Q1, (-.30, .3, 1.55+.03*sin(t*3)), (pi/2, 0, .25*sin(t*2)), pop(9.0, t)*.75); letak(Q2, (0, 0, -60))
    cam((mix(.12, 0, sm(0, 5, u)), mix(-2.9, -2.45, sm(0, 5, u)), 1.15), (-.02, .7, .88), 44)
def e3(t):   # peluk
    show(*RUANG, 'sofa', 'hati', 'lampu'); hari(.9); u = t-11.9; sembunyi(ayah); h = sm(.4, 1.7, u); c = sm(2.6, 4.6, u); sw = .035*sin(u*1.5)*h
    dg = (1-c)*.02*sin(u*16)
    adam.pose(mix(.36, .17, h), .25, 0, yaw=mix(-.3, -.75, h), side=sw+dg, hy=.25*h, hr=-.16*h, hp=mix(.25, .02, h), lhw=(mix(.2, -.17, h), mix(0, -.02, h), mix(.45, .66, h)), rh=(mix(.2, .12, h), -.28, mix(.45, .62, h)), smile=mix(-.9, .8, c), lid=mix(.75, .97, c), brow=.4, ang=mix(-1.1, -.2, c), t=t)
    ibu.pose(mix(-.42, -.19, h), .30, yaw=.72, side=sw, lean=.06*h, hy=-.15*h, hr=.20*h, hp=.10, rhw=(mix(-.1, .34, h), mix(0, .12, h), .60+.02*sin(u*3)), lhw=(mix(-.4, .18, h), mix(-.1, -.02, h), mix(.6, .80, h)), smile=.7, brow=.3, ang=-.4*(1-c), lid=.93*sm(1.2, 1.8, u), t=t, **KNEEL(ibu))
    for i, o in enumerate(HT):
        a = u-2.9-i*.5; letak(o, ((-.35, .35, -.05, .5, -.5)[i]+.06*sin(a*2+i), .3, 1.25+max(0, a)*.26), (0, 0, .4*sin(a*2)), .075*pop(0, a)*(1-sm(2.4, 3.2, a))+1e-4)
    cam((mix(-.2, .12, sm(0, 6.5, u)), mix(-2.8, -2.3, sm(0, 6.5, u)), 1.1), (0, .25, .80), 44)
def e4(t):   # ibu mencatat
    show(*RUANG, 'sofa', 'lampu', 'nota'); u = t-18.6; sembunyi(ayah)
    world('7C8CD0', .42); setl(KEY, 110, 'FFD9A8', (-2.2, -2.6, 3.2), (.3, 1.2, .9)); setl(FILL, 45, '8FA8FF', (3.2, -3, 2.4)); setl(RIM, 35, '9FB4FF', (2.4, 2.2, 3)); setl(LAMP, 55); setl(SL, 0)
    adam.pose(.80, 1.42, .17, yaw=-.1, hy=.30, hr=-.30, side=-.22, hp=.2, lid=.97, smile=.3, lh=(-.10, -.26, .48), rh=(.10, -.26, .48), t=t, **DUDUK)
    w = sin(u*13)*.028
    ibu.pose(.24, 1.42, yaw=-.06, hip=-ibu.hip+.60, lf=(-.12, -.43, .055), rf=(.12, -.43, .055), knee=(0, -.6, 1), legL=1.25, hy=mix(.05, .5, sm(4.0, 4.6, u)-sm(5.6, 6.1, u)), hp=.34, gz=-.6, lhw=(.02, .92, .78), rhw=(.32+w, .84, .92-.045*min(4, u*.8)), smile=.15, brow=.4, ang=-.3, t=t)
    ibu.skirt.hide_render = True
    NB.location = (.21, .92, .84); NB.rotation_euler = (1.0, 0, 0); NB.scale = (1.15,)*3
    for k in range(5):
        q = sm(.6+k*1.0, 1.4+k*1.0, u); BRS[k].scale = (max(q, .001), 1, 1); BRS[k].location.x = .025-.085*(1-q); TK[k].scale = (pop(1.4+k, u),)*3
    hp_ = ibu.limbs[1][2].location; PEN.location = hp_+V((.0, -.02, .05)); PEN.rotation_euler = (-.5, .35, 0)
    cam((mix(-.05, .30, sm(0, 6.6, u)), mix(-1.75, -1.35, sm(0, 6.6, u)), 1.70), (.46, 1.25, .93), 42)
def e5(t):   # sekolah
    show('watak', 'kelas', 'cikgu', 'mainan'); hari(1.05); u = t-25.2; sembunyi(ayah); sembunyi(ibu)
    j = abs(sin(u*5))
    adam.pose(-.18, .48, -.06, side=.12*sin(u*6), hy=-.7*sin(u*2.1), hr=.14*sin(u*4), hp=-.05, gx=sin(u*3), lh=(-.26, -.32, .64), rh=(.24, -.28, .82+.12*sin(u*7)), smile=.8, op=.35, brow=.6, t=t, **SEAT)
    q = adam.limbs[1][2].location
    toys((q.x, q.y, q.z+.02, (.35*sin(u*7), .4, 0), .7), (0, 0, -60, 0, 1), (0, 0, -60, 0, 1), (-.36, -.10, .54, .4, .7), (0, 0, -60, 0, 1), (0, 0, -60, 0, 1))
    cikgu.pose(.50, .95, yaw=-.45, hy=-.25, hp=.26, gz=-.4, rh=(.16, -.26, 1.0), lh=(-.24, -.24, 1.1+.04*sin(u*4)), smile=-.1, op=.25*max(0, sin(u*10)), brow=.7, ang=-.7, t=t)
    cam((mix(.15, 0, sm(0, 3.7, u)), mix(-2.9, -2.6, sm(0, 3.7, u)), 1.35), (.10, .6, 1.0), 42)
def e6(t):   # doktor
    show('watak', 'klinik', 'doktor', 'buih', 'mainan'); u = t-28.9; world('E9F4FF', .6); setl(KEY, 210, 'FFF3E2', (-2.4, -3.2, 4)); setl(FILL, 80, 'DDEBFF', (3.4, -3.3, 2.6)); setl(RIM, 40, 'FFFFFF', (1, 1.5, 3.4)); setl(LAMP, 0); setl(SL, 0)
    sembunyi(ayah)
    dtg = sm(0, 1.0, u); tk = .3*max(0, sin(u*10))
    bA = sm(9.2, 9.8, u); bI = sm(5.8, 6.3, u)-bA
    doktor.pose(.56, .15, .0, yaw=-.55, hy=-.35+.15*bI-.05*bA, hp=mix(.12, .28, bA), gz=-.35*bA, lh=(-.18, -.32, 1.05+.05*sin(u*2.3)), rh=(.20, -.26, .98), smile=.9, op=tk*(u > 2.6), brow=.7, t=t)
    adam.pose(-.40, .12, .0, yaw=.40, hy=.25, hr=.08*sin(u*1.7), hp=-.10, hip=-.05, lh=(-.06, -.24, .52), rh=(.08, -.24, .52), lf=(-.08, -.26, .055), rf=(.08, -.26, .055), knee=(0, -.6, 1), legL=1.15, smile=mix(.1, 1, bA), op=.45*bA, brow=.7, t=t)
    ibu.pose(-.74, .72, yaw=.5, hy=.2, hp=.10, lh=(-.14, -.26, 1.0), rh=(.12, -.26, 1.0), smile=.4, op=.25*max(0, sin(u*9))*(6 < u < 7.8), brow=.6, ang=-.4*(1-bA), t=t); ibu.skirt.hide_render = False
    toys((-.40, -.17, .53, (0, .1*sin(u*2), .3), .72), *[(0, 0, -60, 0, 1)]*5)
    for b, x, z, t0 in ((B1b, -.50, 2.12, 34.9), (B2b, .02, 2.34, 36.3), (B3b, .54, 2.12, 37.8)): letak(b, (x, .2, z+.02*sin(t*2.5+x*4)), (0, .06*sin(t*2+x), 0), pop(t0, t)*.92)
    cam((mix(-.2, .1, sm(0, 11.7, u)), mix(-4.1, -3.75, sm(0, 11.7, u)), 1.45), (-.03, .3, mix(1.15, 1.27, sm(5, 6.5, u))), 42)
def e7(t):   # taman
    show('watak', 'taman', 'hati'); u = t-40.6; g = gz(0, 0)
    world('FFD8C0', .7); setl(KEY, 200, 'FFE2C0', (-3, -4, 3.8)); setl(FILL, 60, 'FFD0D8', (4, -4, 2.5)); setl(RIM, 0); setl(LAMP, 0); setl(SL, 3.2, 'FFC07A', (4, 9, 6), (0, 0, 0))
    ph = u*4.6; sg = sin(ph); up = sm(6.2, 7.0, u); w = 1-up
    fy = lambda q, f=1, d=.20: (q*.11, -d*sg*q*f*w, .055+.07*w*max(0, cos(ph)*q*f))
    Y = mix(.9, -.05, sm(0, 6.8, u)); G = lambda x: gz(x, Y)
    adam.pose(0, Y, G(0)+.12*abs(sin(ph))*w*.6+.0, hr=.08*sin(u*2), hp=-.06, lhw=(-.27, Y+.04, G(0)+.74), rhw=(.27, Y+.04, G(0)+.74), lf=fy(-1), rf=fy(1), smile=1, op=.6, brow=.7, t=t)
    ayah.pose(-.52, Y+.06, G(-.52), hy=.30, hp=.16, side=.02*sg*w, rhw=(-.27, Y+.04, G(0)+.74), lh=(-.30, -.05+.12*sg*w, .72), lf=fy(-1, -1), rf=fy(1, -1), smile=1, brow=.5, t=t)
    ibu.pose(.50, Y+.06, G(.5), hy=-.30, hp=.16, side=.02*sg*w, lhw=(.27, Y+.04, G(0)+.74), rh=(.28, -.05-.12*sg*w, .70), lf=fy(-1, 1, .11), rf=fy(1, 1, .11), smile=1, brow=.5, t=t); ibu.skirt.hide_render = False
    for i, o in enumerate(HT):
        a = u-4.4-i*.6; letak(o, ((-.45, .4, -.1, .55, -.6)[i]+.08*sin(a*2+i), .1, g+1.9+max(0, a)*.2), (0, 0, .5*sin(a*2)), .08*pop(0, a)*(1-sm(3.2, 4, a))+1e-4)
    cam((mix(.25, 0, sm(0, 8, u)), -4.0, g+1.05), (0, .1, g+1.18), 47)
SC2 = [e1, e2, e3, e4, e5, e6, e7]
def frame(f):
    t = f/FPS; i = max(k for k in range(len(SC2)) if t >= CUT[k]-1e-6); ibu.skirt.hide_render = False; SC2[i](t)
    A.SKY.active_material = mat('1B2A5C', 1, emit=.6) if i == 3 else mat('8FD0FF', 1, emit=1.6)
    if i != 3: A.MOON.hide_render = True
def main(a):
    out = a[0]; r = S.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = 1080, 1920; r.resolution_percentage = int(a[4]) if len(a) > 4 else 50
    cy = S.cycles; cy.samples = int(a[5]) if len(a) > 5 else 8; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .04; cy.use_denoising = True; cy.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; cy.denoising_prefilter = 'FAST'; cy.denoising_quality = 'BALANCED'
    cy.max_bounces = 3; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.sample_clamp_indirect = 3; cy.caustics_reflective = cy.caustics_refractive = False; cy.use_light_tree = False
    for m in bpy.data.materials: m.cycles.emission_sampling = 'NONE'
    r.use_persistent_data = True
    if len(a) > 6: r.threads_mode = 'FIXED'; r.threads = int(a[6])
    S.view_settings.view_transform = 'Khronos PBR Neutral'; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 96; os.makedirs(out, exist_ok=True)
    for f in range(int(a[1]), int(a[2]), int(a[3]) if len(a) > 3 else 1):
        p = f'{out}/{f:04d}.jpg'
        if os.path.exists(p) and os.path.getsize(p) > 0: continue
        t0 = time.time(); frame(f); r.filepath = p; bpy.ops.render.render(write_still=True); print('MASA', f, round(time.time()-t0, 2), flush=True)
if __name__ == '__main__': main(sys.argv[1:])
