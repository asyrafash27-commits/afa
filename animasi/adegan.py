"""Dunia Adam - animasi 3D 50 saat tentang ADHD (Blender/bpy, Cycles).
python adegan.py OUTDIR START END [STEP] [SCALE%] [SAMPLES] [THREADS]"""
import bpy, bmesh, time, sys, os, random
from math import *
from mathutils import Vector as V, Matrix as M, Euler
FPS = 24; DUR = 50
S = bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o)

# ---------- asas ----------
def rgb(h):
    c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)
_m = {}
def mat(h, rough=.55, emit=0, metal=0, sheen=0):
    k = (h, rough, emit, metal, sheen)
    if k not in _m:
        m = bpy.data.materials.new(str(k)); m.use_nodes = True
        b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
        b.inputs['Base Color'].default_value = rgb(h); b.inputs['Roughness'].default_value = rough
        b.inputs['Metallic'].default_value = metal
        if sheen: b.inputs['Sheen Weight'].default_value = sheen
        if emit:
            b.inputs['Emission Color'].default_value = rgb(h); b.inputs['Emission Strength'].default_value = emit
        _m[k] = m
    return _m[k]
GROUP = None; GROUPS = {}
def add(name, data, m=None, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)):
    o = bpy.data.objects.new(name, data); S.collection.objects.link(o)
    if m and data: data.materials.append(m)
    o.parent = parent; o.location = loc; o.rotation_euler = rot
    o.scale = (scale,)*3 if isinstance(scale, (int, float)) else scale
    GROUPS.setdefault(GROUP, []).append(o); return o
def empty(name, parent=None, loc=(0, 0, 0), **k): return add(name, None, None, parent, loc, **k)
def mesh(fn, smooth=True):
    bm = bmesh.new(); fn(bm); me = bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free()
    if smooth: me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
    return me
def ball(r=1, m=None, parent=None, loc=(0, 0, 0), scale=(1, 1, 1), rot=(0, 0, 0), keep=None, thick=0, seg=40):
    def f(bm):
        bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg//2, radius=1)
        if keep: bmesh.ops.delete(bm, geom=[q for q in bm.faces if not keep(q.calc_center_median())], context='FACES')
    sc = (scale,)*3 if isinstance(scale, (int, float)) else scale
    o = add('ball', mesh(f), m, parent, loc, rot, [r*s for s in sc])
    if thick:
        q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = thick; q.offset = -1
        q = o.modifiers.new('ss', 'SUBSURF'); q.levels = q.render_levels = 1
    return o
def box(size, m, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), bev=.03):
    def f(bm):
        bmesh.ops.create_cube(bm, size=1)
        for v in bm.verts: v.co = V(a*b for a, b in zip(v.co, size))
        b = min(bev, min(size)*.45)
        if b: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=b, segments=3, profile=.5, affect='EDGES')
    o = add('box', mesh(f, False), m, parent, loc, rot); return o
def cyl(r1, r2, h, m, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), seg=40):
    def f(bm): bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=h)
    o = add('cyl', mesh(f, False), m, parent, loc, rot)
    for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4
    return o
def lathe(prof, m, parent=None, loc=(0, 0, 0), sy=1, seg=40):
    def f(bm):
        rings = [[bm.verts.new((r*cos(2*pi*i/seg), sy*r*sin(2*pi*i/seg), z)) for i in range(seg)] for r, z in prof]
        for a, b in zip(rings, rings[1:]):
            for i in range(seg): bm.faces.new((a[i], a[(i+1) % seg], b[(i+1) % seg], b[i]))
        bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    o = add('lathe', mesh(f), m, parent, loc)
    q = o.modifiers.new('ss', 'SUBSURF'); q.levels = q.render_levels = 1
    return o
def torus(R, r, m, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), arc=1):
    def f(bm):
        n, k = 40, 10; c = []
        for i in range(n):
            a = 2*pi*i/n
            c.append([bm.verts.new(((R+r*cos(2*pi*j/k))*cos(a), (R+r*cos(2*pi*j/k))*sin(a), r*sin(2*pi*j/k))) for j in range(k)])
        for i in range(n):
            for j in range(k): bm.faces.new((c[i][j], c[(i+1) % n][j], c[(i+1) % n][(j+1) % k], c[i][(j+1) % k]))
    return add('torus', mesh(f), m, parent, loc, rot)
def poly(pts, depth, m, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), scale=1, bev=.02):
    """bentuk 2D (x,z) diekstrud"""
    c = bpy.data.curves.new('p', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'
    s = c.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u = True
    for p, q in zip(s.points, pts): p.co = (q[0], q[1], 0, 1)
    c.extrude = depth/2; c.bevel_depth = bev; c.bevel_resolution = 2
    e = empty('pe', parent, loc, rot=rot, scale=scale)
    add('poly', c, m, e, rot=(pi/2, 0, 0)); return e
STAR = [((1 if i % 2 == 0 else .5)*sin(i*pi/5), (1 if i % 2 == 0 else .5)*cos(i*pi/5)) for i in range(10)]
HEART = [(16*sin(a)**3/16, (13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a))/16) for a in [2*pi*i/48 for i in range(48) if i not in (1, 47, 22, 23, 25, 26)]]
def text(s, size, m, parent=None, loc=(0, 0, 0), rot=(pi/2, 0, 0), ext=.03):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = size; c.extrude = ext; c.bevel_depth = min(.012, size*.03)
    c.align_x = 'CENTER'; c.align_y = 'CENTER'
    for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
        if os.path.exists(f): c.font = bpy.data.fonts.load(f, check_existing=True); break
    return add('text', c, m, parent, loc, rot)
