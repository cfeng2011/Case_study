"""Films drawn without Blender: a row of planets on a shining floor, called up one after the other (class Parade), and the film class Flat (no plates; 1920x1080 units, drawn at 2560x1440).
Flat commands: look T1,T2,… [COLS] [TILE] | video | audio | times"""
from saga import *
from orbs import *
import orbs,worlds
WT=worlds.T; HGT=json.load(open(WT+"heights.json")) if os.path.exists(WT+"heights.json") else {}
POT=dict(phobos=(.06,.045,.02,.6),deimos=(.06,.03,.01,1.9),amalthea=(.12,.03,.02,.2),janus=(.045,.03,.02,2.2),hyperion=(.08,.035,.02,.9),phoebe=(.02,.02,.01,.4),proteus=(.03,.025,.015,1.2),vesta=(.04,.02,.01,.1))
CLAMP=skia.TileMode.kClamp
def lerp(a,b,u): return a+(b-a)*u
def grad(x0,y0,x1,y1,st): return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(x0,y0),(x1,y1)],[C4(k,a) for k,a,_ in st],[p for _,_,p in st]))
def pchip(x,y):
    """smooth curve through points that never overshoots; flat where two neighbors are equal"""
    x,y=np.array(x,float),np.array(y,float); h=np.diff(x); d=np.diff(y)/h; m=np.zeros(len(x))
    for i in range(1,len(x)-1):
        if d[i-1]*d[i]>0: a,b=2*h[i]+h[i-1],h[i]+2*h[i-1]; m[i]=(a+b)/(a/d[i-1]+b/d[i])
    def f(t):
        t=np.clip(t,x[0],x[-1]); i=np.clip(np.searchsorted(x,t,side="right")-1,0,len(h)-1); u=(t-x[i])/h[i]; return y[i]*(1+2*u)*(1-u)**2+m[i]*h[i]*u*(1-u)**2+y[i+1]*u*u*(3-2*u)+m[i+1]*h[i]*u*u*(u-1)
    return f
class _Q(dict):
    """a film without a line called "q": the base class may still ask for it"""
    def __missing__(s,k):
        if k=="q": return s.d
        raise KeyError(k)
