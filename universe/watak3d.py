"""Watak 3D lut sinar berjubah wira untuk infografik. python watak3d.py NAMA.. (guna set Dunia Adam)"""
import sys, os
names = sys.argv[1:]; sys.argv = ['x']; sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D+'/../animasi')
import episod7 as X, adegan as A, bpy
from episod2 import *
def kanak(g, peta):
    A.GROUP = g; c = Char('adam'); warna(c, g, peta); return c
adamw = kanak('adamw', {}); ali = kanak('ali', {'FFB51F': mat('3D8BEA', .8, sheen=.3), '2E5FC2': mat('2B3350', .8), 'E8443A': mat('FFC02E', .5)})
abu = kanak('abu', {'FFB51F': mat('35B07A', .8, sheen=.3), '2E5FC2': mat('5A4636', .8), 'E8443A': mat('F4F1E8', .5)})
A.GROUP = 'ali'; R = ali.R; hp = mat('FF6A4D', .4)
torus(R*1.10, .018, mat('2B2B33', .4), ali.H, (0, .01, 0), (pi/2, 0, 0))
for q in (-1, 1): ball(.085, hp, ali.H, (q*R*1.10, .01, -.01), scale=(.5, 1, 1.1), seg=32)
A.GROUP = 'abu'; lathe([(R*1.02, .02), (R*1.02, .19), (R*.97, .225), (R*.88, .235), (0, .235)], mat('1E1E2A', .9, sheen=.5), abu.H, sy=1.05).location = (0, .01, R*.42)
def jubah(g, c, hexa):
    A.GROUP = g; m = bpy.data.meshes.new('j'); vs = []; fs = []; n, k = 18, 14
    for i in range(n):
        u = i/(n-1)
        for j in range(k):
            v = j/(k-1)*2-1; w = .13+.25*u**.8
            vs.append((v*w+.10*u*u, .13+.05*(1-v*v)+.20*u+.035*sin(v*7+u*5)*u, c.tor*.92-.62*u+.03*sin(u*6)))
    for i in range(n-1):
        for j in range(k-1): a = i*k+j; fs.append((a, a+1, a+k+1, a+k))
    m.from_pydata(vs, [], fs); m.materials.append(mat(hexa, .7, sheen=.4)); o = bpy.data.objects.new('j', m); bpy.context.scene.collection.objects.link(o); o.parent = c.T
    for p in m.polygons: p.use_smooth = True
    s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .012; A.GROUPS.setdefault(g, []).append(o)
    torus(.115, .022, mat(hexa, .7), c.T, (0, .01, c.tor*.95))
for g, c, h in (('adamw', adamw, 'E0355B'), ('ali', ali, 'FFB51F'), ('abu', abu, '7C5CBF')): jubah(g, c, h)
S = A.S; r = S.render; r.engine = 'CYCLES'; r.film_transparent = True; r.resolution_percentage = 100; c = S.cycles; c.samples = 24; c.use_denoising = True; c.max_bounces = 3; c.use_light_tree = False
S.view_settings.view_transform = 'Khronos PBR Neutral'; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'
for m in bpy.data.materials: m.cycles.emission_sampling = 'NONE'
def cahaya():
    world('FFFFFF', .55); setl(KEY, 230, 'FFF3E2', (-2.4, -3.4, 4)); setl(FILL, 90, 'DDE6FF', (3.4, -3.3, 2.6)); setl(RIM, 220, 'FFC9A0', (1.4, 2.2, 3.2)); setl(LAMP, 0); setl(SL, 0)
PINGGANG = dict(lh=(-.155, -.10, .47), rh=(.155, -.10, .47), lf=(-.11, 0, .055), rf=(.11, 0, .055))
for nm in names:
    X.E.frame(int((X.CUT[5]+3)*24)); cahaya(); r.resolution_x, r.resolution_y = 720, 960
    if nm == 'adam':
        show('adamw'); adamw.pose(0, 0, 0, side=.05, hp=-.06, smile=1, op=.7, brow=1, t=1, lh=(-.155, -.10, .47), rh=(.37, -.10, .98), lf=(-.11, 0, .055), rf=(.11, 0, .055)); cam((0, -3.0, .95), (0, 0, .62), 50)
    if nm == 'ali': show('ali'); ali.pose(0, 0, 0, hp=-.03, smile=1, op=0, brow=.7, t=1, **PINGGANG); cam((0, -3.0, .95), (0, 0, .62), 50)
    if nm == 'abu': show('abu'); abu.pose(0, 0, 0, hp=-.05, hy=-.1, smile=1, op=.35, brow=.9, t=1, **PINGGANG); cam((0, -3.0, .95), (0, 0, .62), 50)
    if nm == 'angkasa':
        show('angkasa'); [setattr(o, 'hide_render', True) for o in X.BT7+[X.LGT7, X.BMI, X.PL7]+list(X.BMI.children)]
        for o in A.GROUPS['angkasa']:
            if o.type == 'MESH' and o.parent is None and abs(o.location.y) > 2: o.hide_render = True
        X.angk.pose(0, 0, .2, side=.15, hp=-.12, hr=.06, lh=(-.34, -.10, .62), rh=(.24, -.14, 1.08), lf=(-.13, -.06, .10), rf=(.13, .08, .13), smile=1, op=.75, brow=1, t=1); cam((0, -3.0, 1.0), (0, 0, .80), 46)
    if nm == 'roket':
        show('roket7'); X.RK7P.location = (0, 0, 0); X.RK7P.rotation_euler = (0, .5, 0); X.RK7P.scale = (3,)*3; cam((0, -3, .5), (.22, 0, .42), 50)
    r.filepath = f'{D}/aset/{nm}.png'; bpy.ops.render.render(write_still=True)
