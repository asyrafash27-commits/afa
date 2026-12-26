"""Potong & kuatkan suara bersih ikut edl.json: python voice.py <suara_bersih.wav> <out.wav>
Rantaian: video asal -> dereverb.py -> enhance_voice.py -> voice.py"""
import json,re,subprocess,sys,os
src,out=sys.argv[1:3]; F=30; I=-13.5
edl=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"edl.json")))
fc=f"[0:a]aresample=48000,asplit={len(edl)}"+"".join(f"[s{i}]" for i in range(len(edl)))+";"
for i,(s,e) in enumerate(edl):
    a=round(s*F)/F; d=round((e-s)*F)/F
    fc+=f"[s{i}]atrim={a}:{a+d},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-0.02}:d=0.02[a{i}];"
fc+="".join(f"[a{i}]" for i in range(len(edl)))+f"concat=n={len(edl)}:v=0:a=1,"
fc+="aformat=channel_layouts=mono,pan=stereo|c0=c0|c1=c0,highpass=f=75,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3000:t=q:w=1:g=3,highshelf=f=7500:g=2.5,acompressor=threshold=-24dB:ratio=2.5:attack=6:release=120:makeup=1"
ln=f"loudnorm=I={I}:TP=-1.5:LRA=7"
subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-filter_complex",fc+"[o]","-map","[o]",out+".tmp.wav"],check=True)
G=lambda p: float(re.findall(r"I:\s+(-[\d.]+) LUFS",subprocess.run(["ffmpeg","-hide_banner","-i",p,"-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr)[-1])
g=I-G(out+".tmp.wav")
for _ in range(3):   # gain lurus + limiter: tidak mengangkat bunyi bilik semasa jeda
    subprocess.run(["ffmpeg","-v","error","-y","-i",out+".tmp.wav","-af",f"volume={g}dB,alimiter=limit=0.80:attack=3:release=60:level=0","-ar","48000",out],check=True); g+=I-G(out)
os.remove(out+".tmp.wav"); print("LUFS",G(out))