class Flat(Saga):
    """a Saga without pictures from Blender: draw(c,t) does everything. DUR (seconds of every recording) saves hundreds of ffprobe calls"""
    FP=30; DUR={}
    @property
    def t0(s): return s._t0
    @t0.setter
    def t0(s,v): s._t0=_Q(v); s._t0.d=0.
    @property
    def al(s): return s._al
    @al.setter
    def al(s,v): s._al=_Q(v); s._al.d=(None,[0.],[0.])
    def __init__(s,d):
        o=subprocess.check_output; D=s.DUR
        def quick(a,*b,**k):
            if a and a[0]=="ffprobe" and str(a[-1]).endswith(".mp3"):
                n=os.path.basename(a[-1])[:-4]
                if n in D: return str(D[n]).encode()
            return o(a,*b,**k)
        subprocess.check_output=quick
        try: super().__init__(d)
        finally: subprocess.check_output=o
    def frame(s,c,t): s.t=t; s.draw(c,t)
    def chunk(s,i,a,b,out):
        w,h=2560,1440; f=f"{out}/c{i:03}.mp4"; p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgra","-s",f"{w}x{h}","-r",str(s.FP),"-i","-","-c:v","libx264","-preset","veryfast","-crf","17","-threads","1","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-vf","scale=out_color_matrix=bt709",f+".part.mp4"],stdin=subprocess.PIPE); q=surf(w,h); c=q.getCanvas(); c.scale(4/3,4/3)
        for n in range(a,b): s.frame(c,n/s.FP); p.stdin.write(q.makeImageSnapshot().tobytes())
        p.stdin.close(); assert p.wait()==0; os.replace(f+".part.mp4",f)
    def video(s,only="",pool=4):
        """only: seconds like 314,326 – just the pieces that hold these moments are drawn again"""
        import show; n=int(s.total*s.FP); K=max(8,int(s.total/6)); b=[n*i//K for i in range(K+1)]; show._S=s; os.makedirs(s.out,exist_ok=True); J=[i for i in range(K) if (not only and not(os.environ.get("KEEP") and os.path.exists(f"{s.out}/c{i:03}.mp4"))) or (only and any(b[i]<=float(q)*s.FP<b[i+1] for q in only.split(",")))]; z=time.time()
        with get_context("fork").Pool(int(os.environ.get("POOL",pool))) as p: p.starmap(show._go,[(i,b[i],b[i+1],s.out) for i in J],chunksize=1)
        print(len(J),"pieces drawn in",round(time.time()-z),"s",flush=True); open(s.out+"/l.txt","w").write("".join(f"file c{i:03}.mp4\n" for i in range(K))); s.track(s.out); f=f"{s.d}/{s.name}.mp4"
        subprocess.check_call(["ffmpeg","-v","error","-y","-f","concat","-i",s.out+"/l.txt","-i",s.out+"/a.wav","-filter_complex","[1:a]loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.79:level=false[o]","-map","0:v","-map","[o]","-c:v","copy","-c:a","aac","-b:a","256k","-t",str(n/s.FP),"-movflags","+faststart",f]); print(f,round(n/s.FP,1))
    def look(s,T,cols=4,tile=640,name="look"):
        h=tile*9//16; R=-(-len(T)//cols); o=surf(cols*tile,R*h); q=surf(tile,h); c=q.getCanvas(); G=o.getCanvas(); os.makedirs(s.out,exist_ok=True)
        for i,t in enumerate(T): c.save(); c.scale(tile/1920,tile/1920); c.clear(skia.ColorBLACK); s.frame(c,t); text(c,f"{t:.1f}",1900,1066,30,"#FF66FF",1,700,"r"); c.restore(); G.drawImage(q.makeImageSnapshot(),i%cols*tile,i//cols*h)
        o.makeImageSnapshot().save(f"{s.out}/{name}.png",skia.kPNG); print(f"{s.out}/{name}.png")
    def cli(s):
        m=sys.argv[1]; A=sys.argv[2:]
        if m=="look": s.look([float(x) for x in A[0].split(",")],int(A[1]) if len(A)>1 else 4,int(A[2]) if len(A)>2 else 640)
        elif m=="video": s.video(*A[:1])
        elif m=="speed": q=surf(2560,1440); c=q.getCanvas(); c.scale(4/3,4/3); z=time.time(); T=[float(x) for x in A[0].split(",")]; [(s.frame(c,t),q.makeImageSnapshot().tobytes()) for t in T]; print(round((time.time()-z)/len(T),3),"s a picture")
        else: super().cli()
# --- the sky behind and the floor ----------------------------------------------
class Sky:
    def __init__(s,seed=3):
        rg=np.random.default_rng(seed); s.st=[(rg.uniform(0,2400,n),rg.uniform(0,800,n),rg.uniform(r0,r1,n),rg.uniform(.25,1.,n),v,rg.uniform(0,6.3,n)) for n,r0,r1,v in((210,.7,1.3,.018),(90,1.2,2.0,.035),(26,1.8,2.9,.06))]; s.ne=[(rg.uniform(0,2600),rg.uniform(40,620),rg.uniform(280,560),k) for k in range(7)]; s._c={}
    def draw(s,c,t,pan,col=("#0A0F2C","#1A1F5C","#3A2A7C"),neb=("#4B3BC9","#B23E9A","#1E7FC9"),a=1.,y1=1080):
        # the soft part is drawn small and blown up (it is most of the work at full size); a little noise against bands
        if not hasattr(s,"_lo"): s._lo=surf(480,270); rg=np.random.default_rng(1); z=np.zeros((256,256,4),np.uint8); z[...,:3]=rg.integers(0,255,(256,256,1)); z[...,3]=255; s._no=skia.Image.fromarray(z,skia.kRGBA_8888_ColorType)
        g=s._lo.getCanvas(); g.save(); g.scale(.25,.25); g.drawRect(skia.Rect.MakeWH(1920,1080),grad(0,0,0,760,((col[0],1,0),(col[1],1,.62),(col[2],1,1))))
        for x,y,r,k in s.ne: X=(x-pan*.012)%2700-400; g.drawRect(skia.Rect.MakeLTRB(X-r,y-r,X+r,y+r),skia.Paint(Shader=rad(X,y,r,((neb[k%3],.20,0),(neb[k%3],.07,.5),(neb[k%3],0,1)))))
        g.restore(); pa=skia.Paint(); pa.setAlphaf(a); c.drawImageRect(s._lo.makeImageSnapshot(),skia.Rect.MakeWH(480,y1/4),skia.Rect.MakeWH(1920,y1),skia.SamplingOptions(skia.FilterMode.kLinear),pa); c.drawRect(skia.Rect.MakeWH(1920,y1),skia.Paint(Shader=s._no.makeShader(skia.TileMode.kRepeat,skia.TileMode.kRepeat,skia.SamplingOptions(skia.FilterMode.kNearest)),Alphaf=.010*a,BlendMode=skia.BlendMode.kPlus))
        for X,Y,R,A,v,ph in s.st:
            X=(X-pan*v)%2400-200; tw_=A*(.72+.28*np.sin(t*1.9+ph))*a
            for x,y,r,q in zip(X,Y,R,tw_):
                if y<y1: c.drawCircle(float(x),float(y),float(r),skia.Paint(Color4f=skia.Color4f(1,1,1,float(q)),AntiAlias=True))
_bd={}; GAS=("jupiter","saturn","uranus","neptune")      # no mountains on gas planets
def backdrop_planet(c,name,x,y,R,ex=.55,tilt=.12,a=1.,ring=None,air=(0,0,0,0),lon=0.,blur_=0.):
    """a big dim planet far behind; drawn once, then only moved"""
    k=(name,R,ex,tilt)
    if k not in _bd:
        q=surf(int(R*6.4),int(R*3.4)); g=q.getCanvas(); g.scale(4/3,4/3); cx,cy=R*2.4,R*1.275
        def half(f):
            if not ring: return
            g.save(); g.translate(cx,cy); g.rotate(-14); g.scale(1,.26); g.clipRect(skia.Rect.MakeLTRB(-R*3,0 if f else -R*9,R*3,R*9 if f else 0),skia.ClipOp.kIntersect,True)
            for r0,r1,col,al in ring: g.drawCircle(0,0,R*(r0+r1)/2,skia.Paint(Color4f=skia.Color4f(*[int(col[i:i+2],16)/255*ex*1.25 for i in(1,3,5)],al),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=R*(r1-r0)))
            g.restore()
        half(0); h=WT+f"h_{name}.png"; f_=WT+f"w_{name}.png"; globe(g,load(f_ if os.path.exists(f_) else WT+name+".png"),cx,cy,R,lon,tilt,-.24 if ring else 0.,load(h) if os.path.exists(h) and name not in GAS else None,min(.3,HGT.get(name,0)*.5),ex,.0,(0,0,0,0),air); half(1); _bd[k]=q.makeImageSnapshot()
    im=_bd[k]; p=skia.Paint(AntiAlias=True); p.setAlphaf(a); blur_ and p.setImageFilter(skia.ImageFilters.Blur(blur_,blur_)); c.drawImageRect(im,skia.Rect.MakeXYWH(x-R*2.4,y-R*1.275,im.width()*.75,im.height()*.75),SP,p)
def floor(c,by,top=-64,col=("#39459E","#141A4B","#070A22"),a=1.):
    """from the horizon down to the lower edge"""
    y=by+top; c.drawRect(skia.Rect.MakeLTRB(0,y,1920,1080),grad(0,y,0,1080,((col[0],a,0),(col[1],a,.16),(col[2],a,1)))); c.drawRect(skia.Rect.MakeLTRB(0,y-26,1920,y+26),grad(0,y-26,0,y+26,(("#8FA2FF",0,0),("#9DB0FF",.34*a,.5),("#8FA2FF",0,1)))); c.drawLine(0,y,1920,y,P("#C9D4FF",.30*a,1.4))
def shadow(c,x,y,R,a=1.,lift=0.):
    k=1/(1+1.6*lift/max(1,R)); c.save(); c.translate(x,y+R*.02); c.scale(1,.15); c.drawCircle(0,0,R*.70*(1+.25*(1-k)),skia.Paint(Color4f=skia.Color4f(.01,.01,.06,.62*a*k),AntiAlias=True,MaskFilter=blur(R*.16))); c.restore()
# --- the row -------------------------------------------------------------------
class Item:
    def __init__(s,k,kind,d,name,sub="",w=None,**q): s.k,s.kind,s.d,s.name,s.sub,s.w=k,kind,d,name,sub,w or d; s.wake=1e9; s.ev=[]; s.x=0.; s.q=q; s.seed=sum(map(ord,k))*.37%6.28; s.im=s.hg=None
def size(d): return f"{d*1000:.0f} m" if d<1 else f"{d:.1f} km" if d<20 else f"{d:,.0f} km"
class Parade:
    """items in a row from small to big; KEYS [(second, item)] moves the camera; the item in the middle is ZOOM(t) units wide"""
    def __init__(s,items,keys,zoom,by=770,cx=890,gap=.13):
        s.I=items; s.n={q.k:i for i,q in enumerate(items)}; s.by,s.cx=by,cx; x=0.
        for a,b in zip(items,items[1:]): x+=(a.w+b.w)/2+gap*(a.w+b.w); b.x=x
        K=[]
        for t,k in keys:
            if K and t<=K[-1][0]+.02: t=K[-1][0]+.03
            K.append((t,s.n[k]))
        s.K=K; s.f=pchip([t-.06 for t,_ in K],[i for _,i in K]); L=np.array([math.log(q.d) for q in items]); w=np.exp(-.5*(np.arange(-4,5)/1.5)**2); w/=w.sum(); Lp=np.pad(L,4,mode="reflect",reflect_type="odd"); s.L=np.convolve(Lp,w,"valid"); s.fx=pchip(range(len(items)),[q.x for q in items]); s.zoom=zoom; s.T=np.arange(K[0][0]-3,K[-1][0]+40,1/60)
        i=np.array([s.f(t) for t in s.T]); px=np.array([zoom(t) for t in s.T])/np.exp(np.interp(i,range(len(L)),s.L)); X=s.fx(i); s._p=px; s._x=X; s.P=np.concatenate([[0],np.cumsum(np.diff(X)*px[:-1])]); s.order=sorted([q for q in items if q.wake<1e8],key=lambda q:q.wake)
    def cam(s,t): return float(np.interp(t,s.T,s._x)),float(np.exp(np.interp(t,s.T,np.log(s._p)))),float(np.interp(t,s.T,s.P))
    def place(s,t,m=80):
        """what can be seen: [(item, x, radius)]"""
        X,px,_=s.cam(t); o=[]
        for q in s.I:
            x=s.cx+(q.x-X)*px; r=q.w*px/2
            if x+r>-m and x-r<1920+m and r>1.6: o.append((q,x,q.d*px/2))
        return o
    def active(s,t):
        """(item called last, item called before, second of the call)"""
        a=[q for q in s.order if q.wake<=t]; return (a[-1],a[-2] if len(a)>1 else a[-1],a[-1].wake) if a else (None,None,0)
