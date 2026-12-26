"""Narasi beremosi: Malaysian F5-TTS v3 (mesolitica, CC-BY-NC 4.0). Hasil terpilih ada dalam ./suara.
Perlu f5m/m.pt (checkpoints/model_220000.pt) dan ref/NN.mp3 (sampel demoNN_finetuned.mp3, Scicom-intl/Drama-3-Malaysian)."""
import sys,os,time,torch,numpy as np,scipy.io.wavfile as W
from importlib.resources import files
from f5_tts.infer.utils_infer import load_model,load_vocoder,infer_process,preprocess_ref_audio_text
from f5_tts.model import DiT
torch.set_num_threads(4)
R={'gembira':('ref/01.mp3','Weh, model baru kita dah siap latih! Tak sangka jadi juga akhirnya.'),
'bisik':('ref/03.mp3','Jangan cakap kuat-kuat, budak tu baru je tidur.'),
'risau':('ref/09.mp3','Weh, kau dengar tak bunyi tu? Macam ada orang kat dapur.'),
'hangat':('ref/11.mp3','Good morning, thank you for calling. How can I help you today, ya?')}
_m=None
def init():
    global _m,_v
    if not os.path.exists('f5m/ema.safetensors'):
        from safetensors.torch import save_file
        d=torch.load('f5m/m.pt',map_location='cpu',weights_only=True,mmap=True)['ema_model_state_dict']
        save_file({k:v.clone().contiguous() for k,v in d.items()},'f5m/ema.safetensors')
    _m=load_model(DiT,dict(dim=1024,depth=22,heads=16,ff_mult=2,text_dim=512,conv_layers=4),'f5m/ema.safetensors',vocab_file=str(files('f5_tts').joinpath('infer/examples/vocab.txt')),device='cpu'); _v=load_vocoder(device='cpu')
def say(emo,text,seed,out,nfe=16,cfg=2.0,speed=1.0):
    p,t=R[emo]; a,t=preprocess_ref_audio_text(p,t,show_info=lambda *x:None); torch.manual_seed(seed); t0=time.time()
    w,sr,_=infer_process(a,t,text,_m,_v,nfe_step=nfe,cfg_strength=cfg,speed=speed,device='cpu',show_info=lambda *x:None)
    W.write(out,sr,np.asarray(w,np.float32)); print('ID',out,round(len(w)/sr,2),'masa',round(time.time()-t0,1),flush=True)
PILIH = [('hangat', 'Ini Adam. Umurnya tujuh tahun.', .72, 3), ('gembira', 'Dunianya sentiasa bergerak laju!', .88, 4), ('gembira', 'Buku ini belum habis, mainan itu sudah memanggil!', .9, 4),
 ('risau', 'Ibu dan ayah keliru. Kenapa Adam tidak mahu dengar?', .85, 2), ('hangat', 'Lalu mereka belajar. Adam bukan nakal, dan bukan malas.', .72, 1),
 ('hangat', 'Otaknya bekerja dengan cara yang berbeza. Itulah, A D H D.', .72, 3), ('hangat', 'Mereka mula mencuba. Satu arahan pada satu masa. Jadual bergambar.', .72, 1),
 ('gembira', 'Dan masa rehat untuk bergerak!', .88, 4), ('gembira', 'Sedikit demi sedikit, Adam berjaya! Dan setiap usahanya dipuji.', .92, 4), ('bisik', 'Adam... tidak perlu diubah. Adam... perlu difahami.', .62, 1)]  # ayat akhir: nfe=20
if __name__ == '__main__':
    init(); os.makedirs('suara', exist_ok=True)
    for i, (e, t, sp, seed) in enumerate(PILIH): say(e, t, seed, f'suara/{i}.wav', speed=sp)
