"""The paper ring as paper.py sees it: relax, cut 1 (one long strip), open to a big loop, cut 2 (two linked loops), pull them apart. Writes the points of every picture to $WORK/s88/sim.npz."""
import sys,os,json,time; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from paper import *
W_=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work")+"/s88"; os.makedirs(W_,exist_ok=True); FPS=30
R,W,N,H=1.45,1.25,150,4; n=2*N; hu=2*np.pi*R/N; hv=W/4/H; K=H+1; A=np.arange(n*K).reshape(n,K); B=A+n*K; Z=2*n*K; rows=np.tile(np.repeat(np.arange(n),K),2)
def make():
    th=2*np.pi*np.arange(n)/N; v=np.concatenate([np.arange(K)*hv,W/4+np.arange(K)*hv])[None]; X=np.stack([(R+v*np.cos(th[:,None]/2))*np.cos(th[:,None]),(R+v*np.cos(th[:,None]/2))*np.sin(th[:,None]),v*np.sin(th[:,None]/2)],-1); X=np.concatenate([X[:,:K].reshape(-1,3),X[:,K:].reshape(-1,3)]); b=3e-6
    s=Paper(X,np.zeros(Z),rows%N,[N]); [grid(s,I,hu,hv,True,b,0) for I in(A,B)]
    s.lin(np.stack([A[:,H],B[:,0]],1),[1,-1],0,1); s.lin(np.stack([A[:,H-1],A[:,H],B[:,1]],1),[1,-2,1],b*(hu/hv)**3,1); s.lin(np.stack([A[:N,0],A[N:,0]],1),[1,-1],0,2); s.lin(np.stack([A[:N,1],A[:N,0],A[N:,1]],1),[1,-2,1],b*(hu/hv)**3,2); return s
def rot(x,a,ax): c,s=np.cos(a),np.sin(a); i,j=[(1,2),(2,0),(0,1)][ax]; y=x.copy(); y[...,i]=c*x[...,i]-s*x[...,j]; y[...,j]=s*x[...,i]+c*x[...,j]; return y
sm=lambda t,a,d:(lambda q:q*q*(3-2*q))(min(1,max(0,(t-a)/d)))
V_=np.concatenate([np.arange(K)*hv,W/4+np.arange(K)*hv]); G=lambda x:[x[:n*K].reshape(n,K,3),x[n*K:].reshape(n,K,3)]
def lk(P,Q):
    """Gauss linking number of two closed polylines"""
    p=(P+np.roll(P,-1,0))/2; q=(Q+np.roll(Q,-1,0))/2; dp=np.roll(P,-1,0)-P; dq=np.roll(Q,-1,0)-Q; r=p[:,None]-q[None]; c=np.cross(dp[:,None],dq[None]); return float((np.einsum("ijk,ijk->ij",r,c)/np.linalg.norm(r,axis=2)**3).sum()/(4*np.pi))
def even(C,m,start):
    """m points evenly spaced on a closed curve, the first one nearest to `start`"""
    i0=int(np.argmin(np.linalg.norm(C-start,axis=1))); C=np.roll(C,-i0,0); C=np.vstack([C,C[:1]]); L_=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]); q=np.arange(m)/m*L_[-1]; return np.stack([np.interp(q,L_,C[:,k]) for k in range(3)],1),L_[-1]
def ribbon(C,twist,ps0,v):
    """a strip along the closed curve C (m points, seen from above counter-clockwise): `twist` full turns on the way; v: places across"""
    m=len(C); T=np.roll(C,-1,0)-np.roll(C,1,0); T/=np.linalg.norm(T,axis=1)[:,None]; out=np.cross(T,[0,0,1]); out/=np.linalg.norm(out,axis=1)[:,None]; up=np.cross(out,T); ps=twist*2*np.pi*np.arange(m)/m+ps0; w=out*np.cos(ps)[:,None]+up*np.sin(ps)[:,None]; return C[:,None]+w[:,None]*np.asarray(v)[None,:,None]
