"""python ep2_gabung.py DIR_BINGKAI AUDIO OUT.mp4 [NOMBOR,.. UJIAN.png]"""
import sys, subprocess
from ep2_teks import SK
from PIL import Image, ImageFilter
argv = sys.argv; fr, au, out = argv[1:4]
import os
D = os.path.dirname(os.path.abspath(__file__)); q = open(D+'/gabung_tiktok.py').read(); G = type(sys)('g'); G.__file__ = D+'/gabung_tiktok.py'
exec(q[:q.index('lap = ')], G.__dict__)   # guna semula tulis() sahaja
W, H, F = 1080, 1920, 24
lap = [(a, b, G.tulis(s, 78, 1370, '#FFFFFF', '#2A1B3D', 9, 23), .12) for a, b, s in SK]
lap += [(0, 3.2, G.tulis('Bila Adam Mengamuk', 150, 230, '#FFC02E', '#5A2A6B', 14, 12), .25), (0, 3.2, G.tulis('DUNIA ADAM  •  EPISOD 2', 50, 545, '#FFFFFF', '#5A2A6B', 7, 40), .25),
 (29.1, 34.4, G.tulis('Bagaimana ADHD dikenal pasti?', 96, 230, '#FFFFFF', '#1F7F86', 12, 17), .3), (34.4, 40.5, G.tulis('Bagaimana ADHD dikenal pasti?', 60, 190, '#FFFFFF', '#1F7F86', 9, 40), .3),
 (47.3, 60, G.tulis('Episod 3: Adam di Sekolah', 110, 230, '#FFC02E', '#5A2A6B', 13, 16), .35), (47.3, 60, G.tulis('Video ini bukan pengganti diagnosis doktor.', 44, 1610, '#FFFFFF', '#2A1B3D', 6, 60), .35)]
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
