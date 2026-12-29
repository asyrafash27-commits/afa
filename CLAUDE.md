# Projek video TikTok: Educational Visit to Brunei Darussalam (27–31 Oktober 2026)

Akaun: Cikgu Osman, Pensyarah Kanan Pendidikan Khas, QUEST International University

Video dihasilkan satu demi satu daripada gambar dalam folder Drive "Kerja tiktok".
Pautan folder disimpan dalam fail `.drive-folder` (tidak di-commit kerana repo ini awam).
Jika fail itu tiada, minta pautan daripada pengguna. Jangan commit pautan, gambar atau video.

**Jangan buat sesuatu video sehingga pengguna memberi skrip untuk video itu.**
Pengguna tidak akan merakam suara.

## Peraturan video

- MP4 menegak 1080x1920, 30fps, H.264 + AAC
- 45–55 saat, maksimum 60 saat
- Suara text-to-speech: edge-tts, `ms-MY-OsmanNeural`
- Tempoh babak ikut panjang audio
- Sarikata ikut suara, besar dan jelas, dalam zon selamat TikTok
- TEKS dalam skrip = tajuk besar pada skrin
- Jangan potong kepala; gambar melintang diletakkan atas latar kabur
- Zoom perlahan dan peralihan lembut
- Muzik latar perlahan hanya jika ada fail muzik dalam folder
- Kekalkan pelekat penutup muka kanak-kanak
- Jangan tambah fakta di luar skrip
- Simpan dalam folder `output/` (video01.mp4, video02.mp4, ...), dan tunjukkan kapsyen selepas siap
- Jika gambar tidak dijumpai, beritahu pengguna

## Nama gambar

- `WA####` = `IMG-20261028-WA####` (jika ditanda 1029: `IMG-20261029-WA####`)
- `1028-######` = `IMG_20261028_######` (sama untuk 1029 dan 1030)

## Cara hasilkan video

1. Tulis skrip ke `skrip/videoNN.json` (ikut format `skrip/video01.json`)
2. `pip install edge-tts pillow numpy opencv-python-headless fonttools brotli`
3. `python3 scripts/buat_video.py skrip/videoNN.json`
4. Semak tempoh dan bingkai. Jika kurang 45 saat, perlahankan `kelajuan`; jangan tambah ayat.

edge-tts memerlukan akses rangkaian ke `speech.platform.bing.com` (persekitaran "afa").

## Rakaman suara Cikgu Osman (digunakan untuk video01)

Jika ada rakaman untuk sesuatu video, guna suara itu dan bukan edge-tts.
Hanya bersihkan bunyi bising; jangan ubah kelajuan atau tiru suara.

1. Muat turun rakaman dari folder Drive dan tukar ke wav 48k mono
2. Bersihkan: `python .claude/skills/abah/scripts/enhance_voice.py masuk.wav .cache/suaraNN.wav`
   (`pip install torch torchaudio clearvoice faster-whisper`; guna venv berasingan)
3. Dalam JSON: `"rakaman": "suaraNN.wav"` dan `"jeda": {"ayat", "babak", "akhir"}` dalam saat untuk cukup 45 saat
4. `suara` dalam JSON mesti sama dengan apa yang disebut; semak baris "SEMAK" yang dicetak

## Hook, muzik dan kesan (diminta pengguna untuk video01)

- Pengguna meminta muzik latar, sound effect dan hook yang lebih menarik. Muzik dijana oleh `scripts/muzik.py`
  (tiada hak cipta pihak lain); jika ada fail muzik dalam folder Drive, tanya sama ada mahu guna yang itu.
- JSON: `muzik` (LUFS, cth. -27), `sfx` (kekuatan 0-1), `hook` (tulisan gergasi di belakang kepala, kemudian `imbasan` gambar),
  `kiraan` (nombor dalam TEKS dikira naik), `butang` (butang ajakan pada sebutan sesuatu perkataan)
- Teks hook dan butang mesti datang daripada tajuk atau skrip
- Perlu juga `pip install onnxruntime` untuk hook
- Thumbnail: `python3 scripts/thumbnail.py skrip/videoNN.json` (medan `thumbnail`). Beri caption bersama tepat 5 hashtag dalam blok kod.

## Versi Mandarin (untuk pelajar dari China)

- Fail `skrip/videoNN-zh.json` -> `output/videoNN-zh.mp4`; contoh: `skrip/video01-zh.json`
- `"bahasa": "zh"`, `"suara_tts": "zh-CN-YunyangNeural"` (suara sedia ada, bukan tiruan suara Cikgu Osman)
- Tulisan ringkas (简体). Pisahkan perkataan dengan ruang dalam `suara` dan `teks` untuk sorotan; ruang itu tidak dipaparkan
- Istilah: Cikgu Osman = Osman老师, Pensyarah Kanan = 高级讲师, Pendidikan Khas = 特殊教育, QIU = QUEST International University (rumi penuh)
- Kekalkan dalam rumi: "Brunei", "Brunei Darussalam" dan "Educational Visit to Brunei Darussalam" (jangan guna 文莱).
  Guna `~` untuk ruang dalam satu perkataan rumi, cth. `Brunei~Darussalam`

## Pilihan JSON tambahan (mula digunakan untuk video02)

- `sebutan`: ejaan khas untuk suara sahaja, cth. `{"SHBIE": "S.H.B.I.E"}`; sarikata tidak berubah
- `kad`: gambar menegak yang perlu dibingkai penuh (elak tajuk menutup kepala)
- `garis_bawah` dalam `hook` dan `thumbnail`: naikkan tulisan gergasi jika kepala menutup huruf
- `label` dalam `thumbnail`: nombor siri di atas tajuk, cth. "VLOG 2"
- `turun` dalam `hook`, `kepala_y` dalam `thumbnail`: turunkan gambar jika kepala dekat dengan tepi atas (contoh: video03).
  Latar di atas dipantulkan tanpa orang; semak bingkai pertama
- `tanpa_potongan` dalam `hook`/`thumbnail`: gambar penuh yang jelas dengan bahagian atas gelap, untuk gambar tanpa subjek utama (contoh: video04)
- `kad_zum` dalam `hook`/`thumbnail`: [x0, y0, x1, y1], kad sebahagian gambar sahaja, cth. hasil kerja tanpa muka orang (contoh: video04)
- `zum` dalam babak: `{"kod": [x0, y0, x1, y1]}` (0-1), untuk gambar yang diulang; pastikan tiada kepala terpotong
