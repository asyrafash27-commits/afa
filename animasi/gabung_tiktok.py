"""Versi TikTok 9:16. python gabung_tiktok.py DIR_BINGKAI AUDIO OUT.mp4 [NOMBOR_BINGKAI_UJIAN OUT.png]"""
import sys, subprocess, os, textwrap
from sarikata import SK
from PIL import Image, ImageDraw, ImageFont, ImageFilter
fr, au, out = sys.argv[1:4]; W, H, F = 1080, 1920, 24
D = os.path.dirname(os.path.abspath(__file__)); fon = lambda s: ImageFont.truetype(D+'/fon.ttf', s)
VW, VH, VY = 1350, 760, 470          # video dibesarkan, tepi dipotong sedikit
CUT = [0, 6.2, 11.1, 17.0, 23.5, 29.7, 35.1, 38.0, 43.8, 50]
PAN = [.5, .5, .42, .5, .42, .5, .42, .42, .5]   # 0 = kiri, 1 = kanan
def seimbang(s, lebar):
    L = textwrap.wrap(s, lebar); n = len(L)
    for w in range(8, lebar):
        q = textwrap.wrap(s, w, break_long_words=False)
        if len(q) == n: return q
    return L
LATAR = Image.new('RGB', (1, 2)); LATAR.putpixel((0, 0), (96, 58, 170)); LATAR.putpixel((0, 1), (30, 16, 70)); LATAR = LATAR.resize((W, H), Image.BICUBIC)
def tulis(s, size, y, fill, stroke, sw, lebar):
    im = Image.new('RGBA', (W, H)); f = fon(size); L = seimbang(s, lebar); g = size*1.08
    for n, ln in enumerate(L):
        yy = y+n*g
        ImageDraw.Draw(im).text((W/2, yy), ln, font=f, anchor='mm', fill=fill, stroke_width=sw, stroke_fill=stroke)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.putalpha(im.getchannel('A').point(lambda v: v*6//10).filter(ImageFilter.GaussianBlur(9)))
    sh.alpha_composite(im); return sh
lap = [(a, b, tulis(s, 74, 1325, '#FFFFFF', '#2A1B3D', 8, 24), .12) for a, b, s in SK]
lap.append((0, 48.2, tulis('Dunia Adam', 136, 290, '#FFC02E', '#5A2A6B', 12, 30), .01))
lap.append((0, 48.2, tulis('Kisah seorang anak ADHD', 58, 405, '#FFFFFF', '#5A2A6B', 6, 40), .01))
lap.append((48.2, 60, tulis('Fahami. Sokong. Sayangi.', 118, 260, '#FFFFFF', '#5A2A6B', 12, 16), .3))
mask = Image.new('L', (W, VH), 255)
def bingkai(i):
    src = Image.open(f'{fr}/{i:04d}.jpg').convert('RGB'); t = i/F
    k = max(j for j in range(9) if t >= CUT[j]-1e-6)
    bg = LATAR.copy()
    v = src.resize((VW, VH), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2)); x = int((VW-W)*PAN[k])
    d = ImageDraw.Draw(bg); d.rectangle((0, VY-8, W, VY+VH+7), fill='#FFC02E'); bg.paste(v.crop((x, 0, x+W, VH)), (0, VY))
    for a, b, l, dd in lap:
        q = min(1, (t-a)/dd+1e-6 if a > 0 else 1, (b-t)/dd)
        if q > 0: bg.paste(l.convert('RGB'), (0, 0), l.getchannel('A').point(lambda z: int(z*q)))
    return bg
if __name__ == '__main__':
    if len(sys.argv) > 4:
        T = [int(x) for x in sys.argv[4].split(',')]; s = Image.new('RGB', (360*len(T), 640))
        for n, i in enumerate(T): s.paste(bingkai(i).resize((360, 640)), (360*n, 0))
        s.save(sys.argv[5]); sys.exit()
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(F), '-i', '-', '-i', au, '-vf', 'fps=30', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '48000', '-t', '50', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(1200): p.stdin.write(bingkai(i).tobytes())
    p.stdin.close(); sys.exit(p.wait())
