"""Long films on one running clock: every line of the narration starts at a fixed second, every scene is a Blender file of its own that gets the time of the film.
film.py: class F(Saga) with AT (start of each line), END, SHOTS [(name, from, to)], draw(c,t). Commands: times | look T1,T2,… [COLS] [TILE] (small test pictures) | plates SHOT… | video | audio | have"""
from real import *
from multiprocessing import get_context
class Saga(Real):
    PW=1440; PH=810; SAT,CON=1.40,1.09; CALM=(.99,42.); THINK=.05; SUB=""; FOLLOW=""; AT={}; END=60.; SHOTS=[]; PAD=.0
    def __init__(s,d):
        sc=json.load(open(d+"/script.json")); D={k:float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{d}/audio/{k}.mp3"])) for k,_ in sc}; K=[k for k,_ in sc]; s.LG=(s.AT[K[0]],.0); s.HOLD={k:s.AT[m]-s.AT[k]-D[k] for k,m in zip(K,K[1:])}; s.HOLD[K[-1]]=0.; s.TAIL=s.END-s.AT[K[-1]]-D[K[-1]]; s.room=dict(s.HOLD); s.dur=D
        super().__init__(d); s.W,s.H=1920,1080; lib.W,lib.H=1920,1080; s.UI=[]; s.sh=[(k,int(round(a*FPS/4))*4,int(round(b*FPS/4))*4) for k,a,b in s.SHOTS]; s.sh[-1]=(s.sh[-1][0],s.sh[-1][1],int(s.total*FPS)); s.test=False
    def captions(s,*a): pass
    def shot(s,f): return next((q for q in s.sh if q[1]<=f<q[2]),s.sh[-1])
    def dirof(s,k): return f"{s.out}/{k}/"+("test" if s.test else "plates")
    def plate(s,t):
        f=min(int(t*FPS+1e-6),int(s.total*FPS)-1)
        if f not in s._im:
            d=s.dirof(s.shot(f)[0]); p=f"{d}/p{f:05}"
            if not os.path.exists(p+".jpg") and s.test: f0=min((int(x[1:6]) for x in os.listdir(d) if x.endswith(".jpg")),key=lambda q:abs(q-f)); p=f"{d}/p{f0:05}"
            if len(s._im)>4: s._im.clear()
            s._im[f]=(skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(open(p+".jpg","rb").read())),json.load(open(p+".json")))
        return s._im[f]
    def an(s,k): x,y=s._A[k]; return x*16/9,y*16/9
    def frame(s,c,t):
        im,s._A=s.plate(t); c.drawImageRect(im,skia.Rect.MakeWH(1920,1080),skia.SamplingOptions(skia.CubicResampler.Mitchell()),skia.Paint(ColorFilter=vivid(s.SAT,s.CON))); s.draw(c,t)
    def blend(s,k,a,b,st,keep=True,w=None,frames=None,jobs=1):
        """one shot, pictures a…b"""
        out=s.dirof(k); os.makedirs(out,exist_ok=True); w=w or s.PW; env=dict(os.environ,BEATS=s.beats(),BT=str(max(1,4//jobs)),OMP_NUM_THREADS=str(max(1,4//jobs)),**({"KEEP":"1"} if keep else {}),**({"FRAMES":",".join(map(str,frames))} if frames else {})); n=-(-(b-a)//st); J=max(1,min(jobs,n//8)) if not frames else 1; P_=[subprocess.Popen([BLP,f"{s.d}/{k.split('_')[0]}.py",out,str(a+st*(n*j//J)),str(min(b,a+st*(n*(j+1)//J))),str(st),str(w),str(s.SPP),str(s.high(w))],env=env,stdout=open(f"{out}/log{j}.txt","w"),stderr=subprocess.STDOUT) for j in range(J)]; ok=[p.wait() for p in P_]; L=[open(f"{out}/log{j}.txt").read().strip() for j in range(J)]; assert not any(ok) and all("DONE" in x for x in L),[x[-900:] for x in L]; return " | ".join([x for x in l.split("\n") if "DONE" in x][-1] for l in L)
    def render(s,k):
        """every 4th picture, calm moments in between computed, the rest from Blender"""
        _,a,b=next(q for q in s.sh if q[0]==k); z=time.time(); cv=os.environ.get("CV"); d=s.dirof(k)
        os.environ.setdefault("CALM","%g,%g"%s.CALM); J=int(os.environ.get("JOBS","1"))
        for st,m in((4,"two"),(2,"odd")): print(s.blend(k,a,b,st,jobs=J),flush=True); print(subprocess.check_output([cv,os.path.dirname(os.path.abspath(__file__))+"/between.py",d,m],text=True).strip(),flush=True)
        print(s.blend(k,a,b,1,jobs=J)); miss=[f for f in range(a,b) if not os.path.exists(f"{d}/p{f:05}.jpg")]; assert not miss,(k,len(miss),"missing"); print(k,"complete",b-a,"pictures",round(time.time()-z),"s",flush=True)
    def video(s,only=""):
        import show; n=int(s.total*FPS); miss=[f for f in range(n) if not os.path.exists(f"{s.dirof(s.shot(f)[0])}/p{f:05}.jpg")]; assert not miss,(len(miss),"pictures missing, first",miss[0]); K=48; b=[n*i//K for i in range(K+1)]; show._S=s
        with get_context("fork").Pool(4) as p: p.starmap(show._go,[(i,b[i],b[i+1],s.out) for i in range(K)],chunksize=1)
        open(s.out+"/l.txt","w").write("".join(f"file c{i:03}.mp4\n" for i in range(K))); s.track(s.out); f=f"{s.d}/{s.name}.mp4"
        subprocess.check_call(["ffmpeg","-v","error","-y","-f","concat","-i",s.out+"/l.txt","-i",s.out+"/a.wav","-filter_complex","[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]","-map","0:v","-map","[o]","-c:v","copy","-c:a","aac","-b:a","256k","-t",str(n/FPS),"-movflags","+faststart",f]); print(f,round(n/FPS,1))
    def look(s,T,cols=5,tile=640,w=720,jobs=2):
        """test pictures: renders the wanted moments small, several scenes side by side, and puts them on one sheet"""
        import shutil; s.test=True; F=sorted({int(t*FPS) for t in T}); G={}
        for f in F: G.setdefault(s.shot(f)[0],[]).append(f)
        s.beats()
        for k in G: shutil.rmtree(f"{s.out}/{k}/test",ignore_errors=True)
        from concurrent.futures import ThreadPoolExecutor as X
        with X(jobs) as x: print(list(x.map(lambda q:(q[0],s.blend(q[0],0,0,1,False,w,q[1],jobs)[-22:]),G.items())))
        h=tile*9//16; R=-(-len(F)//cols); o=surf(cols*tile,R*h); c=o.getCanvas()
        for i,f in enumerate(F): c.save(); c.translate(i%cols*tile,i//cols*h); c.scale(tile/1920,tile/1920); c.clipRect(skia.Rect.MakeWH(1920,1080)); s.frame(c,f/FPS+.001); text(c,f"{f/FPS:.1f}",960,1070,34,"#FF66FF",1,700,"c"); c.restore()
        o.makeImageSnapshot().save(s.out+"/look.png",skia.kPNG); print(s.out+"/look.png")
    def cli(s):
        m=sys.argv[1]; A=sys.argv[2:]
        if m=="times": [print(f"{k:<4}{s.AT[k]:7.2f} – {s.AT[k]+s.dur[k]:7.2f}  room {s.room[k]:5.2f} {'<<<' if s.room[k]<.12 else ''} {x[:80]}") for k,x in s.sc]; print({k:round(v,2) for k,v in s.b.items()},"\ntotal",round(s.total,2)); print(s.sh)
        elif m=="look": s.look([float(x) for x in A[0].split(",")],int(A[1]) if len(A)>1 else 5,int(A[2]) if len(A)>2 else 640)
        elif m=="plates": [s.render(k) for k in (A or [q[0] for q in s.sh])]
        elif m=="video": s.video()
        elif m=="audio": os.makedirs(s.out,exist_ok=True); s.track(s.out); print(s.out+"/a.wav")
        elif m=="have": [print(k,len([x for x in os.listdir(f"{s.out}/{k}/plates") if x.endswith('.jpg')]) if os.path.exists(f"{s.out}/{k}/plates") else 0,"of",b-a) for k,a,b in s.sh]
