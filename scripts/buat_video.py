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
YELLOW, WHITE = (255, 214, 10), (255, 255, 255)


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
    def __init__(self, im, focus_x):
        self.wide = im.width / im.height > 0.8
        self.focus_x = focus_x
        if self.wide:
            bg = ImageOps.fit(im, (W // 4, H // 4)).filter(ImageFilter.GaussianBlur(14))
            self.bg = (np.asarray(bg.resize((W, H), Image.BICUBIC)) * 0.5).astype(np.uint8)
            im = im.resize((1060, round(1060 * im.height / im.width)), Image.LANCZOS)
            im = ImageOps.expand(im, 5, WHITE)
        else:
            k = max(W / im.width, H / im.height)
            im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        self.im = np.asarray(im)
        self.mask = np.full(self.im.shape[:2], 255, np.uint8)

    def frame(self, p):
        h, w = self.im.shape[:2]
        if self.wide:
            s = 0.93 + 0.07 * p                       # membesar hingga lebar penuh, tepi tidak terpotong
            tx, ty = W / 2 - s * w / 2, PHOTO_CY - s * h / 2
        else:
            s = 1 + 0.06 * p
            tx = min(0, max(W - s * w, W / 2 - s * w * self.focus_x))
            ty = -(s - 1) * h * 0.38                  # zoom berpusat dekat muka
        M = np.float32([[s, 0, tx], [0, s, ty]])
        fg = cv2.warpAffine(self.im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        if not self.wide:
            return fg
        a = cv2.warpAffine(self.mask, M, (W, H), flags=cv2.INTER_LINEAR)[..., None].astype(np.uint16)
        return ((fg * a + self.bg * (255 - a)) // 255).astype(np.uint8)


# ---------- teks ----------
def font(weight, size):
    ttf = CACHE / f"poppins-{weight}.ttf"
    if not ttf.exists():
        f = TTFont(ROOT / f"ppd-video/assets/fonts/poppins-latin-{weight}-normal.woff2")
        f.flavor = None
        f.save(ttf)
    return ImageFont.truetype(str(ttf), size)


def layer(lines, fnt, cy, colours, stroke):
    """lines: senarai baris; setiap baris senarai perkataan. Pulangkan (y0, rgb, alpha)."""
    lh = round(fnt.size * 1.22)
    y0 = round(cy - lh * len(lines) / 2) - 30
    size = (W, lh * len(lines) + 60)
    txt, sh = Image.new("RGBA", size), Image.new("RGBA", size)
    d, ds, n, sp = ImageDraw.Draw(txt), ImageDraw.Draw(sh), 0, fnt.getlength(" ")
    for r, words in enumerate(lines):
        x = (W - fnt.getlength(" ".join(words))) / 2
        y = 30 + lh * r + lh / 2
        for w in words:
            ds.text((x, y + 6), w, font=fnt, fill=(0, 0, 0, 200), anchor="lm", stroke_width=stroke + 3, stroke_fill=(0, 0, 0, 200))
            d.text((x, y), w, font=fnt, fill=colours[n], anchor="lm", stroke_width=stroke, stroke_fill=(0, 0, 0))
            x += fnt.getlength(w) + sp
            n += 1
    out = np.asarray(Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)), txt)).astype(np.float32)
    return y0, out[..., :3], out[..., 3:] / 255


def paste(frame, lay, opacity):
    if opacity <= 0:
        return
    y, rgb, a = lay
    a = a * min(1, opacity)
    part = frame[y:y + rgb.shape[0]]
    part[:] = (rgb * a + part * (1 - a)).astype(np.uint8)


def wrap(words, fnt):
    """Bahagi kepada bilangan baris paling sedikit, dengan lebar seimbang."""
    if fnt.getlength(" ".join(words)) <= TEXT_W:
        return [words]
    cuts = [(max(fnt.getlength(" ".join(words[:i])), fnt.getlength(" ".join(words[i:]))), i) for i in range(1, len(words))]
    i = min(cuts)[1]
    return [words[:i], words[i:]]


def title(text):
    # utamakan satu baris; jika terlalu kecil baru dua baris
    for size, one in [(s, True) for s in range(104, 62, -2)] + [(s, False) for s in range(104, 50, -2)]:
        f = font(800, size)
        lines = [text.split()] if one else wrap(text.split(), f)
        if max(f.getlength(" ".join(l)) for l in lines) <= TEXT_W:
            break
    return layer(lines, f, TITLE_CY, [WHITE] * 20, 5)


# ---------- suara ----------
async def tts(text, rate, path):
    audio, marks = b"", []
    async for x in edge_tts.Communicate(text, VOICE, rate=rate, boundary="WordBoundary",
                                        proxy=os.environ.get("HTTPS_PROXY")).stream():
        if x["type"] == "audio":
            audio += x["data"]
        else:
            marks.append((x["offset"] / 1e7, (x["offset"] + x["duration"]) / 1e7, x["text"]))
    path.write_bytes(audio)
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
    f, groups, cur = font(800, 74), [], []
    for i, w in enumerate(words):
        cur.append(w)
        nxt = " ".join(x[2] for x in cur + words[i + 1:i + 2])
        if w[2][-1] in ".,!?" or len(nxt) > 26 or i == len(words) - 1:
            groups.append(cur)
            cur = []
    out = []
    for g, group in enumerate(groups):
        end = groups[g + 1][0][0] if g + 1 < len(groups) else group[-1][1] + 0.5
        end = min(end, group[-1][1] + 0.5)
        lines = wrap([w[2] for w in group], f)
        for i, w in enumerate(group):
            lay = layer(lines, f, SUB_CY, [YELLOW if j == i else WHITE for j in range(len(group))], 6)
            out.append((t0 + w[0], t0 + (group[i + 1][0] if i + 1 < len(group) else end), lay))
    return out


# ---------- bina ----------
def main():
    spec = json.loads(Path(sys.argv[1]).read_text())
    stem, rate = Path(spec["output"]).stem, spec.get("kelajuan", "+0%")
    photos = fetch(list(dict.fromkeys(c for b in spec["babak"] for c in b["gambar"])))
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
            words = asyncio.run(tts(b["suara"], rate, mp3))
            clips.append((mp3, t + lead, 0, words[-1][1] + 0.3))
        last = n == len(spec["babak"]) - 1
        dur = lead + words[-1][1] + (hold if last else tail)
        # tukar gambar pada permulaan ayat (atau perkataan) yang paling hampir dengan bahagian sama rata
        k, cuts = len(b["gambar"]), [t]
        starts = [words[i][0] for i in range(1, len(words)) if words[i - 1][2][-1] in ".!?"]
        for j in range(1, k):
            pool = starts if len(starts) >= k - 1 else [w[0] for w in words[1:]]
            cuts.append(t + lead - 0.2 + min(pool, key=lambda s: abs(s - dur * j / k)))
        for c, a, z in zip(b["gambar"], cuts, cuts[1:] + [t + dur]):
            shots.append((a, z, Photo(photos[c], spec.get("fokus_x", {}).get(c, 0.5))))
        titles.append((t, t + dur, title(b["teks"])))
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
    flt += f"amix={len(clips)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo,apad[a]"
    cmd += ["-filter_complex", flt, "-map", "0:v", "-map", "[a]", "-t", f"{total:.3f}",
            "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-c:v", "libx264", "-preset", "fast", "-crf", "20",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    ease = lambda x: x * x * (3 - 2 * x)

    def render(i):
        now, frame = i / FPS, None
        for j, (a, z, ph) in enumerate(shots):          # setiap gambar masuk secara cross-fade
            if a <= now < z + FADE:
                img = ph.frame((now - a) / (z + FADE - a))
                if frame is None:
                    frame = img
                else:
                    v = ease(min(1, (now - a) / FADE))
                    frame = cv2.addWeighted(img, v, frame, 1 - v, 0)
        frame = frame.copy()
        for j, (a, z, lay) in enumerate(titles):
            fade_out = 1 if j == len(titles) - 1 else (z - now) / 0.25
            fade_in = 1 if j == 0 else (now - a - 0.1) / 0.35   # tajuk pertama terus nampak (muka depan)
            if a <= now < z:
                paste(frame, lay, min(fade_in, fade_out))
        for a, z, lay in subs:
            if a <= now < z:
                paste(frame, lay, 1)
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


main()
