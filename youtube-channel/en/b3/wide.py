"""Long 3D videos (16:9). A part is one of the Shorts again: same scene.py and lettering, but a wide camera, its own narration, the titles in a column at the left, a clock while people think.
film(parts) puts them together: python3 en/x01/film.py times | frames PART T1,T2,… [WIDTH] | plates PART | plates all | video | sheet"""
from real import *
import real
LV=dict(EASY="#63D471",MEDIUM="#FFD23F",HARD="#FF9A3D",EXTREME="#FF5C5C",IMPOSSIBLE="#C77DFF")
class Wide:
    """goes before the class of the Short: class P1(Wide,S72)"""
    SUB=""
    SRC=""; NR=1; OF=12; CUT=(); LEVEL="EASY"; THINK=4.; PW=1440; PH=810; ZOOM=2.12; SX=-.07; SY=.061; TK=.84; LG=(.55,.20)
    def __init__(s,d):
        super().__init__(d); s.W,s.H=1920,1080; lib.W,lib.H=1920,1080; f=os.path.basename(os.path.dirname(d)); s.name=f+"_"+os.path.basename(d); s.out=f"{WD}/{f}/{os.path.basename(d)}"; s.pl=s.out+"/plates"; s.scene=f"{EN}/{s.SRC}/scene.py" if s.SRC else d+"/scene.py"; s.ENV=dict(WIDE=str(s.ZOOM),WIDEX=str(s.SX),WIDEY=str(s.SY)); s._T=[]
        s.UI=[u for u in s.UI if u[1]!="tick"]+[(s.b["cd"]+j,"tick") for j in range(int(s.THINK))]
    def plate(s,t):
        """the picture with more color, like the Shorts (Blender's own pictures are a little pale)"""
        r=super().plate(t); im=r[0]; v=s.__dict__.setdefault("_vi",{})
        if id(im) not in v: len(v)>4 and v.clear(); f=skia.Surface(im.width(),im.height()); f.getCanvas().drawImage(im,0,0,skia.SamplingOptions(),skia.Paint(ColorFilter=vivid(s.SAT,s.CON))); v[id(im)]=(im,f.makeImageSnapshot())
        return (v[id(im)][1],*r[1:])
    def an(s,k): x,y=s._A[k]; return x*16/9,y*16/9
    def upr(s,x,y): k=16/9/s.ZOOM; return 960-s.SX*1920+(x-540)*k,540+s.SY*1920+(y-960)*k      # the place of an upright picture's point in the wide one
    def shade(s,*a): pass
    def captions(s,*a): pass
    def timer(s,c,t,y,w=0): pass
    def tagp(s,c,s_,x,y,sz,col,g,fg=BG): super().tagp(c,s_,x,y,sz*s.TK,col,g,fg)
    def arrow(s,c,x0,y0,x1,y1,col=YEL,a=1.,w=17): super().arrow(c,x0,y0,x1,y1,col,a,w*s.TK)
    def title(s,c,L,y=250,sz=92,a=1.,z=1.,mx=990,gap=1.12):
        if a>.01: s._T.append((y,L,sz,a,z))
    # ---- the column at the left
    X0,Y0,MX=58,262,512
    def breaks(s,p,sz):
        """lines of at most MX; a yellow phrase stays in one piece if it fits"""
        U=[]; L=[""]
        for i,q in enumerate(p.split("*")):
            if i%2 and tw(q,sz)<=s.MX: U.append("*"+q+"*")
            elif i%2: U+=["*"+w+"*" for w in q.split()]
            else: U+=[("",w) if j==0 and q[:1]!=" " and U else w for j,w in enumerate(q.split())]      # punctuation right after a yellow phrase sticks to it
        for w in U:
            if isinstance(w,tuple): L[-1]+=w[1]; continue
            if L[-1] and tw(plain(L[-1]+" "+w),sz)>s.MX: L.append(w)
            else: L[-1]=(L[-1]+" "+w).strip()
        return L
    LOW=0
    def lines(s,c,L,y,sz,a=1.,z=1.):
        G=[]; R=[]; L=[p.replace(" ...","...") for p in L]      # three dots never stand alone
        for p in L: G[-1:]=[G[-1]+" "+p] if G and p.lstrip("*")[0] not in "=+" and G[-1].rstrip("*")[-1] not in ":!." and not(p.lstrip("*")[0].isupper() and len(plain(p).split())>1) else [*G[-1:],p]      # one sentence, broken again; ~ is a space that is never broken
        for p in G: k=max(tw(plain(w),sz) for w in p.split()); q=min(sz,sz*s.MX/k); R+=[(r.replace("~"," "),q) for r in s.breaks(p,q)]
        if a>0:
            c.save(); c.translate(s.X0,y); c.scale(.9+.1*min(1,z),.9+.1*min(1,z)); Y=0
            for r,q in R:
                Y+=q*1.12; X=0
                for p,h in [(p,j%2) for j,p in enumerate(r.split("*")) if p]: text(c,p,X,Y-q*.22,q,YEL if h else "#FFFFFF",a,800,"l",out=12); X+=tw(p,q)
            c.restore()
        return y+sum(q*1.12 for _,q in R)
    def column(s,c,t):
        up=[q for q in s._T if q[0]<260]; lo=[q for q in s._T if q[0]>=260]; h=s.Y0+s.LOW
        for y,L,sz,a,z in sorted(up,key=lambda q:q[3]): h=s.lines(c,L,s.Y0,min(92,sz*.80),a,z)
        for y,L,sz,a,z in sorted(lo,key=lambda q:q[3]): s.lines(c,L,h+20,min(84,sz*.74),a,z)
    def left(s,c):
        p=skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([(0,0),(760,0)],[C4("#050A18",.80),C4("#050A18",0)])); c.drawRect(skia.Rect.MakeLTRB(0,0,760,1080),p)
    def head(s,c,t):
        g=pop(t,.12,.35); 
        if g<=0: return
        c.save(); c.translate(58,60); c.scale(g,g); w=tw("PUZZLE",50); text(c,"PUZZLE",0,52,50,"#FFFFFF",1,800,"l",out=9); text(c,str(s.NR),w+18,58,84,YEL,1,800,"l",out=11); w+=18+tw(str(s.NR),84)+22; f=34; q=tw(s.LEVEL,f)+44; rr(c,w,12,q,54,27,LV[s.LEVEL]); text(c,s.LEVEL,w+22,51,f,"#10182E",1,800,"l"); c.restore()
        n=s.OF; d=min(42,504/n); [c.drawCircle(64+j*d,160,8,P(YEL if j<s.NR else "#7F8DB5",1 if j<s.NR else .55)) for j in range(n)]
    def clock(s,c,t):
        u=t-s.cd; T=s.THINK
        if not -.15<u<T: return
        g=pop(u,-.15,.3)*(1-sm(u,T-.12,.12)); x,y,r=150,890,86; c.save(); c.translate(x,y); c.scale(max(.01,g),max(.01,g)); c.drawCircle(0,0,r+12,P("#050A18",.75)); c.drawCircle(0,0,r,P("#33467F",1,16)); p=skia.Path(); p.addArc(skia.Rect.MakeLTRB(-r,-r,r,r),-90,-360*(1-max(0,u)/T)); q=P(YEL if u<T-1 else RED,1,16); c.drawPath(p,q); m=max(1,math.ceil(T-max(0,u)-1e-6)); f=max(0,u)%1; text(c,str(m),0,34,96*(1+.15*max(0,1-f*5)),"#FFFFFF",1,800,"c"); c.restore()
    def frame(s,c,t):
        im,s._A=s.plate(t); c.drawImageRect(im,skia.Rect.MakeWH(1920,1080),skia.SamplingOptions(skia.CubicResampler.Mitchell())); s.left(c); s._T=[]; s.draw(c,t); s.column(c,t); s.head(c,t); s.clock(c,t); s.also(c,t); s.wipe(c,t)
    def also(s,c,t): pass
    def part(s):
        """this part as v.mp4 (picture only) and a.wav, both exactly n/30 s long"""
        from multiprocessing import get_context
        import show; n=len(s.F); K=12; b=[n*i//K for i in range(K+1)]; show._S=s; os.makedirs(s.out,exist_ok=True)
        with get_context("fork").Pool(4) as p: p.starmap(show._go,[(i,b[i],b[i+1],s.out) for i in range(K)],chunksize=1)
        open(s.out+"/l.txt","w").write("".join(f"file c{i:03}.mp4\n" for i in range(K))); subprocess.check_call(["ffmpeg","-v","error","-y","-f","concat","-i",s.out+"/l.txt","-c","copy",s.out+"/v.mp4"]); s.track(s.out); print(s.name,round(n/FPS,1),"s",flush=True)
    def wipe(s,c,t,D=.30):
        """a band of color goes across at the beginning and at the end of every part"""
        for u in(((t)/D+1)/2 if t<D else None,((t-s.total)/D+1)/2 if t>s.total-D else None):
            if u is None: continue
            x=-2600+u*5200; p=skia.Path(); [p.moveTo(x-1150,1080),p.lineTo(x-850,0),p.lineTo(x+1150,0),p.lineTo(x+850,1080),p.close()]; c.drawPath(p,P(YEL)); p=skia.Path(); [p.moveTo(x-1010,1080),p.lineTo(x-710,0),p.lineTo(x+1010,0),p.lineTo(x+710,1080),p.close()]; c.drawPath(p,P("#1B2C57")); text(c,"Gut vs Math",x,575,110,"#FFFFFF",1,800,"c")
def join(P_,out):
    """all parts after each other: pictures copied, sound joined with a whoosh at every joint and brought to -14 LUFS once"""
    o=f"{WD}/"+os.path.basename(out)[:-4]; X=[]; z=[0]
    for p in P_:
        n=int(p.total*FPS)*SR//FPS; a=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",p.out+"/a.wav","-f","f32le","-ac","2","-ar",str(SR),"-"]),np.float32).reshape(-1,2)[:n]; X.append(np.concatenate([a,np.zeros((n-len(a),2),np.float32)])); z.append(z[-1]+n)
    x=np.concatenate(X); u=np.arange(int(.55*SR))/SR; w=(np.convolve(np.random.default_rng(1).normal(size=len(u)),np.ones(30)/30,"same")*np.sin(np.pi*u/.55)**2*.40).astype(np.float32)
    for i in z[1:-1]: j=i-len(w)//2; x[j:j+len(w)]+=w[:,None]
    wav(o+"/all.wav",x/max(1,np.abs(x).max()/.97)); open(o+"/all.txt","w").write("".join(f"file {os.path.basename(p.out)}/v.mp4\n" for p in P_))
    subprocess.check_call(["ffmpeg","-v","error","-y","-f","concat","-i",o+"/all.txt","-i",o+"/all.wav","-filter_complex","[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]","-map","0:v","-map","[o]","-c:v","copy","-c:a","aac","-b:a","256k","-movflags","+faststart",out]); print(out,round(z[-1]/SR,1),"s"); [print(f"{int(a/SR)//60}:{int(a/SR)%60:02}",os.path.basename(p.out),p.LEVEL) for a,p in zip(z,P_)]
