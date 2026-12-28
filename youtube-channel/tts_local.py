"""tts_local.py en/epNN [声音] [语速]：本机免费英文配音（Kokoro-82M，Apache-2.0），输出格式与 tts.py 相同；已有的段落跳过。
字母 A 会被读成冠词“呃”：在该期放 say.json，如 {"\\bA\\b": "eigh"}（该期就不能有句首冠词 A）。
模型：KOKORO 目录下 kokoro-v1.0.onnx、voices-v1.0.bin（github.com/thewh1teagle/kokoro-onnx 的 model-files-v1.0）；pip install kokoro-onnx soundfile"""
import json,os,sys,re,subprocess,difflib,numpy as np
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
M=os.environ.get("KOKORO","/tmp/claude-0/s/791909806012/scratchpad/kok"); SR=24000
ep=sys.argv[1]; V=sys.argv[2] if len(sys.argv)>2 else "af_heart"; SP=float(sys.argv[3]) if len(sys.argv)>3 else 1.0
K=Kokoro(M+"/kokoro-v1.0.onnx",M+"/voices-v1.0.bin"); A=WhisperModel("small.en",device="cpu",compute_type="int8")
norm=lambda w:re.sub(r"[^a-z0-9]","",w.lower())
os.makedirs(ep+"/audio",exist_ok=True)
SAY=json.load(open(ep+"/say.json")) if os.path.exists(ep+"/say.json") else {}   # 只改读音、不改字幕：{正则: 替换}
def say(s):
    for a,b in SAY.items(): s=re.sub(a,b,s)
    return s
def anchors(x,s):
    """句内：whisper 词时间 → 每个字符的时间（对不上的词用线性插值）"""
    y=np.interp(np.arange(0,len(x),1.5),np.arange(len(x)),x).astype(np.float32); dur=len(x)/SR
    g,_=A.transcribe(y,language="en",word_timestamps=True,initial_prompt=s); hw=[w for q in g for w in q.words]
    sw=[(m.start(),m.end(),norm(m.group())) for m in re.finditer(r"[^\s-]+",s)]
    p=[0.]; t=[0.]
    for i,j,n in difflib.SequenceMatcher(None,[w[2] for w in sw],[norm(w.word) for w in hw],autojunk=False).get_matching_blocks():
        for q in range(n):
            for a,b in ((sw[i+q][0],hw[j+q].start),(sw[i+q][1],hw[j+q].end)):
                if a>p[-1] and b>=t[-1]: p.append(a); t.append(min(b,dur))
    if len(s)>p[-1]: p.append(len(s)); t.append(dur)
    return np.interp(np.arange(len(s)+1),p,t),len(p)/(2*len(sw))
for k,txt in json.load(open(ep+"/script.json")):
    f=f"{ep}/audio/{k}"
    if os.path.exists(f+".mp3"): continue
    out=[]; st=[0.]*len(txt); en=[0.]*len(txt); T=0.; r=[]
    for m in re.finditer(r"\S.*?[.?!](?=\s|$)",txt):
        s=m.group(); x,_=K.create(say(s),voice=V,speed=SP,lang="en-us"); x=np.asarray(x,np.float32)
        z=np.where(np.abs(x)>.01)[0]; x=x[max(0,z[0]-600):z[-1]+1800]; c,q=anchors(x,s); r.append(q)
        for i in range(len(s)): st[m.start()+i]=T+float(c[i]); en[m.start()+i]=T+float(c[i+1])
        gap=.34 if s[-1]=="?" else .24; x=np.concatenate([x,np.zeros(int(gap*SR),np.float32)]); out.append(x); T+=len(x)/SR
    for i in range(1,len(txt)):
        if en[i]==0: st[i]=en[i]=en[i-1]
    a=np.concatenate(out); a*=.89/np.abs(a).max()
    p=subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-b:a","192k",f+".mp3"],input=a.tobytes()); assert p.returncode==0
    json.dump({"characters":list(txt),"character_start_times_seconds":st,"character_end_times_seconds":en},open(f+".json","w"))
    print(k,round(T,1),"s 对齐率 %.2f"%min(r),flush=True)
