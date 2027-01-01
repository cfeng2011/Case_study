"""x21: every country in the world is poured into ten boxes, from Italy to the Pacific - real shapes, real size, real physics
Order: words.py script + recordings, words.py times > film.py times | look T1,T2,… [COLS] [TILE] | video | audio | speed"""
import sys,os; H_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H_,H_+"/../b3",H_+"/../x06",H_+"/../sim"]
import words
try: from scenes21b import *; Scenes=SceneB
except ImportError as e_:
    if "scenes21b" not in str(e_): raise
    from scenes21a import *; Scenes=Stage
from parade import Flat
try: from sound21 import Sound
except ImportError as e_:
    if "sound21" not in str(e_): raise
    class Sound: pass
class Game(Sound,Scenes,Flat):
    FP=60; AT=AT; END=END; SHOTS=[tuple(x) for x in T_["SHOTS"]]; DUR=DUR
    def __init__(s,d): super().__init__(d); s.setup()
    def video(s,only="",pool=4):
        """pieces of exactly six seconds; only = "A-B": just draw the pieces between these seconds; KEEP=1 keeps what is there"""
        import show,time; from multiprocessing import get_context; n=int(s.total*s.FP); m=6*s.FP; K=-(-n//m); show._S=s; os.makedirs(s.out,exist_ok=True); lo,hi=(float(x) for x in only.split("-")) if only else (0,1e9); J=[i for i in range(K) if lo<=i*6<hi and not(os.environ.get("KEEP") and os.path.exists(f"{s.out}/c{i:03}.mp4"))]; z=time.time()
        s.warm()
        with get_context("fork").Pool(int(os.environ.get("POOL",pool)),maxtasksperchild=3) as p: p.starmap(show._go,[(i,i*m,min(n,i*m+m),s.out) for i in J],chunksize=1)
        print(len(J),"pieces drawn in",round(time.time()-z),"s",flush=True)
        if only: return
        open(s.out+"/l.txt","w").write("".join(f"file c{i:03}.mp4\n" for i in range(K))); s.track(s.out); f=f"{s.d}/{s.name}.mp4"
        subprocess.check_call(["ffmpeg","-v","error","-y","-f","concat","-i",s.out+"/l.txt","-i",s.out+"/a.wav","-filter_complex","[1:a]loudnorm=I=-14:TP=-2.5:LRA=11,aresample=48000,alimiter=limit=0.70:level=false[o]","-map","0:v","-map","[o]","-c:v","copy","-c:a","aac","-b:a","256k","-t",str(n/s.FP),"-movflags","+faststart",f]); print(f,round(n/s.FP,1))
    def warm(s):
        """everything that many pictures share is made once, before the workers start"""
        z=surf(64,36); g=z.getCanvas(); g.scale(64/1920,64/1920)
        for n in RO21:
            for q in(("aus","usa") if n=="race" else (n,)): B=s.box(q,*(RA_ if q=="aus" else RU_)) if n=="race" else s.box(q); B.art; B.ims()
        for a_ in(1.,8.,12.,22.,85.,166.,325.,345.,355.): s.draw(g,a_)
        s.pieces(); s.plan_home()
    def draw(s,c,t):
        M_=c.getTotalMatrix(); s.m0=math.hypot(M_.getScaleX(),M_.getSkewY()); c.clear(skia.ColorBLACK); k=max(0,next((i for i in range(len(STG)) if STG[i][2]<=t<STG[i][3]),len(STG)-1)); N,sc,a,b=STG[k]; getattr(s,"do_"+N)(c,t,a,b)
if __name__=="__main__": Game(H_).cli()
