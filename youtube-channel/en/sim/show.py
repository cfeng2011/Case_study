"""Puts simulation rounds into a Short (1080x1920) or into the long quiz (1920x1080, rendered at 2560x1440), 60 frames a second.
Sections per round: q (question, then countdown and run), a (answer), optional w and x. In the long video they carry the round's number: q1, a1, w1 ...
A round (rounds.py) maps video time to simulation time with knots(); its sound is made from the simulation's own events at the same moments."""
import sys,os,json,subprocess,math,re
EN=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[EN,EN+"/sim"]
import enlib,lib
from look import *
CD=2.1
def rich(c,s,x,y,sz,a=1,al="c",col=FG):
    """one line; *words* between stars are yellow"""
    parts=[(p,i%2) for i,p in enumerate(s.split("*")) if p]; w=sum(tw(p,sz) for p,_ in parts); X=x-(w/2 if al=="c" else 0)
    for p,h in parts: text(c,p,X,y,sz,YEL if h else col,a,800,"l"); X+=tw(p,sz)
def plain(s): return s.replace("*","")
HUSH=[0]      # 1 while small previews are drawn: no counters in the corner
def tag(c,big,small=None,col=FG,a=1):
    """counter in the top left corner of the scene, on a dark plate so that it stays readable"""
    if a<=0 or HUSH[0]: return
    w=max(tw(big,78),tw(small,40,600) if small else 0)+58; rr(c,20,26,w,150 if small else 100,26,"#070B16",.78*a); text(c,big,48,102,78,col,a,800,"l"); small and text(c,small,49,152,40,DIM if col==FG else col,a,600,"l")
def wrap(s,sz,mx):
    L=[""]; on=False
    for x in s.split():
        if L[-1] and tw(plain(L[-1]+" "+x),sz)>mx: L.append(("*" if on else "")+x); L[-2]+="*" if on else ""
        else: L[-1]=(L[-1]+" "+x).strip()
        on^=x.count("*")%2==1
    return L
def balance(s,sz,mx):
    """as few lines as possible, all about equally long (no single word left over)"""
    n=len(wrap(s,sz,mx)); lo,hi=mx*.4,mx
    for _ in range(14): m=(lo+hi)/2; lo,hi=(lo,m) if len(wrap(s,sz,m))==n and max(tw(plain(q),sz) for q in wrap(s,sz,m))<=mx else (m,hi)
    return wrap(s,sz,hi)
class Tm:
    def __init__(s,ep,n): s.ep=ep; s.n=n
    def start(s,k): return s.ep.t0[k+s.n]
    def stop(s,k): return s.ep.t0[k+s.n]+s.ep.al[k+s.n][1][-1]
    def has(s,k): return k+s.n in s.ep.t0
    def at(s,k,ph,off=0): return s.ep.t0[k+s.n]+s.ep.at(k+s.n,ph)+off
class Round:
    ask=""; opts=(); ans=0; opt_at=None; run=5.; hold={}; take=""; take_at=None; sim=None; name=""; SAY=(); disp=()
    def prep(s,left): """left(k,phrase): seconds from a phrase to the end of its section; may set run and hold"""
    def knots(s,T): return [(T.go,0),(T.ans,s.run)]
    def tie(s,T): s.T=T; s.K=s.knots(T)
    def u(s,t):
        K=s.K
        if t<=K[0][0]: return K[0][1]
        for (a,x),(b,y) in zip(K,K[1:]):
            if t<b: return x+(y-x)*(t-a)/(b-a)
        return K[-1][1]
    def tie2(s,T): pass
    def draw(s,c,t): s.sim.draw(c,s.u(t)); s.over(c,t)
    def stage(s,c,t):
        """the round, and in the long video its bonus, one fading into the other"""
        T=s.T; g=sm(t,T.end,.3) if T.has("y") else 0; R=skia.Rect.MakeWH(1080,1080)
        if g<1: g>0 and c.saveLayerAlpha(R,int(255*(1-g))); s.draw(c,min(t,T.end) if g>0 else t); g>0 and c.restore()
        if g>0: g<1 and c.saveLayerAlpha(R,int(255*g)); s.bonus(c,t); g<1 and c.restore()
    def over(s,c,t): pass
    def mapped(s,notes,K=None):
        """simulation times -> video times, for every passage that runs forward"""
        o=[]; K=K or s.K
        for (a,x),(b,y) in zip(K,K[1:]):
            if y>x+1e-9 and b>a: o+=[(a+(q[0]-x)*(b-a)/(y-x),*q[1:]) for q in notes if x<=q[0]<y]
        return o
    def sound(s): return s.mapped(s.sim.notes())
    MORE=(); more=""      # sections y… that only the long video has, and the line of text shown with them
    def bonus(s,c,t): pass
    def bonus_sound(s): return []
