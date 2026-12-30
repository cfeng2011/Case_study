"""The simulations. Each one is computed once from physics or its own rules, cached, and drawn from the cached states, so a frame at time t is always the same.
A scene has: dur (seconds of the run), draw(c,t) in a 1080x1080 square, notes() for the sound, facts (numbers that the script may quote)."""
import sys,os,inspect,hashlib; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from look import *; from phys import World,Rev,WORK,lib; import ctypes
CX=CY=540
class Sim:
    name=""; dur=10; FPS=60
    def __init__(s,**k):
        s.k={**getattr(s,"K",{}),**k}; src=inspect.getsource(type(s).compute)+repr(sorted(s.k.items()))+open(HERE+"/core.cpp").read()+open(HERE+"/phys.py").read(); f=f"{WORK}/simcache/{type(s).__name__}_{hashlib.md5(src.encode()).hexdigest()[:10]}.npz"
        if not os.path.exists(f): os.makedirs(os.path.dirname(f),exist_ok=True); d=s.compute(**s.k); np.savez(f+".tmp.npz",**d); os.replace(f+".tmp.npz",f)
        z=np.load(f,allow_pickle=False); s.d={k:z[k] for k in z.files}; s.setup()
    def setup(s): pass
    def notes(s): return []
    def fr(s,t,n): return int(max(0,min(n-1,round(t*s.FPS))))
