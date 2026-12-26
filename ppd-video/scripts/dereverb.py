"""Buang gema bilik dengan model anvuew/dereverb_bs_roformer (Hugging Face).
python dereverb.py <in.wav 44.1k> <out.wav> <folder model>  (pip: torch, BS-RoFormer==0.3.10)"""
import torch,yaml,sys,numpy as np,soundfile as sf,inspect,time
from bs_roformer import BSRoformer
torch.set_num_threads(4)
c=yaml.load(open(sys.argv[3]+"/config.yaml").read().replace("!!python/tuple",""),yaml.SafeLoader)["model"]
c={k:tuple(v) if isinstance(v,list) else v for k,v in c.items()}
ok=set(inspect.signature(BSRoformer.__init__).parameters); print("dropped",[k for k in c if k not in ok])
c["flash_attn"]=False
m=BSRoformer(**{k:v for k,v in c.items() if k in ok})
sd=torch.load(sys.argv[3]+"/dereverb_bs_roformer_anvuew_sdr_22.5050.ckpt",map_location="cpu",weights_only=True); sd=sd.get("state_dict",sd)
r=m.load_state_dict(sd,strict=False); print("missing",len(r.missing_keys),r.missing_keys[:6],"unexp",len(r.unexpected_keys),r.unexpected_keys[:6])
if len(r.missing_keys)+len(r.unexpected_keys)>0 and "-f" not in sys.argv: sys.exit()
m.eval(); x,sr=sf.read(sys.argv[1],dtype="float32",always_2d=True); x=x.T if x.shape[1]==2 else np.repeat(x.T,2,0)
g=0.7/abs(x).max(); x=torch.tensor(x*g); L=512*688; H=L//2; w=torch.hann_window(L,periodic=True); n=x.shape[1]; xp=torch.nn.functional.pad(x,(H,L)); o=torch.zeros_like(xp); t=time.time()
with torch.inference_mode():
    for i in range(0,n+H,H): o[:,i:i+L]+=m(xp[None,:,i:i+L])[0].reshape(2,-1)[:,:L]*w
sf.write(sys.argv[2],(o[:,H:H+n]/g).T.numpy(),44100,subtype="FLOAT"); print("ok",time.time()-t)
