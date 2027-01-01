"""Topeng orang (Robust Video Matting). python topeng.py rvm.onnx POTONG.mp4 OUT.mp4 A B"""
import sys, cv2, numpy as np, onnxruntime as ort, subprocess
so = ort.SessionOptions(); so.intra_op_num_threads = 1; s = ort.InferenceSession(sys.argv[1], so)
c = cv2.VideoCapture(sys.argv[2]); W, H = 1080, 1920; A, B = int(sys.argv[4]), int(sys.argv[5]); i = max(0, A-24); c.set(1, i); rec = [np.zeros((1, 1, 1, 1), 'f4')]*4
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'gray', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '8', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', sys.argv[3]], stdin=subprocess.PIPE)
while i < B:
    ok, f = c.read()
    if not ok: break
    x = cv2.resize(f, (W, H), interpolation=cv2.INTER_AREA)[:, :, ::-1].astype('f4').transpose(2, 0, 1)[None]/255
    _, a, *rec = s.run(None, dict(src=x, r1i=rec[0], r2i=rec[1], r3i=rec[2], r4i=rec[3], downsample_ratio=np.array([.4], 'f4')))
    i += 1
    if i > A: p.stdin.write((a[0, 0].clip(0, 1)*255).astype('u1').tobytes())
p.stdin.close(); sys.exit(p.wait())