# ---------------------------------------------------------------- one ball, doubling every second
class Fill(Sim):
    """One ball splits in two every second. After 10 seconds, 1,024 balls fill the ring."""
    R=478; r=13.75; G=10; dur=12
    def compute(s):
        w=World(2**s.G,g=(0,1500),e=.35,mu=.25,sub=10,iters=5,evth=260,drag=.9); w.ring(CX,CY,s.R); w.add(CX-150,CY-330,s.r,240,0); N=2**s.G; hue=np.zeros(N,np.float32); born=np.zeros(N,np.float32); par=np.zeros(N,int); X=[]; Rr=[]; n=[]; E=[]; rg=np.random.default_rng(5); w.im[:]=1.
        for f in range(int(s.dur*60)):
            if f and f%60==0 and f//60<=s.G:
                g=f//60; m=w.n; a=rg.uniform(0,2*np.pi,m)
                for i in range(m): j=w.add(*(w.x[i]+s.r*.7*np.array([np.cos(a[i]),np.sin(a[i])])),s.r,*w.v[i],m=1); hue[j]=hue[i]+.5**g*.98; born[j]=born[i]=f; w.v[j]+=45*np.array([np.cos(a[i]),np.sin(a[i])]); w.v[i]-=45*np.array([np.cos(a[i]),np.sin(a[i])])
            u=np.clip((f-born[:w.n])/38,0,1); w.r[:w.n]=s.r*(.72+.28*u*u*(3-2*u)) if f>=60 else s.r; q=w.step(); X.append(w.x.copy()); Rr.append(w.r.copy()); n.append(w.n); E+=[(*[float(z) for z in (h["t"],h["x"],h["s"])],w.n) for h in q[:60]]
        return dict(X=np.array(X,np.float32),R=np.array(Rr,np.float32),n=np.array(n),hue=hue,E=np.array(E,np.float32))
    def setup(s): s.col=rain(s.d["hue"]+.08,.70); s.facts=dict(at5=2**5/2**10,at9=2**9/2**10,balls=2**10)
    def draw(s,c,t):
        f=s.fr(t,len(s.d["n"])); n=int(s.d["n"][f]); c.drawCircle(CX,CY,s.R+7,P("#0D1428")); c.drawCircle(CX,CY,s.R+7,P("#C9D4F5",.95,8)); z=1+.35*max(0,1-(t%1)/.22)*(1 if 1<=t<11 else 0); balls(c,s.d["X"][f,:n],s.d["R"][f,:n]*(z if n<140 else 1),s.col[:n])
    def notes(s):
        o=[]; rg=np.random.default_rng(2)
        for g in range(1,s.G+1):
            m=min(26,2**(g-1)+1); o+=[(g+.018*i*(1 if m<9 else .5),"mar",note(4+g//2+(i*3)%9),.55*(.5+.5/math.sqrt(m)),float(rg.uniform(-.7,.7))) for i in range(m)]
        for t,x,v,n in s.d["E"]:
            if n<=64: o.append((float(t),"mar",note(int(x/110)),min(.5,v/2500)*(.8 if n<9 else .35),(x-540)/540))
        return o
# ---------------------------------------------------------------- scramble a painting, then run every ball backwards
def paint(f,nx,ny,sat=1.3,gain=1.42,lift=26):
    """average colours of a picture on an nx × ny grid -> 0xAARRGGBB"""
    im=skia.Image.open(f"{HERE}/img/{f}").convert(colorType=skia.kRGBA_8888_ColorType).toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3].astype(float); h,w=im.shape[:2]; o=np.zeros((ny,nx,3))
    for j in range(ny):
        for i in range(nx): o[j,i]=im[j*h//ny:max(j*h//ny+1,(j+1)*h//ny),i*w//nx:max(i*w//nx+1,(i+1)*w//nx)].mean((0,1))
    g=o.mean(2,keepdims=True); o=np.clip((g+(o-g)*sat)*gain+lift,0,255).astype(np.uint32); return 0xFF000000|(o[...,0]<<16)|(o[...,1]<<8)|o[...,2]
class Mona(Sim):
    """4,704 balls form the Mona Lisa, scramble, and are run backwards: once exactly, once with a single ball moved by 2^-32 of a pixel."""
    NX,NY,GAP,SIG=56,84,10.4,10.1; K=dict(T=8.0,v=380.)
    def compute(s,T,v):
        n=s.NX*s.NY; rg=np.random.default_rng(7); i,j=np.meshgrid(np.arange(s.NX),np.arange(s.NY)); x=np.stack([540+(i.ravel()-(s.NX-1)/2)*s.GAP,540+(j.ravel()-(s.NY-1)/2)*s.GAP],1).astype(float); q=rg.normal(size=(n,2))*v; q-=q.mean(0); F=int(T*60); r=Rev(x,q,s.SIG); a0=r.a.copy(); b0=r.b.copy(); A=[r.x]
        for f in range(F): r.step(); A.append(r.x)
        r.flip(); keep=(r.a.copy(),r.b.copy()); B=[r.x]
        for f in range(F): r.step(); B.append(r.x)
        exact=int((r.b!=a0).sum()+(r.a!=b0).sum()); r.a,r.b=keep[0].copy(),keep[1].copy(); k=int(np.argmin(((r.b/r.Q-540)**2).sum(1))); r.b[k,0]+=1; C_=[r.x]
        for f in range(F): r.step(); C_.append(r.x)
        return dict(A=np.array(A),B=np.array(B),C=np.array(C_),wrong=np.array(exact),moved=np.array(k))
    def setup(s): s.col=paint("mona_lisa.jpg",s.NX,s.NY,1.12,1.30,20).ravel(); s.T=s.k["T"]; d=np.hypot(*(s.d["C"][-1]-s.d["A"][0]).T); s.facts=dict(bits_wrong=int(s.d["wrong"]),balls=len(s.col),hair_px=2.0**-32,mean_miss_px=float(d.mean()),still_home=float((d<5).mean())); s.dur=3*s.T
    def draw(s,c,t,run=None):
        """0..T scramble, T..2T exactly backwards, 2T..3T backwards with one ball moved"""
        k=min(2,int(max(0,t)//s.T)) if run is None else run; X=s.d["ABC"[k]]; u=t-k*s.T if run is None else t; f=s.fr(u,len(X)); rr(c,20,20,1040,1040,26,"#0D1428"); rr(c,20,20,1040,1040,26,"#5E74AD",.9,5); balls(c,X[f],s.SIG/2,s.col,shine=False)
# ---------------------------------------------------------------- 1,000 double pendulums, almost alike
class Pend(Sim):
    """1,000 double pendulums; each starts a millionth of a degree further than the one before (Runge-Kutta, 1/960 s, no friction)."""
    K=dict(n=1000,a1=128.,a2=-12.,step=1e-6,T=24.); dur=24; L=250; PY=470
    def compute(s,n,a1,a2,step,T):
        g=9.81; q=np.zeros((4,n)); q[0]=np.radians(a1)+np.radians(step)*np.arange(n); q[1]=np.radians(a2); h=1/960
        def f(q):
            a,b,u,v=q; d=a-b; sd,cd=np.sin(d),np.cos(d); D=3-np.cos(2*d); return np.stack([u,v,(-3*g*np.sin(a)-g*np.sin(a-2*b)-2*sd*(v*v+u*u*cd))/D,2*sd*(2*u*u+2*g*np.cos(a)+v*v*cd)/D])   # equal masses, both rods 1 m
        E=lambda q:-2*g*np.cos(q[0])-g*np.cos(q[1])+q[2]**2+.5*q[3]**2+q[2]*q[3]*np.cos(q[0]-q[1]); e0=E(q); A=[q[:2].copy()]
        for i in range(int(T*60)):
            for _ in range(16): k1=f(q); k2=f(q+h/2*k1); k3=f(q+h/2*k2); k4=f(q+h*k3); q=q+h/6*(k1+2*k2+2*k3+k4)
            A.append(q[:2].copy())
        return dict(A=np.array(A,np.float32),drift=np.abs(E(q)-e0).max())
    def setup(s):
        A=s.d["A"]; x1=np.sin(A[:,0]); y1=np.cos(A[:,0]); s.P1=np.stack([x1,y1],-1); s.P2=s.P1+np.stack([np.sin(A[:,1]),np.cos(A[:,1])],-1); w=s.P2.std(1).max(1); s.spread=w; s.split=float(np.argmax(w>.1)/60); s.facts=dict(split_s=s.split,energy_drift=float(s.d["drift"])); s.col=[skia.ColorSetA(int(v),62) for v in rain(np.linspace(0,.86,A.shape[2]),.8)]
    def draw(s,c,t):
        f=s.fr(t,len(s.P1)); O=np.array([540,s.PY]); a=O+s.L*s.P1[f]; b=O+s.L*s.P2[f]; w=float(s.spread[f]); tight=w<.004; al=int(255*max(.30,1-.75*max(0,w-.25))); p=skia.Paint(AntiAlias=True,StrokeWidth=13 if tight else 4 if w<.3 else 2.6); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeCap(skia.Paint.kRound_Cap); n=len(a)
        for i in ([0] if tight else range(n)): p.setColor(skia.ColorSetA(s.col[i],al)); c.drawLine(540,s.PY,*map(float,a[i]),p); c.drawLine(*map(float,a[i]),*map(float,b[i]),p)
        m=np.arange(0,n,2); r=26-18*min(1,w/.5); balls(c,b[m],r,rain(m/n*.86,.72),shine=tight or w>.6); c.drawCircle(540,s.PY,13,P(FG))
        if tight: balls(c,a[:1],20,np.array([0xFFFFFFFF],np.uint32))
    def notes(s):   # one note whenever the leading pendulum tip passes the lowest or highest point; more voices as they part
        o=[]; Y=s.P2[:,::50,1]; X=s.P2[:,::50,0]
        for i in range(Y.shape[1]):
            y=Y[:,i]; z=np.nonzero((y[1:-1]>y[:-2])&(y[1:-1]>=y[2:]))[0]+1
            for f in z:
                if i==0 or s.spread[f]>.03: o.append((f/60,"soft" if i else "mar",note(5+int((i*7)%11)),(.6 if i==0 else .16),float(np.clip(X[f,i]/2,-1,1))))
        return o
# ---------------------------------------------------------------- blocks that count out pi
class Clack(Sim):
    """A big block slides into a small one next to a wall, no friction, perfect bounces. The number of hits spells pi."""
    K=dict(ratio=1000000); W1,W2,XW=110,350,70
    def compute(s,ratio):
        from fractions import Fraction
        x1,x2=230.,760.; m,M=1.,float(ratio); v1,v2=0.,-150.; t=0.; T=[0.]; S=[(x1,x2,v1,v2)]; k=[0]
        while True:   # x1, x2: left edges, measured from the wall
            tb=(x2-x1-s.W1)/(v1-v2) if v1>v2 else np.inf; tw_=x1/-v1 if v1<0 else np.inf; d=min(tb,tw_)
            if not np.isfinite(d): break
            t+=d; x1+=v1*d; x2+=v2*d
            if tb<tw_: v1,v2=((m-M)*v1+2*M*v2)/(m+M),((M-m)*v2+2*m*v1)/(m+M); k.append(1)
            else: v1=-v1; x1=0.; k.append(2)
            T.append(t); S.append((x1,x2,v1,v2))
        return dict(T=np.array(T),S=np.array(S),k=np.array(k))
    def setup(s): s.W2=int(110+40*math.log10(s.k["ratio"])); s.N=len(s.d["T"])-1; s.facts=dict(hits=s.N,pi_digits=int(math.pi*math.sqrt(s.k["ratio"]))); s.mid=float(np.median(s.d["T"][1:])); s.dur=s.mid+5
    def at(s,t): i=int(np.searchsorted(s.d["T"],t,"right")-1); i=max(0,i); x1,x2,v1,v2=s.d["S"][i]; u=t-s.d["T"][i]; return x1+v1*u,x2+v2*u,i
    def when(s,n): """time of hit n"""; return float(s.d["T"][min(n,s.N)])
    def draw(s,c,t,lab=("1 kg",None),y=800):
        x1,x2,n=s.at(t); X=s.XW; rr(c,X-26,y-460,26,460,6,"#7F92C8"); [c.drawLine(X-26,y-440+i*46,X-60,y-406+i*46,P("#4A5C90",1,6)) for i in range(10)]; c.drawLine(X-60,y+4,2400,y+4,P("#7F92C8",1,8)); hot=n and t-s.d["T"][n]<.05
        def box(x,w,col,l,z): p=skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([(x,y-w),(x,y)],[C4(col),skia.ColorSetARGB(255,*[int(int(col[i:i+2],16)*.62) for i in(1,3,5)])])); c.drawRoundRect(skia.Rect.MakeXYWH(x,y-w,w,w),12,12,p); c.drawRoundRect(skia.Rect.MakeXYWH(x+3,y-w+3,w-6,w-6),10,10,P("#FFFFFF",.35,4)); text(c,l,x+w/2,y-w/2+z*.35,z,"#0A0F1E")
        M=s.k["ratio"]; box(X+x1,s.W1,YEL,"1 kg",36); box(X+x2,s.W2,"#5FA8FF",f"{M:,} kg",fit(f"{M:,} kg",60,800,s.W2-30)); hot and glow(c,X+(x1 if s.d["k"][n]==2 else x1+s.W1),y-50,120,YEL,.7)
    def notes(s): return [(float(t),"clack",900. if k==1 else 1350.,.8,-.3 if k==2 else .1) for t,k in zip(s.d["T"][1:],s.d["k"][1:])]
# ---------------------------------------------------------------- fireflies
class Flies(Sim):
    """Fireflies: each one charges up and flashes about once a second. A flash that it sees gives its own charge a small push (Mirollo & Strogatz 1990)."""
    K=dict(n=220,eps=.0014,see=300.,seed=4,T=40.,jit=.012); dur=40
    def compute(s,n,eps,see,seed,T,jit):
        rg=np.random.default_rng(seed); X=[]
        while len(X)<n:
            p=rg.uniform((50,90),(1030,860)); 
            if all(np.hypot(*(p-q))>38 for q in X): X.append(p)
        X=np.array(X); D=np.hypot(*(X[:,None]-X[None]).transpose(2,0,1)); near=(D<see)&(D>0); b=3.0; ph=rg.uniform(0,1,n); w=1+rg.normal(0,jit,n); F=[]; dt=1/240; U=lambda p:np.log(1+(math.exp(b)-1)*p)/b; G=lambda u:(np.exp(b*u)-1)/(math.exp(b)-1)
        for k in range(int(T/dt)):
            ph+=w*dt; done=np.zeros(n,bool); new=ph>=1
            while new.any(): done|=new; F+=[(k*dt,i) for i in np.nonzero(new)[0]]; u=U(np.clip(ph,0,1))+eps*near[:,new].sum(1); ph=np.where(done,0,G(np.minimum(u,1.0001))); new=(ph>=1)&~done
            ph[done]=0
        return dict(X=X.astype(np.float32),F=np.array(F,np.float32),w=w.astype(np.float32))
    def setup(s):
        n=len(s.d["X"]); s.last=[s.d["F"][s.d["F"][:,1]==i,0] for i in range(n)]; T=np.arange(0,s.dur,.05); h=np.histogram(s.d["F"][:,0],np.arange(0,s.dur+.1,.1))[0]; best=[h[i*10:i*10+10].max()/n for i in range(int(s.dur))]; s.sync=next((i for i,b in enumerate(best) if b>.85),None); s.facts=dict(best_share_in_a_tenth=[round(float(b),2) for b in best],in_step_after_s=s.sync); r=np.random.default_rng(1); s.ph=r.uniform(0,6.3,(n,2))
    def draw(s,c,t):
        p=skia.Path(); p.moveTo(0,1080); r=[930+26*math.sin(i*.9)+18*math.sin(i*2.3) for i in range(25)]; [p.lineTo(i*45,r[i]) for i in range(25)]; p.lineTo(1080,1080); p.close()
        X=s.d["X"]
        for i in range(len(X)):
            L=s.last[i]; j=np.searchsorted(L,t,"right")-1; u=t-L[j] if j>=0 else 9; a=math.exp(-u*7) if u>=0 else 0; x=float(X[i,0]+7*math.sin(t*.9+s.ph[i,0])); y=float(X[i,1]+6*math.sin(t*.7+s.ph[i,1])); c.drawCircle(x,y,4,P("#6E8650",.95))
            if a>.03: glow(c,x,y,62,"#C8FF5A",.70*a); c.drawCircle(x,y,4+5*a,P("#F7FFDC",a))
        c.drawPath(p,P("#04070F")); q=P("#04070F",1,3)
        for i in range(120): x=i*9.1; h=30+22*math.sin(i*1.7)+16*math.sin(i*4.1); c.drawLine(x,960,x+8*math.sin(i*2.2+t*.6),930-h,q)
    def notes(s): X=s.d["X"]; return [(float(t),"tick",note(9+int(X[int(i),0]//110),220),.30,float((X[int(i),0]-540)/540)) for t,i in s.d["F"]]
# ---------------------------------------------------------------- sandpile
class Sand(Sim):
    """Grains fall on one spot. Four grains on a cell: it topples and gives one to each neighbour."""
    K=dict(n=451,N=2**18,fr=420); dur=7
    def compute(s,n,N,fr):
        at=np.unique(np.round(np.geomspace(4,N,fr)).astype(np.int64)); out=np.zeros((len(at),n,n),np.uint8); L=lib("misc"); L.sand.restype=ctypes.c_int64; top=L.sand(n,at.ctypes.data_as(ctypes.c_void_p),len(at),out.ctypes.data_as(ctypes.c_void_p)); return dict(at=at,G=out,top=np.array(top))
    def setup(s):
        g=s.d["G"]; n=g.shape[1]; s.rad=[max(4,int(np.abs(np.nonzero(q.any(0))[0]-n//2).max())+1) for q in g]; s.facts=dict(grains=int(s.d["at"][-1]),topplings=int(s.d["top"]),width=2*s.rad[-1]-1); s.pal=np.array([[0,0,0,0],[52,96,214,255],[255,200,61,255],[255,107,94,255]],np.uint8)
    def draw(s,c,t,out=1.0):
        i=max(0,min(len(s.rad)-1,int(t/s.dur*len(s.rad)))); g=s.d["G"][i]; n=g.shape[0]; R=max(8,s.rad[i])*1.12; im=skia.Image.fromarray(s.pal[g],colorType=skia.kRGBA_8888_ColorType); k=520/R; c.save(); c.clipRect(skia.Rect.MakeWH(1080,1080)); c.translate(540,540); c.scale(k,k); c.translate(-n/2,-n/2); c.drawImage(im,0,0,skia.SamplingOptions(skia.FilterMode.kNearest) if k>2.2 else SM); c.restore(); s.count=int(s.d["at"][i])
# ---------------------------------------------------------------- an ellipse brings them all back together
class Ellipse(Sim):
    """Balls leave one focus of an ellipse in every direction at the same speed. They bounce once and meet in the other focus at the same moment."""
    A,B=505,330; K=dict(n=240,v=330.,T=12.4,off=0.); dur=12.4
    def compute(s,n,v,T,off):
        a,b=s.A,s.B; f=math.sqrt(a*a-b*b); an=(np.arange(n)+.5)/n*2*np.pi; x=np.stack([np.full(n,-f+off),np.zeros(n)],1); d=np.stack([np.cos(an),np.sin(an)],1); X=[x.copy()]; H=[]
        for k in range(int(T*60)):
            left=np.full(n,v/60)
            for _ in range(6):
                qa=(d[:,0]/a)**2+(d[:,1]/b)**2; qb=2*(x[:,0]*d[:,0]/a**2+x[:,1]*d[:,1]/b**2); qc=(x[:,0]/a)**2+(x[:,1]/b)**2-1; u=(-qb+np.sqrt(np.maximum(0,qb*qb-4*qa*qc)))/(2*qa); go=np.minimum(left,np.maximum(u,0)); x=x+d*go[:,None]; left=left-go; hit=left>1e-9
                if not hit.any(): break
                N=np.stack([x[:,0]/a**2,x[:,1]/b**2],1); N/=np.hypot(*N.T)[:,None]; d=np.where(hit[:,None],d-2*(d*N).sum(1,keepdims=True)*N,d); H+=[(k/60,float(x[i,0])) for i in np.nonzero(hit)[0]]
            X.append(x.copy())
        return dict(X=np.array(X,np.float32),H=np.array(H,np.float32),f=np.array(f))
    def setup(s): X=s.d["X"]; f=float(s.d["f"]); w=np.hypot(X[...,0]-f,X[...,1]).max(1); s.meet=int(np.argmin(w[:int(4*s.A/s.k["v"]*60*.8)])); s.facts=dict(meet_s=s.meet/60,should_be=2*s.A/s.k["v"],widest_then_px=float(w[s.meet])); s.col=rain(np.linspace(0,1,X.shape[1],endpoint=False),.75)
    def draw(s,c,t):
        f=float(s.d["f"]); r=skia.Rect.MakeXYWH(540-s.A-9,540-s.B-9,2*s.A+18,2*s.B+18); c.drawOval(r,P("#0D1428")); c.drawOval(r,P("#C9D4F5",.95,8)); i=s.fr(t,len(s.d["X"])); X=s.d["X"]
        for q,a in((9,.12),(6,.20),(3,.34)): i>q and balls(c,X[i-q]+540,7,(s.col&0xFFFFFF)|(int(a*255)<<24),shine=False)
        balls(c,X[i]+540,10,s.col); [c.drawCircle(540+z*f,540,7,P(FG,.9)) for z in(-1,1)]
    def notes(s): o=[(float(t),"mar",note(5+int((x+s.A)/2/s.A*12)),.16,float(x/s.A)) for t,x in s.d["H"][::3]]; T=2*s.A/s.k["v"]; return o+[(T*k,"bell",f,.5,0) for k in(1,2,3,4) if T*k<s.dur for f in(440,660,880)]
# ---------------------------------------------------------------- times tables on a circle
class Heart(Sim):
    """Points on a circle; every number n is joined to n times m. m=2 draws a cardioid."""
    dur=14; K=dict(n=240)
    def compute(s,n): return dict(n=np.array(n))
    def draw(s,c,t,m=None,upto=1.):
        n=s.k["n"]; R=490; an=lambda i:-np.pi/2+np.pi*0+2*np.pi*i/n; i=np.arange(n); m=2. if m is None else m; A=np.stack([540+R*np.cos(an(i)+np.pi),540+R*np.sin(an(i)+np.pi)],1); B=np.stack([540+R*np.cos(an(i*m)+np.pi),540+R*np.sin(an(i*m)+np.pi)],1); L=np.hypot(*(A-B).T)/2/R; col=rain(.02+.72*L,.72); c.drawCircle(540,540,R,P("#C9D4F5",.55,3)); p=skia.Paint(AntiAlias=True,StrokeWidth=2.6); p.setBlendMode(skia.BlendMode.kPlus)
        for k in range(int(n*upto)): p.setColor(skia.ColorSetA(int(col[k]),150)); c.drawLine(*map(float,A[k]),*map(float,B[k]),p)
        balls(c,A,4.5,0xFFF6F3EA,shine=False)
# ---------------------------------------------------------------- dominoes, each 1.5 times the size of the last
class Domino(Sim):
    """Domino k is 5 cm x 1.5^k high. Fall of each one: rigid block turning about its front edge under gravity; it starts when the one before touches it and then leans on it. Real time, drawn to scale."""
    K=dict(n=23,h0=.05,q=1.5,thick=.12,gap=.40,kick=.62); g=9.81
    def compute(s,n,h0,q,thick,gap,kick):
        # one domino in its own units (length h, time sqrt(h/g)): theta'' = 1.5 (sin - thick cos)/(1+thick^2)
        th=[0.]; w=kick; a=0.; d=1/2000
        while a<np.pi/2 and len(th)<40000: w+=d*1.5*(math.sin(a)-thick*math.cos(a))/(1+thick**2); a+=d*w; th.append(a)
        th=np.array(th); h=h0*q**np.arange(n); x=np.zeros(n); 
        for i in range(1,n): x[i]=x[i-1]+thick*h[i-1]+gap*h[i-1]           # back edge of each domino
        touch=np.argmax(np.sin(th)>=gap)*d; unit=np.sqrt(h/s.g); t0=np.concatenate([[0],np.cumsum(touch*unit[:-1])]); T=t0[-1]+len(th)*d*unit[-1]; F=int(T*60)+60; A=np.zeros((F,n))
        for f in range(F):
            t=f/60
            for i in range(n-1,-1,-1):
                u=(t-t0[i])/unit[i]; free=th[min(len(th)-1,int(max(0,u)/d))]
                if i==n-1: A[f,i]=min(free,np.pi/2); continue
                b=A[f,i+1]; Pn=x[i]+thick*h[i]; Q=x[i+1]+thick*h[i+1]; lo,hi=0.,np.pi/2        # largest angle before the top edge touches the back of the next one
                for _ in range(30):
                    m=(lo+hi)/2; dx=Pn+h[i]*math.sin(m)-Q; dy=h[i]*math.cos(m); lo,hi=(m,hi) if -dx*math.cos(b)+dy*math.sin(b)>thick*h[i+1] else (lo,m)
                A[f,i]=min(free,lo)
        return dict(A=A.astype(np.float32),h=h,x=x,t0=t0,T=np.array(T))
    def setup(s): s.dur=float(s.d["T"])+.5; h=s.d["h"]; s.facts=dict(last_m=round(float(h[-1]),1),before_m=round(float(h[-2]),1),seconds=round(float(s.d["T"]),1),starts_last=round(float(s.d["t0"][-1]),1)); s.col=[hsv(.02+.80*i/len(h),.72,1) for i in range(len(h))]
    def now(s,t): return max(1,int(np.searchsorted(s.d["t0"],t,"right")))
    THINGS=((.10,"mug","mug"),(1.75,"man","person"),(8,"house","house"),(96,"ben","Big Ben"),(330,"eiffel","Eiffel Tower"))      # heights in meters
    def thing(s,c,q,col):
        """a silhouette of height 1, standing on (0,0)"""
        p=P(col); L=lambda w:P(col,1,w); B=P("#0F1830")
        if q=="mug": rr(c,-.36,-1,.72,1,.1,col); c.drawArc(skia.Rect.MakeXYWH(.14,-.8,.5,.55),-90,180,False,L(.11))
        elif q=="man": c.drawCircle(0,-.91,.085,p); rr(c,-.13,-.8,.26,.42,.09,col); rr(c,-.12,-.5,.105,.5,.045,col); rr(c,.015,-.5,.105,.5,.045,col); rr(c,-.205,-.79,.065,.4,.03,col); rr(c,.14,-.79,.065,.4,.03,col)
        elif q=="house":
            c.drawRect(skia.Rect.MakeLTRB(-.55,-.6,.55,0),p); r=skia.Path(); r.moveTo(-.68,-.57); r.lineTo(0,-1); r.lineTo(.68,-.57); r.close(); c.drawPath(r,p); c.drawRect(skia.Rect.MakeLTRB(-.09,-.34,.09,0),B); [c.drawRect(skia.Rect.MakeXYWH(x,-.42,.18,.17),B) for x in(-.4,.22)]
        elif q=="ben": c.drawRect(skia.Rect.MakeLTRB(-.075,-.78,.075,0),p); c.drawRect(skia.Rect.MakeLTRB(-.092,-.78,.092,-.58),p); r=skia.Path(); r.moveTo(-.092,-.78); r.lineTo(0,-1); r.lineTo(.092,-.78); r.close(); c.drawPath(r,p); c.drawCircle(0,-.68,.062,P("#F4F1E6")); c.drawLine(0,-.68,0,-.725,P("#0F1830",1,.012)); c.drawLine(0,-.68,.03,-.665,P("#0F1830",1,.012))
        elif q=="eiffel":
            w=lambda y:.006+.17*(1-y)**3.1+.012*(1-y); Y=np.linspace(0,.94,60); r=skia.Path(); r.addPoly([skia.Point(-w(y),-y) for y in Y]+[skia.Point(w(y),-y) for y in Y[::-1]],True); a=skia.Path(); a.moveTo(-.1,0); a.quadTo(0,-.235,.1,0); a.close(); r=skia.Op(r,a,skia.kDifference_PathOp); c.drawPath(r,p); c.drawLine(0,-.94,0,-1,L(.008)); [c.drawRect(skia.Rect.MakeLTRB(-w(y)-.014,-y-.017,w(y)+.014,-y),p) for y in(.175,.35,.84)]
            [c.drawPath(z,P("#0F1830",.8)) for z in s.holes(w)]
    def holes(s,w):
        o=[]
        for a,b in((.375,.55),(.57,.7),(.2,.33)): r=skia.Path(); r.moveTo(-w(a)*.55,-a); r.lineTo(w(a)*.55,-a); r.lineTo(0 if a!=.2 else w(b)*.5,-b); r.lineTo(0 if a!=.2 else -w(b)*.5,-b); r.close(); o.append(r)
        return o
    def draw(s,c,t,y0=880,cam=None,names=0):
        """cam: camera at domino cam (0 = the first) instead of following the fall; names: how visible the names of the things are"""
        h,x,t0=s.d["h"],s.d["x"],s.d["t0"]; n=len(h); lt=np.log(t0+.35); u=np.interp(math.log(max(0,t)+.35),lt,np.arange(n)) if cam is None else cam; H=float(h[0]*1.5**min(n-1,u+.35)); Xc=float(np.interp(u,np.arange(n),x+.3*h)); q_=max(0,min(1,(u-(n-3.5))/2.5)); q_=q_*q_*(3-2*q_); k=(330+230*q_)/H; X0=430+125*q_; f=s.fr(t,len(s.d["A"])); X=lambda v:X0+(v-Xc)*k; Y=lambda v:y0-v*k
        c.drawRect(skia.Rect.MakeLTRB(0,y0,1080,1080),P("#141D36")); c.drawLine(0,y0,1080,y0,P("#7F92C8",1,5)); dc=min((q*10**z for z in range(-3,4) for q in(1,2,5)),key=lambda v:abs(math.log(v*k/230))); [ (c.drawLine(X(i*dc),y0+8,X(i*dc),y0+24,P("#5B6C9C",1,4)),text(c,(f"{i*dc:,.0f} m" if dc>=1 else f"{i*dc*100:.0f} cm" if dc>=.01 else f"{i*dc*100:.1f} cm"),X(i*dc),y0+60,28,"#7F92C8",1,500)) for i in range(int((Xc-X0/k)/dc),int((Xc+(1090-X0)/k)/dc)+1) if i>=0 ]
        for H_,q,nm in s.THINGS:
            i=int(np.searchsorted(h,H_*1.02)); v=x[i]-(.36*H_ if q!="eiffel" else .47*H_); hh=H_*k
            if hh<14 or hh>1500 or not -900<X(v)<1700: continue
            c.save(); c.translate(X(v),y0); c.scale(hh,hh); s.thing(c,q,"#4A62A8"); c.restore(); a=names*max(0,min(1,(hh-70)/60))*max(0,min(1,(760-hh)/120))*max(0,min(1,(X(v)-140)/50)); a>0 and text(c,nm,X(v),y0-hh-22,44,"#B9C6F2",a,800,"c",6)
        for i in range(n):
            w=h[i]*s.k["thick"]*k; hh=h[i]*k
            if hh<1.2 or X(x[i])>1500: continue
            c.save(); c.translate(X(x[i])+w,y0); c.rotate(math.degrees(float(s.d["A"][f,i]))); p=skia.Paint(AntiAlias=True); a,b=s.col[i],"#101830"; c.drawRoundRect(skia.Rect.MakeXYWH(-w,-hh,w,hh),min(8,w*.18),min(8,w*.18),P(a)); hh>40 and c.drawRoundRect(skia.Rect.MakeXYWH(-w*.82,-hh*.97,w*.2,hh*.94),2,2,P("#FFFFFF",.35)); c.restore()
        s.big=float(h[min(n-1,s.now(t)-1)])
    def notes(s): h=s.d["h"]; return [(float(t),"thud" if i>9 else "clack",max(46.,1500*1.5**(-i*.62)),min(1,.45+.03*i),-.1) for i,t in enumerate(s.d["t0"])]+[(float(s.d["T"])-.05,"thud",46.,1,0)]
# ---------------------------------------------------------------- Conway's Game of Life from five cells
class Life(Sim):
    """The R-pentomino: 5 cells, two rules. It settles after 1,103 generations."""
    K=dict(n=420,gens=1200); dur=14
    def compute(s,n,gens):
        m=1000; k=(m-n)//2; a=np.zeros((m,m),np.uint8); c=m//2; [a.__setitem__((c+y,c+x),1) for y,x in((-1,0),(-1,1),(0,-1),(0,0),(1,0))]; A=[a[k:-k,k:-k].copy()]; pop=[5]
        for _ in range(gens): z=np.pad(a,1,'wrap'); h=z[:,:-2]+z[:,1:-1]+z[:,2:]; b=h[:-2]+h[1:-1]+h[2:]-a; a=((b==3)|((a==1)&(b==2))).astype(np.uint8); A.append(a[k:-k,k:-k].copy()); pop.append(int(a.sum()))
        return dict(A=np.packbits(np.array(A),axis=2),pop=np.array(pop))
    def setup(s):
        n=s.k["n"]; s.A=np.unpackbits(s.d["A"],axis=2)[:,:,:n]; p=s.d["pop"]; L=len(p); k=next(i for i in range(L) if (p[i:]==p[-1]).all()); s.facts=dict(settles_after=k,cells_then=int(p[-1]),most_cells=int(p.max())); seen=np.zeros((n,n),np.float32); s.H=[]; rad=[]
        for g in range(L): seen=np.maximum(seen*.985,s.A[g]); s.H.append((seen*255).astype(np.uint8)); w=np.nonzero(s.A[g][60:-60,60:-60])[0]; rad.append(8 if len(w)==0 else max(8,int(max(np.abs(q+60-n//2).max() for q in np.nonzero(s.A[g][60:-60,60:-60])))+3))
        s.rad=np.minimum(150,np.maximum.accumulate(rad)).astype(float); s.rad=np.convolve(np.pad(s.rad,(0,60),"edge"),np.ones(60)/60,"valid")[:L]; s.rad=np.minimum(s.rad,5.5+.42*np.arange(L))      # close up while there are only a few cells
    def gen(s,t): u=max(0,min(1,t/s.dur)); return int(1103*u**2.1) if t<=s.dur else min(len(s.H)-1,1103+int((t-s.dur)*8))
    def draw(s,c,t,g=None):
        g=s.gen(t) if g is None else g; n=s.k["n"]; al=s.A[g].astype(bool); h=s.H[g].astype(np.float32)/255; im=np.zeros((n,n,4),np.uint8); im[...,3]=255; tr=h[...,None]*np.array([40,90,150],np.float32)+np.array([13,20,40],np.float32); im[...,:3]=np.where(al[...,None],np.array([255,214,92]),tr).astype(np.uint8); R=float(s.rad[g]); k=540/R; c.save(); c.clipRect(skia.Rect.MakeWH(1080,1080)); c.translate(540,540); c.scale(k,k); c.translate(-n/2-.5,-n/2-.5); c.drawImage(skia.Image.fromarray(im,colorType=skia.kRGBA_8888_ColorType),0,0,skia.SamplingOptions(skia.FilterMode.kNearest))
        if k>9: q=P("#0A0F1E",.9,.06); [ (c.drawLine(i,0,i,n,q),c.drawLine(0,i,n,i,q)) for i in range(int(n/2-R)-1,int(n/2+R)+3) ]
        c.restore()
    def notes(s):
        o=[]; p=s.d["pop"]
        for i in range(int(s.dur*12)): t=i/12; g=s.gen(t); o.append((t,"mar",note(3+int(p[g])%13),.34,math.sin(i*.7)*.5))
        return o
# ---------------------------------------------------------------- Langton's ant
class Ant(Sim):
    """White square: turn right. Dark square: turn left. Flip the square, one step on."""
    K=dict(n=180,steps=12600,fr=960); dur=16
    def compute(s,n,steps,fr): u=np.linspace(0,1,fr); at=np.round(np.where(u<.62,10000*(u/.62)**2.3,10000+(steps-10000)*np.clip((u-.62)/.38,0,1))).astype(np.int64); G=np.zeros((len(at),n,n),np.uint8); q=np.zeros((len(at),3),np.int32); L=lib("misc"); v=lambda a:a.ctypes.data_as(ctypes.c_void_p); L.ant(n,v(at),len(at),v(G),v(q)); return dict(at=at,G=G,q=q)
    def setup(s): at=s.d["at"]; n=s.k["n"]; s.facts=dict(steps=int(at[-1]))
    def draw(s,c,t,i=None):
        at=s.d["at"]; i=max(0,min(len(at)-1,int(t/s.dur*len(at)))) if i is None else i; n=s.k["n"]; g=s.d["G"][i]; q=s.d["q"][i]; w=np.nonzero(g); a=(lambda v:(v.min(),v.max()) if len(v) else (n//2,n//2)); (y0,y1),(x0,x1)=a(w[0]),a(w[1]); 
        if not hasattr(s,"cam"):
            C_=[]
            for j in range(len(at)):
                w=np.nonzero(s.d["G"][min(len(at)-1,j+20)]); C_.append(((w[1].min()+w[1].max())/2,(w[0].min()+w[0].max())/2,max(5,(w[1].max()-w[1].min())/2+3,(w[0].max()-w[0].min())/2+3)) if len(w[0]) else (n/2,n/2,5))
            C_=np.array(C_); C_[:,2]=np.maximum.accumulate(C_[:,2]); z=np.ones(61)/61; s.cam=np.stack([np.convolve(np.pad(C_[:,q],30,"edge"),z,"valid") for q in range(3)],1)
        cx,cy,R=s.cam[i]; k=520/R; im=np.zeros((n,n,4),np.uint8); im[...,3]=255; im[...,:3]=np.where(g[...,None]>0,np.array([255,200,61]),np.array([17,25,48])); c.save(); c.clipRect(skia.Rect.MakeWH(1080,1080)); c.translate(540,540); c.scale(k,k); c.translate(-cx-.5,-cy-.5); c.drawImage(skia.Image.fromarray(im,colorType=skia.kRGBA_8888_ColorType),0,0,skia.SamplingOptions(skia.FilterMode.kNearest)); k>14 and [ (c.drawLine(j,0,j,n,P("#2A3760",.8,.05)),c.drawLine(0,j,n,j,P("#2A3760",.8,.05))) for j in range(n) ]
        x,y,d=map(int,q); c.translate(x+.5,y+.5); c.rotate(90*d); c.scale(max(1,14/k),max(1,14/k)); c.drawCircle(0,.18,.30,P(RED)); c.drawCircle(0,-.2,.2,P(RED)); [c.drawLine(z*.2,o,z*.45,o-.12,P(RED,1,.07)) for z in(-1,1) for o in(.0,.2,.4)]; c.restore(); s.count=int(at[i])
    def notes(s): at=s.d["at"]; q=s.d["q"]; return [(i/len(at)*s.dur,"mar",note(5+int(q[i,2])*2+int(q[i,0])%5),.30,(q[i,0]-s.k["n"]/2)/60) for i in range(0,len(at),7)]
# ---------------------------------------------------------------- the chaos game
class Jump(Sim):
    """Pick a corner at random, jump half the way there, mark the spot, repeat."""
    K=dict(N=60000,seed=3); dur=14
    def compute(s,N,seed):
        r=np.random.default_rng(seed); V=np.array([[540,70],[50,1000],[1030,1000]],float); k=r.integers(0,3,N); x=np.zeros((N,2)); p=V[0].copy()   # start on a corner: from there no dot can ever fall into a hole
        for i in range(N): p=(p+V[k[i]])/2; x[i]=p
        return dict(x=x.astype(np.float32),k=k,V=V)
    def setup(s): s.facts=dict(points=len(s.d["x"])); s.C=np.array([0xFFFFC83D,0xFF3FD0B6,0xFFFF6B5E],np.uint32)
    def upto(s,t): u=max(0,min(1,t/s.dur)); return int(1+ (len(s.d["x"])-1)*u**4.2+u*24)
    def draw(s,c,t,n=None):
        n=min(len(s.d["x"]),s.upto(t) if n is None else n); X=s.d["x"]; k=s.d["k"]; r=max(1.7,9*(1-min(1,n/2500)**.5)); n<700 and balls(c,X[:n],r,s.C[k[:n]],shine=False)
        if n>=700:
            for j in range(3): m=X[:n][k[:n]==j]; p=skia.Paint(AntiAlias=True,Color=int(s.C[j]),StrokeWidth=r*2); p.setStrokeCap(skia.Paint.kRound_Cap); c.drawPoints(skia.Canvas.PointMode.kPoints_PointMode,[skia.Point(float(a),float(b)) for a,b in m],p)
        for j,v in enumerate(s.d["V"]): c.drawCircle(*map(float,v),22,skia.Paint(AntiAlias=True,Color=int(s.C[j]))); c.drawCircle(*map(float,v),22,P(FG,1,4))
        if n<40 and n>1: a,b=X[n-2],X[n-1]; c.drawLine(*map(float,a),*map(float,b),P(FG,.9,5)); c.drawCircle(*map(float,b),13,P(FG))
        s.count=n
    def notes(s):
        o=[]; last=0
        for f in range(int(s.dur*60)):
            n=s.upto(f/60)
            if n>last and (n<60 or f%4==0): i=n-1; o.append((f/60,"mar",note([12,5,8][s.d["k"][i]]+int((1000-s.d["x"][i,1])/200)),.5 if n<60 else .3,float((s.d["x"][i,0]-540)/540)))
            last=n
        return o
# ---------------------------------------------------------------- a gas leaks out of a ring
class Leak(Sim):
    """512 bouncing balls in a ring with one hole. Perfect bounces, no gravity."""
    R=470; K=dict(n=512,r=9.0,v=640.,gw=.21,spin=.35,T=240.,seed=2)
    def compute(s,n,r,v,gw,spin,T,seed):
        g=np.random.default_rng(seed); w=World(n,box=(-400,-400,1480,1480),g=(0,0),e=1,mu=0,sub=6,iters=2,gas=1,evth=1e9); w.ring(540,540,s.R,gw=gw,g0=-np.pi/2,w=spin); P_=[]
        while len(P_)<n:
            q=g.uniform(-s.R+12,s.R-12,2)
            if np.hypot(*q)<s.R-12 and all(np.hypot(*(q-z))>2*r+.5 for z in P_[-n:]): P_.append(q)
        a=g.uniform(0,2*np.pi,n); [w.add(540+q[0],540+q[1],r,v*math.cos(b),v*math.sin(b),m=1) for q,b in zip(P_,a)]; X=[]; left=[]; out=np.full(n,1e9)
        for f in range(int(T*60)):
            w.step(); d=np.hypot(*(w.x-540).T); o=(d>s.R+r)&(out>1e8); out[o]=f/60; gone=(d>900)&(w.alive>0); w.alive[gone]=0; left.append(int((out>1e8).sum())); 
            if f%2==0: X.append(np.where((w.alive>0)[:,None],w.x,-999).astype(np.float32))
            if left[-1]==0: break
        return dict(X=np.array(X),left=np.array(left),out=out,g=np.array([gw,spin]))
    def setup(s): L=s.d["left"]; t=lambda k:float(np.argmax(L<=k)/60) if (L<=k).any() else None; s.facts=dict(half=t(256),quarter=t(128),eighth=t(64),one_percent=t(5),last=t(0),still_in=int(L[-1])); s.col=rain(np.arange(s.k["n"])/s.k["n"],.7); s.dur=len(L)/60
    def draw(s,c,t):
        gw,sp=s.d["g"]; g0=math.degrees(-np.pi/2+sp*t); a=math.degrees(float(gw)); r=skia.Rect.MakeXYWH(540-s.R-7,540-s.R-7,2*s.R+14,2*s.R+14); c.drawCircle(540,540,s.R,P("#0D1428")); c.drawArc(r,g0+a,360-2*a,False,P("#C9D4F5",.95,9)); f=max(0,min(len(s.d["X"])-1,int(t*30))); X=s.d["X"][f]; i=X[:,0]>-900; u=t*30-f; 
        if f+1<len(s.d["X"]): Y=s.d["X"][f+1]; j=Y[:,0]>-900; X=np.where((i&j)[:,None],X+(Y-X)*np.clip(u,0,1),X)
        n=int(i.sum()); balls(c,X[i],s.k["r"]*(1.25 if n<60 else 1),s.col[i]); s.left=int(s.d["left"][min(len(s.d["left"])-1,int(t*60))])
# ---------------------------------------------------------------- crystal of random walkers
class Crystal(Sim):
    """Specks wander at random and stick where they touch."""
    K=dict(n=1000,want=34000,seed=11); dur=14
    def compute(s,n,want,seed): o=np.zeros(want,np.int32); L=lib("misc"); k=L.dla(n,want,seed,o.ctypes.data_as(ctypes.c_void_p)); return dict(o=o[:k])
    def setup(s): n=s.k["n"]; o=s.d["o"]; s.xy=np.stack([o%n,o//n],1)-n//2; s.r=np.maximum.accumulate(np.hypot(*s.xy.T)); s.facts=dict(specks=len(o),radius=float(s.r[-1])); s.col=rain(.60-.62*np.arange(len(o))/len(o),.62)
    def upto(s,t): return max(1,int(len(s.d["o"])*max(0,min(1,t/s.dur))**2.0))
    def draw(s,c,t):
        k=s.upto(t); n=s.k["n"]; o=s.d["o"][:k]; im=np.zeros((n*n,4),np.uint8); q=s.col[:k]; im[o]=np.stack([(q>>16)&255,(q>>8)&255,q&255,np.full(k,255)],1); R=max(26,s.r[k-1]+4); z=525/R; c.save(); c.clipRect(skia.Rect.MakeWH(1080,1080)); c.translate(540,540); c.scale(z,z); c.translate(-n/2-.5,-n/2-.5); c.drawImage(skia.Image.fromarray(im.reshape(n,n,4),colorType=skia.kRGBA_8888_ColorType),0,0,skia.SamplingOptions(skia.FilterMode.kNearest) if z>3 else SM); c.restore(); s.count=k