class Show(lib.Episode):
    TAIL=.45
    def __init__(s,d,rounds,vertical=True,quality=None):
        s.v=vertical; s.R=rounds; s.W,s.H=(1080,1920) if vertical else (1920,1080); s.Z=quality or 4/3; lib.W,lib.H,lib.FPS=s.W,s.H,60; s.CHAP=not vertical
        s.LEAD,s.GAP=(.12,.22) if vertical else (.35,.40); s.PAUSE={}; txt=dict(json.load(open(d+"/script.json")))
        for i,r in enumerate(rounds,1):
            n="" if vertical else str(i)
            def left(k,ph): a=json.load(open(f"{d}/audio/{k+n}.json")); return a["character_end_times_seconds"][-1]-a["character_start_times_seconds"][txt[k+n].index(ph)]
            r.hold=dict(r.hold); r.prep(left); s.PAUSE["q"+n]=CD+.1+r.run
            for k,v in r.hold.items(): s.PAUSE[k+n]=v
        super().__init__(d); s.SFX=[]; s.UI=[]
        for i,r in enumerate(rounds,1):
            n="" if vertical else str(i); T=Tm(s,n); T.q=T.start("q"); T.cd=T.stop("q")+.1; T.go=T.cd+CD; T.ans=T.go+r.run; T.end=s.total if vertical else s.t0[f"q{i+1}" if i<len(rounds) else "end"]-.05; T.opt=T.at("q",r.opt_at) if r.opt_at else T.stop("q")-1.2; T.take=T.at(*r.take_at) if r.take_at else (T.start("w") if T.has("w") else T.ans+2.5); T.last=T.end; T.has("y") and setattr(T,"end",T.start("y")-.06); r.tie(T); T.has("y") and r.tie2(T)
            s.UI+=[(T.opt+.12*j,"pop") for j in range(3)]+[(T.cd+j*CD/3,"tick") for j in range(3)]+[(T.ans,"ding")]+([] if vertical else [(T.q-.3,"whoosh")]); s.UI+=getattr(r,"extra",lambda T:[])(T)
        s.chunks()
    # ---- words on screen
    def chunks(s):
        s.caps=[]; pats=sorted((p for r in s.R for p in r.disp),key=lambda p:-len(p[0]))
        for k,x in s.sc:
            T=[]; i=0
            while i<len(x):
                if x[i].isspace(): i+=1; continue
                for a,b in pats:
                    if x[i:i+len(a)].lower()==a.lower() and not x[i+len(a):i+len(a)+1].isalnum(): j=i+len(a); m=re.match(r"[^\w\s]*",x[j:]).end(); T.append((i,b+x[j:j+m])); i=j+m; break
                else: m=re.match(r"\S+",x[i:]).end(); T.append((i,x[i:i+m])); i+=m
            T=[(s.t0[k]+s.al[k][0][i],w) for i,w in T]; g=[]; L=[]; mx=800 if s.v else 700
            for q in T:
                if g and (tw(" ".join(w for _,w in g+[q]),s.CS)>mx or g[-1][1][-1] in ".?!" or (g[-1][1][-1] in ",:" and len(g)>2)): L.append(g); g=[]
                g.append(q)
            L.append(g); end=s.t0[k]+s.al[k][1][-1]+.2; s.caps+=[(g[0][0]-.03,L[n+1][0][0]-.03 if n+1<len(L) else end,g) for n,g in enumerate(L)]
    CS=60
    def captions(s,c,t,x,y,sz):
        for a,b,g in s.caps:
            if a<=t<b:
                sp=tw(" ",sz); ws=[tw(w,sz) for _,w in g]; X=x-(sum(ws)+sp*(len(g)-1))/2
                for i,(q,w) in enumerate(g): on=t>=q and (i+1==len(g) or t<g[i+1][0]); text(c,w,X,y,sz,YEL if on else FG,1,800,"l",out=7); X+=ws[i]+sp
                break
    def pill(s,c,x,y,w,h,j,r,t,big):
        T=r.T; g=pop(t,T.opt+.12*j)
        if g<=0: return
        ok=j==r.ans; hot=ok and t>=T.ans; al=1 if ok or t<T.ans else 1-.74*sm(t,T.ans,.3); z=g*(1+.08*max(0,math.sin((t-T.ans)*9))*math.exp(-(t-T.ans)*3) if hot else g and 1)
        c.save(); c.translate(x+w/2,y+h/2); c.scale(g*(z/g if hot else 1),g*(z/g if hot else 1)); c.translate(-w/2,-h/2); rr(c,0,0,w,h,h/2,TEAL if hot else "#1D2B52",al); hot or rr(c,0,0,w,h,h/2,"#5870AD",al,3); R=h*.33; c.drawCircle(h/2,h/2,R,P(BG if hot else YEL,al)); text(c,"ABC"[j],h/2,h/2+R*.42,R*1.2,TEAL if hot else BG,al); m=w-h*1.18; f=fit(r.opts[j],big,800,m); text(c,r.opts[j],h*.95+(m)/2-4,h/2+f*.35,f,BG if hot else FG,al); c.restore()
    def bar(s,c,x,y,w,t,T):
        u=(t-T.cd)/CD
        if 0<=u<1: rr(c,x,y,w,12,6,"#22335E"); rr(c,x,y,max(12,w*(1-u)),12,6,YEL if u<.7 else RED)
    def right(s,c): p=skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([(1080,0),(1030,0)],[C4("#0A0E1B",1),C4("#0A0E1B",0)])); c.drawRect(skia.Rect.MakeLTRB(1030,0,1080,1080),p)
    def takeline(s,c,x,y,mx,sz,r,t,rows=1):
        z=r.T.has("y") and r.more and t>=r.T.end; a=e(t,r.T.end+.1,.3) if z else e(t,r.T.take,.3); txt=r.more if z else r.take
        if a<=0 or not txt: return
        L=balance(txt,sz,mx); [rich(c,q,x,y+i*sz*1.15,min(sz,fit(plain(q),sz,800,mx)),a,col=YEL) for i,q in enumerate(L)]
    # ---- frames
    def frame(s,c,t):
        if s.v: s.vertical(c,t)
        else: s.wide(c,t)
    def edges(s,c,w,h):   # soft edge above and below the square
        for y0,y1 in((0,46),(h,h-46)): p=skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([(0,y0),(0,y1)],[C4("#0A0E1B",1),C4("#0A0E1B",0)])); c.drawRect(skia.Rect.MakeLTRB(0,min(y0,y1),w,max(y0,y1)),p)
    Y0=470
    def vertical(s,c,t):
        r=s.R[0]; T=r.T; back(c,1080,1920); c.save(); c.translate(0,s.Y0); c.clipRect(skia.Rect.MakeWH(1080,1080)); r.stage(c,t); s.edges(c,1080,1080); c.restore()
        L=r.ask.split("\n"); n=len(L); [rich(c,q,540,232+i*88-(n-2)*44,fit(plain(q),74,800,1010)) for i,q in enumerate(L)]
        gone=sm(t,T.take-.05,.25) if r.take else 0
        if gone<1:
            c.saveLayerAlpha(None,int(255*(1-gone))); [s.pill(c,28+j*346,362,332,92,j,r,t,44) for j in range(3)]; s.bar(c,28,466,1024,t,T); c.restore()
        s.takeline(c,540,430,1000,58,r,t); s.captions(c,t,540,1500,s.CS); text(c,"Gut vs Math",540,132,30,DIM,.9,600)
    def wide(s,c,t):
        back(c,1920,1080); k=[q for q,_ in s.sc if t>=s.t0[q]-.12 or q==s.sc[0][0]][-1]
        if k=="intro": s.intro(c,t); return
        if k=="end": s.outro(c,t); return
        i=int(re.sub(r"\D","",k)); r=s.R[i-1]; T=r.T; a=min(e(t,T.q-.12,.35),1-sm(t,T.last-.22,.2)); a<1 and c.saveLayerAlpha(None,int(255*a)); c.save(); c.clipRect(skia.Rect.MakeWH(1080,1080)); r.stage(c,t); s.right(c); c.restore()
        X,WW=1128,744; c.drawCircle(X+36,78,36,P(YEL)); text(c,str(i),X+36,95,44,BG); text(c,r.name,X+92,96,46,FG,1,800,"l"); n=len(s.R); [c.drawCircle(X+8+j*(WW-16)/(n-1),146,7,P(TEAL if j<i-1 or (j==i-1 and t>T.ans) else YEL if j==i-1 else "#2A3B69")) for j in range(n)]
        L=[q for p_ in r.ask.split("\n") for q in balance(p_,58,WW)]; L=L if len(L)<4 else balance(r.ask.replace("\n"," "),58,WW); [rich(c,q,X,236+j*70,58,1,"l") for j,q in enumerate(L)]; y=236+len(L)*70-20
        for j in range(3): s.pill(c,X,y+j*112,WW,94,j,r,t,48)
        s.bar(c,X,y+346,WW,t,T); s.takeline(c,X+WW/2,y+430,WW,54,r,t); s.captions(c,t,X+WW/2,1030,42); a<1 and c.restore()
    def intro(s,c,t): pass
    def outro(s,c,t): pass
    # ---- sound: voice, the simulation's notes (quieter under the voice), interface sounds, a soft pad
    def track(s,out):
        n=int(s.total*SR); v=np.zeros(n+2*SR,np.float32)
        for k,_ in s.sc: y=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f"{s.d}/audio/{k}.mp3","-f","f32le","-ac","1","-ar",str(SR),"-"]),np.float32); i=int(s.t0[k]*SR); v[i:i+len(y)]+=y*getattr(s,"VG",{}).get(k,1.)
        v=v[:n]; loud=np.abs(v)>.02; v=v*(.16/max(1e-6,math.sqrt((v[loud]**2).mean()))); q=np.convolve(np.add.reduceat(np.abs(v),np.arange(0,n,480)),np.ones(25)/25,"same")/480; duck=1-.62*np.clip(np.interp(np.arange(n),np.arange(len(q))*480,q)/.05,0,1)
        ev=[z for r in s.R for z in r.sound() if r.T.q-.2<=z[0]<r.T.end]+[z for r in s.R if r.T.has("y") for z in r.bonus_sound() if r.T.end<=z[0]<r.T.last]+s.extra_sound(); x=mix(s.total,ev)*s.SIMVOL*duck[:,None].astype(np.float32); ui=[]
        for a,k in s.UI:
            if k=="tick": ui.append((a,"tick",1500.,.55,0))
            elif k=="pop": ui.append((a,"mar",523.25,.35,0))
            elif k=="ding": ui+=[(a,"bell",f,.42,0) for f in(659.25,880.,1318.5)]
            elif k=="go": ui.append((a,"bell",1046.5,.5,0))
        x=x+mix(s.total,ui)*.8; R=np.random.default_rng(1); u=np.arange(int(.45*SR))/SR; wh=(np.convolve(R.normal(size=len(u)),np.ones(30)/30,"same")*np.sin(np.pi*u/.45)**2*.42).astype(np.float32)
        for a,k in s.UI:
            if k=="whoosh": i=int(max(0,a)*SR); m=min(len(wh),n-i); m>0 and x.__setitem__(slice(i,i+m),x[i:i+m]+wh[:m,None])
        b=s.bed(n)
        if b is not None: x[:n]+=b*(.35+.65*duck[:,None]).astype(np.float32)
        if s.PAD:
            lib.music(out+"/m.wav",s.total); m=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",out+"/m.wav","-f","f32le","-ac","1","-ar",str(SR),"-"]),np.float32)[:n]; x[:len(m)]+=m[:,None]*s.PAD
        y=v[:,None]+x[:n]; y=y/max(1,np.abs(y).max()/.95); wav(out+"/a.wav",y); return ev
    SIMVOL,PAD=.62,.045
    def bed(s,n):
        """background noise (n,2), like rain"""
        return None
    def extra_sound(s): return []
    def chunk(s,i,a,b,out):
        w,h=int(s.W*s.Z),int(s.H*s.Z); p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgra","-s",f"{w}x{h}","-r","60","-i","-","-c:v","libx264","-preset","veryfast","-crf","17" if s.v else "18","-threads","1","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-vf","scale=out_color_matrix=bt709",f"{out}/c{i:03}.mp4"],stdin=subprocess.PIPE); f=surf(w,h); c=f.getCanvas(); c.scale(s.Z,s.Z)
        for n in range(a,b): s.frame(c,n/60); p.stdin.write(f.makeImageSnapshot().tobytes())
        p.stdin.close(); assert p.wait()==0
    def video(s,only=""):
        """only: seconds like 314,326 – renders just the pieces that hold these moments again and keeps the others"""
        from multiprocessing import get_context
        out=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work")+"/"+s.name; os.makedirs(out,exist_ok=True); n=int(s.total*60); K=12 if s.v else 64; b=[n*i//K for i in range(K+1)]; global _S; _S=s
        J=[i for i in range(K) if not only or any(b[i]<=float(q)*60<b[i+1] for q in only.split(","))]
        with get_context("fork").Pool(4) as p: p.starmap(_go,[(i,b[i],b[i+1],out) for i in J],chunksize=1)
        open(out+"/l.txt","w").write("".join(f"file c{i:03}.mp4\n" for i in range(K))); s.track(out); f=f"{s.d}/{s.name}.mp4"
        subprocess.check_call(["ffmpeg","-v","error","-y","-f","concat","-i",out+"/l.txt","-i",out+"/a.wav","-filter_complex","[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]","-map","0:v","-map","[o]","-c:v","copy","-c:a","aac","-b:a","256k","-t",str(s.total),"-movflags","+faststart",f])
        if s.CHAP: m=json.load(open(s.d+"/meta.json"))["chapters"]; z=lambda k:0 if k==s.sc[0][0] else int(s.t0[k]); open(s.d+"/chapters.txt","w").write("\n".join(f"{z(k)//60}:{z(k)%60:02} {x}" for k,x in m.items())+"\n")
        print(f,round(s.total,1))
    def strip(s,out,T,cols=6,tw_=None):
        w,h=s.W,s.H; q=tw_ or (300 if s.v else 640); th=q*h//w; f=surf(w,h); g=surf(cols*q,-(-len(T)//cols)*th); G=g.getCanvas()
        for i,t in enumerate(T): s.frame(f.getCanvas(),t); G.drawImageRect(f.makeImageSnapshot(),skia.Rect.MakeWH(w,h),skia.Rect.MakeXYWH(i%cols*q,i//cols*th,q,th),SM); text(G,f"{t:.1f}",i%cols*q+6,i//cols*th+18,15,"#FF66FF",1,600,"l")
        g.makeImageSnapshot().save(out,skia.kPNG)
    def cli(s,thumb=None):
        m=sys.argv[1]
        if m=="video": s.video(*sys.argv[2:3])
        elif m=="strip": s.strip(sys.argv[2],[float(x) for x in sys.argv[3].split(",")],int(sys.argv[4]) if len(sys.argv)>4 else 6)
        elif m=="sheet": n=int(sys.argv[3]) if len(sys.argv)>3 else 24; s.strip(sys.argv[2],[s.total*(i+.5)/n for i in range(n)],int(sys.argv[4]) if len(sys.argv)>4 else 8)
        elif m=="times": print(round(s.total,2)); [print(f"{k:<6}{s.t0[k]:7.2f}–{s.t0[k]+s.al[k][1][-1]:6.2f}  {x[:80]}") for k,x in s.sc]; [print(r.name or type(r).__name__,"cd",round(r.T.cd,2),"go",round(r.T.go,2),"ans",round(r.T.ans,2),"run",round(r.run,2)) for r in s.R]
        elif m=="audio": out=os.environ["WORK"]+"/"+s.name; os.makedirs(out,exist_ok=True); s.track(out); print(out+"/a.wav")
        elif m=="thumb": f=surf(1280,720); thumb(f.getCanvas()); f.makeImageSnapshot().save(s.d+"/thumbnail.png",skia.kPNG)
class Quiz(Show):
    """the long video: intro with a teaser scene and a wall of all rounds, the rounds, outro. HEAD: question shown beside the teaser; WALL: simulation time shown in the wall for each round."""
    HEAD=("",""); TEASE=7; WALL=(); FROM="simulations"
    def __init__(s,d,rounds,quality=None): super().__init__(d,rounds,vertical=False,quality=quality); s.w0=s.t0["intro"]+s.at("intro",s.FROM)-.35; s.first=s.R[0].T.q-.12; s.SCENES=[]
    def tile(s,c,i,t,x,y,z,a=1,lab=None,w=0):
        """one round, small, playing by itself (w: wider than high)"""
        w=w or z; r=s.R[i]; c.save(); c.translate(x,y); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeWH(w,z),22,22),True); a<1 and c.saveLayerAlpha(None,int(255*a)); c.drawRect(skia.Rect.MakeWH(w,z),P("#0D1428")); c.save(); c.translate((w-z)/2,0); c.scale(z/1080,z/1080); HUSH[0]=1; s.WALL[i](r,c,t); HUSH[0]=0; c.restore(); a<1 and c.restore(); c.restore(); rr(c,x,y,w,z,22,"#5870AD",a,3); c.drawCircle(x+38,y+38,27,P(YEL,a)); text(c,str(i+1),x+38,y+51,36,BG,a)
        if lab: rr(c,x+3,y+z-62,w-6,59,20,"#070B16",.86*a); text(c,lab,x+w/2,y+z-22,fit(lab,34,800,w-30),TEAL,a)
    def wall(s,c,t,t0,lab=False,h=1080):
        for i in range(len(s.R)): g=pop(t,t0+.07*i,.4); x,y,w,z=s.cell(i,h); g>0 and (c.save(),c.translate(x+w/2,y+z/2),c.scale(g,g),c.translate(-x-w/2,-y-z/2),s.tile(c,i,t-t0,x,y,z,1,s.R[i].opts[s.R[i].ans] if lab else None,w),c.restore())
    def cell(s,i,h=1080):
        """x, y, width, height of tile i: 2 rows of 4 squares, or 3 rows of 4 wide tiles for 12 rounds"""
        if len(s.R)>8: z,w=308,452; return 23+i%4*(w+22),16+i//4*(z+18),w,z
        z=(1920-5*30)/4; return 30+i%4*(z+30),(h-2*z-30)/2-30+i//4*(z+30),z,z
    def intro(s,c,t):
        a=1-sm(t,s.first-.25,.25); a<1 and c.saveLayerAlpha(None,int(255*a))
        if t<s.w0: s.tease(c,t); s.captions(c,t,1500,1030,42)
        else: s.wall(c,t,s.w0); s.captions(c,t,960,1040,46)
        a<1 and c.restore()
    def outro(s,c,t): s.wall(c,t,s.t0["end"]-.1,True); s.captions(c,t,960,1040,46)
def _go(*a): _S.chunk(*a)
