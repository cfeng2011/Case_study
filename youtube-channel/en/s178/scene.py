"""Two paper rings glued crosswise: cut 1 makes handcuffs, cut 2 a square (all shapes from rings.py: bent, never stretched)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
import rings as G
from mathutils import Quaternion
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9; FILM=WIDE>1
GO=Q("go"); C1=(GO-.05,GO+1.15); O1=C1[1]-.04; C2=(Q("second")-.22,Q("second")+1.02); O2=Q("square")-.06; TW=Q("twist",BIG)-.05; N,H,h,S,D=G.N,G.H,G.h,G.S,G.D; K=H+1
spr=lambda t,a,w=7.,d=3.4: 0. if t<=a else 1-math.exp(-d*(t-a))*(math.cos(w*(t-a))+d/w*math.sin(w*(t-a)))
def quat(R): return Matrix((R[0]*[1,1,-1],R[1]*[1,1,-1],R[2]*[1,1,-1])).to_quaternion()
def frame(q): M=np.array(q.to_matrix()); return M*np.array([1,1,-1])[None]
R2=np.stack([(1,0,0),(0,1,0),(0,0,-1)],1).astype(float)
def R1(g): c,s=math.cos(g),math.sin(g); return np.array([(c,-s,0),(s,c,0),(0,0,1)])@np.stack([(0,-1,0),(0,0,1),(1,0,0)],1).astype(float)
ZC=2.75; ZS=3.72; YB=-.35
def gam(t): return .62+.34*math.sin(.55*(t-.6))
def twisted(t):
    """the same two rings, but with half a twist in each one (one to the left, one to the right): a picture for the last question, a bit bigger and narrower"""
    g=-.55+.55*(t-TW); e1,e2,e3=R1(g).T; k=1.22; z0=np.array([0,0,.10]); a,b,_=G._curve(G.K0); a=a*k; b=b*k; o=[]; f=np.pi*np.clip((G.ss-G.W/2)/(2*S-G.W),0,1); f=f-.16*np.sin(2*f); tg=np.stack([np.gradient(a),np.gradient(b)],1); tg/=np.linalg.norm(tg,axis=1)[:,None]; top=z0+2*D*k*e2
    for up in(1,0):
        for sg in(1,-1):
            x,y,C,w,ph=(-e3,-e2,top,-e1,f) if up else (e1,e2,z0,e3,-f); P=C+a[:,None]*x+b[:,None]*y; n=-tg[:,1:]*x+tg[:,:1]*y; q=np.cos(ph)[:,None]*w+np.sin(ph)[:,None]*n; m=np.cross(q,tg[:,:1]*x+tg[:,1:]*y); m*=np.sign((m[0]@e2))*(1 if up else -1); o.append(P[:,None]+sg*.86*G.uu[None,:,None]*q[:,None]+.02*m[:,None]*np.cos(ph)[:,None,None])
    return o
# ---- the film only: the twisted rings are cut, too, and become two linked hearts (hearts.py)
TE=Q("tell",BIG) if FILM else BIG; T1=(TE-.05,TE+.55); T2=(TE+.60,TE+1.20); O3=TE+1.22
def hearts(t):
    import hearts as E
    Y=E.final(-1,.35,.20,1.5,.60,-1); a=.16*math.sin(1.1*(t-O3)); c,s=math.cos(a),math.sin(a); u=spr(t,O3,6.2,3.6); X=twisted(O3); o=[]
    for x,y in zip(X,Y): p=np.stack([y[...,0],-y[...,2],y[...,1]],-1); q=np.stack([c*p[...,0]-s*p[...,1],s*p[...,0]+c*p[...,1]-.5,p[...,2]+.95],-1); o.append(x*(1-u)+q*u)
    return o
def shape(t):
    """the four strips at second t"""
    if t>=O3: return hearts(t)
    if t>=TW: return twisted(t)
    if t<O1:
        R=R1(gam(t)); X=G.where(1,1,(0,0,.05),R); dz=1.15*(1-sm(t,-.12,.62))**1.5; [x.__iadd__(np.array([0,0,dz])) for x in X[:2]]; return X
    if t<O2:
        u=spr(t,O1,6.4,3.6); v=min(1,max(0,u)); lb=1+(.30-1)*u; lb=lb*(1-sm(t,C2[0]-.05,.75)); q0,q1=quat(R1(gam(O1))),quat(R2); q=q0.slerp(q1,sm(t,O1,.80)); return G.where(1,lb,np.array([0,0,.05])*(1-v)+np.array([0,YB,ZC])*v+np.array([0,0,.55*math.sin(math.pi*sm(t,O1,.8))]),frame(q))
    u=spr(t,O2,5.4,3.3); la=1-u; far=np.array([0,YB-D,ZC+(ZS-ZC)*sm(t,O2,1.0)]); X=G.where(la,0.,(0,YB,ZC),R2,far); d=-math.radians(12)*sm(t,O2,1.1); c,s=math.cos(d),math.sin(d); M=np.array([(1,0,0),(0,c,-s),(0,s,c)]); return [(x-far)@M.T+far for x in X]
def build():
    global st,sc,fr
    room(wall=10.4,bg="#7FA8E0"); box("wall",(0,10.6,17.6),(60,.4,14),mat("wall"),0,uvs=.14); lights(3000,900,size=5); board(11.6,9.6); st=[]
    X=G.where(1,1,(0,0,0),R1(0.)); Fc=[(i*K+j,(i+1)*K+j,(i+1)*K+j+1,i*K+j+1) for i in range(N) for j in range(H)]; uv=np.array([(a/N*13,b/H*.985+.005) for i in range(N) for j in range(H) for a,b in((i,j),(i+1,j),(i+1,j+1),(i,j+1))])
    for k in range(4):
        m=mat("pap%d"%(k//2),"#FFFFFF",.68,tex=("pst_red","pst_blue")[k//2],spec=.25,sheen=.12,emit=.05); o=mesh("strip%d"%k,X[k].reshape(-1,3),Fc,m,uv); q=o.modifiers.new("s","SOLIDIFY"); q.thickness=.026; q.offset=0; st.append(o)
    sc=Scissors(.86); fr=[Friend("yellow",-2.5,2.9,1.05,1.05,lean=-.12),Friend("pink",2.5,2.9,1.05,1.05,lean=.12)]
def slit(X,k,done,c):
    """the cut edge of strip k opens a little where the scissors have been"""
    w=np.clip(done/2.5,0,1)*c; X[k][:,0]+=(X[k][:,1]-X[k][:,0])*w[:,None]
def pose(t):
    X=shape(t); n=G.normals(X); m=N//2; tw=t>=TW
    p1=(t-C1[0])/(C1[1]-C1[0]); p2=(t-C2[0])/(C2[1]-C2[0]); r=np.arange(N+1)
    if not tw:
        if t>C1[0]: d=p1*(N+5)-((r-m)%N); d[N]=d[0]; [slit(X,k,d,.42*(1-sm(t,O1+.5,.5))) for k in(0,1)]
        if t>C2[0]: [slit(X,k,p2*(N+5)-r,.42*(1-sm(t,O2+.5,.5))) for k in(2,3)]
    P=[x+n_*(.0165 if k<2 else -.0165)*(0 if tw else 1) for k,(x,n_) in enumerate(zip(X,n))]; [move(o,p.reshape(-1,3)) for o,p in zip(st,P)]
    on=False
    if FILM and T1[0]-.35<t<T2[1]+.3:      # the scissors run along the red ring, then along the blue one
        on=True; Y=twisted(t); k_=0 if t<(T1[1]+T2[0])/2 else 2; a,b=T1 if k_==0 else T2; p=max(0.,min(1.,(t-a)/(b-a))); L_=(Y[k_][:,0]+Y[k_+1][:,0])/2; r_=np.arange(N+1); g=lambda f:np.array([np.interp(min(max(f,0),N),r_,L_[:,i]) for i in range(3)]); P0=g(p*N); T=g(p*N+1.5)-g(p*N-1.5); T/=np.linalg.norm(T)+1e-9; out=(1-sm(t,T1[0]-.35,.35))+sm(t,T2[1],.3); view=np.array([0,-1.,.25]); Yv=np.cross(view,T); Yv/=np.linalg.norm(Yv)+1e-9; Zv=np.cross(T,Yv); sc.pose(tuple(P0-T*.35+np.array([3.4,-3.,2.6])*out),Matrix((tuple(T),tuple(Yv),tuple(Zv))).transposed().to_euler(),.62*abs(math.sin(t*16.))+.06,True)
    for k_,(a,b),first in((0,C1,True),(2,C2,False)):
        if a-.42<t<b+.34 and not tw:
            L_=X[k_][:,0] if t<b else shape(min(t,b,O1-1e-3 if first else O2-1e-3))[k_][:,0]
            p=max(0,min(1,(t-a)/(b-a))); f=p*N+(m if first else 0); g=lambda f:np.array([np.interp(f%N if first else min(max(f,0),N),r,L_[:,i]) for i in range(3)]); P0=g(f); T=g(f+1.5)-g(f-1.5); T/=np.linalg.norm(T)+1e-9; out=(1-sm(t,a-.42,.42))+sm(t,b,.34)
            view=np.array([0,-1.,.25]); Yv=np.cross(view,T); Yv/=np.linalg.norm(Yv)+1e-9; Zv=np.cross(T,Yv); R=Matrix((tuple(T),tuple(Yv),tuple(Zv))).transposed(); P1=P0-T*.35+Zv*(.02 if first else .10)+np.array([3.4,-3.,2.6] if first else [-3.4,-3.,-1.2])*out; sc.pose(tuple(P1),R.to_euler(),.62*abs(math.sin(t*11.))+.06,True); on=True
    if not on: sc.pose((0,0,-60),on=False)
    ctr=np.mean([x.mean((0,1)) for x in X],0); bl=(1.3,4.1,7.4,10.6,13.5,17.1,20.3,23.6); sq=sm(t,O2+.15,.6)*(1-sm(t,TW-.1,.35))
    for i,f in enumerate(fr):
        x0=(-2.5,2.5)[i]; jy=hop(t,O1+.25+.12*i,.42,.5)+hop(t,O2+.55+.13*i,.45,.7)+hop(t,O2+1.15+.13*i,.45,.5)+hop(t,TW+.5+.1*i,.4,.4)+hop(t,O3+.35+.1*i,.42,.6)+hop(t,O3+1.0+.1*i,.42,.45)
        f.pose(t,(x0*(1-.38*sq),2.9,1.05),f.see(tuple(ctr) if sq<.5 else (0,-16,5)),1. if t>O1+.1 or t<Q("cutq") else .15,jy,[b+.5*i for b in bl],turn=(.12,-.12)[i])
    z1=sm(t,O1-.1,1.0); z2=sm(t,O2,1.1); z3=sm(t,TW-.05,.6); w=lerp(lerp(6.3-.3*sm(t,0,5),8.3,z1),9.5,z2); w=lerp(w,6.3,z3); tz=lerp(lerp(lerp(2.0,2.55,z1),3.35,z2),2.0,z3); z4=sm(t,O3-.05,.7); w=lerp(w,8.3,z4); tz=lerp(tz,2.9,z4)
    camera((.5*math.sin(t*.25),-17.,lerp(lerp(6.3,5.9,z1),6.6,z2)),(0,0,tz),w)
    f=X[2][:,0]; g_=X[3][:,0]; c_=[X[2][0,0],X[2][N,0],X[3][0,0],X[3][N,0]]; [anchor("c%d"%i,tuple(p)) for i,p in enumerate(c_)]; [anchor("s%d"%k,tuple(X[k][m].mean(0))) for k in range(4)]; anchor("mid",tuple(ctr)); anchor("top",(0,0,2*D+.3))
if __name__=="__main__": build(); run(pose)
