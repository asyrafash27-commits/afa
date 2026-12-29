"""Thumbnail TikTok 1080x1920. Guna: python3 scripts/thumbnail.py skrip/video01.json
Semua teks dalam y 240-1680 supaya selamat pada grid profil 3:4."""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
from buat_video import H, RED, ROOT, W, WHITE, YELLOW, cutout, fetch, font, poster, set_lang, without_subject

spec = json.loads(Path(sys.argv[1]).read_text())
set_lang(spec)
hook, th = spec["hook"], spec["thumbnail"]
code = hook["gambar"]
im = fetch([code])[code]
kad = th.get("kad_zum")
if kad:                                                              # kad sebahagian gambar sahaja
    im = poster(im, kad, th.get("kad_y", 1120), 880)
    th.update(tanpa_potongan=True, skala=1, kepala=[0.5, 0.5], kepala_y=H // 2)
plain = th.get("tanpa_potongan")                                     # gambar jelas, tanpa subjek di depan tulisan
alpha = Image.new("L", im.size) if plain else cutout(im, code).point(lambda v: max(0, min(255, round((v - 120) * 255 / 110))))
k, (fx, fy), (px, py) = th["skala"], th["kepala"], (540, th.get("kepala_y", 745))       # puncak kepala (0-1) diletak pada px,py
size = (round(im.width * k), round(im.height * k))
pos = (round(px - fx * size[0]), round(py - fy * size[1]))
big, mask = im.resize(size, Image.LANCZOS), alpha.resize(size, Image.LANCZOS)

card = Image.new("RGB", (W, H))
up = max(0, pos[1])                                                  # penuhi ruang atas dengan pantulan
card.paste(Image.fromarray(cv2.copyMakeBorder(np.asarray(without_subject(big, mask) if up and not plain else big), up, 0, 0, 0, cv2.BORDER_REFLECT)), (pos[0], pos[1] - up))
base = th.get("garis_bawah", 850)
if kad:
    card = card.convert("RGBA")
elif plain:
    ramp = np.clip((np.arange(H) - base * 0.95) / 300, 0, 1)[:, None, None] * 0.65 + 0.35
    card = Image.fromarray((np.asarray(card) * ramp).astype(np.uint8)).convert("RGBA")
else:
    card = ImageEnhance.Brightness(card.filter(ImageFilter.GaussianBlur(9))).enhance(0.55).convert("RGBA")
glow = Image.new("RGBA", (W, H))
ImageDraw.Draw(glow).ellipse((90, 420, 990, 1500), fill=(255, 214, 130, 0 if plain else 80))
card.alpha_composite(glow.filter(ImageFilter.GaussianBlur(140)))

d = ImageDraw.Draw(card)
f = font(400, 100, "league-gothic", hook["besar"])
f = font(400, int(100 * 1000 / f.getlength(hook["besar"])), "league-gothic", hook["besar"])
d.text((W / 2, base), hook["besar"], font=f, fill=YELLOW, anchor="ms", stroke_width=6, stroke_fill=(30, 10, 20))
top = base + f.getbbox(hook["besar"], anchor="ls")[1]
g = font(400, 165, "league-gothic", hook["atas"])
g = font(400, min(165, int(165 * 820 / g.getlength(hook["atas"]))), "league-gothic", hook["atas"])   # muat dalam skrin
tag = Image.new("RGBA", (round(g.getlength(hook["atas"])) + 90, 180), (*RED, 255))
ImageDraw.Draw(tag).text((tag.width / 2, 92), hook["atas"], font=g, fill=WHITE, anchor="mm")
tag = tag.rotate(3, expand=True, resample=Image.BICUBIC)
card.alpha_composite(tag, ((W - tag.width) // 2, max(245, round(top - tag.height + 6))))

fg = Image.new("RGBA", (W, H))
fg.paste(big, pos, mask)
shadow = Image.new("RGBA", (W, H))
shadow.paste((0, 0, 0, 170), (0, 0), fg.getchannel("A"))
card.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(22)))
card.alpha_composite(fg)

fade = Image.new("L", (1, H))
for y in range(H):
    fade.putpixel((0, y), round(235 * max(0, min(1, (y - (1330 if kad else 1180)) / (150 if kad else 330)))))
card.paste((16, 12, 17, 255), (0, 0), fade.resize((W, H)))
d = ImageDraw.Draw(card)
y = th.get("baris_y", 1355)
for n, line in enumerate(th["baris"]):
    f = font(800, 84, text=line)
    f = font(800, min(84, int(84 * 900 / f.getlength(line))), text=line)
    d.text((W / 2, y), line, font=f, fill=WHITE if n == 0 else YELLOW, anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
    y += 98
f = font(800, 56)
w = f.getlength(th["tarikh"]) + 90
d.rounded_rectangle((W / 2 - w / 2, y - 22, W / 2 + w / 2, y + 74), 48, fill=RED)
d.text((W / 2, y + 26), th["tarikh"], font=f, fill=WHITE, anchor="mm")
if th.get("label"):                                                # cth. "VLOG 2", atas tajuk
    f = font(800, 70, text=th["label"])
    w = f.getlength(th["label"]) + 90
    d.rounded_rectangle((W / 2 - w / 2, 256, W / 2 + w / 2, 362), 53, fill=WHITE, outline=(30, 10, 20), width=5)
    d.text((W / 2, 309), th["label"], font=f, fill=RED, anchor="mm")
out = ROOT / "output" / (Path(spec["output"]).stem + "-thumbnail.jpg")
card.convert("RGB").save(out, quality=95)
print(out)
