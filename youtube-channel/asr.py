import json,subprocess,os,sys
LANG="en" if sys.argv[1].startswith("en/") else "zh"; os.chdir(sys.argv[1])  # asr.py epNN [段落...]
import numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
import sys
for k,t in json.load(open("script.json")):
    if sys.argv[2:] and k not in sys.argv[2:]: continue
    s,_=m.transcribe(np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"audio/{k}.mp3","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32),language=LANG,beam_size=3,initial_prompt=None if LANG=="en" else "以下是普通话的句子。")
    print(k,"\n 稿:",t,"\n 听:","".join(x.text for x in s))
