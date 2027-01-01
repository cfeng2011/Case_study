"""Models and the clock of the film "What If One Ant Doubled Every 3 Seconds?": ant, swarm, heap, cat, mug, elephant. Film time = ant time: the number doubles at 3, 6, 9 … seconds."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from onebox import *
import party; STEP=3.; M0=5e-6; PACK=600.      # kg per ant; kg per cubic meter of heap
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
def back(u,c=1.2): u=max(0.,min(1.,u)); return 1+(c+1)*(u-1)**3+c*(u-1)**2
def jig(t): return 7*t if t<22 else 154+2.6*(t-22)      # how fast the small ants hop: calm when there are many (a trembling crowd turns to mush in the video)
def NN(t,d=.6):
    """doublings at second t; every step takes d seconds and swings a little over"""
    k=int(t/STEP+1e-6); return 0. if k<=0 else k-1+back((t-STEP*k)/d)
def vol(n): return M0*2.**n/PACK
def high(n): return (vol(n)/math.pi)**(1/3)      # height of a heap with slopes of 30 degrees; its radius is 1.732 times that
def wide_(K,t):
    """camera width between knots (time, width), smooth on a logarithmic scale"""
    T=[a for a,_ in K]; L=[math.log(b) for _,b in K]
    if t<=T[0]: return K[0][1]
    if t>=T[-1]: return K[-1][1]
    i=max(j for j in range(len(T)) if T[j]<=t); d=[(L[j+1]-L[j])/(T[j+1]-T[j]) for j in range(len(T)-1)]; m=[d[0]]+[0. if d[j-1]*d[j]<=0 else 2*d[j-1]*d[j]/(d[j-1]+d[j]) for j in range(1,len(d))]+[d[-1]]
    h=T[i+1]-T[i]; u=(t-T[i])/h; return math.exp((2*u**3-3*u**2+1)*L[i]+(u**3-2*u**2+u)*h*m[i]+(-2*u**3+3*u**2)*L[i+1]+(u**3-u**2)*h*m[i+1])
BODY="#B24E29"; DARK="#5A2614"
def ant(name="ant",lod=0,hat=None):
    """one ant, feet at z=0, 1.3 long without feelers, looking to -y"""
    V=[];F=[];M=[]
    def add(v,f,mi): k=len(V); V.extend([tuple(q) for q in v]); F.extend([tuple(i+k for i in g) for g in f]); M.extend([mi]*len(f))
    def sph(c,r,mi,a,b): add([(c[0]+r[0]*math.sin(p)*math.cos(q),c[1]+r[1]*math.sin(p)*math.sin(q),c[2]+r[2]*math.cos(p)) for p in np.linspace(.02,math.pi-.02,b+1) for q in np.arange(a)/a*math.tau],[(j*a+i,(j+1)*a+i,(j+1)*a+(i+1)%a,j*a+(i+1)%a) for j in range(b) for i in range(a)],mi)
    a,b,k=((9,6,4),(28,18,10))[lod]; sph((0,-.44,.38),(.22,.20,.20),0,a,b); sph((0,-.10,.34),(.125,.21,.13),0,a,b); sph((0,.37,.38),(.215,.31,.20),0,a,b)
    for s in(-1,1):
        sph((s*.115,-.575,.47),(.098,)*3,2,max(8,a*2//3),max(5,b*2//3)); sph((s*.108,-.655,.475),(.056,)*3,3,max(6,a//2),max(4,b//2)); add(*tube([(s*.07,-.55,.54),(s*.13,-.66,.72),(s*.17,-.82,.80),(s*.19,-.95,.74)][:4 if lod else 3],.021,k),1)
        for y0,y1,y2 in((-.20,-.34,-.50),(-.10,-.05,-.06),(.00,.20,.38)): add(*tube([(s*.07,y0,.31),(s*.34,y1,.50),(s*.56,y2,.0)],.027,k),1)
    if lod: add(*tube([(x,-.635+.35*x*x*2,.315+.9*x*x) for x in np.linspace(-.085,.085,9)],.014,6),3)
    o=mesh(name,V,F,[mat("antb",BODY,.38,spec=.5,coat=.3,emit=.05),mat("antd",DARK,.5,emit=.03),mat("antw","#FFFFFF",.3,emit=.10),mat("antp","#0B1020",.25)],mi=M)
    if hat: c=mat("ahat",hat,.9); w=mat("awool","#FFFFFF",1.); g=group("ahatg",[lathe("acone",[(.135,0),(.10,.10),(.05,.22),(.004,.32)],c,20),ball("apom",(0,0,.33),.042,w,14)]+[ring("abrim",.135,.028,w,24,8)]); g.parent=o; g.location=(.02,-.40,.555); g.rotation_euler=(-.20,.16,0); o["hat"]=1
    return o
def swarm(name,n,child):
    """n places for copies of child; set() says where they stand, where they look and how big they are (1 = as modeled)"""
    o=mesh(name,np.zeros((3*n,3)),[(3*i,3*i+1,3*i+2) for i in range(n)],mat("x")); o.instance_type="FACES"; o.use_instance_faces_scale=True; o.instance_faces_scale=1.; o.show_instancer_for_render=False; child.parent=o; return o
def unit(a): a=np.asarray(a,float); return a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-12)
def set_(o,P,F,U,S):
    """places P, looking directions F, up directions U, sizes S"""
    P=np.asarray(P,float); U=unit(np.broadcast_to(U,P.shape)); F=np.broadcast_to(F,P.shape); Y=-unit(F-U*(F*U).sum(1)[:,None]); X=np.cross(Y,U); a=(1.5197*np.maximum(np.broadcast_to(S,(len(P),)),1e-4))[:,None]; move(o,np.stack([P-a*(X/2+Y*.28868),P+a*(X/2-Y*.28868),P+a*Y*.57735],1).reshape(-1,3))
def spiral(n,c=1.): k=np.arange(n)+.35; a=k*math.pi*(3-math.sqrt(5)); r=c*np.sqrt(k); return np.stack([r*np.cos(a),r*np.sin(a)],1)
def antmat(name="heapm",scale=7.,col=("#6B2B15","#B24E29","#DC7C4A")):
    """ant brown, speckled"""
    if name in _M: return _M[name]
    m=mat(name,BODY,.75,spec=.25); T=m.node_tree; b=next(q for q in T.nodes if q.type=="BSDF_PRINCIPLED"); tc=T.nodes.new("ShaderNodeTexCoord"); vo=T.nodes.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value=scale; cr=T.nodes.new("ShaderNodeValToRGB"); E=cr.color_ramp.elements; E[0].position=.0; E[0].color=lin(col[2]); E[1].position=.62; E[1].color=lin(col[0]); x=E.new(.28); x.color=lin(col[1])
    T.links.new(tc.outputs["Object"],vo.inputs["Vector"]); T.links.new(vo.outputs["Distance"],cr.inputs[0]); T.links.new(cr.outputs[0],b.inputs["Base Color"]); bu=T.nodes.new("ShaderNodeBump"); bu.inputs["Strength"].default_value=.8; bu.inputs["Distance"].default_value=.02; bu.invert=True; T.links.new(vo.outputs["Distance"],bu.inputs["Height"]); T.links.new(bu.outputs[0],b.inputs["Normal"]); _M[name]=m; return m
_M={}
class Heap:
    """a heap (radius 1, height 1 before scaling) with ants walking on it"""
    def __init__(s,n=2600,seed=4,scale=34.,bumps=.05,name="heap"):
        rg=np.random.default_rng(seed); s.R=np.linspace(0,1,40); s.A=np.arange(120)/120*math.tau; G=rg.normal(size=(9,2)); ph=rg.uniform(0,6.3,9); s.f=lambda x,y: sum(np.sin(4.2*(g[0]*x+g[1]*y)+p) for g,p in zip(G,ph))/9
        V=[(0,0,s.z(0,0))]+[(r*math.cos(a),r*math.sin(a),s.z(r*math.cos(a),r*math.sin(a))) for r in s.R[1:] for a in s.A]; m=len(s.A); F=[(0,1+i,1+(i+1)%m) for i in range(m)]+[(1+j*m+i,1+(j+1)*m+i,1+(j+1)*m+(i+1)%m,1+j*m+(i+1)%m) for j in range(len(s.R)-2) for i in range(m)]; s.o=mesh(name,V,F,antmat(name+"m",scale)); s.n=n
        a=rg.uniform(0,math.tau,n); r=np.sqrt(rg.uniform(0,1,n)); k=(np.sin(a)<.75)|(r<.5); a[~k]=-abs(a[~k])%math.tau; s.a,s.r=a,r; s.yaw=rg.normal(0,.55,n); s.ph=rg.uniform(0,6.3,n); s.sz=rg.uniform(.8,1.2,n); s.sw=swarm(name+"s",n,ant(name+"a"))
    def z(s,x,y): r=np.hypot(x,y); q=.10; f=1-np.sqrt(r*r+q*q)+ (math.sqrt(1+q*q)-1); return np.maximum(-.02,f/(1-q+math.sqrt(1+q*q)-1)*(1+.10*s.f(x,y))+.035*s.f(3.1*x,3.1*y)*np.clip(1.15-r,0,1))
    def put(s,x,y,R,H):
        """places on the heap and the directions away from it, for points x,y in units of the radius"""
        d=.02; nx=-(s.z(x+d,y)-s.z(x-d,y))/(2*d)*H/R; ny=-(s.z(x,y+d)-s.z(x,y-d))/(2*d)*H/R; return np.stack([x*R,y*R,s.z(x,y)*H],1),unit(np.stack([nx,ny,np.ones_like(nx)],1))
    def pose(s,t,R,H,at=(0,0,0),size=.05,on=True,edge=1.):
        """R radius, H height, size of one ant in units of the scene"""
        show(s.o,on); show(s.sw.children[0],on)
        if not on: return
        s.o.location=at; s.o.scale=(R,R,H); a=s.a+.04*np.sin(t*.6+s.ph); r=np.clip(s.r+.014*np.sin(t*.8+s.ph*2),0,1.02)*edge; x,y=r*np.cos(a),r*np.sin(a); P,U=s.put(x,y,R,H)
        yw=s.yaw+.35*np.sin(t*1.0+s.ph*3); F=np.stack([np.sin(yw),-np.cos(yw),0*yw],1); P[:,2]+=size*(.03+.035*np.abs(np.sin(t*2.6+s.ph))); P+=np.asarray(at,float); set_(s.sw,P,F,U*.55+np.array([0,-.12,.55]),s.sz*size)
    def top(s,H,at=(0,0,0)): return (at[0],at[1],at[2]+float(s.z(0.,0.))*H)
class Cat:
    """sits, looks, does not care; head radius .5, about 2 high"""
    def __init__(s,col="#F2A65A",dark="#C9742B"):
        f=mat("fur",col,.75,sheen=.3,emit=.05); d=mat("furd",dark,.8,emit=.04); w=mat("furw","#FFF6EA",.8,emit=.05); P_=[ball("cb",(0,.16,.62),.56,f,36,(1,.92,1.12)),ball("cch",(0,-.24,.66),.34,w,28,(.86,.62,1.05))]
        P_+=[ball("cp",(x,-.42,.11),.15,w,20,(1,1.35,.75)) for x in(-.20,.20)]+[mesh("ctl",*tube([(.42*math.cos(a)+.10,.40-.10*math.sin(a)+.0*a,.13+.10*q) for q,a in zip(np.linspace(0,1,14)**2*3.,np.linspace(.9,-2.2,14))],np.linspace(.12,.085,14),10),d)]
        h=ball("ch",(0,0,0),.50,f,40,(1.04,.95,.92)); E=[lathe("ce",[(.19,0),(.12,.16),(.0,.36)],f,4) for _ in(0,1)]; EI=[lathe("cei",[(.11,0),(.07,.10),(.0,.24)],mat("furp","#FFB3B8",.8),4) for _ in(0,1)]
        for i,sg in enumerate((-1,1)): E[i].location=(sg*.29,-.02,.30); E[i].rotation_euler=(0,sg*.36,.785); EI[i].location=(sg*.285,-.085,.315); EI[i].rotation_euler=(.10,sg*.36,.785)
        st=[mesh("cst",*tube([(x,-.30-.0*abs(x),.415+.0*x),(x*1.05,-.10,.475)],.030,8),d) for x in(-.12,0.,.12)]; mz=ball("cmz",(0,-.42,-.13),.17,w,24,(1.25,.75,.80)); no=ball("cno",(0,-.555,-.06),.045,mat("furn","#E8687A",.5),14,(1.3,.8,.9)); wh=[mesh("cwh",*tube([(sg*.16,-.50,-.13+.03*j),(sg*.62,-.44,-.10+.10*j)],.009,5),mat("whisk","#FFFFFF",.6,emit=.3)) for sg in(-1,1) for j in(-1,0,1)]
        s.eyes=[(ball("cey",(sg*.19,-.40,.08),.125,mat("cew","#E9F7B0",.3,emit=.15),20,(1,.55,1)),ball("cpu",(sg*.19,-.468,.08),.062,mat("pupil","#0B1020",.2,coat=.6),16,(.75,.5,1.25)),mesh("cld",*tube([(sg*.19+.11*math.cos(a),-.485,.085-.055*math.sin(a)) for a in np.linspace(0,math.pi,9)],.017,6),mat("pupil")),sg) for sg in(-1,1)]; s.hd=group("chead",[h,mz,no]+E+EI+st+wh+[x for e_ in s.eyes for x in e_[:3]]); s.g=group("cat",P_+[s.hd]); s.hd.location=(0,-.10,1.36)
    def pose(s,t,at,k=1.,turn=0.,look=(0,0),closed=False,on=True,nod=0.):
        s.g.location=at; s.g.scale=(k,k,k); s.g.rotation_euler=(0,0,turn); s.hd.rotation_euler=(.06+nod,.05*math.sin(t*.8),-.6*look[0]*.5); cl=closed or (t%4.3)<.13
        for o in party_all(s.g): show(o,on)
        for e_,p,l,sg in s.eyes: show(e_,on and not cl); show(p,on and not cl); show(l,on and cl); p.location=(sg*.19+.045*look[0],-.468,.08+.04*look[1])
def party_all(g): return [o for c in g.children for o in ([c] if c.type!="EMPTY" else party_all(c))]
class Face:
    """two eyes and a mouth for anything: pose(at, k) puts it with its middle at a point, k = half the distance of the eyes"""
    def __init__(s,skin=None,mouth="#5A1626",eye=.62,pup=.56):
        s.e=eye; s.pu=pup; s.eyes=[(ball("fe",(0,0,0),eye,mat("eyew","#FFFFFF",.25,coat=.5,emit=.08),32,(1,.55,1)),ball("fp",(0,0,0),eye*pup,mat("pupil","#0B1020",.2,coat=.6),24,(1,.5,1)),mesh("fl",*tube([(eye*.95*math.cos(a),-.30*eye,-eye*.55*math.sin(a)) for a in np.linspace(0,math.pi,12)],.075,8),mat("pupil")),sg) for sg in(-1,1)]
        s.m=mesh("fm",*tube(s._m(1.),.075,8),mat("fmouth"+mouth,mouth,.4)); s.g=group("face",[x for q in s.eyes for x in q[:3]]+[s.m]); s.all=[x for q in s.eyes for x in q[:3]]+[s.m]
    def _m(s,mood,w=.62): return [(u*w,-.10+.10*u*u,-1.02-.26*mood*(1-u*u)+.10*mood) for u in np.linspace(-1,1,15)]
    def pose(s,t,at,k=1.,look=(0,0),mood=1.,closed=0.,on=True,rot=(0,0,0),big=1.,w=.62):
        s.g.location=at; s.g.scale=(k,k,k); s.g.rotation_euler=rot; cl=closed>.5 or (t%3.7)<.12
        for e_,p,l,sg in s.eyes: show(e_,on and not cl); show(p,on and not cl); show(l,on and cl); e_.location=(sg,0,0); e_.scale=(big,.55*big,big); r=s.e*big*(1-s.pu/big)*.92; n=max(1.,math.hypot(*look)); p.location=(sg+look[0]/n*r,-.33*s.e*big,look[1]/n*r); l.location=(sg,0,0)
        move(s.m,tube(s._m(mood,w),.075,8)[0]); show(s.m,on)
class Elephant:
    """13 units high (3.2 m when a unit is 24.5 cm), looks to -y"""
    def __init__(s):
        g=mat("ele","#9FB2C8",.75,emit=.04); d=mat("eled","#8299B3",.8,emit=.03); iv=mat("ivory","#FFF6DF",.4); pk=mat("elep","#F0A9B5",.8); P_=[ball("eb",(0,5.0,6.9),4.5,g,44,(.96,1.25,.98))]
        P_+=[lathe("el",[(0,0),(1.25,0),(1.38,.25),(1.2,1.1),(1.15,3.),(1.5,5.5),(0,5.5)],g,28) for _ in range(4)]; [setattr(o,"location",(x,y,0)) for o,(x,y) in zip(P_[1:5],((-2.3,1.8),(2.3,1.8),(-2.4,8.6),(2.4,8.6)))]; P_+=[ball("et",(x+dx,y-1.1,.42),.36,iv,12,(1,.6,1)) for x,y in((-2.3,1.8),(2.3,1.8)) for dx in(-.62,0,.62)]
        P_.append(mesh("tail",*tube([(.3*math.sin(u*2),10.4+.5*u,7.6-4.2*u) for u in np.linspace(0,1,10)],np.linspace(.28,.14,10),8),d)); h=[ball("eh",(0,0,0),3.0,g,44,(1.,.92,1.02)),ball("eh2",(0,.3,1.5),2.3,g,36,(1,.9,.8))]
        s.ear=[]
        for sg in(-1,1): e_=group("ear",[ball("e1",(sg*2.1,0,0),2.5,g,32,(1,.16,1.12)),ball("e2",(sg*2.1,-.18,-.05),2.0,pk,32,(1,.14,1.1))]); e_.location=(sg*2.2,.5,.9); s.ear.append((e_,sg))
        s.tr=mesh("trunk",*tube(s._t(0.),s._r(),16),g); tk=[mesh("tusk",*tube([(sg*1.15,-2.2,-1.1),(sg*1.45,-3.4,-1.9),(sg*1.45,-4.6,-1.7)],[.34,.27,.06],10),iv) for sg in(-1,1)]; s.f=Face(eye=.66); s.hd=group("ehead",h+[q[0] for q in s.ear]+[s.tr]+tk+[s.f.g]); s.hd.location=(0,-.6,9.4); s.g=group("elephant",P_+[s.hd]); s.all=party_all(s.g)
    def _r(s): return np.linspace(.98,.42,18)
    def _t(s,t): u=np.linspace(0,1,18); return np.stack([.9*np.sin(t*1.3)*u**2,-2.3-1.5*np.sin(u*1.6)-.9*u*u*np.cos(t*.9),-.4-6.2*u+1.9*u**4],1)
    def pose(s,t,at,turn=0.,sq=1.,on=True,look=(0,-.4),mood=.6):
        [show(o,on) for o in s.all]; s.g.location=at; s.g.rotation_euler=(0,0,turn); s.g.scale=(1/math.sqrt(sq),1/math.sqrt(sq),sq); move(s.tr,tube(s._t(t),s._r(),16)[0])
        for e_,sg in s.ear: e_.rotation_euler=(0,0,sg*(-.35+.22*math.sin(t*2.6)))
        s.f.pose(t,(0,-2.62,.75),1.05,look,mood,on=on,w=.0)
        show(s.f.m,False)
def place(f,M):
    """a whole friend, after .pose(), put somewhere else by the matrix M (size included)"""
    for o in (f.h,f.m,*[e[2] for e in f.eyes]): o.scale=(1,1,1)
    for e in f.eyes: e[0].rotation_euler=e[1].rotation_euler=(0,0,0)
    tilt(f,M)
def land(t,t0,top=40.,d=.45):
    """something falls from the sky and hits the ground at t0: height above the ground, squash, visible"""
    u=(t-t0+d)/d
    if u<0: return top,1.,False
    if u<1: return top*(1-u*u),1.,True
    v=t-t0; return 0.,1-.16*math.exp(-7*v)*math.cos(20*v),True
def rampmat(name,stops,rough=.85,noise=.0,scale=6.,axis=2,emit=0.):
    """color by height (Generated coordinates, 0 bottom to 1 top), a little uneven"""
    m=mat(name,"#FFFFFF",rough,spec=.2); T=m.node_tree; b=next(q for q in T.nodes if q.type=="BSDF_PRINCIPLED"); tc=T.nodes.new("ShaderNodeTexCoord"); sx=T.nodes.new("ShaderNodeSeparateXYZ"); T.links.new(tc.outputs["Generated"],sx.inputs[0]); n=T.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=scale; T.links.new(tc.outputs["Generated"],n.inputs["Vector"])
    k=T.nodes.new("ShaderNodeMath"); k.operation="MULTIPLY_ADD"; k.inputs[1].default_value=noise; T.links.new(n.outputs[0],k.inputs[0]); T.links.new(sx.outputs[axis],k.inputs[2]); q=T.nodes.new("ShaderNodeMath"); q.operation="SUBTRACT"; q.inputs[1].default_value=noise/2; T.links.new(k.outputs[0],q.inputs[0]); cr=T.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.interpolation="LINEAR"; E=cr.color_ramp.elements
    for i,(p,c) in enumerate(stops): e=E[i] if i<2 else E.new(p); e.position=p; e.color=lin(c)
    T.links.new(q.outputs[0],cr.inputs[0]); T.links.new(cr.outputs[0],b.inputs["Base Color"])
    if emit: T.links.new(cr.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=emit
    return m
def boxes(name,L,mats,uvs=.25):
    """many boxes in one object: L = [(x,y,z0,sx,sy,sz,material number)…], window pictures on the walls"""
    V=[];F=[];M=[];UV=[]
    for x,y,z,a,b,h,mi in L:
        k=len(V); V+=[(x-a/2,y-b/2,z),(x+a/2,y-b/2,z),(x+a/2,y+b/2,z),(x-a/2,y+b/2,z),(x-a/2,y-b/2,z+h),(x+a/2,y-b/2,z+h),(x+a/2,y+b/2,z+h),(x-a/2,y+b/2,z+h)]
        for f,l in(((0,1,5,4),a),((1,2,6,5),b),((2,3,7,6),a),((3,0,4,7),b)): F.append([k+i for i in f]); M.append(mi); n=max(1,round(l*uvs*3))/3; m=max(1,round(h*uvs*3))/3; UV+=[(0,0),(n,0),(n,m),(0,m)]
        F.append([k+i for i in(4,5,6,7)]); M.append(mi); UV+=[(.01,.01)]*4
    return mesh(name,V,F,mats,UV,M,smooth=False)
def clouds(L,name="cloud",emit=.45):
    """L = [(x,y,z,size)…]"""
    cl=mat(name,"#FFFFFF",1.,emit=emit); o=[]
    for x,y,z,s in L: o.append(group("cl",[ball("c",(dx,0,dz),r,cl,18,(1.25,.7,.8)) for dx,dz,r in((0,0,2.),(2.1,-.2,1.5),(-2.1,-.3,1.4),(.8,.9,1.4))])); o[-1].location=(x,y,z); o[-1].scale=(s,s,s)
    return o
def quake(t,T,w): return sum(.008*w*math.exp(-7*(t-a))*math.sin(55*(t-a)) for a in T if 0<=t-a<1)
def shoot(at,to,w,near=.5,far=9000): camera(at,to,w); c=bpy.context.scene.camera.data; c.clip_start=near; c.clip_end=far
def view(t,K,el,tz=.15,f=1.6,cx=0.,y=0.,shake=()):
    """camera from the south, el degrees up, K = widths; tz: height of the middle as a part of the width"""
    w=wide_(K,t); e=math.radians(el); q=quake(t,shake,w); to=(cx*w,y,tz*w+q); shoot((cx*w,y-w*f*math.cos(e),tz*w+w*f*math.sin(e)+q),to,w,w*.02,w*60+4000); return w
class Planet:
    """a globe with a face that always looks at us; the map turns under it"""
    def __init__(s,tex,rough=.42,face=True,coat=.4,name="p",emit=0.,mouth="#5A1626",col="#FFFFFF"):
        s.b=globe(1.,mat("pl"+tex,col,rough=rough,tex=tex,spec=.4,coat=coat,emit=emit)); s.o=[s.b]; s.face=face
        if face:
            k=1/1.18; ew,pm=mat("eyew","#FFFFFF",.25,coat=.5,emit=.08),mat("pupil","#0B1020",.2,coat=.6); s.eyes=[(ball("eye",(0,0,0),.25*k,ew,36),ball("pup",(0,0,0),.14*k,pm,24),mesh("lid",*tube([(.22*k*math.cos(q),0,-.12*k*math.sin(q)) for q in np.linspace(0,math.pi,12)],.036*k,8),pm),sg) for sg in(-1,1)]; s.m=mesh("pm",*tube(s._m(1.,1.),.040,8),mat("pmouth"+mouth,mouth,.4)); s.o+=[x for e in s.eyes for x in e[:3]]+[s.m]
        s.g=group("planet",s.o)
    def _m(s,mood,f):
        o=[]
        for u in np.linspace(-1,1,15): a,e=u*.34,-.36-.15*mood*(1-u*u)+.05*mood; o.append((1.02*f*math.sin(a)*math.cos(e),-1.02*f*math.cos(a)*math.cos(e),1.02*f*math.sin(e)))
        return o
    def pose(s,t,at,R,turn=0.,tip=.18,look=(0,0),mood=1.,closed=False,on=True,lift=0.,sq=1.,rot=0.,big=1.):
        """lift: how far eyes and mouth stand out of the ground (for an earth covered with ants)"""
        s.g.location=at; s.g.scale=(R/math.sqrt(sq),R/math.sqrt(sq),R*sq); s.g.rotation_euler=(0,rot,0); s.b.rotation_euler=(tip,0,turn); [show(o,on) for o in s.o]
        if not on or not s.face: return
        k=1/1.18; cl=closed or (t%3.9)<.13; n=max(1.,math.hypot(*look)); lk=(look[0]/n,look[1]/n)
        for e,p,l,sg in s.eyes: v=Vector((sg*.44,-1.02,.06)).normalized(); f=v*(1.07*k+lift); e.location=f; e.scale=(big,)*3; p.location=f+(v+Vector((lk[0]*.62,0,lk[1]*.55))).normalized()*.150*k*big; show(e,not cl); show(p,not cl); show(l,cl); l.location=f+v*(.19*k+1.1*lift); l.rotation_euler=(0,0,sg*.38)
        move(s.m,tube(s._m(mood,1+lift*1.9),.040,8)[0])
class AntBall:
    """a ball (radius 1 before scaling) made of ants"""
    def __init__(s,n=2600,seed=6,scale=9.,name="ab"):
        rg=np.random.default_rng(seed); i=np.arange(n)+.5; z=1-2*i/n; a=i*math.pi*(3-math.sqrt(5)); q=np.sqrt(1-z*z); s.n=np.stack([q*np.cos(a),q*np.sin(a),z],1)+rg.normal(0,.012,(n,3)); s.n=unit(s.n); keep=s.n[:,1]<.25; s.n=s.n[keep]; m=len(s.n); s.yaw=rg.normal(0,.55,m); s.ph=rg.uniform(0,6.3,m); s.sz=rg.uniform(.85,1.2,m); s.m=antmat(name+"m",scale); s.b=ball(name,(0,0,0),1.,s.m,72); s.sw=swarm(name+"s",m,ant(name+"a")); s.a=s.sw.children[0]
    def pose(s,t,at,r,size=.085,on=True,ants=True,flat=1.):
        show(s.b,on); show(s.a,on and ants); s.b.location=at; s.b.scale=(r,r,r)
        if not(on and ants): return
        y=s.yaw+.35*np.sin(t*1.0+s.ph*3); P=s.n*(r*(1+size*(.02+.035*np.abs(np.sin(t*2.6+s.ph)))))[:,None]+np.asarray(at,float); set_(s.sw,P,np.stack([np.sin(y),-np.cos(y),0*y],1),s.n*.75+np.array([0,-.20,.40]),s.sz*size*r*flat)
def space(bg="#101A4A",amb=.55,expo=.15,n=230,y=60,w=24,h=15,key=(.45,.80,-.60),power=3.4):
    reset(bg,amb,expo=expo); sun("sun",key,power,5,"#FFF4E0"); return stars(n,y=y,w=w,h=h)
def shades(k=1.,name="sg"):
    """sunglasses, as wide as a cat's head (1 wide), in front of the eyes"""
    m=mat("shade","#0A0D16",.08,spec=.9,coat=1.); g=group(name,[box("sl",(sg*.25,0,0),(.40,.05,.27),m,.05,4) for sg in(-1,1)]+[box("sb",(0,0,.07),(.16,.045,.05),m,.02)]+[box("sa",(sg*.50,.24,.07),(.035,.52,.05),m,.01) for sg in(-1,1)]); g.scale=(k,k,k); return g
