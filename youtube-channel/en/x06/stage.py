"""x06, part 2: the clock of the film (words ↔ bites), the time of every battle with slow motion, the flight of the camera, lips that follow the recordings"""
from cast import *
import words,subprocess
WD_=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); W6=WD_+"/x06/"; T_=json.load(open(D+"/times.json")); AT=T_["AT"]; DUR=T_["DUR"]; TS={k:a for k,a,_ in T_["SHOTS"]}; TE={k:b for k,_,b in T_["SHOTS"]}; TS["fin"]=T_["END"]; AL={}
LINE={e[0]:e for e in words.lines()}
def al(k):
    if k not in AL: AL[k]=words.clockof(k)
    return AL[k]
def W(k,ph,off=0.,n=0):
    """second at which a phrase of line k is said (n: the n-th time it occurs)"""
    X,a,_=al(k); i=-1
    for _ in range(n+1): i=X.index(ph,i+1)
    return AT[k]+a[i]+off
def E_(k,ph,off=0.): X,_,b=al(k); return AT[k]+b[X.index(ph)+len(ph)-1]+off
def Z_(k): return AT[k]+DUR[k]
# --- lips: loudness of the recordings, 60 values a second --------------------------
_LP={}
def lips(t,v):
    """how wide the mouth of voice v ("M" or "G") is open at second t"""
    if not _LP:
        f=D+"/audio/lips.npz"; ks=[k for k in AT]; old=dict(np.load(f)) if os.path.exists(f) else {}; new=False
        for k in ks:
            n=int(DUR[k]*60)+1
            if k not in old or abs(len(old[k])-n)>2:
                x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",words.rec(k),"-f","f32le","-ac","1","-ar","12000","-"]),np.float32); m=len(x)//200; r=np.sqrt((x[:m*200].reshape(m,200)**2).mean(1)); r=np.convolve(r,(.25,.5,.25),"same"); old[k]=np.clip(r/max(1e-4,np.percentile(r,92)),0,1.15).astype(np.float32); new=True
        if new: np.savez(f,**{k:old[k] for k in ks})
        _LP.update({k:(AT[k],LINE[k][1],old[k]) for k in ks})
    for a,w,r in _LP.values():
        if w==v and a<=t<a+len(r)/60: return float(r[min(len(r)-1,int((t-a)*60))])
    return 0.
def talking(t,v,lead=.0,tail=.0): return next((k for k,(a,w,r) in _LP.items() if w==v and a-lead<=t<a+len(r)/60+tail),None)
# --- one battle on the clock of the film --------------------------------------------
NAMEX={"uk":"gb"}
def ids(*c): return [IX[q] for q in c]
def smooth(x,sg,hz=60):
    n=int(sg*hz*3); h=np.exp(-.5*(np.arange(-n,n+1)/(sg*hz))**2); h/=h.sum(); return np.convolve(np.pad(x,n,mode="edge"),h,"valid")
def rmax_(x,n): p=np.pad(x,n,mode="edge"); return np.lib.stride_tricks.sliding_window_view(p,2*n+1).max(1)
def run(rk):
    """log of the chosen battle; played again if it is not there"""
    f=W6+f"{rk}_{words.SEED[rk]}"
    if not os.path.exists(f+".log") or os.path.getsize(f+".log")<1e6: o=subprocess.check_output([WD_+"/sim6",W6+rk+".txt",str(words.SEED[rk]),"1",f+".log"],text=True); open(f+".txt","w").write(o)
    return Run(f)
