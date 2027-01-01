"""tts_local.py en/NAME [voice] [speed] [out_dir]: free local narration (Kokoro-82M, Apache-2.0). Same output as tts.py; sections that exist are skipped.
Sounds come from misaki, the phoneme set Kokoro was trained on (espeak's "out of" was misheard as "our"). Sentences are sent in bundles of 100-200 sounds,
because Kokoro is weak on very short lines; sentence starts are then read off the pauses in the audio, word times come from Whisper.
say.json changes the pronunciation only, never the subtitles: {regex: text}, e.g. the letter A: {"\\bA(?=,)": "[A](/ˈA/)"}.
Models: KOKORO folder with kokoro-v1.0.onnx and voices-v1.0.bin (github.com/thewh1teagle/kokoro-onnx, release model-files-v1.0). Setup: see CHANNEL.md."""
import json,os,sys,re,subprocess,difflib,warnings,numpy as np; warnings.filterwarnings("ignore")
import onnxruntime as ort
from kokoro_onnx import Kokoro
from misaki import en,espeak
from faster_whisper import WhisperModel
M=os.environ.get("KOKORO","/tmp/claude-0/s/791909806012/scratchpad/kok"); SR=24000; NT=int(os.environ.get("THREADS","4"))
ep=sys.argv[1]; V=sys.argv[2] if len(sys.argv)>2 else "af_heart"; SP=float(sys.argv[3]) if len(sys.argv)>3 else 1.0; OUT=sys.argv[4] if len(sys.argv)>4 else ep+"/audio"
o=ort.SessionOptions(); o.intra_op_num_threads=NT; K=Kokoro.from_session(ort.InferenceSession(M+"/kokoro-v1.0.onnx",o,providers=["CPUExecutionProvider"]),M+"/voices-v1.0.bin")
G=en.G2P(trf=False,british=False,fallback=espeak.EspeakFallback(british=False)); A=WhisperModel("small.en",device="cpu",compute_type="int8",cpu_threads=NT)
norm=lambda w:re.sub(r"[^a-z0-9]","",w.lower())
os.makedirs(OUT,exist_ok=True)
SAY={r"\bdives\b":"[dives](/dˈIvz/)",r"\bTürkiye\b":"[Türkiye](/tˈɜɹkijˌɛ/)",**(json.load(open(ep+"/say.json")) if os.path.exists(ep+"/say.json") else {})}   # words the misaki dictionary gets wrong, for every video ("dives" came out as "DIE-veez")
def sounds(s):
    for a,b in SAY.items(): s=re.sub(a,b,s)
    p=G(s)[0].strip(); assert "❓" not in p,s
    return p if p[-1] in ".?!" else p+s.rstrip()[-1]          # misaki drops the full stop after a single letter ("It's B.")
def bundle(S):
    """sentences → groups of about 100-200 sounds"""
    g=[]; n=0
    for i,p in enumerate(S):
        if g and (n+len(p)>210 or n>=110): n=0
        if n==0: g.append([])
        g[-1].append(i); n+=len(p)+1
    if len(g)>1 and sum(len(S[i]) for i in g[-1])<60: x=g.pop(); g[-1]+=x
    return g
def pauses(x,lo=.012,least=.09):
    """quiet stretches (start, end) in seconds"""
    w=240; r=np.sqrt(np.convolve(x**2,np.ones(w)/w,"same"))[::120]; q=np.concatenate([[0],r<lo,[0]]).astype(int); d=np.diff(q); return [(a*.005,b*.005) for a,b in zip(np.where(d==1)[0],np.where(d==-1)[0]) if (b-a)*.005>=least]
def words(x,s):
    """Whisper word times matched to the text: [(char start, char end, t0, t1)], share matched"""
    y=np.interp(np.arange(0,len(x),1.5),np.arange(len(x)),x).astype(np.float32); g,_=A.transcribe(y,language="en",word_timestamps=True,initial_prompt=s); hw=[w for q in g for w in q.words]
    sw=[(m.start(),m.end(),norm(m.group())) for m in re.finditer(r"[^\s-]+",s)]; r=[]
    for i,j,n in difflib.SequenceMatcher(None,[w[2] for w in sw],[norm(w.word) for w in hw],autojunk=False).get_matching_blocks():
        r+=[(sw[i+q][0],sw[i+q][1],hw[j+q].start,hw[j+q].end) for q in range(n)]
    return r,len(r)/len(sw)
