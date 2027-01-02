"""The paper ring with half a twist (shapes from sim.py): cut along the middle, one long ring; cut again, two linked rings."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
N,H=150,4; n=2*N; K=H+1; S_=np.load(os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work")+"/s88/sim.npz"); F_,T0=S_["F"].astype(np.float64),float(S_["t0"]); O=np.array([0,-.2,1.7])
G=lambda x:[x[:n*K].reshape(n,K,3),x[n*K:].reshape(n,K,3)]
def build():
    global A_,B2,sc,fr,key,fill,R0,R1,ln_,dot
    room(wall=10.4); key,fill=lights(3000,820,size=5); board(10.4,12.6); pa=mat("band","#FFFFFF",.62,tex="band",spec=.3,sheen=.1)
    Fc=[(i*K+j,((i+1)%n)*K+j,((i+1)%n)*K+j+1,i*K+j+1) for i in range(n) for j in range(H)]
    uv=lambda v0:np.array([(a/n,(v0+b/H)*.5*.98+.01) for i in range(n) for j in range(H) for a,b in((i,j),(i+1,j),(i+1,j+1),(i,j+1))])
    A_,B2=[mesh(nm,g.reshape(-1,3),Fc,pa,uv(v)) for nm,g,v in zip(("A","B"),G(F_[0]),(0,1))]
    for o in(A_,B2): k=o.modifiers.new("s","SOLIDIFY"); k.thickness=.03; k.offset=0; q=o.modifiers.new("b","SUBSURF"); q.levels=q.render_levels=1
    if WIDE>1: g_=mat("glowy","#FFE14A",emit=5.); ln_=mesh("ln_",*tube(np.zeros((400,3))+np.linspace(0,1,400)[:,None],.045,8),g_); dot=ball("dot",(0,0,-90),.17,g_)
    sc=Scissors(.92); C=G(F_[0])[0][:N,0]; R0=int(np.argmin(C[:,1]+.25*C[:,0])); big=F_[int((Q("again")-T0-(Q("no",9.27)-9.27 if WIDE>1 else 0.))*30)]; C=G(big)[0][:,H]; R1=int(np.argmin(C[:,1]+.3*C[:,0]))
    fr=[Friend("mint",-3.1,5.8,.2,1.1,lean=-.28),Friend("yellow",0,6.3,.2,1.1),Friend("pink",3.1,5.8,.2,1.1)]
def shape(t):
    k=max(0.,min(len(F_)-1.001,(t-T0-(Q("no",9.27)-9.27 if WIDE>1 else 0.))*30)); i=int(k);      # the shapes were worked out for the times of the Short
    if WIDE>1 and t>=Q("why")-.30: return F_[0]
    return F_[i]*(1-k+i)+F_[i+1]*(k-i)
def gam(t):
    """a slow turn of the paper, so that one sees it from more than one side"""
    return -.38*(1-sm(t,0,Q("no")-.6))+.07*math.sin((t-Q("two_"))*16)*sm(t,Q("two_"),.15)*(1-sm(t,Q("two_")+.35,.25))+.30*(sm(t,Q("twice")-.2,1.6)-sm(t,Q("again")+1.0,1.5))
def turn(V,a): c,s=math.cos(a),math.sin(a); W=V-O; return np.stack([c*W[...,0]-s*W[...,1],s*W[...,0]+c*W[...,1],W[...,2]],-1)+O
def cutter(C,p,m,u0,u1,t,a):
    """scissors along the closed curve C (m rows) at row p"""
    f=lambda q:np.stack([np.interp(q%m,np.arange(m+1),np.r_[C[:,k],C[:1,k]]) for k in range(3)]); P0=f(p); D=f(p+3)-f(p-3); return P0,math.atan2(D[1],D[0])
def pose(t):
    ring_,snip,many,no,twice,again,two,linked=[Q(k) for k in("ring","snip","many","no","twice","again","two","linked")]; a=gam(t); X=turn(shape(t),a); A,B=[g.copy() for g in G(X)]; on=False
    # first cut: along column 0 of A (rows i and i+N touch there)
    c0,c1=snip+.10,many-.05; e0,e1=again+.10,two-.10
    if t<no+.2:
        p=sm(t,c0,c1-c0)*1.0; p=max(0,min(1,(t-c0)/(c1-c0))); w=np.clip((p*(N+4)-((np.arange(n)-R0)%N))/3.,0,1)*.42; w=w*(1-sm(t,no-.03,.2)); A[:,0]+=(A[:,1]-A[:,0])*w[:,None]
    if again-.1<t<two: p=max(0,min(1,(t-e0)/(e1-e0))); w=np.clip((p*(n+4)-((np.arange(n)-R1)%n))/3.,0,1)*.36; A[:,H]+=(A[:,H-1]-A[:,H])*w[:,None]; B[:,0]+=(B[:,1]-B[:,0])*w[:,None]
    if t<1.3:
        u=t/.30; dz=2.6*(1-u*u) if u<1 else .55*max(0,1-((t-.30)/.17-1)**2)*(t<.64)+.14*max(0,1-((t-.64)/.09-1)**2)*(t>=.64)*(t<.82); q_=-1.5*(1-sm(t,0,.62))**1.6; c_,s_=math.cos(q_),math.sin(q_)
        for Z_ in(A,B): x,y=Z_[...,0].copy(),Z_[...,1]+.2; Z_[...,0]=c_*x-s_*y; Z_[...,1]=s_*x+c_*y-.2; Z_[...,2]+=dz
    if WIDE>1:      # the film: at the end the first ring comes back, and a line runs around it twice
        w=Q("why",1e9); u=t-w+.62; up=34*u*u if 0<u<.32 else drop(t,w-.30,3.4,.30) if t>=w-.30 else 0.
        for Z_ in(A,B): Z_[...,2]+=min(up,40.)
        C_=A[:,H]; p=sm(t,Q("turn")+.1,Q("so")-Q("turn")-.3)*.5+.5*sm(t,Q("so")+.1,2.2); on=t>Q("turn",1e9)+.1; show(ln_,on); show(dot,on)
        if on: i=np.linspace(0,p*n,400); q=np.stack([np.interp(i,np.arange(n+1),np.r_[C_[:,k],C_[:1,k]]) for k in range(3)],1); move(ln_,tube(q,.045,8)[0]); dot.location=q[-1]
    move(A_,A.reshape(-1,3)); move(B2,B.reshape(-1,3))
    for C,m,r0,s0,s1 in((G(X)[0][:N,0],N,R0,c0,c1),(G(X)[0][:,H],n,R1,e0,e1)):
        if s0-.45<t<s1+.5:
            p=max(0,min(1,(t-s0)/(s1-s0))); P0,an=cutter(C,r0+p*m,m,0,0,t,a); out=(1-sm(t,s0-.42,.42))*(.38 if s0==c0 else 1.)+sm(t,s1,.45); d=np.array([math.cos(an),math.sin(an),0]); P=P0-d*.35+np.array([2.2,-6.5,1.5])*out; sc.pose(tuple(P),(0,0,an),.62*abs(math.sin(t*11.))+.06,True); on=True
    if not on and .22<t<c0:
        P0,an=cutter(G(X)[0][:N,0],R0,N,0,0,t,a); out=1-.62*sm(t,.22,.5); d=np.array([math.cos(an),math.sin(an),0]); sc.pose(tuple(P0-d*.35+np.array([2.2,-6.5,1.5])*out+np.array([0,0,.25*math.sin(5*t)])),(0,0,an),.62*abs(math.sin(t*11.))+.06,True); on=True
    if not on: sc.pose((0,0,-60),on=False)
    b_=(1.3,3.9,7.2,10.4,13.2,16.9,19.8); at=(0,-.2,1.7)
    for i,f in enumerate(fr): jy=hop(t,twice+.15*i,.42,.6)+hop(t,linked+.55+.12*i,.42,.6); f.pose(t,None,f.see(at),1. if not no-.7<t<no else .2,jy,[b+.4*i for b in b_],turn=(.15,0,-.15)[i])
    z1=sm(t,no,1.5); z2=sm(t,two,1.3); bk=1-sm(t,Q("why")-.35,.6) if WIDE>1 else 1.; z1*=bk; z2*=bk; camera((.3*math.sin(t*.25),-12.6,20.8),(0,lerp(lerp(.9,.55,z1),.45,z2),0.),lerp(lerp(5.9-.25*sm(t,0,4),8.8,z1),9.8,z2)); anchor("mid",(0,-.2,1.7)); anchor("cut",tuple(G(X)[0][R0,0]))
if __name__=="__main__": build(); run(pose)
