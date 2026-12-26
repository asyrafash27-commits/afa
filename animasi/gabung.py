"""Sari kata + tajuk + video + bunyi. python gabung.py DIR_BINGKAI AUDIO OUT.mp4 [DIR_VO]"""
import sys, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
fr, au, out = sys.argv[1:4]; W, H = 1920, 1080; F = 24
D = os.path.dirname(os.path.abspath(__file__)); fon = lambda s: ImageFont.truetype(D+'/fon.ttf', s)
SK = [(0.8, 3.6, 'Ini Adam. Umurnya tujuh tahun.'), (3.6, 6.05, 'Dunianya sentiasa bergerak laju.'), (6.8, 10.4, 'Buku ini belum habis, mainan itu sudah memanggil.'),
 (11.9, 13.6, 'Ibu dan ayah keliru.'), (13.65, 15.8, 'Kenapa Adam tidak mahu dengar?'), (17.9, 19.15, 'Lalu mereka belajar.'), (19.15, 21.8, 'Adam bukan nakal, dan bukan malas.'),
 (24.1, 26.95, 'Otaknya bekerja dengan cara yang berbeza.'), (26.95, 29, 'Itulah ADHD.'), (30, 31.55, 'Mereka mula mencuba.'), (31.6, 33.65, 'Satu arahan pada satu masa.'), (33.7, 35.1, 'Jadual bergambar.'), (35.1, 37.1, 'Dan masa rehat untuk bergerak.'),
 (38.4, 40.8, 'Sedikit demi sedikit, Adam berjaya.'), (40.9, 43.2, 'Dan setiap usahanya dipuji.'), (44.5, 46.1, 'Adam tidak perlu diubah.'), (46.1, 47.8, 'Adam perlu difahami.')]
def tulis(s, size, y, fill, stroke, sw):
    im = Image.new('RGBA', (W, H)); f = fon(size); sh = Image.new('RGBA', (W, H))
    ImageDraw.Draw(sh).text((W/2, y+5), s, font=f, anchor='mm', fill=(0, 0, 0, 150), stroke_width=sw, stroke_fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)))
    ImageDraw.Draw(im).text((W/2, y), s, font=f, anchor='mm', fill=fill, stroke_width=sw, stroke_fill=stroke); return im
lap = [(a, b, tulis(s, 60, 985, '#FFFFFF', '#2A1B3D', 7), .12) for a, b, s in SK]
lap.append((.25, 2.6, tulis('Dunia Adam', 170, 175, '#FFC02E', '#5A2A6B', 14), .35))
e = tulis('Fahami. Sokong. Sayangi.', 118, 175, '#FFFFFF', '#5A2A6B', 12); lap.append((47.9, 60, e, .35))
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(F), '-i', '-', '-i', au, '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', '-t', '50', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
for i in range(1200):
    im = Image.open(f'{fr}/{i:04d}.jpg').convert('RGB').resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2)); t = i/F
    for a, b, l, d in lap:
        k = min(1, (t-a)/d, (b-t)/d)
        if k > 0: im.paste(l.convert('RGB'), (0, 0), l.getchannel('A').point(lambda v: int(v*k)))
    k = min(1, (i+1)/8, (1200-i)/10)
    if k < 1: im = Image.blend(Image.new('RGB', (W, H)), im, k)
    p.stdin.write(im.tobytes())
p.stdin.close(); sys.exit(p.wait())