class Battle:
    """shots: (phrase time or second, eater, eaten or None, seconds before, seconds after, width, height of the camera)"""
    def __init__(s,rk,cam=(),az=.3,spin=.055,el=.55,least=1000.,slow=.07,sky=5,tint=None,sunr=45.,must=()):
        s.must=must
        s.rk=rk; s.n=int(rk[1]); s.r=run(rk); s.sc=Scene(s.r,Sky(sky)); s.a,s.b=TS["b%d"%s.n],TE["b%d"%s.n]; s.i0=TS["i%d"%s.n]; s.z=TE["w%d"%s.n]; s.tint=tint; s.sunr=sunr
        K=[list(k) for k in T_["KNOTS"][rk]]; F,S=[k[0] for k in K],[k[1] for k in K]; f1=s.z+1.; F+=[F[-1]+.6+(f1-F[-1])]; S+=[S[-1]+(F[-1]-F[-2])*.55]; keep=[0]+[i for i in range(1,len(F)) if F[i]>F[i-1]+1e-4]; F=[F[i] for i in keep]; S=[S[i] for i in keep]; f=pchip(F,S); s.T=np.arange(s.a,f1,1/240); tm=s.T.copy(); last=-9.
        # slow motion at the big bites (the word and the bite stay together)
        for e in s.r.ev:
            big=e.mb>=slow or e.left==1
            if not big: continue
            tb=float(np.interp(e.t,f(s.T),s.T)); w=.85 if e.left>1 else 1.1
            if tb-last<1.0: continue
            u=(s.T-tb)/w; m=np.abs(u)<1; tm[m]-=.62*w*u[m]*(1-u[m]**2)**2; last=tb
        s.S=np.maximum.accumulate(f(tm)); s.sc.clock(np.concatenate([[s.i0-1,s.a-1e-6],s.T]),np.concatenate([[0.,0.],s.S])); s.ev=s.r.ev; s.dead=np.full(N_,1e9); s.by_=np.full(N_,-1)
        for e in s.ev: s.dead[e.b]=e.f; s.by_[e.b]=e.a
        s.left_=np.array([e.f for e in s.ev]); s.win=s.r.win; s.place=np.ones(N_,int)
        for e in s.ev: s.place[e.b]=e.left+1
        s.fly(cam,az,spin,el,least); s.ranks()
    def st(s,t): return s.sc.st(t)
    def left(s,t): return N_-int(np.searchsorted(s.left_,t,side="right"))
    def fly(s,cam,az,spin,el,least):
        """the camera: wide = all living planets fit in; near = with the eater, the sun behind it"""
        s.C=np.arange(s.i0,s.z+.5,1/60); n=len(s.C); q=np.arange(s.i0,s.z+.6,.1); R=[]
        for t in q:      # the heavy ones and the called ones always, of the many small ones not the lonely ones far outside
            A=s.r.at(s.st(t)); m=A[:,3]>=0; r=np.hypot(A[:,0],A[:,1])+A[:,2]; n_=int(m.sum()); M=np.where(m,A[:,3],0); k=np.argsort(-M)[:5]; k=k[M[k]>.05]; R.append(max([float(r[k].max()) if len(k) else 0.,float(np.percentile(r[m],float(np.interp(n_,(4,8,20),(100,70,84)))))*1.04]+[float(r[i])+15 for a_,b_,i,_ in s.must if a_-1.2<t<b_ and m[i]]))
        R=np.interp(s.C,q,R); R=smooth(rmax_(R,40),.75); wide=lambda e: np.maximum(R*np.maximum(math.cos(e)+math.sin(e)*Cam.F/455,Cam.F/890)*1920/Cam.F,least); X,Y=np.zeros(n),np.zeros(n); Sp=wide(el); El=np.full(n,el); Az=np.zeros(n); off=az; last=0
        Az[:]=az+spin*(s.C-s.a)
        for tb,a,b,pre,post,w,e in cam:
            t0,t1=tb-pre,tb+post; i0,i1=max(0,int((t0-s.i0)*60)),min(n,int((t1-s.i0)*60)); tx,ty,ta=[],[],[]
            for i in range(i0,i1):
                A,_=s.sc.state(s.C[i],s.st(s.C[i])); k=A[a] if a is not None else (0.,0.)
                if b is not None and A[b,3]>=0: z=.38*(1-float(sm(s.C[i],tb-.35,.5))); x,y=k[0]+(A[b,0]-k[0])*z,k[1]+(A[b,1]-k[1])*z
                else: x,y=k[0],k[1]
                tx.append(x); ty.append(y); ta.append(math.atan2(-x,-y) if a is not None else float(Az[i]))
            tx,ty=smooth(np.array(tx),.06),smooth(np.array(ty),.06); ta=np.unwrap(np.array(ta)); d=(Az[i0]-ta[0]+PI)%(2*PI)-PI; ta+=Az[i0]-d-ta[0]; rate=np.abs(np.gradient(ta))*60; m=i1-i0; ib=min(m-1,max(0,int((tb+.15-t0)*60))); th=(Az[i0+ib]-ta[ib]+PI)%(2*PI)-PI; ta=ta if np.median(rate)<.75 else Az[i0:i1]+min(1.15,max(-1.15,th))-th; u=np.minimum(1,np.arange(m)/60/min(1.25,pre*.72)); v=np.minimum(1,(m-1-np.arange(m))/60/min(1.0,post*.8)); g=(u*u*(3-2*u))*(v*v*(3-2*v)); ga=u*u*(3-2*u)
            X[i0:i1]=tx*g; Y[i0:i1]=ty*g; Sp[i0:i1]=np.exp(np.log(Sp[i0:i1])*(1-g)+math.log(w)*g); El[i0:i1]=El[i0:i1]*(1-g)+e*g; base=Az[i0:i1].copy(); Az[i0:i1]=base+(ta-base)*ga; i1<n and Az.__setitem__(slice(i1,n),Az[i1:]+(Az[i1-1]-base[-1]))
        s.P=np.stack([smooth(X,.05),smooth(Y,.05),np.exp(smooth(np.log(Sp),.12)),smooth(El,.12),smooth(Az,.10)],1)
        s.sh=[(e.f,min(26.,70*(e.mb)**.55)) for e in s.ev if e.mb>.045]
    def cam(s,t,cy=520.,cx=960.):
        i=min(max((t-s.C[0])*60,0),len(s.C)-1.001); k=int(i); p=s.P[k]+(s.P[k+1]-s.P[k])*(i-k); jx=jy=0.
        for f,a in s.sh:
            u=t-f
            if 0<=u<.5: g=a*math.exp(-u*9); jx+=g*math.sin(u*61); jy+=g*math.cos(u*53)*.7
        return Cam(float(p[0]),float(p[1]),float(p[2]),float(p[3]),float(p[4]),cy+jy,cx+jx)
    def ranks(s):
        """share and smooth place of everybody, 30 times a second, for the list of the five biggest"""
        s.q=np.arange(s.a-.5,s.z+.5,1/30); M=np.zeros((len(s.q),N_),np.float32)
        for i,t in enumerate(s.q): M[i]=np.maximum(s.r.at(s.st(t))[:,3],0)
        s.M=M; o=np.argsort(np.argsort(-(M+1e-9*np.arange(N_,0,-1)),axis=1),axis=1).astype(np.float32); h=np.hanning(13); h/=h.sum(); top=np.where(o.min(0)<6.5)[0]; s.rk_={int(j):np.convolve(np.pad(o[:,j],6,mode="edge"),h,"valid") for j in top}; s.sh_={int(j):np.convolve(np.pad(M[:,j],6,mode="edge"),h,"valid") for j in top}
    def top(s,t):
        i=min(max(int((t-s.q[0])*30),0),len(s.q)-1); return sorted(((float(s.rk_[j][i]),j,float(s.sh_[j][i])) for j in s.rk_ if s.rk_[j][i]<5.2),key=lambda q:-q[0])
    def film(s,c_): return s.dead[IX[c_]]
