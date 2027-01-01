"""Potong video dan audio ikut rancang.json. python potong.py ASAL RANCANG OUT.mp4 OUT.wav"""
import json, sys, subprocess, numpy as np, scipy.io.wavfile as WF
src, rj, vo, ao = sys.argv[1:]; R = json.load(open(rj)); S = R['seg']
f = ''.join(f"[0:v]trim=start={s['a']:.4f}:duration={s['n']/30+.1:.4f},setpts=PTS-STARTPTS,fps=30,trim=end_frame={s['n']},setpts=PTS-STARTPTS[v{i}];" for i, s in enumerate(S))
# gred warna: kontras lembut, kulit kurang merah, serlahan hangat
f += ''.join(f'[v{i}]' for i in range(len(S)))+f"concat=n={len(S)}:v=1:a=0,scale=1080:1920,curves=all='0/0 .25/.225 .5/.525 .75/.79 1/1',colorbalance=rs=-.02:bs=.03:rm=-.03:gm=.01:rh=.02:bh=-.03,eq=saturation=1.02[o]"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-filter_complex', f, '-map', '[o]', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', vo], check=True)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vn', '-ac', '1', '-ar', '48000', '-af', 'highpass=f=85,afftdn=nr=14:nf=-48,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=3,acompressor=threshold=-34dB:ratio=3:attack=8:release=160:makeup=4', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
a = np.frombuffer(raw, 'f4').copy(); o = np.zeros(R['n']*1600, 'f4'); k = 480
for s in S:
    n = s['n']*1600; i = int(s['a']*48000); x = np.zeros(n, 'f4'); y = a[i:i+n]; x[:len(y)] = y
    x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k); o[s['o']*1600:s['o']*1600+n] = x
WF.write(ao, 48000, o)
