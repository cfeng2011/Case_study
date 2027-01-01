"""Everyone jumps. The crowd: about 260 small friends, copies of eight, standing on the ball and looking at us; the Earth braces itself and waits."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from onebox import *
import party; party.RX=-.06
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
RE=2.85; EC=np.array([0.,0.,-.30]); PIT=math.radians(9); K=RE/1.18; N=300; r=.158; COLS=(("yellow",1),("pink",0),("blue",0),("green",1),("orange",0),("mint",0),("purple",0),("red",0))
def mini(k,hat):
    """one small friend as a single object: head, hat, eyes"""
    def cone(a,b,z0,z1,m,n=10): return [(a*math.cos(q),a*math.sin(q),z0) for q in np.arange(n)/n*math.tau]+[(b*math.cos(q),b*math.sin(q),z1) for q in np.arange(n)/n*math.tau],[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    V=[];F=[];M=[]
    def add(v,f,mi): k_=len(V); V.extend(v); F.extend([tuple(i+k_ for i in g) for g in f]); M.extend([mi]*len(f))
    def sph(c,rr,mi,a=10,b=6): v=[(c[0]+rr*math.sin(p)*math.cos(q),c[1]+rr*math.sin(p)*math.sin(q),c[2]+rr*math.cos(p)) for p in np.linspace(0.02,math.pi-.02,b+1) for q in np.arange(a)/a*math.tau]; add(v,[(j*a+i,(j+1)*a+i,(j+1)*a+(i+1)%a,j*a+(i+1)%a) for j in range(b) for i in range(a)],mi)
    sph((0,0,r),r,0,16,10)
    if hat: v,f=cone(r*.80,r*.06,r*1.62,r*2.7,1,14); add(v,f,1); sph((0,0,r*2.75),r*.2,2,8,4)
    for sg in(-1,1): sph((sg*.36*r,-.84*r,1.22*r),r*.28,2,10,6); sph((sg*.36*r,-1.07*r,1.24*r),r*.15,3,8,5)
    v,f=tube([(.34*r*q,-math.sqrt(1-.0-(.34*q)**2-(.30-.16*q*q)**2)*r,r*(.70+.16*q*q)) for q in np.linspace(-1,1,7)],.055*r,5); add(v,f,3)
    return mesh("mini"+k,V,F,[mat("sk"+k,SKIN[k],.5,emit=.05),mat("cp"+k,CAPS.get(k,"#F2C230"),.9),mat("wh","#FFFFFF",.6),mat("bk","#0B1020",.3)],mi=M)
def build():
    global earth,eyes,mo,G,P0,nr,hh,TR
    reset("#16235C",.62,expo=.15); sun("sun",(.45,.80,-.65),3.4,5,"#FFF4E0"); area("fill",(5,-9,2),(0,0,0),7,360,"#BFD6FF"); stars()
    earth=globe(RE,mat("earthm",rough=.42,tex="earth",spec=.4,coat=.4)); earth.location=EC; earth.rotation_euler=(.18,0,-1.05)
    ew,pm=mat("eyew","#FFFFFF",.25,coat=.5),mat("pupil","#0B1020",.2,coat=.6); eyes=[(ball("eye",(0,0,0),.25*K,ew),ball("pup",(0,0,0),.14*K,pm),mesh("lid",*tube([(.22*K*math.cos(q),0,-.12*K*math.sin(q)) for q in np.linspace(0,math.pi,12)],.036*K,8),pm),mesh("lid2",*tube([(.20*K*q,0,.07*K*(1-abs(q))) for q in np.linspace(-1,1,9)],.036*K,8),pm),sg) for sg in(-1,1)]; mo=Friend("blue",*EC,RE,hat=None)
    rg=np.random.default_rng(12); G=[]; ga=math.pi*(3-math.sqrt(5)); n=[]; zmin=math.cos(math.radians(60))
    for i in range(N): z=1-(1-zmin)*(i+.5)/N; a=i*ga; s_=math.sqrt(1-z*z); n.append((s_*math.cos(a),s_*math.sin(a),z))
    nr=np.array(n)+rg.normal(0,.010,(N,3)); nr/=np.linalg.norm(nr,axis=1)[:,None]; nr=nr[nr[:,1]<.35]; M_=len(nr); hh=rg.uniform(.80,1.2,M_); who=rg.integers(0,len(COLS),M_); P0=[np.where(who==k)[0] for k in range(len(COLS))]
    # a small triangle under everybody: its normal is "up", its first side points to his left hand, so all look at the camera (and a bit past it)
    f=np.tile((0,-1.,0.),(M_,1)); ya=rg.normal(0,.28,M_); f=np.stack([np.sin(ya),-np.cos(ya),0*ya],1); up_=nr*.38+np.array([0,-.10,.62]); up_/=np.linalg.norm(up_,axis=1)[:,None]; f-=up_*(f*up_).sum(1)[:,None]; f/=np.linalg.norm(f,axis=1)[:,None]; X=np.cross(-f,up_); TR=.01*np.stack([-X+f*.577,X+f*.577,-f*1.155],1)
    for k,(c,ht) in enumerate(COLS):
        m_=len(P0[k]); o=mesh("pts",(nr[P0[k]][:,None]*RE+TR[P0[k]]).reshape(-1,3),[(3*i,3*i+1,3*i+2) for i in range(m_)],mat("x")); o.instance_type="FACES"; o.use_instance_faces_scale=False; o.show_instancer_for_render=False; ch=mini(c,ht); ch.parent=o; o.location=EC; G.append((o,ch))
def jumpt(): return Q("jump")+.10
def up(t):
    """height of everybody, one jump that all begin and end together, and small excited hops before"""
    return hop(t,jumpt(),.62,.62)+sum(hop(t,b,.34,.19) for b in(.10,.55,1.00,1.45))+.0
def pose(t):
    j=jumpt(); L=j+.62; h=up(t); cr=sm(t,j-.28,.2)*(1-sm(t,j-.02,.05)); late=sum(hop(t,Q("its_c")+.05+.40*k,.34,.28) for k in range(4))
    for k,(o,ch) in enumerate(G): i=P0[k]; move(o,(nr[i][:,None]*(RE-.01+(h*hh[i]+late*(.6+.4*np.sin(i*1.7)))[:,None,None])+TR[i]).reshape(-1,3)); ch.scale=(1,1,1-.3*cr)
    brace=sm(t,Q("three")+.1,.25)*(1-sm(t,L+.75,.12)); peek=t>L+.75; shock=.05*math.exp(-max(0,t-L)*5)*math.sin(max(0,t-L)*30) if t>L else 0.
    earth.location=EC; lk=(0,1.) if t<Q("three") else ((.9*math.sin((t-L)*2.6),.5) if peek and t<Q("earth_") else (0,.9 if t<Q("its_c") else .1)); bk=any(abs(t-b)<.07 for b in(1.9,4.4,16.2,19.3,22.0))
    for e,pu,l1,l2,sg in eyes:
        one=peek and t<L+1.35 and sg>0; shut=brace>.5 or one; v=Vector((sg*.44,-1.02,.06)).normalized(); f=Vector(EC)+v*1.07*K; e.location=f; pu.location=f+(v+Vector((lk[0]*.62,0,lk[1]*.55))).normalized()*.150*K; on=not shut and not bk; show(e,on); show(pu,on); show(l1,bk and not shut); show(l2,shut)
        for l in(l1,l2): l.location=f+v*.19*K; l.rotation_euler=(0,0,sg*.38)
    m=-.9 if brace>.5 else .1 if t<Q("earth_") and peek else 1.; mo.pose(0.,tuple(EC),(0,0),m); show(mo.h,False); [show(o,False) for g in mo.eyes for o in g[:3]]
    anchor("top",(0,-.5,EC[2]+RE+.5)); anchor("face",(0,-RE,EC[2])); e=np.array([0,-math.cos(PIT),math.sin(PIT)]); z=1-sm(t,Q('how')-.15,.8)+.0; cc=np.array([0,0,lerp(.42,2.12,z)]); camera(tuple(cc+e*26),tuple(cc),lerp(7.9,4.3,z))
if __name__=="__main__": build(); run(pose)
