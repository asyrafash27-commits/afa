"""Narasi Bahasa Melayu Malaysia: python narasi.py bunga.onnx DIR_KELUAR
Suara 'Bunga' (Mesolitica VITS), ONNX: huggingface.co/dyfo/suara-malay-voices (tertakluk terma model asal)."""
import sys, os, string, numpy as np, onnxruntime as ort, scipy.io.wavfile as W
SY = ['pad', 'start', 'eos']+list("-!'(),.:;? ")+list(string.ascii_uppercase+string.ascii_lowercase)
AYAT = ["Ini Adam. Umurnya tujuh tahun. Dunianya sentiasa bergerak laju.", "Buku ini belum habis, mainan itu sudah memanggil.",
 "Ibu dan ayah keliru. Kenapa Adam tidak mahu dengar?", "Lalu mereka belajar. Adam bukan nakal, dan bukan malas.",
 "Otaknya bekerja dengan cara yang berbeza. Itulah, ei di eij di.", "Mereka mula mencuba. Satu arahan pada satu masa. Jadual bergambar. Dan masa rehat untuk bergerak.",
 "Sedikit demi sedikit, Adam berjaya. Dan setiap usahanya dipuji.", "Adam tidak perlu diubah. Adam perlu difahami."]
if __name__ == '__main__':
    s = ort.InferenceSession(sys.argv[1]); os.makedirs(sys.argv[2], exist_ok=True)
    for i, t in enumerate(AYAT):
        x = [0]
        for c in t: x += [SY.index(c), 0]
        a = s.run(None, {'input': np.array([x], np.int64), 'input_lengths': np.array([len(x)], np.int64), 'scales': np.array([.333, 1.08, .333], np.float32)})[0].ravel()
        W.write(f'{sys.argv[2]}/{i}.wav', 22050, a)