def oval(a,b,p=2.,m=4000): f=np.linspace(0,2*np.pi,m,endpoint=False); c,s=np.cos(f),np.sin(f); return np.stack([a*np.sign(c)*abs(c)**(2/p),b*np.sign(s)*abs(s)**(2/p),0*f],1)
def col(k,i,j): a=(230,60,75) if i<N else (60,125,240); return a if k==0 else tuple(int(v*.45+255*.55) for v in a)
if __name__=="__main__":
    b_=json.load(open(sys.argv[1])); no,two,linked=b_["no"],b_["two"],b_["linked"]; end=b_.get("why",b_["total"])+.6; t0=time.time(); s=make()
    for k in range(240): s.step(1/30,30,4. if k<200 else 12.)
    X=s.x; X-=X.mean(0); X=rot(X,np.pi/2,2); X[:,2]+=1.7; left=int(np.argmin(G(X)[0][:N,0,0])); Ln=n*hu; idx=np.arange(Z)
    def fit(f,lo=.3,hi=3.):
        for _ in range(40): k=(lo+hi)/2; lo,hi=(k,hi) if even(f(k),n,[-9,0,0])[1]<Ln else (lo,k)
        return f(k)
    flat=lambda Q:np.concatenate([Q[:,:K].reshape(-1,3),Q[:,K:].reshape(-1,3)])
    C=fit(lambda k:oval(3.2*k,2.55*k))+[0,-.3,1.7]; C,_=even(C,n,[-9,0,1.7]); XB=flat(np.roll(ribbon(C,2,0,V_-W/4),left,0))
    r=1.15; hz=.30
    def stad(tall):      # Solomon's link: a tall and a wide oval, over and under by turns
        def f(h):
            q=np.linspace(0,1,1000,endpoint=False); a=np.pi*q; P=np.concatenate([np.stack([r*np.cos(a),h+r*np.sin(a)],1),np.stack([np.full(1000,-r),h-2*h*q],1),np.stack([-r*np.cos(a),-h-r*np.sin(a)],1),np.stack([np.full(1000,r),-h+2*h*q],1)])
            if not tall: P=np.stack([-P[:,1],P[:,0]],1)
            z=-(1 if tall else -1)*hz*np.sign(P[:,0]*P[:,1])*np.exp(-((abs(P[:,0])-r)**2+(abs(P[:,1])-r)**2)/(2*.75**2)); return np.concatenate([P,z[:,None]],1)
        return fit(f,.5,5.)
    O=np.array([0,-.2,1.7]); CA,_=even(stad(True),n,[-9,0,0]); CB,_=even(stad(False),n,[-9,0,0]); TA,TB=[np.roll(ribbon(c+O,2,np.pi/2,np.arange(K)*hv-W/8),left,0) for c in(CA,CB)]; XT=np.concatenate([TA.reshape(-1,3),TB.reshape(-1,3)]); print("linked",round(lk(CA,CB),2),"edges",round(lk(TA[:,0],TA[:,H]),2),round(lk(TB[:,0],TB[:,H]),2))
    T0=no-.05; F=[X.astype(np.float32)]; isA=np.arange(Z)<Z//2; s.x=X; s.on(2,False); s.strips(np.zeros(Z),rows,[n]); s.opts(.07,6); cut2=False; worst=0
    for k in range(int((end-T0)*FPS)+1):
        t=T0+k/FPS
        if t<two-.02:
            a=t-T0; u=sm(a,0,1.9); s.goals(idx,X*(1-u)+XB*u,np.exp(np.log(2e-1)*(1-sm(a,.5,1.5))+np.log(2e-4)*sm(a,.5,1.5))); s.step(1/FPS,40,3.)
        else:
            if not cut2: cut2=True; s.on(1,False); x=s.x; x[A[:,H]]=x[A[:,H]]*.8+x[A[:,H-1]]*.2; x[B[:,0]]=x[B[:,0]]*.8+x[B[:,1]]*.2; s.x=x; s.strips(np.concatenate([np.zeros(Z//2),np.ones(Z//2)]),rows,[n,n]); XS=x.copy()
            a=t-two; u=sm(a,0,1.5); pull=sum(sm(t,linked+p,.34)*(1-sm(t,linked+p+.42,.34)) for p in(.35,1.25)); sh=np.zeros((Z,3)); sh[:,1]=np.where(isA,1.25,-1.25)*pull; sh[:,0]=0
            s.opts(.05+.05*sm(a,0,.6),5); s.goals(idx,XS*(1-u)+XT*u+sh,np.exp(np.log(6e-2)*(1-sm(a,.4,1.2))+np.log(4e-4)*sm(a,.4,1.2))*(1+30*pull)); s.step(1/FPS,40,3.)
        x=s.x; F.append(x.astype(np.float32)); g=G(x)[0]; worst=max(worst,float(np.linalg.norm(np.diff(g,axis=0),axis=-1).max()/hu))
    F=np.array(F); g=G(F[-1]); print("pictures",len(F),"worst stretch",round(worst,3),"linked at the end",round(lk(g[0][:,2].astype(float),g[1][:,2].astype(float)),2),round(time.time()-t0,1),"s"); np.savez(W_+"/sim.npz",F=F,t0=T0-1/FPS,left=left)
    L_=[sheet(G(F[min(len(F)-1,int((q-T0)*FPS)+1)].astype(float)),wide=9.6,w=200,cols=col) for q in(no,no+.5,no+.9,no+1.2,no+1.6,no+2.4,two+.1,two+.5,two+.9,two+1.3,linked+.35,linked+.6,linked+.8,linked+1.05,linked+1.6,linked+2.)]; tile(L_,W_+"/sim.png",8)