def cuts(x,W,L,n):
    """L: (char start, char end) of each sentence in the bundle; n: number of sounds in each. Returns the pause (end of one, start of next) for every boundary, or None.
    All boundaries are matched to pauses together and in order (dynamic programming); every sentence must also get a plausible length."""
    dur=len(x)/SR; Q=pauses(x); B=len(L)-1; est=[]
    if B==0: return []
    tot=sum(n); acc=np.cumsum(n)/tot*dur
    for i in range(B):
        e0=[w[3] for w in W if L[i][0]<=w[0] and w[1]<=L[i][1]]; b1=[w[2] for w in W if L[i+1][0]<=w[0] and w[1]<=L[i+1][1]]
        est.append((max(e0)+min(b1))/2 if e0 and b1 else float(acc[i]))
    if len(Q)<B: return None
    c=lambda i,p:4*max(0,p[0]-est[i],est[i]-p[1])+.3*abs((p[0]+p[1])/2-est[i])-1.2*min(.4,p[1]-p[0]); D=np.full((B,len(Q)),np.inf); R=np.zeros((B,len(Q)),int)
    for i in range(B):
        for j in range(i,len(Q)):
            if i==0: D[i,j]=c(i,Q[j])
            else: h=int(np.argmin(D[i-1,:j])); D[i,j]=D[i-1,h]+c(i,Q[j]); R[i,j]=h
    j=int(np.argmin(D[-1])); o=[j]
    for i in range(B-1,0,-1): j=int(R[i,j]); o.append(j)
    C=[Q[j] for j in o[::-1]]; E=[0.]+[p[1] for p in C]; F=[p[0] for p in C]+[dur]; rate=sum(b-a for a,b in zip(E,F))/tot
    return C if all(.35*rate*m-.05<b-a<2.2*rate*m+.35 for a,b,m in zip(E,F,n)) else None
def speak(p): x,_=K.create(p,voice=V,speed=SP,is_phonemes=True); x=np.asarray(x,np.float32); z=np.where(np.abs(x)>.01)[0]; return x[max(0,z[0]-600):z[-1]+1800]
for k,txt in json.load(open(ep+"/script.json")):
    f=f"{OUT}/{k}"
    assert txt.rstrip()[-1] in ".?!",f"section {k} has to end with . ? or !"
    if os.path.exists(f+".mp3"): continue
    ss=[(m.start(),m.end()) for m in re.finditer(r"\S.*?[.?!](?=\s|$)",txt)]; ph=[sounds(txt[a:b]) for a,b in ss]
    st=np.zeros(len(txt)); en_=np.zeros(len(txt)); T=0.; out=[]; r=[]; alone=0; todo=bundle(ph)
    while todo:
        g=todo.pop(0); x=speak(" ".join(ph[i] for i in g)); c0=ss[g[0]][0]; W,q=words(x,txt[c0:ss[g[-1]][1]]); dur=len(x)/SR
        cut=cuts(x,W,[(ss[i][0]-c0,ss[i][1]-c0) for i in g],[len(ph[i]) for i in g])
        if cut is None: h=max(1,len(g)//2); todo[:0]=[g[:h],g[h:]]; alone+=1; continue      # pauses unclear: say it again in two halves
        r.append(q); B=[(0. if n==0 else cut[n-1][1],dur if n==len(g)-1 else cut[n][0]) for n in range(len(g))]
        for n,i in enumerate(g):
            a,b=ss[i]; t0,t1=B[n]; p=[a]; t=[t0]
            for u,v,w0,w1 in W:
                for h,d in ((u+c0,w0),(v+c0,w1)):
                    if a<h<b and t[-1]<=d<=t1 and h>p[-1]: p.append(h); t.append(d)
            p.append(b); t.append(t1); y=np.interp(np.arange(a,b+1),p,t)-t0; st[a:b]=T+y[:-1]; en_[a:b]=T+y[1:]
            x1=x[int(t0*SR):int(t1*SR)]; least=.36 if txt[b-1]=="?" else .28; gap=max(least,(B[n+1][0]-t1) if n+1<len(g) else 0); x1=np.concatenate([x1,np.zeros(int(min(gap,.62)*SR),np.float32)]); out.append(x1); T+=len(x1)/SR
    for i in range(1,len(txt)):
        if en_[i]==0: st[i]=en_[i]=en_[i-1]
    a=np.concatenate(out); a*=.89/np.abs(a).max()
    p=subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-b:a","192k",f+".mp3"],input=a.astype(np.float32).tobytes()); assert p.returncode==0
    json.dump({"characters":list(txt),"character_start_times_seconds":st.tolist(),"character_end_times_seconds":en_.tolist()},open(f+".json","w"))
    print(ep,k,round(T,1),"s matched %.2f"%min(r),f"bundles split {alone}" if alone else "",flush=True)
