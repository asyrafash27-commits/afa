import sys
from clearvoice import ClearVoice
v=ClearVoice(task="speech_enhancement",model_names=["MossFormer2_SE_48K"])
for a,b in zip(sys.argv[1::2],sys.argv[2::2]):
    o=v(input_path=a,online_write=False); v.write(o,output_path=b)
