"""listen.py [-l] [-a] NAME…: transcribe the finished videos (voice, music and effects together) and compare word by word with script.json. Prints only the differences.
-a checks the recordings in en/NAME/audio instead, before anything is rendered.
-l uses the large model (slower, more reliable). Whatever it lists is a spelling variant or a line people may mishear: reword or re-record the latter."""
import sys,os,json,re,subprocess,difflib,numpy as np
from faster_whisper import WhisperModel
U="zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); T="0 0 twenty thirty forty fifty sixty seventy eighty ninety".split()
def say(n):
    if n<20: return U[n]
    if n<100: return T[n//10]+(" "+U[n%10] if n%10 else "")
    if n<1000: return ("a" if n//100==1 else U[n//100])+" hundred"+(" "+say(n%100) if n%100 else "")
    if 1900<=n<2000: return "nineteen "+say(n%100)
    if n<10**6: return ("a" if n//1000==1 else say(n//1000))+" thousand"+(" "+say(n%1000) if n%1000 else "")
    return ("a" if n//10**6==1 else say(n//10**6))+" million"
def norm(s):
    s=s.lower().replace(",","").replace("50/50","fifty fifty")
    for a,b in (("they're","they are"),("it's","it is"),("don't","do not"),("there's","there is"),("that's","that is"),("i'm","i am"),("you're","you are"),("everyone","every one")): s=s.replace(a,b)
    s=re.sub(r"\$(\d+)",lambda x:say(int(x[1]))+(" dollar" if x[1]=="1" else " dollars"),s)
    s=re.sub(r"\d+",lambda x:" "+say(int(x[0]))+" ",s.replace("%"," percent").replace("-"," ")); return re.sub(r"[^a-z0-9 ]","",s.replace("'","")).split()
if __name__=="__main__":
    m=WhisperModel("large-v3-turbo" if "-l" in sys.argv else "small.en",device="cpu",compute_type="int8",cpu_threads=3)
    wav=lambda f:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
    for k in [a for a in sys.argv[1:] if a not in("-l","-a")]:
        a=np.concatenate([np.append(wav(f"en/{k}/audio/{q}.mp3"),np.zeros(8000,np.float32)) for q,_ in json.load(open(f"en/{k}/script.json"))]) if "-a" in sys.argv else wav(f"en/{k}/{k}.mp4")
        h=norm(" ".join(x.text for x in m.transcribe(a,language="en",beam_size=3)[0])); said=f"en/{k}/said.txt"; t=norm(open(said).read() if "-a" not in sys.argv and os.path.exists(said) else " ".join(x for _,x in json.load(open(f"en/{k}/script.json"))))
        q=difflib.SequenceMatcher(None,t,h,autojunk=False); print(k,f"{q.ratio():.3f}",[(" ".join(t[a:b])," ".join(h[c:d])) for o,a,b,c,d in q.get_opcodes() if o!="equal"],flush=True)
