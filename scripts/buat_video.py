"""Hasilkan video TikTok daripada skrip JSON.  Guna: python3 scripts/buat_video.py skrip/video01.json
Perlu: ffmpeg, pip install edge-tts pillow numpy opencv-python-headless fonttools brotli"""
import asyncio, difflib, html, json, os, re, subprocess, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import cv2, edge_tts, numpy as np
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache"
# ID folder Drive tidak disimpan dalam repo (repo awam): letak pautan folder dalam fail .drive-folder
_link = ROOT / ".drive-folder"
if not _link.exists():
    sys.exit("Letak pautan folder Drive dalam fail .drive-folder dahulu")
FOLDER = _link.read_text().strip().split("?")[0].rstrip("/").split("/")[-1]
W, H, FPS = 1080, 1920, 30
VOICE = "ms-MY-OsmanNeural"
LEAD, TAIL, END_HOLD, FADE = 0.6, 0.9, 2.0, 0.6   # saat
PHOTO_CY, TITLE_CY, SUB_CY = 915, 345, 1425        # zon selamat TikTok
TEXT_W = 860
YELLOW, WHITE, RED = (255, 214, 10), (255, 255, 255), (224, 48, 92)
SFX = ROOT / ".claude/skills/abah/assets/sfx"
ONSET = json.loads((ROOT / ".claude/skills/abah/scripts/sfx_onset.json").read_text())
SEP, CJK = " ", False                              # pemisah perkataan pada skrin; Cina tidak guna ruang


def set_lang(spec):
    """"bahasa": "zh" -> fon dan susunan Cina. Dalam JSON, perkataan Cina dipisah ruang untuk sorotan sahaja."""
    global SEP, CJK, VOICE
    CJK = spec.get("bahasa") == "zh"
    SEP = "" if CJK else " "
    VOICE = spec.get("suara_tts", VOICE)


def tokens(text):
    """Pecah ikut ruang; "~" ialah ruang yang kekal dalam satu perkataan (cth. Brunei~Darussalam)."""
    return [w.replace("~", " ") for w in text.split()]


clamp = lambda x: max(0.0, min(1.0, x))
ease = lambda x: 1 - (1 - clamp(x)) ** 3                       # laju kemudian perlahan
back = lambda x: 1 + 2.7 * (clamp(x) - 1) ** 3 + 1.7 * (clamp(x) - 1) ** 2   # terlajak sedikit


# ---------- gambar ----------
def full_name(code):
    m = re.fullmatch(r"(?:(\d{4})-)?WA(\d{4})", code)
    if m:
        return f"IMG-2026{m[1] or '1028'}-WA{m[2]}.jpg"
    m = re.fullmatch(r"(\d{4})-(\d{6})", code)
    if m:
        return f"IMG_2026{m[1]}_{m[2]}.jpg"
    sys.exit(f"Kod gambar tidak difahami: {code}")


def fetch(codes):
    CACHE.mkdir(exist_ok=True)
    page = urllib.request.urlopen(f"https://drive.google.com/embeddedfolderview?id={FOLDER}").read().decode()
    ids = {html.unescape(n): i for i, n in re.findall(
        r'id="entry-([^"]+)".*?flip-entry-title">([^<]*)<', page, re.S)}
    missing = [full_name(c) for c in codes if full_name(c) not in ids]
    if missing:
        sys.exit("GAMBAR TIDAK DIJUMPAI: " + ", ".join(missing))
    out = {}
    for c in codes:
        p = CACHE / full_name(c)
        if not p.exists():
            urllib.request.urlretrieve(
                f"https://drive.usercontent.google.com/download?id={ids[full_name(c)]}&export=download&confirm=t", p)
        out[c] = ImageOps.exif_transpose(Image.open(p)).convert("RGB")
    return out


