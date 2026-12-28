"""seg.py NAME a-b…: 大模型听成片里的几段"""
import sys,subprocess,numpy as np; from faster_whisper import WhisperModel
k=sys.argv[1]; m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8",cpu_threads=4)
for r in sys.argv[2:]:
    a,b=map(float,r.split("-")); x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",f"en/{k}/{k}.mp4","-vn","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
    print(r,"|"," ".join(z.text.strip() for z in m.transcribe(x,language="en",beam_size=3)[0]),flush=True)
