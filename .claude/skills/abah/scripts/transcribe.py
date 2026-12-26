"""python transcribe.py <audio 16k mono .wav> <words.json> <folder faster-whisper-large-v3> [prompt istilah]"""
import json,sys,soundfile as sf
from faster_whisper import WhisperModel
from faster_whisper.vad import get_speech_timestamps,VadOptions
a,out,mdl=sys.argv[1:4]; x,_=sf.read(a,dtype="float32")
v=get_speech_timestamps(x,VadOptions(threshold=.5,min_silence_duration_ms=180,speech_pad_ms=0,min_speech_duration_ms=60))
print("VAD:"," ".join(f"[{t['start']/16000:.2f}-{t['end']/16000:.2f}]" for t in v))
seg,_=WhisperModel(mdl,device="cpu",compute_type="int8",cpu_threads=4).transcribe(x,language="ms",beam_size=5,word_timestamps=True,condition_on_previous_text=False,initial_prompt=" ".join(sys.argv[4:]) or None)
W=[]
for s in seg:
    print(f"[{s.start:.2f}-{s.end:.2f}]{s.text}",flush=True)
    W+=[dict(t=w.word.strip(),s=round(float(w.start),2),e=round(float(w.end),2),p=round(float(w.probability),2)) for w in s.words]
json.dump(W,open(out,"w"),ensure_ascii=False); print("ragu:",[(w["t"],w["s"],w["p"]) for w in W if w["p"]<.7])