def glowmat(name,c1,c2,scale=6.,power=1.5):
    """the surface of a star: bright, with darker grains; returns (material, set(color1,color2,power,shift))"""
    m=bpy.data.materials.new(name); m.use_nodes=True; T=m.node_tree; T.nodes.clear(); out=T.nodes.new("ShaderNodeOutputMaterial"); em=T.nodes.new("ShaderNodeEmission"); cr=T.nodes.new("ShaderNodeValToRGB"); n=T.nodes.new("ShaderNodeTexNoise"); n.noise_dimensions="4D"; n.inputs["Scale"].default_value=scale; n.inputs["Detail"].default_value=3; tc=T.nodes.new("ShaderNodeTexCoord"); lw=T.nodes.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.35; mx=T.nodes.new("ShaderNodeMix"); mx.data_type="RGBA"; T.links.new(tc.outputs["Object"],n.inputs["Vector"]); T.links.new(n.outputs[0],cr.inputs[0]); T.links.new(cr.outputs[0],mx.inputs[6]); T.links.new(lw.outputs["Facing"],mx.inputs[0]); T.links.new(mx.outputs[2],em.inputs[0]); T.links.new(em.outputs[0],out.inputs[0]); E=cr.color_ramp.elements; E[0].position=.36; E[1].position=.62
    def put_(a,b,p,w=0.): E[0].color=lin(b); E[1].color=lin(a); mx.inputs[7].default_value=lin(b); em.inputs[1].default_value=p; n.inputs["W"].default_value=w
    put_(c1,c2,power); return m,put_
class Star:
    """a shining ball (radius 1) with a face and, for the ants, two feelers"""
    def __init__(s,name,c1,c2,feel=False,power=1.5,scale=6.):
        s.mt,s.set=glowmat(name,c1,c2,scale,power); s.p=Planet("earth",name=name); s.p.b.data.materials.clear(); s.p.b.data.materials.append(s.mt); s.fe=[]
        if feel: d=mat("feel","#4A1D0E",.5); s.fe=[mesh("fe",*tube([(sg*.20,-.05,.93),(sg*.30,-.10,1.16),(sg*.46,-.16,1.34),(sg*.66,-.20,1.36)],[.040,.034,.030,.030],10),d) for sg in(-1,1)]+[ball("fb",(sg*.68,-.20,1.36),.062,d,18) for sg in(-1,1)]; [setattr(o,"parent",s.p.g) for o in s.fe]
    def pose(s,t,at,R,look=(0,0),mood=1.,on=True,sq=1.,closed=False): s.p.pose(t,at,R,t*.10,.1,look,mood,closed,on,sq=sq); [show(o,on) for o in s.fe]
