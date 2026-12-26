"""Narasi Melayu: python narasi.py (tulis ke ./vo). Model facebook/mms-tts-zlm, CC-BY-NC 4.0."""
import os,torch,scipy.io.wavfile as w,numpy as np
from transformers import VitsModel,AutoTokenizer
m=VitsModel.from_pretrained('facebook/mms-tts-zlm');t=AutoTokenizer.from_pretrained('facebook/mms-tts-zlm')
os.makedirs('vo',exist_ok=True)
L=["Ini Adam. Umurnya tujuh tahun. Dunianya sentiasa bergerak laju.",
"Buku ini belum habis, mainan itu sudah memanggil.",
"Ibu dan ayah keliru. Kenapa Adam tidak mahu dengar?",
"Lalu mereka belajar. Adam bukan nakal, dan bukan malas.",
"Otaknya bekerja dengan cara yang berbeza. Itulah, ei, di, eich, di.",
"Mereka mula mencuba. Satu arahan pada satu masa. Jadual bergambar. Dan masa rehat untuk bergerak.",
"Sedikit demi sedikit, Adam berjaya. Dan setiap usahanya dipuji.",
"Adam tidak perlu diubah. Adam perlu difahami."]
for i,s in enumerate(L):
    torch.manual_seed({3:2,4:1,5:1}.get(i,3)); m.speaking_rate=0.92; m.noise_scale=.6
    with torch.no_grad(): a=m(**t(s,return_tensors='pt')).waveform[0].numpy()
    w.write(f'vo/{i}.wav',m.config.sampling_rate,a.astype(np.float32)); print(i,round(len(a)/m.config.sampling_rate,2),s)
