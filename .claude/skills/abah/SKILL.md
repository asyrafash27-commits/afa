---
name: abah
description: Style editing untuk video Abah - gaya video "talking head" menegak untuk TikTok, Reels dan Shorts dalam Bahasa Melayu - hook teks gergasi di belakang kepala, potong jeda dan ulangan, kapsyen sorot perkataan, kad animasi, sound effect, lighting premium, suara bersih tanpa gema, thumbnail, caption dan hashtag. Guna skill ini setiap kali pengguna minta edit video orang bercakap, "guna style Abah", "edit video Abah", "edit macam video PPD", "style editing saya", "buat video TikTok macam sebelum ini", atau beri video ceramah, pandangan atau penerangan untuk dijadikan video pendek, walaupun nama gaya tidak disebut.
---

# Abah: style editing untuk video Abah

Gaya yang diluluskan pengguna pada video "Adakah PPD masih relevan?". Penceramahnya ialah abah pengguna, Cikgu Osman. Hasil: 1080×1920, 30fps, dengan HyperFrames (HTML kepada video). Berkomunikasi dalam Bahasa Melayu.

## Pilihan tetap pengguna

- Tunjukkan preview dahulu. Render akhir hanya selepas pengguna meluluskan.
- Suara mesti jelas, sedikit kuat dan tidak bergema.
- Caption TikTok diberi dalam blok kod supaya mudah disalin, bersama tepat 5 hashtag.
- Nama penceramah: tanya jika tidak pasti. Untuk video asal ialah "Cikgu Osman", bukan nama penuh.
- Jangan letak kata-kata yang tidak disebut ke dalam mulut penceramah. Isi grafik daripada transkrip.

## Rupa

| Perkara | Nilai |
| --- | --- |
| Merah | `#E0305C` |
| Krim | `#FFF4E6` |
| Emas (perkataan aktif) | `#F0BC5E` |
| Kad | `rgba(16,12,17,.80)`, sudut 26px |
| Tajuk | League Gothic, huruf besar |
| Kapsyen dan label | Poppins 600-800 |

- **Hook (0-2s):** kata kunci gergasi (~640px) sudah ada pada bingkai pertama, di belakang kepala. Perkataan soalan dihentak masuk dalam jalur merah condong -3° tepat pada sebutannya, dengan impak dan kilat putih kecil. Kapsyen bermula selepas jalur keluar.
- **Kad animasi:** satu idea setiap 3-6 saat, dalam zon x 120-840, y 288-488 (atas kepala). Masuk pada saat perkataan disebut. Pelbagaikan bentuk: tanda semak, rangkaian nod, bar naik, bingkai sudut, cip ikon, graf tangga, dua pilihan, singkatan, tukar kata, senarai semak. Jangan reka angka.
- **Kapsyen:** 2-5 perkataan ikut frasa semula jadi, 54px, tepi bawah pada y 1230, perkataan aktif emas. Kumpulan bersambung tanpa ruang kosong supaya tidak berkelip.
- **Kamera:** tukar skala 1.0 dan 1.12-1.16 pada titik potong untuk menyorok jump cut. Titik asal zum di puncak kepala.
- **Penutup:** panel merah naik, kemudian kad gelap dengan kesimpulan dan akaun, tahan sekurang-kurangnya 2 saat.
- **Sound effect:** sedikit dan bersebab. `pop` untuk cip, `whoosh-short` untuk kad, `click-soft` untuk item kecil, impak hanya pada hook dan penutup. Tiada muzik kecuali pengguna beri fail.

## Aliran kerja

1. **Pasang:** `npm i -g hyperframes`, kemudian `hyperframes init <nama> --non-interactive`. Salin `assets/` dan `scripts/` skill ini ke dalam projek. Python: `faster-whisper soundfile numpy opencv-python-headless torch BS-RoFormer==0.3.10 pyyaml clearvoice audioop-lts`.
2. **Transcribe:** `scripts/transcribe.py` dengan `Systran/faster-whisper-large-v3`. Beri istilah khusus sebagai prompt. Betulkan ejaan yang tersalah dengar. Sempadan potongan ikut VAD, bukan ambang senyap, kerana suara perlahan mudah disangka jeda.
3. **Potong:** tulis `scripts/edl.json` (contoh: `references/contoh_edl.json`), pad 0.05s sebelum dan 0.08s selepas. Buang jeda, permulaan semula dan ulangan. Jalankan `cut.py`, transkrip semula hasilnya dan pastikan setiap sambungan berbunyi wajar.
4. **Suara:** audio penuh 44.1k -> `dereverb.py` (model `anvuew/dereverb_bs_roformer`) -> 48k mono -> `enhance_voice.py` (MossFormer2_SE_48K) -> `voice.py`. Sasaran akhir campuran -13 hingga -14 LUFS, puncak -1 dB. Fail suara mesti stereo; suara mono menjadi 3 dB lebih kuat dalam render. Mampatan berat pada suara mentah menonjolkan gema, jadi bersihkan dahulu.
5. **Mask subjek:** `hyperframes remove-background cut.mp4 -o cut_fg.webm` (kira-kira 2.6 bingkai/s pada CPU, jalankan di latar belakang).
6. **Watermark:** minta fail asal dahulu. Hanya buang watermark pada kandungan milik pengguna sendiri dan kekalkan kredit akaun dalam kad nama. `unmark.py` mengandungi koordinat video pertama: ubah `BOX`, `ICON`, `SW`, `C` dan templat buku. Letak mask yang terhasil di sebelah fail input `relight.py`, dan ubah syarat `n>=142` di situ.
7. **Lighting:** `relight.py`: latar kabur, sejuk dan lebih gelap; kulit semula jadi tanpa jingga; meja tidak menyilau. Ubah `W,H`, `TABLE` (garis meja), `KEY` dan `NECK` (muka) ikut video. Uji pada satu bingkai dan banding dengan asal sebelum proses semua. Jangan cerahkan warna kulit sebenar.
8. **Bina:** guna `references/contoh_build.py` sebagai templat; ganti babak, masa, `LINES` dan `FIX`. Letak `edl.json`, `cuts.json` dan `words.json` (transkrip selepas potong) dalam `scripts/`.
9. **Semak:** `hyperframes check --json`, kemudian `snapshot` pada setiap kad. Cari teks terpotong, teks bertindih, halo di tepi badan dan tompok leher.
10. **Preview:** `hyperframes render -q draft -w 4`, kecilkan ke 720p bertanda PREVIEW, ukur LUFS, hantar dan tunggu.
11. **Render akhir:** `hyperframes render -q delivery -w 4` selepas lulus.
12. **Thumbnail:** `references/contoh_thumbnail.html`. Pilih bingkai mata terbuka, semua teks dalam y 240-1680 supaya selamat pada grid 3:4, dan pastikan kepala tidak mengubah bentuk huruf.

## Perkara yang pernah silap

- Semak pemberat model benar-benar dimuatkan. ClearVoice tetap berjalan walaupun muat turun gagal dan menghasilkan bunyi rosak. Muat turun fail Hugging Face dengan `curl` jika Xet disekat.
- Hos yang diperlukan: `huggingface.co`, `us.aws.cdn.hf.co`, dan `drive.google.com` serta `drive.usercontent.google.com` untuk video di Drive.
- Claude tidak boleh mendengar: nyatakan bahawa audio diukur, dan minta pengguna dengar sendiri.
- Repo awam: tanya sebelum push footage atau suara.
