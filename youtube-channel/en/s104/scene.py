"""A postcard is cut in, out, in, out and once along the middle, and pulled open to a loop (paper that does not stretch, sim.py). Three friends jump through."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
Z_=np.load(os.environ["WORK"]+"/s104/sim.npz"); P_,F_,UV_,H_=Z_["P"],Z_["F"],Z_["UV"],Z_["h"]; CZ=3.88; W,H,N=3.6,2.4,12; w=W/N; RF=.84; NF=len(P_)
def times():
    """(cutting starts, seconds per cut, middle cut starts, ends, pull, jumps)"""
    i0=Q("yes")+.85; i1=Q("then_")-.15; m0=Q("then_")+.25; m1=Q("middle")+.45; pull=Q("pull")+.05; return i0,(i1-i0)/11,m0,m1,pull,(pull+2.25,Q("one")+.35,Q("cut2")+.9)
def build():
    global card,sc_,fr,th,bd,wall2
    room(wall=8.4); box("wall",(0,8.6,17.6),(48,.4,14),mat("wall"),0,uvs=.14); lights(2200,820); board(13.,10.)
    m=mat("card",rough=.55,tex="card104",spec=.35); T=m.node_tree; b=T.nodes["Principled BSDF"]; im=[n for n in T.nodes if n.type=="TEX_IMAGE"][0]; g=T.nodes.new("ShaderNodeNewGeometry"); q=T.nodes.new("ShaderNodeMix"); q.data_type="RGBA"; T.links.new(g.outputs["Backfacing"],q.inputs[0]); T.links.new(im.outputs[0],q.inputs[6]); q.inputs[7].default_value=lin("#FFF1D6"); T.links.new(q.outputs[2],b.inputs["Base Color"])
    card=mesh("card",np.zeros((P_.shape[1],3)),F_,m,UV_); sc_=Scissors(.80); t_=mat("thread","#FFFFFF",.6); th=[mesh("thr",*tube([(0,0,0),(0,0,1)],.022,8),t_) for _ in H_]; bd=[ball("bead",(0,0,0),.085,mat(f"bead{i%3}",("#FFD23F","#4FD1B5","#FF6B6B")[i%3],.35,coat=.5),18) for i in range(len(H_))]
    fr=[Friend("yellow",0,3.3,RF,RF,lean=.22),Friend("mint",-2.75,3.5,RF,RF),Friend("pink",2.75,3.5,RF,RF,lean=-.24)]
ST=[(0,3.3),(-2.75,3.5),(2.75,3.5)]; EN=[(-2.30,-1.55),(2.30,-1.55),(0,-1.75)]; A_,C_=(0,3.3),(0,-2.25); DUR=1.0; LOW=.06      # LOW: how far below the middle of the loop the friend goes through
def way(u):
    """a jump straight through the middle of the loop, u from 0 to 1"""
    y=A_[1]+(C_[1]-A_[1])*u; v=A_[1]/(A_[1]-C_[1]); hz=(CZ-LOW-RF)/(4*v*(1-v)); return np.array([0.,y,RF+4*hz*u*(1-u)])
def place(i,t,J):
    """friend i: waits at the side, hops to the middle, jumps through the loop, hops out of the way"""
    if i==0 and t<1.1:
        if t<.27: u=(t+.08)/.35; return np.array([-1.7+1.3*u,-2.9+1.9*u,RF+(CZ-.25-RF)*(1-(1-u)**2)])
        if t<.66: u=(t-.27)/.39; return np.array([-.4-.5*u,-1.0-1.3*u,RF+(CZ-.25-RF)*(1-u*u)])
        u=max(0,min(1,(t-.70)/.36)); return np.array([-.9+.9*u,-2.3+5.6*u,RF+4*.10*u*(1-u)])
    d=t-J[i]; h=lambda a,b,u,z: np.array([a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,RF+4*z*u*(1-u)])
    if d<-.14: u=max(0,min(1,(d+.56)/.42)); return h(ST[i],A_,u if ST[i]!=A_ else 0,.45)
    if d<DUR: return way(max(0,d/DUR))
    u=max(0,min(1,(d-DUR-.22)/.42)); return h(C_,EN[i],u if EN[i]!=C_ else 0,.45)
def sheet_at(t):
    *_,pull,J=times(); k=max(0.,(t-pull))*30*.92; i=min(NF-1,int(k)); j=min(NF-1,i+1); return P_[i]*(1-(k-i if j>i else 0))+P_[j]*(k-i if j>i else 0) if k<NF-1 else P_[-1]
def clear():
    """smallest gap between the paper and the friends while they jump"""
    X=P_[-1]+np.array([0,0,CZ]); o=[]
    for g in(1,-1):
        for u in np.linspace(0,1,160):
            p=way(u); k=RF/1.18
            for c,r in((p,RF),(p+np.array([0,0,.46*k]),1.27*k),(p+np.array([.25*g*k,.5*k,1.35*k]),.66*k),(p+np.array([.6*g*k,1.1*k,2.1*k]),.28*k)): o.append((float(np.linalg.norm(X-c,axis=1).min()-r),round(float(u),2)))
    return min(o)
def pose(t):
    i0,dt,m0,m1,pull,J=times(); end=Q("total",30.); V=sheet_at(t)+np.array([0,0,CZ]); kick=.95*math.sin(9*(t-.27))*math.exp(-2.6*(t-.27)) if .27<t<2.6 else 0.; V[:,1]+=kick*(CZ+1.2-V[:,2])*.5; fi=.17*kick; swing=lambda X: np.stack([X[...,0]*math.cos(fi)+(CZ+9-X[...,2])*math.sin(fi),X[...,1],CZ+9-(CZ+9-X[...,2])*math.cos(fi)+X[...,0]*math.sin(fi)],-1); V0,V=V,swing(V); op=sm(t,pull,1.5); V=V+np.stack([0*V[:,0],.05*math.sin(t*1.7)*(V[:,2]-CZ)*.4*(1-op)+.03*math.sin(t*2.3)*op*np.sin(V[:,0]),0*V[:,0]],1); move(card,V)
    for i,h in enumerate(H_):
        p=V[h]; a=math.atan2(p[2]-CZ,p[0]); two=i in(0,5); d0=np.array([0,0,1.]); d1=np.array([math.cos(a),0,math.sin(a)]); u=sm(t,pull-.25,.35); d=(d0*(1-u)+d1*u) if two else d1; d=d/np.linalg.norm(d); on=two or t>pull-.25; L=9. if two else 9*u; show(th[i],on); show(bd[i],on)
        if on: move(th[i],tube([p,swing(V0[h]+d*(L+.01)) if kick else p+d*(L+.01)],.022,8)[0]); bd[i].location=p
    # scissors: up along one cut, down along the next, then once along the middle
    if t<i0-.30 or t>m1+.45: sc_.pose((0,0,-60),on=False)
    else:
        if t<i0+11*dt: k=max(0.,(t-i0)/dt); n=min(10,int(k)); f=min(1,k-n); x=-W/2+w*(n+1); z=CZ+(f*1.04-.52)*H*(1 if n%2==0 else -1); up=n%2==0; x0=x; rot=math.pi/2 if up else -math.pi/2; op_=.25+.55*abs(math.sin(2*math.pi*f)); off=1-sm(t,i0-.30,.28); pz=z-(1.0 if up else -1.0)*.8; at=(x0+3.5*off,-.30,pz)
        else: f=min(1,max(0,(t-m0)/(m1-m0))); x=W/2-w-(W-2*w)*f; rot=math.pi; op_=.25+.55*abs(math.sin(5*math.pi*f)); off=sm(t,m1+.02,.4); o2=1-sm(t,i0+11*dt,m0-i0-11*dt); at=(x+.8+1.2*o2-5*off,-.30,CZ-.2*o2)
        sc_.pose(at,(math.pi/2,-rot,0),op_)
    b_=(1.3,4.1,8.4,12.2,15.9,19.4,23.1)
    for i,q in enumerate(fr):
        u=(t-J[i])/DUR; pr=sm(t,J[i]-.30,.25)*(1-sm(t,J[i]-.05,.06)); q.p=place(i,t,J); s2=hop(t,Q("big")+.12*i,.42,.5)+hop(t,end-1.35+.1*i,.42,.55)*(u>1)+hop(t,end-.8+.1*i,.42,.45)*(u>1); q.pose(t,None,(0,-.15) if u>1.1 else q.see((0,0,CZ)),((1. if t<.27 else -.7 if t<1.25 else .15) if i==0 else 1. if t<.3 else .2) if t<Q("hole") else 1. if t>pull+.8 else .15,s2-.10*pr,[b+.5*i for b in b_],turn=0. if u>.05 else (0,.14,-.14)[i])
    camera((.35*math.sin(t*.2),-19.,5.9),(0,0,3.28),7.55-.3*sm(t,0,4)); anchor("c",(0,-.05,CZ))
    if t<pull:
        for k in range(1,N): X=-W/2+k*w; lo,hi=(-H/2+w,H/2-w) if k%2 else (-H/2,-w); anchor(f"l{k}",(X,-.03,CZ+lo)); anchor(f"h{k}",(X,-.03,CZ+hi)); anchor(f"m{k}",(X,-.03,CZ+w)); anchor(f"t{k}",(X,-.03,CZ+H/2))
        anchor("ma",(W/2-w,-.03,CZ)); anchor("mb",(-W/2+w,-.03,CZ))
if __name__=="__main__": build(); run(pose)
