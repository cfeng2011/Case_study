"""x06: 195 Countries Become Planets and EAT Each Other. Five battles out of fifty thousand, played with real gravity (sim.cpp), drawn by shaders (space.py, ../b3/orbs.py), no Blender.
Order: worlds6.py → sim → words.py script + recordings → words.py times → film.py times | look T1,T2,… [COLS] [TILE] | video | audio | speed"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+"/../b3"]
from rounds import *
from ends import Ends
from sound import Sound
class Eat(Sound,Ends,Rounds,Flat):
    FP=60; AT=AT; END=T_["END"]; SHOTS=[tuple(x) for x in T_["SHOTS"]]; DUR=T_["DUR"]
    def __init__(s,d): super().__init__(d); lips(0,"M"); s.setup(); s.ready()
    def draw(s,c,t):
        c.clear(skia.ColorBLACK); k=next((k for k,a,b in s.SHOTS if a<=t<b),s.SHOTS[-1][0]); n=int(k[1]) if k[-1].isdigit() else 0; dict(o=s.opening,e=s.ending,i=s.intro,b=s.battle,w=s.winner)[k[0]](c,t,*([n] if n else []))
        for q,a,_ in s.SHOTS[1:]:
            if q[0]=="i" or q=="end":
                u=t-a
                if -.14<u<.32: c.drawRect(skia.Rect.MakeWH(1920,1080),P("#FFFFFF",(1+u/.14)*.9 if u<0 else (1-u/.32)**2*.9))
    def video(s,only=""):
        """pieces of six seconds that stay where they are when the ending changes. only: main = everything before the ending, rest = the ending, or seconds like 314,326; KEEP=1 leaves finished pieces"""
        import show,time; from multiprocessing import get_context
        n=int(round(s.END*s.FP)); b=list(range(0,n,360))+[n]; K=len(b)-1; show._S=s; os.makedirs(s.out,exist_ok=True); cut=(TS["end"]-.2)*60; z=time.time(); want=lambda i: b[i+1]<=cut if only=="main" else b[i+1]>cut if only=="rest" else not only or any(b[i]<=float(q)*60<b[i+1] for q in only.split(",")); J=[i for i in range(K) if want(i) and not(os.environ.get("KEEP") and os.path.exists(f"{s.out}/c{i:03}.mp4"))]
        with get_context("fork").Pool(int(os.environ.get("POOL",4))) as p: p.starmap(show._go,[(i,b[i],b[i+1],s.out) for i in J],chunksize=1)
        print(len(J),"pieces drawn in",round(time.time()-z),"s",flush=True)
        if only=="main": return
        open(s.out+"/l.txt","w").write("".join(f"file c{i:03}.mp4\n" for i in range(K))); s.track(s.out); f=f"{s.d}/{s.name}.mp4"
        subprocess.check_call(["ffmpeg","-v","error","-y","-f","concat","-i",s.out+"/l.txt","-i",s.out+"/a.wav","-filter_complex","[1:a]loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.79:level=false[o]","-map","0:v","-map","[o]","-c:v","copy","-c:a","aac","-b:a","256k","-t",str(n/s.FP),"-movflags","+faststart",f]); print(f,round(n/s.FP,1))
if __name__=="__main__": Eat(D).cli()