class Photo:
    """Melintang: gambar penuh (tanpa potong) atas latar kabur. Menegak: penuhi skrin."""
    def __init__(self, im, focus_x, card=False, cover=False):
        self.wide = not cover and (card or im.width / im.height > 0.8)    # card: gambar menegak pun dibingkai penuh
        self.focus_x = focus_x
        if self.wide:
            bg = ImageOps.fit(im, (W // 4, H // 4)).filter(ImageFilter.GaussianBlur(14))
            self.bg = (np.asarray(bg.resize((W, H), Image.BICUBIC)) * 0.5).astype(np.uint8)
            k = min(1060 / im.width, 880 / im.height)
            im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
            im = ImageOps.expand(im, 5, WHITE)
        else:
            k = max(W / im.width, H / im.height)
            im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        self.im = np.asarray(im)
        self.mask = np.full(self.im.shape[:2], 255, np.uint8)

    def frame(self, p, e=9.0, side=1):
        """p: kemajuan zum 0-1; e: saat sejak gambar masuk (animasi masuk); side: arah masuk."""
        h, w = self.im.shape[:2]
        if self.wide:
            k = ease(e / 0.5)
            s = (0.90 + 0.10 * p) * (0.86 + 0.14 * back(e / 0.5))
            ang = np.radians(5 * side * (1 - k))
            cx, cy = W / 2 + side * 420 * (1 - k), PHOTO_CY
            c, n = s * np.cos(ang), s * np.sin(ang)
            M = np.float32([[c, -n, cx - c * w / 2 + n * h / 2], [n, c, cy - n * w / 2 - c * h / 2]])
        else:
            s = 1 + 0.08 * p + 0.10 * (1 - ease(e / 0.5))
            tx = min(0, max(W - s * w, W / 2 - s * w * self.focus_x))
            M = np.float32([[s, 0, tx], [0, s, -(s - 1) * h * 0.38]])      # zoom berpusat dekat muka
        if not self.wide:
            return cv2.warpAffine(self.im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        z = 1.08 + 0.10 * p                                                # latar kabur bergerak perlahan
        B = np.float32([[z, 0, -(z - 1) * W * (0.5 + 0.4 * side * (p - 0.5))], [0, z, -(z - 1) * H / 2]])
        out = cv2.warpAffine(self.bg, B, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        fg = cv2.warpAffine(self.im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        a = cv2.warpAffine(self.mask, M, (W, H), flags=cv2.INTER_LINEAR)[..., None].astype(np.uint16)
        return ((fg * a + out * (255 - a)) // 255).astype(np.uint8)


def cutout(im, code):
    """Alpha subjek (model ISNet) untuk meletak tulisan di belakang kepala."""
    png = CACHE / f"{code}-alpha.png"
    if not png.exists():
        import onnxruntime
        model = CACHE / "isnet.onnx"
        if not model.exists():
            urllib.request.urlretrieve(
                "https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-general-use.onnx", model)
        net = onnxruntime.InferenceSession(str(model), providers=["CPUExecutionProvider"])
        x = np.asarray(im.resize((1024, 1024), Image.LANCZOS), np.float32) / 255 - 0.5
        y = net.run(None, {net.get_inputs()[0].name: x.transpose(2, 0, 1)[None]})[0][0, 0]
        y = (y - y.min()) / (y.max() - y.min())
        Image.fromarray((y * 255).astype(np.uint8)).resize(im.size, Image.LANCZOS).save(png)
    return Image.open(png)


def without_subject(im, alpha):
    """Latar tanpa orang (kasar, untuk dikaburkan), supaya pantulan tidak menunjukkan orang terbalik."""
    small = (im.width // 12, im.height // 12)
    mask = np.asarray(alpha.resize(small, Image.BILINEAR)) > 12
    mask = cv2.dilate(mask.astype(np.uint8), np.ones((15, 15), np.uint8))
    out = cv2.inpaint(np.asarray(im.resize(small, Image.LANCZOS)).copy(), mask, 7, cv2.INPAINT_TELEA)
    return Image.fromarray(cv2.GaussianBlur(out, (0, 0), 2)).resize(im.size, Image.BICUBIC)


def poster(im, box, cy, width):
    """Kad sebahagian gambar (box: x0, y0, x1, y1 pecahan 0-1) atas latar kabur gelap, 1080x1920."""
    im = im.crop([round(v * d) for v, d in zip(box, im.size * 2)])
    out = ImageOps.fit(im, (W, H)).filter(ImageFilter.GaussianBlur(45)).point(lambda v: v * 0.45).convert("RGBA")
    c = ImageOps.expand(im.resize((width, round(width * im.height / im.width)), Image.LANCZOS), 8, WHITE).convert("RGBA")
    c = c.rotate(-2.5, expand=True, resample=Image.BICUBIC)
    at = ((W - c.width) // 2, cy - c.height // 2)
    shade = Image.new("RGBA", (W, H))
    shade.paste((0, 0, 0, 190), (at[0], at[1] + 14), c.getchannel("A"))
    out.alpha_composite(shade.filter(ImageFilter.GaussianBlur(24)))
    out.alpha_composite(c, at)
    return out.convert("RGB")


class Hook:
    """Tulisan gergasi di belakang kepala; sudah kelihatan pada bingkai pertama."""
    def __init__(self, photo, alpha, small, big, base=800, down=0):
        self.ph, self.down = photo, down             # down: turunkan gambar jika kepala terlalu dekat tepi atas
        h, w = photo.im.shape[:2]
        a = np.asarray(alpha.resize((w, h), Image.LANCZOS)) if alpha else np.zeros((h, w), np.uint8)
        a = np.clip((a.astype(np.float32) - 120) / 110, 0, 1) * 255   # buang pinggir kabur
        self.a, self.punch = a.astype(np.uint8), 1e9
        src = photo.im if not down else np.asarray(without_subject(Image.fromarray(photo.im), alpha.resize((w, h))))
        far = cv2.GaussianBlur(src, (0, 0), 7).astype(np.float32)
        self.far = (far * np.array([0.52, 0.56, 0.66])).astype(np.uint8)     # latar gelap dan kabur
        if alpha is None and photo.im.shape[1] != W:                              # tiada potongan: gambar jelas, bahagian atas gelap
            dark = np.clip((np.arange(h) - base * 0.95) / (h * 0.16), 0, 1)[:, None, None] * 0.65 + 0.35
            self.far = (photo.im * dark).astype(np.uint8)
        elif alpha is None:
            self.far = photo.im
        f = font(400, 100, "league-gothic", big)
        f = font(400, int(100 * 1010 / f.getlength(big)), "league-gothic", big)
        txt = Image.new("RGBA", (W, H))
        d = ImageDraw.Draw(txt)
        d.text((W / 2, base), big, font=f, fill=(*YELLOW, 255), anchor="ms", stroke_width=4, stroke_fill=(30, 10, 20))
        top = base - f.getbbox(big, anchor="ls")[1] * -1
        g = font(400, 150, "league-gothic", small)
        g = font(400, min(150, int(150 * 820 / g.getlength(small))), "league-gothic", small)   # muat dalam skrin
        tag = Image.new("RGBA", (round(g.getlength(small)) + 90, 180))
        ImageDraw.Draw(tag).rectangle((0, 0, *tag.size), fill=(*RED, 255))
        ImageDraw.Draw(tag).text((tag.width / 2, 92), small, font=g, fill=WHITE, anchor="mm")
        tag = tag.rotate(3, expand=True, resample=Image.BICUBIC)
        txt.alpha_composite(tag, ((W - tag.width) // 2, max(130, round(top - tag.height - 12))))
        t = np.asarray(txt)
        self.txt = cv2.merge([t[..., :3] * (t[..., 3:] > 0), t[..., 3]])

    def frame(self, p, e, side=1):
        h, w = self.ph.im.shape[:2]
        s = 1.0 + 0.07 * p + 0.05 * (1 - ease(e / 0.35)) + 0.10 * ease((e - self.punch) / 0.3)
        tx = min(0, max(W - s * w, W / 2 - s * w * self.ph.focus_x))
        M = np.float32([[s, 0, tx], [0, s, self.down - (s - 1) * h * 0.38]])
        go = lambda im, m: cv2.warpAffine(im, m, (W, H), flags=cv2.INTER_LINEAR)
        k = 1 - 0.10 * (1 - back(e / 0.35)) + 0.015 * p
        T = go(self.txt, np.float32([[k, 0, W / 2 * (1 - k)], [0, k, 620 * (1 - k)]]))
        out = cv2.warpAffine(self.far, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
        ta = T[..., 3:].astype(np.float32) / 255
        out += (T[..., :3] - out) * ta
        out += (go(self.ph.im, M) - out) * (go(self.a, M)[..., None].astype(np.float32) / 255)
        return out.clip(0, 255).astype(np.uint8)


# ---------- teks ----------
def font(weight, size, family="poppins", text=None):
    """text: jika diberi dan semuanya rumi, guna fon asal walaupun dalam mod Cina."""
    if CJK and (text is None or re.search(r"[\u3000-\u9fff\uff00-\uffef]", text)):
        noto = CACHE / "notosc.ttf"
        if not noto.exists():
            urllib.request.urlretrieve(
                "https://raw.githubusercontent.com/google/fonts/main/ofl/notosanssc/NotoSansSC%5Bwght%5D.ttf", noto)
        f = ImageFont.truetype(str(noto), size)
        f.set_variation_by_axes([900 if family != "poppins" else 800])
        return f
    ttf = CACHE / f"{family}-{weight}.ttf"
    if not ttf.exists():
        f = TTFont(ROOT / f"ppd-video/assets/fonts/{family}-latin-{weight}-normal.woff2")
        f.flavor = None
        f.save(ttf)
    return ImageFont.truetype(str(ttf), size)


def layer(lines, fnt, cy, colours, stroke):
    """lines: senarai baris; setiap baris senarai perkataan. Pulangkan (y0, rgb, alpha)."""
    lh = round(fnt.size * 1.22)
    y0 = round(cy - lh * len(lines) / 2) - 30
    size = (W, lh * len(lines) + 60)
    txt, sh = Image.new("RGBA", size), Image.new("RGBA", size)
    d, ds, n, sp = ImageDraw.Draw(txt), ImageDraw.Draw(sh), 0, (fnt.getlength(SEP) if SEP else 0)
    for r, words in enumerate(lines):
        x = (W - fnt.getlength(SEP.join(words))) / 2
        y = 30 + lh * r + lh / 2
        for w in words:
            ds.text((x, y + 6), w, font=fnt, fill=(0, 0, 0, 200), anchor="lm", stroke_width=stroke + 3, stroke_fill=(0, 0, 0, 200))
            d.text((x, y), w, font=fnt, fill=colours[n], anchor="lm", stroke_width=stroke, stroke_fill=(0, 0, 0))
            x += fnt.getlength(w) + sp
            n += 1
    out = np.asarray(Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)), txt)).astype(np.float32)
    return y0, out[..., :3], out[..., 3:] / 255


def paste(frame, lay, opacity, scale=1.0):
    if opacity <= 0:
        return
    y, rgb, a = lay
    if abs(scale - 1) > 0.004:
        h = rgb.shape[0]
        M = np.float32([[scale, 0, W / 2 * (1 - scale)], [0, scale, h / 2 * (1 - scale)]])
        rgb = cv2.warpAffine(rgb, M, (W, h))
        a = cv2.warpAffine(a, M, (W, h))[..., None]
    a = a * min(1, opacity)
    part = frame[y:y + rgb.shape[0]]
    part[:] = (rgb * a + part * (1 - a)).astype(np.uint8)


def wrap(words, fnt):
    """Bahagi kepada bilangan baris paling sedikit, dengan lebar seimbang."""
    if fnt.getlength(SEP.join(words)) <= TEXT_W:
        return [words]
    cuts = [(max(fnt.getlength(SEP.join(words[:i])), fnt.getlength(SEP.join(words[i:]))), i) for i in range(1, len(words))]
    i = min(cuts)[1]
    return [words[:i], words[i:]]


def title(text):
    # utamakan satu baris; jika terlalu kecil baru dua baris
    for size, one in [(s, True) for s in range(104, 62 if SEP else 82, -2)] + [(s, len(tokens(text)) == 1) for s in range(104, 48, -2)]:
        f = font(800, size, text=text)
        lines = [tokens(text)] if one else wrap(tokens(text), f)
        if max(f.getlength(SEP.join(l)) for l in lines) <= TEXT_W:
            break
    lines = [l[1:] if l[0] == "·" else l for l in lines]          # jangan mulakan baris dengan titik
    if sum(w == "·" for l in lines for w in l) == 1 and len(lines) == 2:
        lines = [[w for w in l if w != "·"] if l[-1] == "·" else l for l in lines]   # dua perkara, dua baris: titik tidak perlu
    n, flat = sum(map(len, lines)), [w for l in lines for w in l]
    gold = [i >= n - len(lines[-1]) if len(lines) > 1 else any(c.isdigit() for c in w) for i, w in enumerate(flat)]
    bar_y = round(TITLE_CY + size * 1.22 * len(lines) / 2 + 12)
    bar_w = max(f.getlength(SEP.join(l)) for l in lines) * 0.5
    return layer(lines, f, TITLE_CY, [YELLOW if g else WHITE for g in gold], 5), bar_y, bar_w


def pill(text, cy):
    """Butang ajakan (CTA) merah."""
    f = font(800, 64)
    w = f.getlength(text) + 110
    im = Image.new("RGBA", (W, 190))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((W / 2 - w / 2, 35, W / 2 + w / 2, 155), 60, fill=(*RED, 255), outline=WHITE, width=5)
    d.text((W / 2, 95), text, font=f, fill=WHITE, anchor="mm")
    x = np.asarray(im).astype(np.float32)
    return cy - 95, x[..., :3], x[..., 3:] / 255


class Dust:
    """Titik cahaya keemasan yang terapung perlahan."""
    def __init__(self, n=22):
        g = np.random.default_rng(3)
        self.d = [(g.uniform(0, W), g.uniform(0, H), g.uniform(18, 55), g.uniform(-14, 14), g.uniform(0, 6.3), int(g.uniform(7, 20))) for _ in range(n)]
        self.im = {}
        for *_, r in self.d:
            y, x = np.mgrid[-r:r + 1, -r:r + 1]
            self.im[r] = (np.clip(1 - np.hypot(x, y) / r, 0, 1) ** 1.6)[..., None] * np.array([255, 214, 130]) * 0.42

    def draw(self, frame, now):
        for x, y, vy, vx, ph, r in self.d:
            cx = int((x + vx * now) % (W - 2 * r - 2)) + r
            cy = int((y - vy * now) % (H - 2 * r - 2)) + r
            part = frame[cy - r:cy + r + 1, cx - r:cx + r + 1]
            part[:] = np.minimum(255, part + self.im[r] * (0.6 + 0.4 * np.sin(now * 2 + ph))).astype(np.uint8)


# ---------- suara ----------
async def tts(text, rate, path, say={}):
    """say: sebutan khas, cth. {"SHBIE": "S.H.B.I.E"}; huruf mesti sama, sarikata tidak berubah."""
    spoken = SEP.join(tokens(text))
    for a, b in say.items():
        spoken = spoken.replace(a, b)
    audio, marks = b"", []
    async for x in edge_tts.Communicate(spoken, VOICE, rate=rate, boundary="WordBoundary",
                                        proxy=os.environ.get("HTTPS_PROXY")).stream():
        if x["type"] == "audio":
            audio += x["data"]
        else:
            marks.append((x["offset"] / 1e7, (x["offset"] + x["duration"]) / 1e7, x["text"]))
    path.write_bytes(audio)
    if CJK or say:                                     # padan ikut aksara
        clean = lambda q: re.sub(r"\W", "", q)
        chars = [(a + (b - a) * i / len(clean(m)), a + (b - a) * (i + 1) / len(clean(m)), c)
                 for a, b, m in marks for i, c in enumerate(clean(m))]
        script, out, i = tokens(text), [], 0
        assert "".join(c[2] for c in chars) == clean(text), (marks, text)
        for w in script:
            k = len(clean(w))
            out.append((chars[i][0], chars[i + k - 1][1], w))
            i += k
        return out
    # satu tanda boleh meliputi beberapa perkataan ("31 Oktober 2026"): bahagi ikut panjang sebutan
    times = []
    for a, b, t in marks:
        ws = t.split()
        wt = [{1: 1, 2: 3, 4: 6}.get(len(w), 3) if w.isdigit() else 3 for w in ws]
        for i in range(len(ws)):
            times.append((a + (b - a) * sum(wt[:i]) / sum(wt), a + (b - a) * sum(wt[:i + 1]) / sum(wt), ws[i]))
    script = text.split()
    norm = lambda s: re.sub(r"\W", "", s).lower()
    assert [norm(w) for w in script] == [norm(t[2]) for t in times], (script, times)
    return [(a, b, w) for (a, b, _), w in zip(times, script)]


def align(wav, script):
    """Masa setiap perkataan skrip dalam rakaman (whisper + padanan dengan skrip)."""
    os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
    from faster_whisper import WhisperModel
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(wav), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    segs, _ = WhisperModel("small", compute_type="int8").transcribe(
        a, language="ms", word_timestamps=True, condition_on_previous_text=False, initial_prompt=" ".join(script))
    heard = [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]
    print("Didengar:", " ".join(h[2] for h in heard))
    norm = lambda x: re.sub(r"\W", "", x).lower()
    times = [None] * len(script)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(
            None, [norm(w) for w in script], [norm(h[2]) for h in heard], autojunk=False).get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                times[i1 + k] = heard[j1 + k][:2]
        elif i2 > i1:                                  # tidak sepadan: bahagi masa ikut panjang perkataan
            print("  SEMAK:", script[i1:i2], "<- didengar", [h[2] for h in heard[j1:j2]])
            t0 = heard[j1][0] if j2 > j1 else heard[max(0, j1 - 1)][1]
            t1 = heard[j2 - 1][1] if j2 > j1 else heard[min(j1, len(heard) - 1)][0]
            c = np.cumsum([0] + [len(w) for w in script[i1:i2]]) / sum(len(w) for w in script[i1:i2])
            for k in range(i2 - i1):
                times[i1 + k] = (t0 + (t1 - t0) * c[k], t0 + (t1 - t0) * c[k + 1])
    # sempadan ayat = senyap paling panjang berhampiran masa whisper
    n = 320
    e = 20 * np.log10(np.sqrt((a[:len(a) // n * n].reshape(-1, n) ** 2).mean(1)) + 1e-9)
    loud = e > np.percentile(e, 95) - 32
    edge = np.flatnonzero(loud) * 0.02
    out, i = [], 0
    ends = [k for k, w in enumerate(script) if w[-1] in ".!?"]
    bounds = [(0, edge[0])]
    for k in ends[:-1]:
        lo, hi = max(0, times[k][1] - 0.35), times[k + 1][0] + 1.0
        best = run = (lo, lo)
        for f in range(int(lo / 0.02), min(len(loud), int(hi / 0.02))):
            run = (run[0], (f + 1) * 0.02) if not loud[f] else ((f + 1) * 0.02,) * 2
            best = max(best, run, key=lambda q: q[1] - q[0])
        bounds.append(best)
    bounds.append((edge[-1] + 0.02, len(a) / 16000))
    for q, k in enumerate(ends):
        start, stop = bounds[q][1], bounds[q + 1][0]
        ws = [(max(start, min(times[x][0], stop)), max(start, min(times[x][1], stop)), script[x]) for x in range(i, k + 1)]
        ws[0], ws[-1] = (start, *ws[0][1:]), (ws[-1][0], stop, ws[-1][2])
        out.append((max(bounds[q][0], start - 0.1), min(bounds[q + 1][1], stop + 0.2), ws))
        i = k + 1
    return out                                         # [(mula klip, tamat klip, perkataan)] setiap ayat


def subtitles(words, t0, t_end):
    """Kumpulan 2-5 perkataan, putus pada tanda baca; perkataan semasa berwarna kuning."""
    f, groups, cur = font(800, 74 if SEP else 82), [], []
    units = lambda q: sum(0.55 if c < "\u0100" else 1 for c in q)
    latin = [CJK and not re.search(r"[\u3000-\u9fff\uff00-\uffef]", w[2]) for w in words]
    alone, i = set(), 0                                # nama rumi yang panjang dapat kumpulan sendiri
    while i < len(words):
        j = i
        while j < len(words) and latin[j]:
            j += 1
        if units("".join(w[2] for w in words[i:j])) > 10:
            alone |= set(range(i, j))
        i = max(j, i + 1)
    for i, w in enumerate(words):
        cur.append(w)
        if i in alone or i + 1 in alone:
            if not (i in alone and i + 1 in alone):
                groups.append(cur)
                cur = []
            continue
        nxt = SEP.join(x[2] for x in cur + words[i + 1:i + 2])
        if w[2][-1] in ".,!?。，！？" or (len(nxt) > 26 if SEP else units(nxt) > 10) or i == len(words) - 1:
            groups.append(cur)
            cur = []
    out = []
    for g, group in enumerate(groups):
        end = groups[g + 1][0][0] if g + 1 < len(groups) else group[-1][1] + 0.5
        end = min(end, group[-1][1] + 0.5)
        for size in range(82 if CJK else 74, 50, -2):
            f = font(800, size)
            lines = wrap([w[2] for w in group], f)
            if max(f.getlength(SEP.join(l).strip()) for l in lines) <= TEXT_W:
                break
        for i, w in enumerate(group):
            lay = layer(lines, f, SUB_CY, [YELLOW if j == i else WHITE for j in range(len(group))], 6)
            out.append((t0 + w[0], t0 + (group[i + 1][0] if i + 1 < len(group) else end), lay, t0 + group[0][0]))
    return out


# ---------- bina ----------
def main():
    spec = json.loads(Path(sys.argv[1]).read_text())
    set_lang(spec)
    stem, rate = Path(spec["output"]).stem, spec.get("kelajuan", "+0%")
    hook = spec.get("hook")
    photos = fetch(list(dict.fromkeys([c for b in spec["babak"] for c in b["gambar"]] + ([hook["gambar"]] if hook else []))))
    focus = lambda c: spec.get("fokus_x", {}).get(c, 0.5)
    sfx, count, cta, flash = [], None, None, []
    gap, lead = spec.get("jeda", {}), LEAD
    tail, hold = gap.get("babak", TAIL), gap.get("akhir", END_HOLD)
    if "rakaman" in spec:
        wav = CACHE / spec["rakaman"]
        sents = align(wav, " ".join(b["suara"] for b in spec["babak"]).split())
    t, shots, titles, subs, clips = 0.0, [], [], [], []
    for n, b in enumerate(spec["babak"]):
        if "rakaman" in spec:
            words, pos = [], 0.0
            while len(words) < len(b["suara"].split()):
                a, z, ws = sents.pop(0)
                clips.append((wav, t + lead + pos, a, z - a))
                words += [(x - a + pos, y - a + pos, w) for x, y, w in ws]
                pos += z - a + gap.get("ayat", 0.4)
        else:
            mp3 = CACHE / f"{stem}-{n + 1}.mp3"
            words = asyncio.run(tts(b["suara"], rate, mp3, spec.get("sebutan", {})))
            shift, begin, moved = 0.0, 0.0, []         # tambah jeda antara ayat jika "jeda.ayat" diberi
            for i, (x, y, w) in enumerate(words):
                moved.append((x + shift, y + shift, w))
                end = i == len(words) - 1
                if end or w[-1] in ".!?。！？":
                    stop = y + 0.3 if end else (y + words[i + 1][0]) / 2
                    clips.append((mp3, t + lead + begin + shift, begin, stop - begin))
                    begin, shift = stop, shift + gap.get("ayat", 0)
            words = moved
        last = n == len(spec["babak"]) - 1
        dur = lead + words[-1][1] + (hold if last else tail)
        # tukar gambar pada permulaan ayat (atau perkataan) yang paling hampir dengan bahagian sama rata
        k, cuts = len(b["gambar"]), [t]
        starts = [words[i][0] for i in range(1, len(words)) if words[i - 1][2][-1] in ".!?。！？"]
        for j in range(1, k):
            pool = starts if len(starts) >= k - 1 else [w[0] for w in words[1:]]
            cuts.append(t + lead - 0.2 + min(pool, key=lambda s: abs(s - dur * j / k)))
        t_title = t
        if n == 0 and hook:                            # hook, kemudian imbasan pantas, kemudian gambar babak 1
            wi = hook["sehingga_perkataan"]
            end = t + lead + words[wi][0] - 0.15
            code, quick = hook["gambar"], hook.get("imbasan", [])
            q0 = end - 0.22 * len(quick)
            pic = photos[code]
            if hook.get("kad_zum"):                    # hook dengan kad sebahagian gambar sahaja
                pic, hook["tanpa_potongan"] = poster(pic, hook["kad_zum"], 1000, 900), True
            shots.append((0, q0, Hook(Photo(pic, focus(code), cover=True), None if hook.get("tanpa_potongan") else cutout(photos[code], code), hook["atas"], hook["besar"], hook.get("garis_bawah", 800), hook.get("turun", 0))))
            shots[0][2].punch = lead + words[1][0]
            sfx += [("whoosh-short", lead + words[1][0], 0.3), ("impact-bass-1", 0.06, 0.55)] + ([("whoosh", q0, 0.35)] if quick else [])
            for q, c in enumerate(quick):
                shots.append((q0 + 0.22 * q, q0 + 0.22 * (q + 1), Photo(photos[c], focus(c))))
                sfx.append(("click-soft", q0 + 0.22 * q, 0.5))
            cuts[0] = t_title = end
        for q, (c, a, z) in enumerate(zip(b["gambar"], cuts, cuts[1:] + [t + dur])):
            pic, box = photos[c], b.get("zum", {}).get(c)              # zum: [x0, y0, x1, y1] sebagai pecahan 0-1
            if box:
                pic = pic.crop([round(v * d) for v, d in zip(box, pic.size * 2)])
            shots.append((a, z, Photo(pic, focus(c), bool(box) or c in spec.get("kad", []))))
            if a > 0:
                sfx.append(("whoosh" if q == 0 else "whoosh-short", a, 0.4))
                flash += [a] if q == 0 else []
        titles.append((t_title, t + dur, title(b["teks"])))
        sfx.append(("impact-bass-2" if n == 0 and hook else "pop", t_title + 0.15, 0.35))
        if b.get("kiraan"):                            # nombor pertama dalam TEKS dikira naik
            num = int(re.match(r"\d+", b["teks"])[0])
            at = t + lead + words[0][0]
            count = (len(titles) - 1, at, 0.9, [title(re.sub(r"^\d+", str(x), b["teks"])) for x in range(1, num + 1)])
            sfx += [("click-soft", at + 0.9 * x / num, 0.35) for x in range(num)] + [("sparkle", at + 0.9, 0.3)]
        if b.get("butang"):
            at = t + lead + next(w[0] for w in words if w[2].lower().startswith(b["butang"]["pada"].lower()))
            cta = (at, pill(b["butang"]["teks"], 1190))
            sfx += [("pop", at, 0.5), ("sparkle", at + 0.1, 0.25)]
        subs += subtitles(words, t + lead, t + dur)
        t += dur
    total = t
    print(f"Tempoh: {total:.1f}s")
    if total > 60:
        sys.exit("Melebihi 60 saat")

    (ROOT / "output").mkdir(exist_ok=True)
    out = ROOT / "output" / spec["output"]
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    flt = ""
    for i, (p, at, src, length) in enumerate(clips):
        cmd += ["-i", str(p)]
        flt += (f"[{i + 1}:a]atrim={src:.3f}:{src + length:.3f},asetpts=PTS-STARTPTS,"
                f"aresample=48000,aformat=channel_layouts=mono,afade=t=in:d=0.02,afade=t=out:st={length - 0.05:.3f}:d=0.05,"
                f"adelay={round(at * 1000)}:all=1[a{i}];")
    flt += "".join(f"[a{i}]" for i in range(len(clips)))
    flt += f"amix={len(clips)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{total:.3f}"
    k = len(clips) + 1
    if spec.get("muzik"):                              # muzik perlahan, turun lagi apabila ada suara
        import muzik
        muzik.make(CACHE / "muzik.wav", total)
        cmd += ["-i", str(CACHE / "muzik.wav")]
        flt += (f",asplit[v][key];[{k}:a]loudnorm=I={spec['muzik']}:TP=-6,aresample=48000[m0];"
                "[m0][key]sidechaincompress=threshold=0.03:ratio=3:attack=60:release=500[m]")
        k += 1
    else:
        flt += "[v]"
    mix = "[v]" + ("[m]" if spec.get("muzik") else "")
    if spec.get("sfx"):
        for i, (name, at, vol) in enumerate(sfx):
            on, cut = ONSET.get(name, 0), max(0, ONSET.get(name, 0) - at)
            cmd += ["-i", str(SFX / f"{name}.mp3")]
            flt += (f";[{k + i}:a]atrim=start={cut:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
                    f"volume={vol * spec['sfx']:.3f},adelay={round(max(0, at - on) * 1000)}:all=1[x{i}]")
            mix += f"[x{i}]"
    flt += f";{mix}amix={mix.count('[')}:normalize=0,volume={spec.get('kuat', 0)}dB,alimiter=limit=0.84:level=0,aresample=48000[a]"
    cmd += ["-filter_complex", flt, "-map", "0:v", "-map", "[a]", "-t", f"{total:.3f}",
            "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-c:v", "libx264", "-preset", "fast", "-crf", "20",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    dust = Dust()

    def render(i):
        now, frame = i / FPS, None
        for j, (a, z, ph) in enumerate(shots):
            quick = z - a < 0.5
            if a <= now < z + (0 if quick else FADE):
                img = ph.frame((now - a) / (z + FADE - a), 9 if quick else now - a, 1 if j % 2 else -1)
                v = 1 if quick or frame is None else ease((now - a) / 0.35)
                frame = img if v >= 1 else cv2.addWeighted(img, v, frame, 1 - v, 0)
        frame = frame.copy()
        for f in flash:                                # kilat putih kecil pada pertukaran babak
            if 0 <= now - f < 0.25:
                frame = cv2.addWeighted(frame, 1, np.full_like(frame, 255), 0.28 * (1 - (now - f) / 0.25), 0)
        if not hook or now >= shots[1][0]:
            dust.draw(frame, now)
        for j, (a, z, item) in enumerate(titles):
            if not a <= now < z:
                continue
            if count and count[0] == j and now < count[1] + count[2]:
                item = count[3][max(0, min(len(count[3]) - 1, int((now - count[1]) / count[2] * len(count[3]))))]
            lay, by, bw = item
            e = now - a - 0.1
            paste(frame, lay, min(e / 0.15, 1 if j == len(titles) - 1 else (z - now) / 0.2), 0.6 + 0.4 * back(e / 0.4))
            half = round(bw / 2 * ease((e - 0.25) / 0.5) * (1 if j == len(titles) - 1 else clamp((z - now) / 0.2)))
            if half > 4:
                cv2.rectangle(frame, (W // 2 - half, by), (W // 2 + half, by + 9), RED, -1)
        for a, z, lay, g in subs:
            if a <= now < z:
                paste(frame, lay, 1, 0.82 + 0.18 * back((now - g) / 0.18))
        if cta and now >= cta[0]:
            e = now - cta[0]
            paste(frame, cta[1], e / 0.1, 0.5 + 0.5 * back(e / 0.35) + (0.035 * np.sin((e - 0.4) * 6) if e > 0.4 else 0))
        return frame.tobytes()

    n, step = round(total * FPS), 32
    with ThreadPoolExecutor(os.cpu_count()) as pool:
        for s in range(0, n, step):
            for data in pool.map(render, range(s, min(n, s + step))):
                ff.stdin.write(data)
    ff.stdin.close()
    if ff.wait():
        sys.exit("ffmpeg gagal")
    print("Siap:", out, "\nKAPSYEN:", spec["kapsyen"])


if __name__ == "__main__":
    main()