class Tube:
    def __init__(s, n, r, m, radii=None):
        c = bpy.data.curves.new('tube', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 6; c.use_fill_caps = True
        s.sp = c.splines.new('POLY'); s.sp.points.add(n-1); s.sp.use_smooth = True
        for i, p in enumerate(s.sp.points): p.radius = radii[i] if radii else 1
        s.o = add('tube', c, m); s.c = c
    def set(s, pts):
        for p, q in zip(s.sp.points, pts): p.co = (*q, 1)
        s.c.update_tag()

# ---------- masa ----------
def sm(a, b, t):
    x = min(1, max(0, (t-a)/(b-a))); return x*x*(3-2*x)
def mix(a, b, u): return a+(b-a)*u
def pop(a, t, d=.45):
    x = min(1, max(0, (t-a)/d))
    return 0.0001 if x <= 0 else 1-(1-x)**2*cos(x*7)*(1-x) if x < 1 else 1
def kf(t, *k):
    """k: (masa, nilai) lembut"""
    if t <= k[0][0]: return k[0][1]
    for (a, x), (b, y) in zip(k, k[1:]):
        if t < b: return x+(y-x)*sm(a, b, t)
    return k[-1][1]

# ---------- watak ----------
SKIN = 'EDB48A'
class Char:
    def __init__(s, kind):
        s.k = kind
        A, D, I = kind == 'adam', kind == 'ayah', kind == 'ibu'
        s.R, s.hip, s.tor, s.arm, s.sw = (.25, .40, .35, .40, .135) if A else (.235, .80, .54, .62, .215) if D else (.225, .76, .50, .57, .18)
        skin = mat(SKIN if not D else 'DDA27A', .5, sheen=.2)
        shirt = mat({'adam': 'FFB51F', 'ayah': '2F7FA8', 'ibu': 'E0698A'}[kind], .8, sheen=.3)
        pants = mat({'adam': '2E5FC2', 'ayah': '4A4660', 'ibu': 'A33F63'}[kind], .8)
        shoe = mat({'adam': 'E8443A', 'ayah': '5C4033', 'ibu': 'F4DCC8'}[kind], .5)
        hair = mat('22150F', .45); dark = mat('1B0F0C', .15); R = s.R; w = s.sw
        s.T = empty('tor'); s.H = empty('head')
        T = s.tor
        lathe([(w*1.02, -.13), (w*1.08, -.125), (w*1.09, -.10), (w*1.07, -.06), (w*1.08, .04), (w*1.0, T*.35), (w*1.05, T*.7), (w*.95, T*.88), (w*.6, T*.98), (w*.3, T*1.02)], shirt, s.T, sy=.8)
        s.skirt = lathe([(w*1.42, -.34), (w*1.48, -.335), (w*1.46, -.30), (w*1.25, -.15), (w*1.10, -.02), (w*1.0, .06)], shirt, s.T, sy=.85) if I else None
        cyl(w*.36, w*.34, .16, skin, s.T, (0, 0, T+.03))
        if A:
            poly(STAR, .02, mat('FFFFFF', .6), s.T, (0, -w*.83, T*.5), scale=.065, bev=.1)
        if D:
            for z in (.2, .5, .8): ball(.012, mat('F4F1E8'), s.T, (0, -w*.86, T*z), seg=12)
        h = s.H
        ball(R, skin, h, scale=(1, .93, 1.0)); ball(R*.62, skin, h, (0, -R*.16, -R*.48), scale=(1.12, 1, .85))
        ball(R*.13, mat('DF9C70' if not D else 'CC8A62', .5), h, (0, -R*.97, -R*.14), scale=(1, .8, .85), seg=20)
        if not I:
            for q in (-1, 1): ball(R*.2, skin, h, (q*R*.99, .02, -R*.08), scale=(.5, .8, 1.1), seg=20)
        for q in (-1, 1): ball(R*.17, mat('EE8C70', .7), h, (q*R*.56, -R*.735, -R*.28), scale=(1, .35, .7), rot=(0, 0, q*.6), seg=20)
        if I:
            tud = mat('7C5CBF', .85, sheen=.4)
            ball(R*1.13, tud, h, (0, .015, 0), keep=lambda c: not (c.y < 0 and (c.x/.74)**2+((c.z+.1)/.80)**2 < 1), thick=.05, seg=64)
            lathe([(w*1.28, T-.24), (w*1.34, T-.18), (w*1.22, T-.06), (w*.95, T+.03), (w*.78, T+.12)], tud, s.T, sy=.88)
            ball(.02, mat('FFD66B', .2, metal=.8), s.T, (w*.45, -w*1.0, T-.04), seg=16)
        else:
            ball(R*1.08, hair, h, keep=lambda c: c.z > -.12-.66*c.y+.06*sin(c.x*9), thick=.06, seg=64)
            random.seed(4)
            tuft = [(-.5, -.62, .72), (-.18, -.70, .78), (.15, -.68, .82), (.48, -.58, .76), (0, -.2, 1.08), (.3, 0, 1.03), (-.3, .1, 1.03), (.05, .35, 1.0)] if A else [(-.4, -.58, .78), (0, -.62, .86), (.38, -.56, .80)]
            for x, y, z in tuft:
                ball(R*.26, hair, h, (x*R, y*R, z*R), scale=(1.25, .8, .62) if D else (.75, .6, 1.15), rot=(.7, x*1.2, x), seg=20)
        if D:
            ball(R*.2, hair, h, (0, -R*.90, -R*.33), scale=(1.5, .35, .3), seg=20)
            fr = mat('2B2B33', .3)
            for q in (-1, 1): torus(R*.29, R*.028, fr, h, (q*R*.36, -R*1.06, R*.06), (pi/2, 0, 0))
            cyl(R*.025, R*.025, R*.16, fr, h, (0, -R*1.06, R*.08), (0, pi/2, 0), 12)
        s.eyes = []
        for q in (-1, 1):
            er = R*(.27 if A else .225)
            e = empty('eye', h, (q*R*.36, -R*.80, R*.06), rot=(0, 0, q*.28), scale=(er, er*.62, er*1.18))
            ball(1, mat('FFFFFF', .2), e)
            g = empty('gz', e)
            ball(.60, mat('6B3A1E', .15), g, (0, -.62, 0), scale=(1, .72, 1), seg=24)
            ball(.40, dark, g, (0, -.80, 0), scale=(1, .72, 1), seg=24)
            ball(.14, mat('FFFFFF', .1, emit=1), g, (.2, -1.08, .24), seg=12)
            lid = ball(1.10, skin, e, keep=lambda c: c.z > 0, seg=32)
            brow = ball(R*.2, hair, h, seg=16); brow.scale = (R*.24, R*.06, R*.055)
            s.eyes.append((q, g, lid, brow))
        s.mouth = Tube(9, R*.03, mat('6E2A22', .5), [.5, .9, 1, 1, 1, 1, 1, .9, .5]); s.mouth.o.parent = h
        s.open = ball(1, mat('7A1F22', .5), h, keep=lambda c: c.z < .02, seg=32)
        s.tong = ball(1, mat('F0817C', .5), h, seg=20)
        ar = .042 if A else .052 if D else .047; lr = .062 if A else .082 if D else .088
        N = 13; s.limbs = {}
        for q in (-1, 1):
            a = Tube(N, ar, skin, [1.05-.25*i/12 for i in range(N)])
            n = {'adam': 5, 'ayah': 5, 'ibu': 12}[kind]
            sl = Tube(n, ar*(1.42 if not I else 1.35), shirt, [1+.12*i/n for i in range(n)])
            hand = ball(ar*1.45, skin, None, scale=(1, 1, 1), seg=24)
            fin = Tube(2, ar*.42, skin); th = ball(ar*.6, skin, None, seg=16)
            sh = ball(ar*1.5, shirt, None, seg=24)
            l = Tube(N, lr, pants, [1.12-.25*i/12 for i in range(N)])
            f = ball(.1 if A else .125, shoe, None, scale=(.62, 1.1, .55), seg=24)
            s.limbs[q] = (a, sl, hand, fin, th, sh, l, f)
    def ik(s, a, b, L, pole):
        d = b-a; n = d.length
        if n > L*.998: b = a+d*(L*.998/n); d = b-a; n = d.length
        h = sqrt(max(0, (L/2)**2-(n/2)**2)); u = d.normalized()
        p = pole-u*pole.dot(u); p = p.normalized() if p.length > 1e-4 else V((0, 0, 1))
        e = (a+b)/2+p*h; pts = []
        for i in range(13):
            x = i/12
            if x < .3: q = a.lerp(e, x*2)
            elif x > .7: q = e.lerp(b, x*2-1)
            else:
                k = (x-.3)/.4; p0 = a.lerp(e, .6); p2 = e.lerp(b, .4)
                q = p0*(1-k)**2+e*2*k*(1-k)+p2*k*k
            pts.append(q)
        return pts, b
    def pose(s, x=0, y=0, z=0, yaw=0, hip=0, lean=0, side=0, twist=0, hp=0, hy=0, hr=0, lh=None, rh=None, lhw=None, rhw=None,
             lf=None, rf=None, smile=.5, op=0, brow=0, ang=0, lid=0, gx=0, gz=0, finger=0, t=0, knee=(0, -1, .1), elbow=(.5, .8, -.3), scale=1, fp=0, legL=1):
        """lh/rh = tangan di kiri/kanan skrin (x-/x+) dalam ruang watak; watak menghadap -Y"""
        breathe = .006*sin(t*2.2+len(s.k))
        B = M.Translation((x, y, z)) @ M.Rotation(yaw, 4, 'Z') @ M.Scale(scale, 4)
        TT = B @ M.Translation((0, 0, s.hip+hip+breathe)) @ Euler((lean, side, twist)).to_matrix().to_4x4()
        s.T.matrix_world = TT
        s.H.matrix_world = TT @ M.Translation((0, 0, s.tor+s.R*.92)) @ Euler((hp-lean*.6, hr-side*.5, hy), 'XYZ').to_matrix().to_4x4()
        Rr = s.R
        bl = 1 if (t+len(s.k)*.37) % 2.9 < .13 else 0
        L = max(lid, bl)
        for q, g, ld, br in s.eyes:
            g.rotation_euler = (-gz*.5, 0, gx*.55)
            ld.rotation_euler = (mix(-.55, 1.45, L), 0, 0); g.scale = (1, .05, 1) if L > .5 else (1, 1, 1)
            br.location = (q*Rr*.37, -Rr*(.86-brow*.05), Rr*(.46+brow*.12)); br.rotation_euler = (0, q*(.12-ang*.45), q*.35)
        W = Rr*.27; P = []
        for i in range(9):
            u = i/4-1; X = u*W; Z = -Rr*.50+smile*Rr*.13*(u*u-.5)
            zz = Z+Rr*.48; yy = -Rr*.16-Rr*.62*sqrt(max(0, 1-(X/(Rr*.694))**2-(zz/(Rr*.527))**2))-.003
            P.append((X, yy, Z))
        s.mouth.set(P); s.mouth.o.hide_render = op > .06
        s.open.hide_render = s.tong.hide_render = op <= .06
        s.open.location = (0, -Rr*.745, -Rr*.43); s.open.scale = (Rr*.27, Rr*.085, Rr*(.12+.33*op)); s.open.rotation_euler = (.15, 0, 0)
        s.tong.location = (0, -Rr*.775, -Rr*(.45+.22*op)); s.tong.scale = (Rr*.13, Rr*.05, Rr*.09*op)
        sg = {-1: (lh, lhw, lf), 1: (rh, rhw, rf)}
        R3 = B.to_3x3()
        for q, (a, sl, hand, fin, th, sh, l, f) in s.limbs.items():
            hl, hw, fl = sg[q]
            S0 = TT @ V((q*(s.sw+.01), 0, s.tor*.80))
            if hw is not None: tg = V(hw)
            else:
                hl = hl if hl is not None else (q*(s.sw+.10), -.04, s.hip+hip+s.tor*.80-s.arm*.95); tg = B @ V(hl)
            pts, w = s.ik(S0, tg, s.arm*scale, R3 @ V((q*elbow[0], elbow[1], elbow[2])))
            a.set(pts); sl.set(pts[:len(sl.sp.points)])
            hand.location = w; sh.location = S0
            dd = (pts[-1]-pts[-3]).normalized(); th.location = w+R3 @ V((-q*.045, -.03, .02))
            fin.o.hide_render = not (finger and q == 1); fin.set([w, w+V((0, 0, .13))])
            F = B @ V(fl if fl is not None else (q*s.sw*.55, 0, .055))
            H = TT @ V((q*s.sw*.52, 0, -.02))
            pts, w = s.ik(H, F+V((0, 0, .05)), (s.hip-.12)*scale*legL, R3 @ V(knee))
            l.set(pts); f.matrix_world = M.Translation(w+R3 @ V((0, -.045, -.05))) @ R3.normalized().to_4x4() @ M.Rotation(fp, 4, 'X') @ M.Diagonal((*( (.075, .13, .062) if s.k == 'adam' else (.085, .16, .07)), 1))

def look(frm, to):
    """yaw utk watak di frm memandang to"""
    return atan2(to[0]-frm[0], -(to[1]-frm[1]))

# ---------- set ----------
GROUP = 'watak'; adam, ayah, ibu = Char('adam'), Char('ayah'), Char('ibu')
GROUP = 'bilik'
box((9, 6, .1), mat('D9A066', .45), None, (0, 0, -.05), bev=0)
for i in range(13): box((9, .012, .004), mat('B97F48', .6), None, (0, -3+i*.48, .001), bev=0)
WALL = mat('9FD3C7', .9)
box((2.5, .1, 3.2), WALL, None, (-3.25, 2.6, 1.6), bev=0); box((5.1, .1, 3.2), WALL, None, (1.95, 2.6, 1.6), bev=0)
box((1.4, .1, .95), WALL, None, (-1.3, 2.6, .475), bev=0); box((1.4, .1, .75), WALL, None, (-1.3, 2.6, 2.83), bev=0)
box((.1, 6, 3.2), WALL, None, (-4.5, 0, 1.6), bev=0); box((.1, 6, 3.2), WALL, None, (4.5, 0, 1.6), bev=0)
box((9, .06, .16), mat('FFFFFF', .5), None, (0, 2.53, .08), bev=.01)
wh = mat('FFFFFF', .5)
box((1.6, .14, .08), wh, None, (-1.3, 2.54, .95)); box((1.6, .14, .08), wh, None, (-1.3, 2.54, 2.45))
for x in (-2.05, -1.3, -.55): box((.07, .12, 1.5), wh, None, (x, 2.54, 1.7))
SKY = box((3, .02, 3), mat('8FD0FF', 1, emit=1.6), None, (-1.3, 3.1, 1.7), bev=0)
MOON = ball(.16, mat('FFF3C4', 1, emit=3), None, (-1.0, 2.95, 2.1))
for x in (-2.35, -.25):
    for j in range(4): cyl(.07, .09, 1.85, mat('FFF0D9', .9, sheen=.3), None, (x+(j-1.5)*.1, 2.45, 1.65), seg=20)
cyl(.02, .02, 2.8, mat('B98A5A', .4), None, (-1.3, 2.45, 2.6), (0, pi/2, 0))
cyl(1.5, 1.5, .03, mat('FF8E72', .95, sheen=.4), None, (0, .2, .015), seg=80); cyl(1.15, 1.15, .034, mat('FFE3B8', .95, sheen=.4), None, (0, .2, .019), seg=80); cyl(.7, .7, .038, mat('FF8E72', .95, sheen=.4), None, (0, .2, .021), seg=80)
def shelf(x):
    wd = mat('C58B54', .5)
    box((1.3, .35, .05), wd, None, (x, 2.36, .05)); box((1.3, .35, .05), wd, None, (x, 2.36, .62)); box((1.3, .35, .05), wd, None, (x, 2.36, 1.19)); box((1.3, .35, .05), wd, None, (x, 2.36, 1.76))
    for q in (-1, 1): box((.05, .35, 1.75), wd, None, (x+q*.64, 2.36, .9))
    random.seed(2); cs = ['E8443A', '2F7FA8', 'FFB51F', '58B368', '7C5CBF', 'F4F1E8']
    for z in (.08, .65, 1.22):
        X = x-.55
        while X < x+.1+z*.3:
            w = random.uniform(.05, .09); h = random.uniform(.3, .44)
            box((w, .24, h), mat(random.choice(cs), .6), None, (X+w/2, 2.33, z+h/2), bev=.008); X += w+.006
    ball(.14, mat('E8443A', .3), None, (x+.45, 2.3, .22)); ball(.12, mat('58B368', .4), None, (x+.42, 2.3, .77))
shelf(3.2)
def plant(x, y):
    cyl(.15, .2, .32, mat('F4F1E8', .5), None, (x, y, .16))
    for i in range(9):
        a = i*2.4; ball(.3, mat('3E9B5A' if i % 2 else '57B36B', .6), None, (x+.2*cos(a), y+.13*sin(a), .62+.07*i), scale=(.32, .12, .9), rot=(.6*sin(a)*-1, .7*cos(a), 0), seg=20)
plant(-3.6, 2.0)
for x, c, sh in ((.55, 'FFB51F', HEART), (1.35, 'E0698A', STAR)):
    box((.6, .05, .6), wh, None, (x, 2.53, 2.2)); box((.5, .05, .5), mat(c, .8), None, (x, 2.515, 2.2), bev=.005)
    poly(sh, .02, wh, None, (x, 2.48, 2.2), scale=.15, bev=.05)
GROUP = 'sofa'
sf = mat('4C8FB8', .9, sheen=.4); sf2 = mat('5BA3CD', .9, sheen=.4)
SX, SY = .6, 1.55
box((2.3, .85, .28), sf, None, (SX, SY, .22), bev=.08); box((2.3, .25, .8), sf, None, (SX, SY+.38, .55), bev=.1)
for q in (-1, 1):
    box((.25, .9, .55), sf, None, (SX+q*1.2, SY, .35), bev=.1); box((1.02, .7, .16), sf2, None, (SX+q*.52, SY-.08, .42), bev=.06)
box((.4, .14, .4), mat('FFB51F', .9, sheen=.4), None, (SX+.85, SY+.12, .68), (-.3, .2, 0), bev=.06)
GROUP = 'lampu'
cyl(.16, .16, .03, mat('B98A5A'), None, (-1.0, 1.8, .015)); cyl(.018, .018, 1.5, mat('B98A5A'), None, (-1.0, 1.8, .75)); cyl(.24, .15, .3, mat('FFE0A0', .9, emit=1.2), None, (-1.0, 1.8, 1.6))
GROUP = 'meja'
TB = empty('meja'); cyl(.75, .75, .06, mat('E8B87A', .4), TB, (0, 0, .5), seg=80); cyl(.09, .09, .48, wh, TB, (0, 0, .25)); cyl(.35, .35, .03, wh, TB, (0, 0, .015))
box((.42, .4, .06), mat('E8443A', .5), None, (0, .82, .30)); box((.42, .06, .5), mat('E8443A', .5), None, (0, 1.03, .55))
for q in (-1, 1):
    for r in (-1, 1): cyl(.022, .022, .3, wh, None, (q*.16, .82+r*.15, .15))
GROUP = 'buku'
BK = empty('buku', None, (0, -.12+.2, .535))
for q in (-1, 1):
    box((.25, .33, .025), mat('FFFDF4', .8), BK, (q*.125, 0, .02), (0, -q*.12, 0), bev=.006)
    for j in range(5): box((.17, .014, .003), mat('8A93A6', .8), BK, (q*.125, .1-j*.05, .036), (0, -q*.12, 0), bev=0)
box((.53, .36, .012), mat('2F7FA8', .6), BK, (0, 0, 0), bev=.004)
def rocket(p=None):
    e = empty('roket', p); lathe([(.05, 0), (.085, .05), (.09, .14), (.07, .23), (.03, .30), (.005, .33)], wh, e)
    cyl(.062, .004, .1, mat('E8443A', .4), e, (0, 0, .29)); ball(.035, mat('4DB6E8', .2), e, (0, -.075, .16), scale=(1, .5, 1))
    for i in range(3): box((.02, .09, .1), mat('E8443A', .4), e, (.09*sin(i*2.09), .09*cos(i*2.09), .04), (0, 0, -i*2.09), bev=.008)
    return e
def car(p=None):
    e = empty('kereta', p); box((.3, .15, .08), mat('E8443A', .3), e, (0, 0, .08), bev=.03); box((.16, .13, .08), mat('BFE8FF', .2), e, (-.01, 0, .15), bev=.03)
    for x in (-.09, .09):
        for y in (-.075, .075): cyl(.038, .038, .03, mat('2B2B33', .6), e, (x, y, .04), (pi/2, 0, 0), 24)
    return e
def bola(p=None, r=.12):
    e = empty('bola', p); ball(r, mat('4DB6E8', .35), e)
    for ax in ((0, 0, 0), (pi/2, 0, 0)): torus(r*.985, r*.09, mat('FFFFFF', .4), e, rot=ax)
    return e
def blok(c, p=None, s=.15, L=''):
    e = empty('blok', p); box((s,)*3, mat(c, .5), e, (0, 0, s/2), bev=.018)
    if L: text(L, s*.75, wh, e, (0, -s*.5, s*.5), ext=.003)
    return e
GROUP = 'mainan'
RK, CR, BL = rocket(), car(), bola(); B1, B2, B3 = blok('FFB51F', L='A'), blok('58B368', L='B'), blok('7C5CBF', L='C')
def toys(*a):
    for o, (x, y, z, r, sc) in zip((RK, CR, BL, B1, B2, B3), a):
        o.location = (x, y, z); o.rotation_euler = r if isinstance(r, tuple) else (0, 0, r); o.scale = (sc,)*3
GROUP = 'tanya'
Q1, Q2 = [text('?', .42, mat(c, .4, emit=.4), None, ext=.05) for c in ('FFB51F', 'E8443A')]
GROUP = 'ilmu'
KB = empty('kb')
for q in (-1, 1):
    box((.27, .018, .36), mat('E8443A', .5), KB, (q*.13, -.02, 0), (0, 0, q*.28), bev=.006); box((.25, .03, .33), mat('FFFDF4', .8), KB, (q*.13, .005, 0), (0, 0, q*.28), bev=.004)
text('ADHD', .078, mat('FFFFFF', .5), KB, (-.133, -.052+.019, .06), (pi/2, 0, -.28), .003)
poly(HEART, .01, mat('FFD66B', .5), KB, (.133, -.036, .02), rot=(0, 0, .28), scale=.06, bev=.05)
BU = empty('mentol'); ball(.12, mat('FFE27A', .3, emit=2.5), BU); cyl(.05, .055, .08, mat('9AA0A8', .3, metal=.7), BU, (0, 0, -.14))
for i in range(7):
    a = -pi/2.6+i*(2*pi/2.6)/6; box((.02, .02, .09), mat('FFE27A', .3, emit=2.5), BU, (.21*sin(a), 0, .21*cos(a)), (0, a, 0), bev=.008)
GROUP = 'mimpi'
box((30, .1, 20), mat('241A52', 1, emit=.35), None, (0, 6, 3), bev=0); cyl(1.1, 1.2, .12, mat('6C4FD0', .4, emit=.25), None, (0, 0, -.06), seg=80); cyl(9, 9, .02, mat('1C1444', .35), None, (0, 0, -.14), seg=80)
random.seed(7)
for i in range(70): ball(random.uniform(.012, .035), mat(random.choice(['FFFFFF', 'FFD66B', '8FD0FF']), 1, emit=3), None, (random.uniform(-6, 6), random.uniform(3, 5.5), random.uniform(-.1, 5)), seg=8)
ORB = []
for i, c in enumerate(['FF6B5E', 'FFC233', '4DD0A0', '4DB6E8', 'B07CF0', 'FF8AC0', 'FFE27A', '7BE0F0']):
    e = empty('orb'); m = mat(c, .4, emit=.9)
    if i == 0: poly(HEART, .1, m, e, scale=.12, bev=.15)
    elif i in (1, 6): poly(STAR, .1, m, e, scale=.13, bev=.15)
    elif i == 2: blok('4DD0A0', e, .19, '1')
    elif i == 3: ball(.12, m, e)
    elif i == 4: text('A', .32, m, e, ext=.05)
    elif i == 5: ball(.06, m, e, (-.04, 0, -.06), scale=(1.2, 1, .9)); cyl(.014, .014, .22, m, e, (.022, 0, .05), seg=12); box((.09, .02, .04), m, e, (.06, 0, .15), (0, .4, 0))
    else: q = rocket(e); q.location = (0, 0, -.15)
    ORB.append(e)
TRAIL = [Tube(14, .012, mat(c, 1, emit=1.6), [i/13 for i in range(14)]) for c in ('FF6B5E', 'FFC233', '4DD0A0', '4DB6E8')]
AD = empty('ADHD'); ADL = [text(ch, .62, mat(c, .4, emit=1.0), AD, ((i-1.5)*.62, 0, 0), ext=.08) for i, (ch, c) in enumerate(zip('ADHD', ('FF6B5E', 'FFC233', '4DD0A0', '4DB6E8')))]
GROUP = 'papan'
PB = empty('papan', None, (1.45, 1.0, 0))
for q in (-1, 1): cyl(.025, .025, 1.75, mat('B98A5A'), PB, (q*.42, .06, .85), (0.03, 0, 0))
box((1.05, .05, 1.2), mat('B98A5A', .5), PB, (0, 0, 1.12), bev=.02); box((.95, .05, 1.1), mat('FFFDF4', .8), PB, (0, -.01, 1.12), bev=.01)
CARD = []
for i, c in enumerate(['FFB51F', '4DB6E8', '58B368', '7C5CBF']):
    e = empty('kad', PB, (-.22+.44*(i % 2), -.05, 1.38-.52*(i//2))); box((.38, .03, .46), mat(c, .6), e, bev=.012)
    if i == 0:
        ball(.075, wh, e, (0, -.02, .02), scale=(1, .3, 1))
        for k in range(8): box((.018, .015, .045), wh, e, (.115*sin(k*pi/4), -.02, .02+.115*cos(k*pi/4)), (0, k*pi/4, 0), bev=.004)
    elif i == 1:
        for q in (-1, 1): box((.12, .02, .17), wh, e, (q*.063, -.02, .02), (0, -q*.12, 0), bev=.006)
    elif i == 2: ball(.1, wh, e, (0, -.02, .02), scale=(1, .3, 1)); torus(.07, .01, mat('58B368', .6), e, (0, -.048, .02), (pi/2, 0, 0))
    else: poly([(.11*cos(a), .11*sin(a)) for a in [pi/2+k*pi/12 for k in range(13)]]+[(-.045*sin(pi*k/12), -.11+.22*k/12) for k in range(1, 12)], .02, wh, e, (.03, -.02, .02), bev=.004)
    CARD.append(e)
TICK = poly([(-.5, 0), (-.3, .2), (-.1, 0), (.4, .55), (.6, .35), (-.1, -.4)], .1, mat('E8443A', .4), CARD[0], (.1, -.05, -.13), scale=.12, bev=.03)
GROUP = 'tramp'
TR = empty('tr', None, (-.2, .4, 0)); torus(.62, .045, mat('E8443A', .4), TR, (0, 0, .28)); TM = ball(.6, mat('2B2F4A', .7), TR, (0, 0, .28), scale=(1, 1, .02))
for i in range(6): cyl(.025, .025, .28, mat('9AA0A8', .3, metal=.6), TR, (.62*cos(i*pi/3), .62*sin(i*pi/3), .14), seg=16)
GROUP = 'menara'
TW = [blok(c, None, .16, l) for c, l in (('E8443A', 'M'), ('4DB6E8', 'A'), ('FFB51F', 'D'), ('58B368', 'A'))]
GROUP = 'bintang'
ST = poly(STAR, .18, mat('FFCB2E', .3, emit=.5), None, scale=.2, bev=.12)
random.seed(5); CONF = [(box((.045, .006, .03), mat(random.choice(['E8443A', 'FFB51F', '58B368', '4DB6E8', 'B07CF0', 'FF8AC0']), .6), bev=0), random.uniform(-1.3, 1.3), random.uniform(-.7, 1.2), random.random(), random.random()*6) for _ in range(90)]
GROUP = 'taman'
ball(1, mat('7CC566', .95), None, (0, 6, -14.0), scale=14, seg=160); ball(1, mat('63B35C', .95), None, (-9, 17, -6.5), scale=(10, 5, 9)); ball(1, mat('57A657', .95), None, (9, 19, -6.8), scale=(12, 5, 9.5))
gz = lambda x, y: -14+sqrt(196-x*x-(y-6)**2)
def tree(x, y, s, c):
    z = gz(x, y) if y < 10 else 0
    cyl(.14*s, .1*s, 1.4*s, mat('8A5A3A', .8), None, (x, y, z+.6*s))
    for dx, dz, r in ((0, 1.9, .75), (-.5, 1.55, .55), (.5, 1.6, .55), (0, 1.45, .6)): ball(r*s, mat(c, .9), None, (x+dx*s, y, z+dz*s))
tree(-2.9, 3.2, 1.15, '4FA85A'); tree(3.1, 4.2, 1.3, '6DBB57'); tree(-5.2, 6, 1.2, '6DBB57'); tree(5.8, 7, 1.2, '4FA85A')
random.seed(9)
for i in range(60):
    x, y = random.uniform(-4, 4), random.uniform(-2.6, 3)
    if abs(x) < 1 and -.6 < y < .8: continue
    z = gz(x, y); cyl(.006, .006, .1, mat('3E8B45'), None, (x, y, z+.05), seg=6); ball(.035, mat(random.choice(['FFFFFF', 'FFD66B', 'FF8AC0', 'B07CF0'])), None, (x, y, z+.11), scale=(1, 1, .5), seg=12)
SUN = ball(1.1, mat('FFE9A8', 1, emit=2.5), None, (2.9, 24, 4.5))
bk = mat('FF9E7A', 1, emit=1.001); nt = bk.node_tree; nt.nodes.clear()
tc, sp, cr, em, ou = [nt.nodes.new('ShaderNode'+n) for n in ('TexCoord', 'SeparateXYZ', 'ValToRGB', 'Emission', 'OutputMaterial')]
nt.links.new(tc.outputs['Generated'], sp.inputs[0]); nt.links.new(sp.outputs[2], cr.inputs[0]); nt.links.new(cr.outputs[0], em.inputs[0]); nt.links.new(em.outputs[0], ou.inputs[0])
e = cr.color_ramp.elements; e[0].position = .2; e[0].color = rgb('FFD9A0'); e[1].position = .9; e[1].color = rgb('8FB4F0'); q = e.new(.5); q.color = rgb('FFA9A0')
box((60, .1, 16), bk, None, (0, 30, 6), bev=0)
for x, z, s in ((-6, 6.8, 1), (6.5, 7.6, 1.2), (-1.5, 8.3, .8)):
    for dx, r in ((-.9, .5), (0, .8), (.9, .55)): ball(r*s, mat('FFF4EC', 1, emit=.5), None, (x+dx*s, 23, z), scale=(1.2, .5, .75))
GROUP = 'hati'
HT = [poly(HEART, .3, mat('FF5C7A', .3, emit=.4), None, bev=.15) for _ in range(5)]

# ---------- cahaya & kamera ----------
GROUP = 'cahaya'
def light(kind, e, col, size=1, loc=(0, 0, 0), to=(0, 0, 0)):
    l = bpy.data.lights.new('l', kind); l.color = rgb(col)[:3]; l.energy = e
    if kind == 'AREA': l.size = size
    elif kind == 'POINT': l.shadow_soft_size = size
    else: l.angle = size
    o = add('light', l); o.location = loc; o.rotation_euler = (V(to)-V(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
KEY = light('AREA', 1, 'FFF1DC', 2.5); FILL = light('AREA', 1, 'CFE4FF', 4); RIM = light('AREA', 1, 'FFFFFF', 2); LAMP = light('POINT', 1, 'FFB765', .15, (-1.0, 1.6, 1.55)); SL = light('SUN', 1, 'FFC98A', .06)
def setl(o, e, col=None, loc=None, to=(0, 0, .8)):
    o.data.energy = e; o.hide_render = e == 0
    if col: o.data.color = rgb(col)[:3]
    if loc: o.location = loc; o.rotation_euler = (V(to)-V(loc)).to_track_quat('-Z', 'Y').to_euler()
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; BG = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND')
def world(h, e): BG.inputs[0].default_value = rgb(h); BG.inputs[1].default_value = e
c = bpy.data.cameras.new('c'); CAM = add('cam', c); S.camera = CAM
def cam(loc, to, lens=40):
    CAM.location = loc; CAM.rotation_euler = (V(to)-V(loc)).to_track_quat('-Z', 'Y').to_euler(); c.lens = lens
def day():
    world('DDEBFF', .55); setl(KEY, 230, 'FFF1DC', (-2.8, -3.2, 4.2)); setl(FILL, 70, 'CFE4FF', (3.8, -3.5, 2.6)); setl(RIM, 90, 'FFE9C8', (1.5, 2.2, 3.4)); setl(LAMP, 0); setl(SL, 0)
def show(*g):
    if show.last == g: return
    show.last = g
    for k, os_ in GROUPS.items():
        for o in os_: o.hide_render = k not in g and k not in ('cahaya',)
FAR = dict(x=0, y=0, z=-60)
SEAT = dict(lf=(-.09, -.36, .06), rf=(.09, -.36, .06), knee=(0, -.3, 1))
KNEEL = lambda c: dict(hip=-c.hip+.36, lf=(-.1, .40, .05), rf=(.1, .40, .05), knee=(0, -1, -.3), fp=.6)

show.last = None
# ---------- 8 adegan ----------
CUT = [0, 6.2, 11.1, 17.0, 23.5, 29.7, 35.1, 38.0, 43.8, 50]
def s1(t):
    show('watak', 'bilik', 'sofa', 'mainan', 'lampu'); day()
    ayah.pose(**FAR); ibu.pose(**FAR)
    st = 4.1; a = -2.6+t*2.55*1 if t < st else -2.6+st*2.55
    X, Y = 1.45*cos(a), .1+.75*sin(a); dx, dy = -1.45*sin(a), .75*cos(a)
    u = sm(st, st+.45, t); ph = t*15; r = 1-u
    yaw = atan2(dx, -dy); yaw = yaw*(1-u) if abs(yaw) < pi else yaw
    j = max(0, sin((t-st-.35)*pi/.62)) if st+.35 < t < st+.35+.62*3 else 0
    X, Y = mix(X, .1, u), mix(Y, -.55, u)
    fl = lambda q: (q*.08, r*-.24*sin(ph+q*pi/2), .055+r*.17*max(0, cos(ph+q*pi/2)))
    adam.pose(X, Y, .33*j+r*.05*abs(sin(ph)), yaw, lean=r*.28, side=-.10*r, hip=-.03*r-.05*u*(j == 0), hr=.08*sin(t*7), lf=fl(-1), rf=fl(1),
              lh=(-.26-.05*u, mix(-.12+.2*sin(ph), -.05, u), mix(.52, .86+.12*j, u)), rh=(.30, mix(.04, -.02, u), mix(1.06, .98+.08*j, u)), smile=1, op=.55+.35*j, brow=.6, t=t)
    P = adam.limbs[1][2].location
    toys((P.x, P.y, P.z-.02, (.6*r*cos(yaw), .6*r*sin(yaw), 0), .85), (-1.7, -.75, 0, .5, 1.1), (1.75, -.5, .13+.02*abs(sin(t*4)), t*.4, 1.1), (-1.25, -1.0, 0, .3, 1.1), (-1.05, -.75, 0, -.4, 1.1), (1.25, -1.0, 0, .5, 1.1))
    cam((mix(-.35, .15, sm(0, 6, t)), mix(-5.2, -4.2, sm(2.5, 6, t)), 1.5), (.05*X, 0, .72), 36)
def s2(t):
    show('watak', 'bilik', 'meja', 'buku', 'mainan'); day(); ayah.pose(**FAR); ibu.pose(**FAR)
    u = t-6.2; d = sm(1.2, 1.55, u); g = sm(2.6, 3.3, u)
    h = lambda k, s=1: max(0, sin(u*6.5+k))*s
    A = pop(6.9, t); Bz = pop(7.15, t); C = pop(7.4, t); D = pop(7.65, t)
    toys((.52, .15, .54+.10*sm(1, 2, u)+.05*sin(u*4), (0, .25*sin(u*5), 0), 1.25*A), (-.52, .02, .53, -.35+.2*sin(u*7), .95*D), (.42, -.28, .66+h(1, .22), u*3, .85*Bz), (.62, -.08, .53+h(2, .1), .2, .8*C), (-.42, -.32, .53+h(3.4, .08), .3, .8*C), (-.6, -.2, .53+h(4.6, .08), -.3, .8*D))
    adam.pose(0, .74, -.06, hy=d*(.6-.9*sm(2.1, 2.5, u)+.85*g), hp=mix(.36, .02, d), hr=.1*d, lean=.12, gx=d*(.6-.9*sm(2.1, 2.5, u)+.8*g), gz=mix(-.7, 0, d), side=.10*g+.03*sin(u*9),
              lh=(-.22, -.42, .66), rh=(mix(.2, .44, g), mix(-.42, -.46, g), mix(.66, .86, g)), smile=mix(-.1, 1, d), op=.6*d*sm(1.3, 1.6, u), brow=mix(-.2, 1, d), ang=.2*(1-d), t=t, **SEAT)
    cam((mix(-.35, .1, sm(0, 4.9, u)), -2.35, 1.42), (.02, .35, .78), 40)
def s3(t):
    show('watak', 'bilik', 'sofa', 'mainan', 'tanya', 'lampu'); day(); u = t-11.1
    p = u*pi/.55; j = abs(sin(p))
    adam.pose(.62+.25*sin(u*1.3), 1.42, .50+.42*j, yaw=.5*sin(u*2.4), hip=-.07*(1-j), lh=(-.30, -.05, .72+.28*j), rh=(.30, -.05, .72+.28*j), lf=(-.10-.05*j, 0, .055), rf=(.10+.05*j, 0, .055), smile=1, op=.8, brow=.7, t=t)
    lk = sm(1.5, 2.0, u)-sm(3.6, 4.1, u); sc = sm(.6, 1.1, u)
    ayah.pose(-1.02, -.35, yaw=.30, hy=mix(1.0, .55, lk)*sm(0, .4, u)-.5*sm(3.9, 4.4, u), hp=.08, gx=.5*lk, hr=.12*sc, rh=(mix(.33, .25, sc), mix(-.04, -.02, sc), mix(.7, 1.70+.025*sin(u*14), sc)), smile=-.6, brow=.6, ang=-.9, t=t, elbow=(1, .1, -.2))
    ibu.pose(1.42, -.35, yaw=-.30, hy=-(1.1-.4*lk)*sm(0, .4, u)+.6*sm(3.9, 4.4, u), hp=.06, gx=-.5*lk, hr=-.10*sc, lh=(mix(-.28, -.15, sc), mix(-.04, -.25, sc), mix(.7, 1.30, sc)), rh=(.1, -.22, 1.0), smile=-.5, brow=.8, ang=-1.0, t=t)
    for q, X, a in ((Q1, -1.02, 12.6), (Q2, 1.42, 13.1)): q.location = (X+.02, -.35, 2.03+.03*sin(t*3+X)); q.scale = (pop(a, t),)*3; q.rotation_euler = (pi/2, 0, .35*sin(t*2.2+X))
    toys((-.35, -.7, .06, (pi/2, 0, 1), 1), (.35, -.85, 0, .6, 1), (.75, .2, .13, 1, 1), (-.1, -.45, 0, .3, 1), (.1, .35, 0, -.4, 1), (.45, -.35, 0, .9, 1))
    cam((.18, mix(-4.7, -4.4, sm(0, 6, u)), 1.5), (.2, .3, 1.22), 38)
def s4(t):
    show('watak', 'bilik', 'sofa', 'lampu', 'ilmu'); u = t-17
    world('7C8CD0', .42); setl(KEY, 105, 'FFD9A8', (-2.6, -2.6, 3.4), (.5, 1.4, .9)); setl(FILL, 40, '8FA8FF', (3.6, -3, 2.6)); setl(RIM, 30, '9FB4FF', (2.6, 2.2, 3)); setl(LAMP, 60); setl(SL, 0)
    adam.pose(**FAR)
    n = sm(3.0, 3.5, u); rd = .06*sin(u*2.2)
    sit = lambda c: dict(z=0, hip=-c.hip+.60, lf=(-.12, -.43, .055), rf=(.12, -.43, .055), knee=(0, -.6, 1), legL=1.25)
    KB.location = (.6, .90, .92); KB.rotation_euler = (-.30, 0, .03*sin(u)); KB.scale = (1.25,)*3
    ayah.pose(.24, 1.42, yaw=.12, hy=mix(.25+rd, .75, n), hp=mix(.34, .04, n), gz=mix(-.6, 0, n), gx=.3*n, lhw=(.30, .84, .82), rhw=(.50, 1.06, .74), lean=.05, smile=mix(.0, .9, n), brow=mix(.2, .9, n), ang=mix(.1, -.2, n), t=t, **sit(ayah))
    ibu.pose(.98, 1.42, yaw=-.12, hy=mix(-.25+rd, -.75, n), hp=mix(.32, .04, n), gz=mix(-.6, 0, n), gx=-.3*n, rhw=(.92, .84, .82), lhw=(.72, 1.06, .74), lean=.05, smile=mix(.1, .9, n), op=.35*n*(.5+.5*sin(u*9)), brow=mix(.4, .9, n), ang=-.2, t=t, **sit(ibu))
    BU.location = (.61, 1.3, 1.86+.02*sin(t*3)); BU.scale = (pop(20.2, t)*1.05,)*3
    cam((mix(-.35, .5, sm(0, 6.5, u)), mix(-2.7, -2.25, sm(0, 6.5, u)), 1.42), (.58, 1.3, 1.17), 40)
def s5(t):
    show('watak', 'mimpi'); u = t-23.5
    world('6A5AC0', .6); setl(KEY, 240, 'FFE6D0', (-2.2, -3.6, 3.4)); setl(FILL, 70, '9FB8FF', (3.4, -3, 2)); setl(RIM, 160, 'C79BFF', (0, 2.6, 3.2)); setl(LAMP, 0); setl(SL, 0)
    k = sm(2.0, 3.6, u); th = 5.2*u if u < 2 else 10.4+5.2*(u-2)-4.6*(u-2)**2/3.2 if u < 3.6 else 10.4+5.2*1.6-4.6*.8+.6*(u-3.6)
    pos = lambda i, th: V((mix(.85+.18*sin(i*2.1+u), 1.0, k)*cos(th+i*pi/4), mix(.85, .8, k)*sin(th+i*pi/4), mix(.75+.55*sin(i*1.9+th*.7), mix(1.0, .70, k)+.05*sin(th*2+i), k)))
    for i, o in enumerate(ORB): o.location = pos(i, th); o.scale = (pop(23.45+i*.05, t)*.85,)*3; o.rotation_euler = (0, 0, .5*sin(u*3+i))
    for i, tr in enumerate(TRAIL): tr.set([pos(i*2, th-(13-n)*.055*(1-k)-.0005*(13-n)) for n in range(14)]); tr.o.hide_render = k > .95
    adam.pose(0, 0, .03*sin(u*2), hy=(1-k)*.6*sin(u*6), hp=-.05, gx=(1-k)*sin(u*8), gz=.2*(1-k), hr=.06*sin(u*2), lh=(mix(-.17, -.30, k), mix(-.18, -.12, k), mix(.88, .55, k)), rh=(mix(.17, .30, k), mix(-.18, -.12, k), mix(.88, .55, k)), smile=mix(-.3, 1, k), op=.4*k, brow=.7, ang=mix(-.8, 0, k), t=t)
    e = sm(1.8, 3.4, u); wk = (1-e)*sin(u*9)
    st = lambda q: dict(lf=(-.12, -.18*wk, .055+.05*max(0, wk)), rf=(.12, .18*wk, .055+.05*max(0, -wk)))
    ayah.pose(mix(-4.4, -1.62, e), .35, -.12, yaw=mix(1.4, .55, e), hy=.35*e, hp=.12, smile=.8, brow=.6, rh=(.30, -.2, 1.0), t=t, **st(1))
    ibu.pose(mix(4.4, 1.62, e), .35, -.12, yaw=-mix(1.4, .55, e), hy=-.35*e, hp=.12, smile=.9, brow=.6, lh=(-.16, -.25, 1.05), rh=(.12, -.26, 1.0), t=t, **st(-1))
    AD.location = (0, .9, 2.12)
    for i, l in enumerate(ADL): l.scale = (pop(27.2+i*.28, t),)*3; l.location.z = .03*sin(t*3+i)
    cam((.25*sin(u*.5), mix(-3.5, -4.9, sm(1.4, 3.4, u)), 1.35), (0, 0, mix(.85, 1.22, sm(1.4, 3.4, u))), 38)
def s6(t):
    show('watak', 'bilik', 'papan', 'lampu'); day(); u = t-29.7
    b = sm(3.6, 4.1, u); nod = .12*max(0, sin((u-2.4)*8))*(2.4 < u < 3.5)
    ibu.pose(-1.02, .02, yaw=1.12, hy=.1, hp=.02, finger=1, lh=(-.05, -.36, .55), rh=(.16, -.30, mix(.62, .98, sm(.9, 1.4, u))), smile=.8, op=.35*max(0, sin(u*11))*(1.3 < u < 3.5), brow=.6, t=t, **KNEEL(ibu))
    adam.pose(.02, -.02, yaw=mix(-1.0, .95, b), hy=mix(-.12, .55, b), hp=mix(-.02+nod, -.16, b), gz=.2*b, smile=mix(.4, 1, sm(2, 2.6, u)), op=.55*b, brow=.7, rh=(mix(.24, .16, b), mix(-.05, -.36, b), mix(.42, .88, b)), t=t)
    ayah.pose(2.36, .92, yaw=-.45, hy=-.40, hp=.14, lh=(mix(-.32, -.36, b), mix(-.1, -.30, b), mix(.75, 1.33, b)), smile=.9, brow=.5, t=t)
    for i, k in enumerate(CARD): k.scale = (pop(29.9+i*.12, t)*(1+.12*sin(min(1, max(0, (u-3.7-i*.22)/.4))*pi)),)*3
    TICK.scale = (.13*pop(34.3, t),)*3
    cam((mix(.35, .55, sm(0, 5, u)), -4.35, 1.35), (mix(.58, .68, sm(0, 5, u)), .3, 1.02), 38)
def s6b(t):
    show('watak', 'bilik', 'tramp', 'sofa', 'mainan'); day(); u = t-35.1
    p = u*pi/.72; j = abs(sin(p)); TM.location.z = .28-.05*(1-j)**3
    sp = 0
    adam.pose(-.2, .4, .27+.62*j-.05*(1-j)**3, yaw=.2*sin(u*3), hip=-.10*(1-j)**2, lh=(-.32, -.05, .62+.36*j), rh=(.32, -.05, .62+.36*j), lf=(-.08-.14*j, -.02, .055+.05*j), rf=(.08+.14*j, -.02, .055+.05*j), smile=1, op=.9, brow=.9, t=t)
    cl = .08+.08*abs(sin(u*11))
    ibu.pose(1.15, .3, yaw=-.75, hy=-.2, hp=-.05*j, lh=(-cl, -.34, 1.12), rh=(cl, -.34, 1.12), smile=1, op=.5, brow=.7, t=t)
    ayah.pose(-1.55, .3, .0+.06*j, yaw=.75, hy=.2, hp=-.05*j, lh=(-.32, -.12, 1.5+.22*j), rh=(.32, -.12, 1.5+.22*j), smile=1, op=.6, brow=.7, t=t)
    toys((2.0, 1.0, -9, 0, 1), (1.9, -.6, 0, .7, 1.1), (-1.0, -.75, .13, 1, 1.1), (.75, -.8, 0, .3, 1), (.95, -.6, 0, -.4, 1), (.5, -9, 0, 0, 1))
    cam((-.15, -4.2, 1.25), (-.18, .4, 1.05), 38)
def s7(t):
    show('watak', 'bilik', 'meja', 'menara', 'bintang'); day(); u = t-38
    pl = sm(.5, 1.5, u); dn = u > 1.6; ch = sm(1.8, 2.2, u); j = abs(sin((u-1.8)*6))*ch
    for i, b in enumerate(TW[:3]): b.location = (.37+.008*(i % 2), .36, .53+.16*i); b.rotation_euler = (0, 0, .08*(i-1)); b.scale = (1,)*3
    q = V((mix(.04, .37, sm(.05, .7, u)), mix(.17, .36, sm(1.05, 1.4, u)), kf(u, (.3, .62), (1.05, 1.13), (1.2, 1.13), (1.6, 1.01))))
    TW[3].location = q; TW[3].rotation_euler = (0, 0, mix(-.4, 0, pl)); TW[3].scale = (1,)*3
    up = V((.30, .52, 1.20+.05*j)); hd = q+V((-.01, .10, .03)); hl = V((-.20, .26, .62))
    adam.pose(0, .62, .15+.05*j, hp=mix(.12, -.05, ch), gz=-.3*(1-ch), gx=.35*(1-ch), hy=.3*(1-ch), lean=.1*(1-ch), lhw=hl.lerp(V((-.30, .52, 1.20+.05*j)), ch), rhw=hd.lerp(up, ch), smile=mix(.1, 1, ch), op=.9*ch, brow=mix(.1, .9, ch), ang=.3*(1-ch), t=t)
    cl = mix(.14, .06+.09*abs(sin(u*11)), ch)
    ayah.pose(-1.0, .72, yaw=.5, hy=.25, hp=.2, lh=(-cl, -.34, 1.12), rh=(cl, -.34, 1.12), smile=mix(.4, 1, ch), op=.6*ch, brow=.6, t=t)
    ibu.pose(1.0, .72, yaw=-.5, hy=-.25, hp=.2, lh=(-cl, -.33, 1.06), rh=(cl, -.33, 1.06), smile=mix(.5, 1, ch), op=.6*ch, brow=.7, t=t)
    ST.location = (0, .75, 1.80+.03*sin(t*4)); ST.scale = (.2*pop(40.3, t),)*3; ST.rotation_euler = (0, 0, 2*pi*sm(2.2, 3.4, u)+.25*sin(t*2))
    for o, x, y, d, r in CONF:
        a = u-2.2-d*.7; o.hide_render = a < 0
        o.location = (x*(.5+.5*min(1, max(a, 0)*2)), y, 2.9-a*.75-.2*sin(a*3+r)); o.rotation_euler = (a*5+r, a*4, r)
    cam((mix(-.2, .2, sm(0, 6, u)), mix(-3.25, -3.6, sm(0, 6, u)), 1.5), (0, .5, 1.12), 38)
def s8(t):
    show('watak', 'taman', 'hati'); u = t-43.8
    world('FFD8C0', .7); setl(KEY, 200, 'FFE2C0', (-3, -4, 3.8)); setl(FILL, 60, 'FFD0D8', (4, -4, 2.5)); setl(RIM, 0); setl(LAMP, 0); setl(SL, 3.2, 'FFC07A', (4, 9, 6), (0, 0, 0))
    g = gz(0, 0); sw = .04*sin(u*1.8); h = sm(.4, 1.3, u)
    adam.pose(0, -.05, g, side=sw, hr=sw*2, hp=-.04, lhw=(mix(-.28, -.33, h), mix(-.1, .02, h), g+mix(.45, .66, h)), rhw=(mix(.28, .33, h), mix(-.1, .02, h), g+mix(.45, .66, h)), smile=1, op=.55, brow=.5, lid=.0, t=t)
    A = KNEEL(ayah); I = KNEEL(ibu); A['hip'] += .02; I['hip'] += .02
    ayah.pose(-.50, .16, g, yaw=.38, side=.10*h+sw, hr=.14*h, hy=.12, hp=.08, rhw=(mix(-.2, .02, h), mix(-.2, .16, h), g+.62), lhw=(-.27, -.22, g+mix(.4, .50, h)), smile=1, brow=.4, lid=.95*sm(3.3, 3.6, u)*(1-sm(4.7, 5, u)), t=t, **A)
    ibu.pose(.50, .16, g, yaw=-.38, side=-.10*h+sw, hr=-.14*h, hy=-.12, hp=.08, lhw=(mix(.2, .04, h), mix(-.2, .18, h), g+.55), rhw=(.26, -.22, g+mix(.4, .48, h)), smile=1, brow=.4, lid=.95*sm(2.6, 2.9, u)*(1-sm(4.7, 5, u)), t=t, **I)
    for i, o in enumerate(HT):
        a = u-1.2-i*.55; o.location = ((-.45, .4, -.1, .55, -.6)[i]+.08*sin(a*2+i), .1, g+1.3+max(0, a)*.32); o.scale = (.085*pop(0, a)*(1-sm(2.6, 3.4, a))+1e-4,)*3; o.rotation_euler = (0, 0, .5*sin(a*2))
    cam((mix(.25, 0, sm(0, 6, u)), mix(-2.9, -4.3, sm(0, 6, u)), g+mix(1.0, 1.25, sm(0, 6, u))), (0, .1, g+mix(.72, 1.12, sm(0, 6, u))), 38)
SC = [s1, s2, s3, s4, s5, s6, s6b, s7, s8]
def frame(f):
    t = f/FPS; i = max(k for k in range(len(SC)) if t >= CUT[k]-1e-6); SC[i](t); ibu.skirt.hide_render = i == 3
    night = i == 3; SKY.active_material = mat('1B2A5C', 1, emit=.6) if night else mat('8FD0FF', 1, emit=1.6)
    if i != 3: MOON.hide_render = True

if __name__ == '__main__':
    a = sys.argv[1:]; out = a[0]; f0, f1 = int(a[1]), int(a[2]); step = int(a[3]) if len(a) > 3 else 1
    r = S.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = 1280, 720; r.resolution_percentage = int(a[4]) if len(a) > 4 else 100
    cy = S.cycles; cy.samples = int(a[5]) if len(a) > 5 else 24; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .04; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'
    cy.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; cy.max_bounces = 3; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.sample_clamp_indirect = 3; cy.caustics_reflective = cy.caustics_refractive = False
    r.use_persistent_data = True; cy.use_light_tree = False
    for m in bpy.data.materials: m.cycles.emission_sampling = 'NONE'
    if len(a) > 6: r.threads_mode = 'FIXED'; r.threads = int(a[6])
    S.view_settings.view_transform = 'Khronos PBR Neutral'; S.view_settings.exposure = 0
    r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 96
    os.makedirs(out, exist_ok=True)
    for f in range(f0, f1, step):
        p = f'{out}/{f:04d}.jpg'
        if os.path.exists(p) and os.path.getsize(p) > 0: continue
        t0 = time.time(); frame(f); r.filepath = p; bpy.ops.render.render(write_still=True); print('MASA', f, round(time.time()-t0, 2), flush=True)
