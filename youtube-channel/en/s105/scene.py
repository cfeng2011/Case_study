"""A quarter through a hole as big as a dime: fold the paper, lift both ends, the hole becomes a slot (paper that bends but does not stretch, sim.py)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
import importlib.util
sp=importlib.util.spec_from_file_location("sim105",D_+"/sim.py"); sim=importlib.util.module_from_spec(sp); sp.loader.exec_module(sim)
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
Z_=np.load(os.environ["WORK"]+"/s105/sim.npz"); P_,F_,UV_,ZC,DD,(I0,I1)=Z_["P"],Z_["F"],Z_["UV"],Z_["z"],Z_["d"],Z_["i"]; ZF=3.72; ZH=ZF-sim.LH/2; RQ,RD,TH=sim.RQ,sim.RD,sim.TH; KF=int(np.argmax(ZC<ZC[0]-1.15)); KL=int(np.argmax(ZC<RQ-ZF)) or len(ZC)-1; Z0=float(ZC[0])      # picture in which the coin is on its way down; in which it reaches the table
E0=int(np.argmin(np.hypot(sim.V[:,0]+sim.W/2,sim.V[:,1]))); E1=int(np.argmin(np.hypot(sim.V[:,0]-sim.W/2,sim.V[:,1]))); C0=int(np.argmin(np.hypot(sim.V[:,0]+sim.W/2,sim.V[:,1]-sim.H/2))); C1=int(np.argmin(np.hypot(sim.V[:,0]-sim.W/2,sim.V[:,1]-sim.H/2)))
def pic(t):
    """which picture of the calculation is shown at t"""
    lift,drops,thats,slot,longer=[Q(k) for k in("lift","drops","thats","slot","longer")]; f=lambda a,b: 4+(KF-4)*max(0,min(1,(t-a)/(b-a)))
    if t<thats-.10: a,b=lift+.15,drops+.15; return f(a,b) if t<b else min(len(ZC)-1,KF+(t-b)*30)
    if t<thats+.60: u=sm(t,thats-.10,.6); k=(len(ZC)-1)*(1-u)+4*u; return k
    a,b=thats+.75,longer+.55; return f(a,b) if t<b else min(len(ZC)-1,KF+(t-b)*30)
def at(A,k): i=min(len(A)-1,int(k)); j=min(len(A)-1,i+1); return A[i]*(1-(k-i))+A[j]*(k-i)
def build():
    global pap,qu,di,fr,th,bd
    room(wall=8.4); box("wall",(0,8.6,17.6),(48,.4,14),mat("wall"),0,uvs=.14); lights(2200,820); board(13.,10.)
    m=mat("origami",rough=.6,tex="origami",spec=.3,rep=(1.,.92)); T=m.node_tree; b=T.nodes["Principled BSDF"]; im=[n for n in T.nodes if n.type=="TEX_IMAGE"][0]; g=T.nodes.new("ShaderNodeNewGeometry"); q=T.nodes.new("ShaderNodeMix"); q.data_type="RGBA"; T.links.new(g.outputs["Backfacing"],q.inputs[0]); T.links.new(im.outputs[0],q.inputs[7]); q.inputs[6].default_value=lin("#FFE9B8"); T.links.new(q.outputs[2],b.inputs["Base Color"])
    pap=mesh("paper",np.zeros((P_.shape[1],3)),F_,m,UV_); qu=Coin(RQ,TH,"quarter"); di=Coin(RD,1.35*sim.K,"dime",118); t_=mat("thread","#FFFFFF",.6); th=[mesh("thr",*tube([(0,0,0),(0,0,1)],.022,8),t_) for _ in range(4)]; bd=[ball("bead",(0,0,0),.085,mat(f"bead{i%3}",("#FFD23F","#4FD1B5","#FF6B6B")[i%3],.35,coat=.5),18) for i in range(4)]
    fr=[Friend("yellow",-2.95,2.6,.95,.95),Friend("pink",2.95,2.6,.95,.95,lean=-.26)]
def pose(t):
    dime_,can,fold_,inside,stuck,lift,drops,thats=[Q(k) for k in("dime_","can","fold_","inside","stuck","lift","drops","thats")]; go=Q("go"); end=Q("total",30.); O=np.array([0,0,ZF]); ph=math.pi*sm(t,inside-.15,.95); k=pic(t)
    HIT=(.34,.78); kick=sum(.34*math.sin(13*(t-h_))*math.exp(-5.5*(t-h_)) for h_ in HIT if h_<t<h_+1.2); V=(sim.fold(ph) if t<lift+.1 else at(P_,k))+O; V=V+np.stack([0*V[:,0],(.03*math.sin(t*1.8)+kick)*(V[:,2]-ZF)*.3*(1-sm(t,inside,.5)),0*V[:,0]],1); move(pap,V)
    # dime: fills the hole at first, then comes out to the front and drops
    u=sm(t,dime_+.05,.75); dt=max(0,t-dime_-.85); z=max(RD,ZH-4.9*2.2*dt*dt); on=t<dime_+2.3; tip=sm(t,dime_+1.45,.35); di.pose((-.02-1.9*sm(t,dime_+.9,.8)*0,-.02-2.2*u+kick*(ZH-ZF)*.3,z*(1-tip)+(.06)*tip if z<=RD+.001 else z),(-math.pi/2*tip,.3*u,0),on)
    # quarter: big in front of the hole, bumps against the paper, then goes inside
    a=sm(t,can-.15,.7); b=abs(math.sin(max(0,min(1,(t-can-.75)/.9))*math.tau)); y=-2.3+1.95*sm(t,can+.25,.5)-.35*b*(can+.75<t<can+1.65); home=np.array([2.05,-2.4,RQ]); bs=sm(t,can+1.75,.5); show_=np.array([1.32*bs,y-.35*bs,ZH+1.47*bs+.05*math.sin(t*2.4)*bs]); p=home*(1-a)+show_*a; p[2]+=1.1*4*a*(1-a)*.5; rz=0.
    if t<1.35: w_=float(np.interp(t,[0,.34,.56,.78,1.25],[.22,1,.55,1,0])); w_=w_*w_*(3-2*w_); p=home*(1-w_)+np.array([0,-.16,ZH])*w_; p[2]+=.5*w_*(1-w_)*4*.4; rz=-.9*(1-w_)*(t<.34)
    i_=sm(t,fold_-.15,.75); p=p*(1-i_)+np.array([0,0,ZF+Z0])*i_; p[1]-=.55*4*i_*(1-i_)*.5
    rot=(0,rz,0)
    if t>=lift+.1:
        zc=float(at(ZC,k)); p=np.array([0,0,ZF+zc]); w=0.
        if p[2]<=RQ: 
            tl=(drops+.15 if t<thats-.1 else Q("longer")+.55)+(KL-KF)/30; w=max(0.,t-tl) if t<thats-.1 or t>thats+.6 else 1.; q_=min(1,w/.55); ang=math.pi/2*q_**2; p=np.array([0,-.9*q_*.6,RQ*math.cos(ang)+TH/2*math.sin(ang)+.05*abs(math.sin(14*w))*math.exp(-5*w)]); rot=(-ang+.10*math.sin(26*w)*math.exp(-5*w)*(q_>=1),0,0)
    elif stuck-.1<t<lift: p[2]-=.03*abs(math.sin((t-stuck)*16))*math.exp(-2.2*(t-stuck)); rot=(0,.06*math.sin((t-stuck)*20)*math.exp(-2.5*(t-stuck)),0)
    qu.pose(tuple(p),rot)
    # threads: two at the top, later two that lift the ends of the fold
    up=sm(t,inside+.2,.5); ls=sm(t,lift-.35,.35)
    for i,(v,on) in enumerate(((C0,up<.99),(C1,up<.99),(E0,ls>0),(E1,ls>0))):
        q=V[v].copy(); s=-1 if i%2==0 else 1
        if i<2: q=q+np.array([0,0,9*up]); d=np.array([0,0,1.]); L=9
        else: d=np.array([s*.30,0,.95]); q=q+d*7*(1-ls); L=9
        show(th[i],on); show(bd[i],on)
        if on: move(th[i],tube([q,q+d*L],.022,8)[0]); bd[i].location=q
    b_=(1.5,4.4,7.9,11.6,15.2,18.9,22.6); free=t>drops+.25 and t<thats-.1 or t>Q("longer")+.7
    for i,q in enumerate(fr): s2=hop(t,.34+.1*i,.34,.3)+hop(t,.80+.1*i,.34,.3)+hop(t,drops+.55+.1*i,.42,.5)+hop(t,end-1.1+.1*i,.42,.5); q.pose(t,None,q.see(p if t>can-.2 else (0,0,ZF)),1. if t<can or free or t>thats else .1 if t<stuck or t>lift else -.5,s2,[c+.5*i for c in b_],turn=(.16,-.16)[i])
    camera((.35*math.sin(t*.2),-19.,5.6),(0,0,3.30),7.45-.3*sm(t,0,4)); [anchor(n,tuple(V[i])) for n,i in(("i0",I0),("i1",I1))]; anchor("hole",(0,-.1,ZF)); anchor("q",tuple(p)); anchor("ql",(p[0]-RQ,p[1]-.1,p[2])); anchor("qr",(p[0]+RQ,p[1]-.1,p[2])); anchor("dd",(float(at(DD,k)) if t>lift+.1 else float(DD[0]),0,0))
if __name__=="__main__": build(); run(pose)
