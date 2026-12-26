"""Potong video ikut edl.json: python cut.py <in.mp4> <outdir>. Setiap potongan dibundarkan ke bingkai 30fps."""
import json,subprocess,sys,os
src,out=sys.argv[1:3]; F=30
edl=json.load(open(os.path.join(os.path.dirname(__file__),"edl.json")))
segs=[];t=0;v=[];a=[]
CH="highpass=f=85,afftdn=nr=20:nf=-52:tn=1,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1.1:g=3,volume=20dB,acompressor=threshold=-22dB:ratio=3:attack=8:release=160:makeup=2,agate=threshold=0.02:ratio=2:range=0.25:attack=5:release=180"
fc=f"[0:v]fps={F}[v0];[0:a]{CH}[a0];[v0]split={len(edl)}"+"".join(f"[vs{i}]" for i in range(len(edl)))+f";[a0]asplit={len(edl)}"+"".join(f"[as{i}]" for i in range(len(edl)))+";"
for i,(s,e) in enumerate(edl):
    sf=round(s*F);n=round((e-s)*F);s=sf/F;d=n/F
    fc+=f"[vs{i}]trim=start_frame={sf}:end_frame={sf+n},setpts=PTS-STARTPTS[v{i}_];[as{i}]atrim={s}:{s+d},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-0.02}:d=0.02[a{i}_];"
    segs.append(dict(src=s,start=round(t,4),dur=round(d,4)));t+=d
fc+="".join(f"[v{i}_][a{i}_]" for i in range(len(edl)))+f"concat=n={len(edl)}:v=1:a=1[v][a]"
subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-filter_complex",fc,"-map","[v]","-c:v","libx264","-crf","8","-preset","fast","-pix_fmt","yuv420p",out+"/cut.mp4","-map","[a]","-ar","48000",out+"/voice_raw.wav"],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i",out+"/voice_raw.wav","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-ar","48000",out+"/voice.wav"],check=True)
json.dump(dict(total=round(t,4),segs=segs),open(os.path.join(os.path.dirname(__file__),"cuts.json"),"w"),indent=1)
print("total",t)
