"""python gabung_ep.py EPISOD DIR_BINGKAI AUDIO OUT.mp4 [NOMBOR,.. UJIAN.png]"""
import sys, subprocess, importlib
T = importlib.import_module(f'ep{sys.argv.pop(1)}_teks'); SK = T.SK
from PIL import Image, ImageFilter
argv = sys.argv; fr, au, out = argv[1:4]
import os
D = os.path.dirname(os.path.abspath(__file__)); q = open(D+'/gabung_tiktok.py').read(); G = type(sys)('g'); G.__file__ = D+'/gabung_tiktok.py'
exec(q[:q.index('lap = ')], G.__dict__)   # guna semula tulis() sahaja
W, H, F = 1080, 1920, 24
lap = [(a, b, G.tulis(s, 78, 1370, '#FFFFFF', '#2A1B3D', 9, 23), .12) for a, b, s in SK]
for a, b, s, z, y, c, c2, sw, w in T.TAJUK: lap.append((a, b, G.tulis(s, z, y, c, c2, sw, w), .25))
def bingkai(i):
    im = Image.open(f'{fr}/{i:04d}.jpg').convert('RGB').resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2)); t = i/F
    for a, b, l, d in lap:
        q = min(1, (t-a)/d if a > 0 else 1, (b-t)/d)
        if q > 0: im.paste(l.convert('RGB'), (0, 0), l.getchannel('A').point(lambda z: int(z*q)))
    k = min(1, (1200-i)/10)
    return im if k >= 1 else Image.blend(Image.new('RGB', (W, H)), im, k)
if __name__ == '__main__':
    if len(argv) > 4:
        T = [int(x) for x in argv[4].split(',')]; s = Image.new('RGB', (300*len(T), 533))
        for n, i in enumerate(T): s.paste(bingkai(i).resize((300, 533)), (300*n, 0))
        s.save(argv[5]); sys.exit()
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(F), '-i', '-', '-i', au, '-vf', 'fps=30', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '48000', '-t', '50', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(1200): p.stdin.write(bingkai(i).tobytes())
    p.stdin.close(); sys.exit(p.wait())
