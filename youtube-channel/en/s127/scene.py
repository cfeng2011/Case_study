"""Through the Earth from pole to pole. Layers and the fall to scale (tunnel.py); the hole and the friends are giant."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from onebox import *
import party,tunnel; party.RX=-.06
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
RE=2.80; EC=np.array([0.,0.,.30]); PIT=math.radians(3); RF=.37; TY=-.50; WB,WK=.60,.09; A0=RE+RF-.02; T_,Z_,V_=tunnel.fall(True); K=RE/1.18
def nodes(m): return m.node_tree
def M_(T,op,a,b=None,c=None):
    n=T.nodes.new("ShaderNodeMath"); n.operation=op
    for i,q in enumerate((a,b,c)):
        if q is None: continue
        if isinstance(q,(int,float)): n.inputs[i].default_value=q
        else: T.links.new(q,n.inputs[i])
    return n.outputs[0]
def xyz(T): g=T.nodes.new("ShaderNodeNewGeometry"); s=T.nodes.new("ShaderNodeSeparateXYZ"); T.links.new(g.outputs["Position"],s.inputs[0]); return s.outputs
def ramp(T,f,stops):
    r=T.nodes.new("ShaderNodeValToRGB"); q=r.color_ramp; q.interpolation="CONSTANT"; q.elements[0].position=0; q.elements[0].color=lin(stops[0][1]); q.elements[1].position=stops[1][0]; q.elements[1].color=lin(stops[1][1])
    for p,h in stops[2:]: e=q.elements.new(p); e.color=lin(h)
    T.links.new(f,r.inputs[0]); return r.outputs[0]
def layers_mat():
    m=mat("layers",rough=.8,spec=.1); T=nodes(m); b=next(q for q in T.nodes if q.type=="BSDF_PRINCIPLED"); x,y,z=xyz(T); z=M_(T,"SUBTRACT",z,float(EC[2])); r=M_(T,"DIVIDE",M_(T,"SQRT",M_(T,"ADD",M_(T,"ADD",M_(T,"MULTIPLY",x,x),M_(T,"MULTIPLY",y,y)),M_(T,"MULTIPLY",z,z))),RE)
    c=ramp(T,r,((0,"#FFF2A8"),(.1917,"#FFB11F"),(.5462,"#E2492A"),(.8948,"#A8321F"),(.985,"#5B3A2C"))); e=ramp(T,r,((0,"#FFFFFF"),(.1917,"#8C8C8C"),(.5462,"#3A3A3A"),(.8948,"#262626"),(.985,"#101010"))); T.links.new(c,b.inputs["Base Color"]); T.links.new(c,b.inputs["Emission Color"]); T.links.new(M_(T,"MULTIPLY",e,2.2),b.inputs["Emission Strength"]); return m
def open_earth(m):
    """the front of the globe is see-through where the wedge is cut out"""
    T=nodes(m); b=next(q for q in T.nodes if q.type=="BSDF_PRINCIPLED"); x,y,z=xyz(T); cut=M_(T,"MULTIPLY",M_(T,"LESS_THAN",M_(T,"ABSOLUTE",x),M_(T,"MULTIPLY_ADD",y,-WK,WB)),M_(T,"LESS_THAN",y,0.)); T.links.new(M_(T,"SUBTRACT",1.,cut),b.inputs["Alpha"]); return m
def walls(m):
    n=48; V=[]; F=[]; o=[]
    R_=RE*.999; X=np.linspace(-WB,WB,9); V=[(x,0,EC[2]+s*math.sqrt(R_*R_-x*x)) for s in(-1,1) for x in X]; k=len(X); o.append(mesh("back",V,[(i,i+1,i+1+k,i+k) for i in range(k-1)],m,smooth=False))
    for sg in(-1,1):
        zm=math.sqrt(R_*R_-WB*WB)*.9999; V=[]; L=14
        for i in range(n+1):
            z=-zm+2*zm*i/n; a=1+WK*WK; b=WB*WK; c=WB*WB+z*z-R_*R_; s1=(-b+math.sqrt(max(0,b*b-a*c)))/a; V+=[(sg*(WB+WK*s1*j/L),-s1*j/L,EC[2]+z) for j in range(L+1)]
        o.append(mesh("side",V,[(i*(L+1)+j,i*(L+1)+j+1,(i+1)*(L+1)+j+1,(i+1)*(L+1)+j) for i in range(n) for j in range(L)],m,smooth=False))
    return o
def ground(x,y=-.5): return math.sqrt(RE*RE-x*x-y*y)
def build():
    global ye,bl,pk,eyes,lids,glass,gm,mo,halo
    reset("#16235C",.62,expo=.15); sun("sun",(.55,.80,-.60),2.7,5,"#FFF4E0"); sun("front",(.06,1,-.10),1.9,8,"#FFF6EA"); area("fill",(3,-9,2),(0,0,0),7,420,"#DDE6FF"); stars()
    earth=globe(RE,open_earth(mat("earthm",rough=.42,tex="earth",spec=.4,coat=.4))); earth.location=EC; earth.rotation_euler=(.18,0,-1.05); walls(layers_mat()); area("core",(0,-.3,EC[2]),(0,-3,EC[2]),.5,16,"#FFC05A")
    gm=mat("glass","#BFE4FF",.05,alpha=.07,spec=.5); a=np.arange(49)/48*math.tau; V=[(.46*math.cos(q),TY+.46*math.sin(q),z) for z in(-RE+.02,RE-.02) for q in a]; glass=mesh("glass",V,[(i,i+1,i+50,i+49) for i in range(24)],gm); glass.location.z=EC[2]; rm=mat("rim","#F4F8FF",.3,metal=.3,emit=.15)
    for j in range(-8,9): z=(RE-.03)*j/8; o=ring("rg",.46,.045 if abs(j)==8 else .010,rm,40,8); o.location=(0,TY,EC[2]+z)
    ew,pm,lm=mat("eyew","#FFFFFF",.25,coat=.5),mat("pupil","#0B1020",.2,coat=.6),mat("pupil"); eyes=[(ball("eye",(0,0,0),.225*K,ew),ball("pup",(0,0,0),.125*K,pm),mesh("lid",*tube([(.21*K*math.cos(q),0,-.13*K*math.sin(q)) for q in np.linspace(0,math.pi,12)],.036*K,8),lm),sg) for sg in(-1,1)]
    mo=ring("mouth",.84,.085,mat("mouth","#7A1C32",.4),48,12); mo.location=(0,-2.50,EC[2]-1.36); mo.rotation_euler=(math.pi/2+.46,0,0)
    ye=Friend("yellow",1.02,-.5,EC[2]+ground(1.02)+RF,RF,lean=-.2); bl=Friend("blue",-1.02,-.5,EC[2]+ground(1.02)+RF,RF,lean=.2); next(q for q in ye.skin.node_tree.nodes if q.type=="BSDF_PRINCIPLED").inputs["Emission Strength"].default_value=.16; pk=Friend("pink",-1.02,-.5,EC[2]-ground(1.02)-RF,RF,lean=.2)
def times(): t0=Q("fall")+.05; t1=Q("hi")-.02; return t0,t1,t1+2.7
def phase(t):
    """how far along his way: 0 up here, 1 on the other side, 2 back again ..."""
    t0,t1,t2=times()
    if t<t0: return 0.
    if t<t1: return (t-t0)/(t1-t0)
    if t<t2: return 1+(t-t1)/(t2-t1)
    return 2+(t-t2)/1.55
def state(t):
    p=phase(t); k=p%2; u=k if k<=1 else 2-k; f=u*(len(T_)-1); j=min(int(f),len(T_)-2); q=f-j; z=Z_[j]*(1-q)+Z_[j+1]*q; v=V_[j]*(1-q)+V_[j+1]*q; d=1. if k<=1 else -1.; ta=Q("air")-.15; w=1-sm(t,ta,1.7); return z*w,v*w*d,p,(T_[j]+(T_[j+1]-T_[j])*q if k<=1 else 2*T_[-1]-T_[j])/60,w
def look_(p,t):
    bk=any(abs(t-b)<.07 for b in(2.1,5.6,11.0,15.3,19.0,23.0)) or 0<=t-Q("its_c")<.45
    for e,pu,ld,sg in eyes:
        v=Vector((sg*.74,-1.02,.22)).normalized(); f=Vector(EC)+v*1.06*K; d=(max(-1,min(1,(p[0]-f.x)/1.3)),max(-1,min(1,(p[2]-f.z)/1.7))); e.location=f; pu.location=f+(v+Vector((d[0]*.78,0,d[1]*.78))).normalized()*.135*K; ld.location=f+v*.20*K; ld.rotation_euler=(0,0,sg*.55); show(e,not bk); show(pu,not bk); show(ld,bk)
def upright(f,x,s=1):
    """stand on the ball: lean with the ground; s=-1: on the other side of the Earth, head down"""
    p=Vector(f.s_at); M=Matrix.Rotation(math.asin(x/RE)*s+(math.pi if s<0 else 0),4,"Y"); tilt(f,Matrix.Translation(p)@M@Matrix.Translation(-p))
def pose(t):
    t0,t1,t2=times(); z,v,p,mi,w=state(t); tj=t0-.62; u=(t-tj)/.62; fell=t>=t0; home=np.array([1.02,-.5,EC[2]+ground(1.02)+RF]); top=np.array([0,TY,EC[2]+A0])
    if u<=0: at=home+np.array([0,0,sum(hop(t,b,.36,.20) for b in(.25,.7,Q("optc",5)+.1,tj-.5))])
    elif u<1: at=home*(1-u)+top*u+np.array([0,0,1.5*u*(1-u)*1.15])
    else: at=np.array([0,TY,EC[2]+A0*z])
    ye.h.scale=ye.m.scale=(1,1,1); fast=abs(v)/max(V_); st=1+.42*fast*w; dz=(1-w)*(1 if fell else 0); ye.pose(0.,tuple(at),(-.9,-.7) if u<=0 else (0,-1 if v>0 else 1) if dz<.5 else (.8*math.sin(t*5),.8*math.cos(t*5)),1. if u<=0 or fast<.45 and dz<.5 else (-.7 if dz<.5 else -1.),0.,(1.3,3.9,Q("hi")+.9))
    ye.h.rotation_euler=ye.m.rotation_euler=(0,0,0)      # else a stretched head swallows the mouth
    u<=0 and (setattr(ye,"s_at",at),upright(ye,1.02)); fell and tilt(ye,Matrix.Translation(Vector(at))@Matrix.Diagonal((1/math.sqrt(st),1/math.sqrt(st),st,1))@Matrix.Translation(-Vector(at)))
    for f,s in((bl,1),(pk,-1)):
        hs=(.55,1.0,t2-.1,t2+.3) if s>0 else (t1-.25,t1+.15,t1+.55); h=sum(hop(t,b,.36,.22) for b in hs); q=f.p+np.array([0,0,s*h]); f.s_at=q; near=u>0 and u<1 or (fell and (z>.1)==(s>0)); f.pose(0.,tuple(q),((.9,-.5) if s>0 else (-.9,-.5)) if near or s>0 else (-.3,.1),1.,0.,(1.7,4.6,9.3,14.4,18.0)); upright(f,-1.02,s)
    look_(at,t); g=sm(t,Q("air")-.15,.5); b=next(n for n in gm.node_tree.nodes if n.type=="BSDF_PRINCIPLED"); b.inputs["Alpha"].default_value=lerp(.07,.34,g); b.inputs["Base Color"].default_value=tuple(lerp(a,c,g) for a,c in zip(lin("#BFE4FF"),lin("#59B8FF")))
    anchor("mid",(.95,-2.3,EC[2])); anchor("bot",(0,-.5,EC[2]-RE)); anchor("top",(0,-.5,EC[2]+RE)); anchor("ye",tuple(at)); anchor("pk",(-1.02,-.5,EC[2]-ground(1.02)-RF)); anchor("st",(mi,0,abs(v)/.44704) if False else (0,0,0)); e=np.array([0,-math.cos(PIT),math.sin(PIT)]); cc=np.array([0,0,.42]); zo=sm(t,.12,1.15); tg=np.array([.25,-.5,EC[2]+RE+.05])*(1-zo)+cc*zo; camera(tuple(tg+e*26),tuple(tg),lerp(2.5,7.9,zo**1.3))
if __name__=="__main__": build(); run(pose)
