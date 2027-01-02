"""A 60-watt and a 100-watt bulb in series: the 60 is brighter. The 100 has the thicker wire; at home, on its own line, it lets more current through. In series both get the same current, and the thin wire gets hotter. Unscrew one: both dark, like an old string of Christmas lights."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.10
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["swit","whic","a_","hund","look","thik","easy","home","more","here","both","thin","squz","hotb","unsc","dark","thwy","dead","kill"]
swit,whic,a_,hund,look,thik,easy,home,more,here,both,thin,squz,hotb,unsc,dark,thwy,dead,kill=[Q(k,1e6) for k in E_]
DX=1.85; ZF=3.42; RG=1.28; ZC=3.25; X2=17.; C1,C2=home-.16,here-.16
def clear(name,tint="#DDF1FF",edge=.34):
    """clear glass without refraction: see-through in front, light edges, mirror of the lamps"""
    m=bpy.data.materials.new(name); m.use_nodes=True; T=m.node_tree; T.nodes.clear(); N=T.nodes.new; out=N("ShaderNodeOutputMaterial"); tr=N("ShaderNodeBsdfTransparent"); tr.inputs[0].default_value=(.97,.985,1,1); gl=N("ShaderNodeBsdfGlossy"); gl.inputs["Roughness"].default_value=.06; em=N("ShaderNodeEmission"); em.inputs[0].default_value=lin(tint); em.inputs[1].default_value=.55; lw=N("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.5
    p=N("ShaderNodeMath"); p.operation="POWER"; p.inputs[1].default_value=3.2; q=N("ShaderNodeMath"); q.operation="MULTIPLY_ADD"; q.inputs[1].default_value=edge; q.inputs[2].default_value=.0; r=N("ShaderNodeMath"); r.operation="MULTIPLY_ADD"; r.inputs[1].default_value=.35; r.inputs[2].default_value=.045; a=N("ShaderNodeMixShader"); b=N("ShaderNodeMixShader"); L=T.links.new
    L(lw.outputs["Facing"],p.inputs[0]); L(p.outputs[0],q.inputs[0]); L(p.outputs[0],r.inputs[0]); L(r.outputs[0],a.inputs[0]); L(tr.outputs[0],a.inputs[1]); L(gl.outputs[0],a.inputs[2]); L(q.outputs[0],b.inputs[0]); L(a.outputs[0],b.inputs[1]); L(em.outputs[0],b.inputs[2]); L(b.outputs[0],out.inputs[0]); return m
def prof():
    th=np.radians(np.linspace(90,-40,30)); P=[(max(0,RG*math.cos(a)),ZC+RG*math.sin(a)) for a in th]; p0=np.array(P[-1]); p1=p0+.62*np.array([-.643,-.766]); p2=np.array([.50,1.62]); p3=np.array([.50,.98])
    return P+[tuple((1-u)**3*p0+3*u*(1-u)**2*p1+3*u*u*(1-u)*p2+u**3*p3) for u in np.linspace(.06,1,14)]
class Bulb:
    def __init__(s,n,rw,rc,nt,sock=True):
        """rw thickness of the wire, rc radius of the coil, nt turns; socket at z=0, filament at z=ZF"""
        br=mat("brass","#E0B04A",.25,metal=.9); st=mat("steel","#C9D1DE",.3,metal=.8); k=np.linspace(0,1,nt*22); x=-.60+1.20*k; sag=-.10*np.sin(math.pi*k); s.m=mat("fil"+n,"#B9B4AC",.35,metal=.3,emit=.01); s.up=[]
        s.up+=[mesh("gls",*(lambda P,N=72:([(r*math.cos(j*math.tau/N),r*math.sin(j*math.tau/N),z) for r,z in P for j in range(N)],[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for i in range(len(P)-1) for j in range(N)]))(prof()),s_glass)]
        s.up+=[mesh("fil",*tube(np.stack([x,rc*np.cos(k*nt*math.tau),ZF+sag+rc*np.sin(k*nt*math.tau)],1),rw,8),s.m)]+[mesh("lead",*tube([(d*.10,0,1.0),(d*.12,0,1.95),(d*.58,0,ZF-.16),(d*.60,0,ZF+.02)],.026+.2*rw,8),st) for d in(-1,1)]+[lathe("stem",[(0,1.0),(.24,1.0),(.17,1.75),(.15,2.05),(0,2.12)],mat("stemg","#D5E4F2",.25,alpha=.55,coat=.5),28)]
        z=np.linspace(.50,1.05,60); s.up+=[lathe("cap",[(.0,.45)]+[(.50+.035*math.sin(q*math.tau/.15),q) for q in z]+[(0,1.06)],br,48)]
        s.g=group("bulb",s.up); s.sk=[lathe("sck",[(0,0),(.80,0),(.80,.10),(.70,.16),(.66,.72),(.60,.78),(.54,.78),(.54,.50),(0,.50)],mat("porc","#F4EFE6",.3,coat=.7),56)] if sock else []; l=bpy.data.lights.new("pl"+n,"POINT"); l.shadow_soft_size=.30; l.color=lin("#FFC98A")[:3]; s.l=l; s.lo=put(bpy.data.objects.new("pl",l)); s.lo.parent=s.g; s.lo.location=(0,0,ZF-.05)
    def glow(s,L,E=950):
        """L: 0 off, .05 dim red, 1 bright"""
        b=s.m.node_tree.nodes["Principled BSDF"].inputs; c=mix3((1.,.045,.004),(1.,.60,.26),min(1,L/.5)); b["Emission Color"].default_value=(*c,1); g=.50 if L<.004 else .05; b["Base Color"].default_value=(g,g*.95,g*.88,1); b["Emission Strength"].default_value=42*L if L>.12 else 11*L; s.l.energy=E*L; s.lo.hide_render=L<.004
    def show(s,on): [show(o,on) for o in s.up+s.sk]
def build():
    global A,BB,K,F,dots,cabs,btn,base,fr,s_glass,garl,gl,gm,gs,smk,PATH,PL,hang,cord
    room(bg="#3E5288",amb=.42,expo=.34,wall=8.2,frames=False); K=list(lights(2300,620,size=5))+[area("k2",(X2-7,-9,15),(X2,0,3),5,900,"#FFF0DA")]; board(10.8,8.6); s_glass=clear("clr")
    A=[Bulb("a60",.020,.10,15),Bulb("a100",.050,.16,9)]; [setattr(o,"location",((i*2-1)*DX,0,0)) for i,b in enumerate(A) for o in [b.g]+b.sk]
    BB=[Bulb("b60",.020,.10,15,False),Bulb("b100",.050,.16,9,False)]; hang=[]
    for i,b in enumerate(BB): b.g.rotation_euler=(math.pi,0,0); b.g.location=(X2+(i*2-1)*DX,0,6.35); k=lathe("hs",[(0,5.28),(.60,5.28),(.66,5.40),(.62,6.10),(.30,6.28),(.10,6.34),(0,6.34)],mat("hsk","#22304F",.4,coat=.5),48); k.location.x=X2+(i*2-1)*DX; hang.append(k)
    cm=mat("cab","#7FE0FF",.25,alpha=.42,coat=.6,emit=.18); cord=[mesh("cord",*tube([(X2+(i*2-1)*DX,0,6.3),(X2+(i*2-1)*DX,0,11.5)],.125,16),cm) for i in(0,1)]
    cabs=[mesh("cb",*tube(P_,.125,16),cm) for P_ in([(-6.5,0,.26),(-DX-.62,0,.26)],[(-DX+.62,0,.26),(-.60,0,.26)],[(.60,0,.26),(DX-.62,0,.26)],[(DX+.62,0,.26),(6.5,0,.26)])]
    box("wall3",(X2,8.4,12.5),(20,.4,3.8),mat("wall"),0,uvs=.14); base=box("bs",(0,0,.22),(1.34,1.15,.44),mat("bsm","#22304F",.4,coat=.5),.08); btn=lathe("bt",[(0,0),(.44,0),(.46,.05),(.45,.26),(.38,.32),(0,.33)],mat("btr","#F2404F",.3,coat=.7),48); fr=Friend("pink",0,0,0,.50)
    def via(x): return [(x-.62,0,.26),(x-.30,0,.40),(x-.11,0,1.0),(x-.12,0,1.95),(x-.58,0,ZF-.16),(x-.60,0,ZF)]+[(x-.60+1.2*u,0,ZF-.10*math.sin(math.pi*u)) for u in np.linspace(.08,.92,11)]+[(x+.60,0,ZF),(x+.58,0,ZF-.16),(x+.12,0,1.95),(x+.11,0,1.0),(x+.30,0,.40),(x+.62,0,.26)]
    P_=np.array([(-6.5,0,.26)]+via(-DX)+[(0,0,.26)]+via(DX)+[(6.5,0,.26)]); PL=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))]); PATH=P_; em=mat("dot","#FFD84A",.4,emit=2.6); dots=[ball("d",(0,0,0),.115,em,16) for _ in range(44)]
    # a string of Christmas lights, high up
    cl=("#F2404F","#FFC93C","#3BD37A","#3FA0FF","#FF7AD0"); garl=[]; gm=[]; n=9; zz=lambda x:6.62-.42*math.sin(math.pi*((x+4.4)/2.2%1)); garl.append(mesh("gw",*tube([(x,1.0,zz(x)+.34) for x in np.linspace(-4.6,4.6,120)],.035,8),mat("gwm","#1E6B3A",.6)))
    for i in range(n):
        x=-3.72+.93*i; c=cl[i%5]; m=mat("gb%d"%i,c,.25,coat=.8,emit=1.); gm.append(m); z=zz(x); o=lathe("gb",[(0,-.42),(.05,-.40),(.14,-.24),(.15,-.08),(.09,.05),(0,.07)],m,28); o.location=(x,1.0,z); p=lathe("gc",[(0,.04),(.10,.04),(.10,.34),(0,.34)],mat("gcp","#154D2A",.5),20); p.location=(x,1.0,z); garl+=[o,p]
    gs=[o.location.z for o in garl]; smk=[ball("sm",(0,0,0),.10,mat("smoke","#DDE3EC",1.,alpha=.5),14) for _ in range(5)]
def at(s): i=min(len(PL)-2,max(0,int(np.searchsorted(PL,s))-1)); u=(s-PL[i])/max(1e-6,PL[i+1]-PL[i]); return PATH[i]*(1-u)+PATH[i+1]*u
def pose(t):
    main=not(C1<=t<C2); out=sm(t,unsc+.15,.95); pw=t>=a_+.02 and out<.30
    # brightness: in series the 60 shines, the 100 barely glows
    L=0. if not pw else min(1,(t-a_)/.14)*(1-.93*sm(t,look-.15,.35)*(1-sm(t,here+.15,.6)*.82)); L=L if t<thin or not pw else max(L,.35+.75*sm(t,hotb-.25,.45)); fl=1.-.25*(t-a_<.35)*abs(math.sin((t-a_)*40)) if pw and t<a_+.35 else 1.
    A[0].glow(.95*L*fl); A[1].glow(.050*L*fl if pw else 0.,1400); BB[0].glow(.42,1000); BB[1].glow(.55+.45*sm(t,more-.1,.4),1500)
    day=(1.5 if t<swit else 1.5-1.05*sm(t,swit,.5)) if t<a_ else .34+.50*sm(t,look-.15,.4)*(1-.45*sm(t,thin-.1,.4)) if t<unsc else .46+.14*sm(t,thwy,.5); day=.42 if not main else day
    K[0].data.energy=2300*day; K[1].data.energy=620*day; ambient(.42*(.45+.55*day))
    for b in A: b.show(main)
    for b in BB: b.show(not main)
    [show(o,not main) for o in hang+cord]; [show(o,main) for o in cabs+[base,btn]]
    i0,i1=1-sm(t,-.10,.86),1-sm(t,.02,.92)  # both are screwed in at the start
    A[0].g.location=(-DX,0,.95*i0); A[0].g.rotation_euler=(0,0,-8.*i0); A[1].g.location=(DX,0,1.0*out+.95*i1); A[1].g.rotation_euler=(0,0,-9.5*out-8.*i1); [show(o,main) for o in A[1].up]
    # the button and the friend on it
    dn=.13*sm(t,a_-.02,.06); btn.location=(0,0,.44-dn); J=hop(t,a_-.50,.52,1.55)+hop(t,a_+.9,.36,.4)+hop(t,swit+.1,.34,.35); mood=1. if t<dark else -1.3*sm(t,dark,.3)+.0; mood=1. if t<dark else mood if t<1e6 else 1.
    fr.pose(t,(0,0,.44-dn+.31+.49),(-.6,.55) if a_<t<look or t>thin and t<unsc else (.6,.5) if unsc<t<dark+.3 else (.1,.95) if t>thwy else (.5*math.sin(t*1.7),.5),mood,J,[1.3,3.9,6.4,9.5,13.,16.2,19.5,23.,26.4,29.6],on=main)
    # the current: dots run along the one wire
    run_=(.0<t-easy+.35 and t<C1) or t>=C2; run_=run_ and pw or False; sp=1.9; k=0; S=PL[-1]; gap=.92
    for i,o in enumerate(dots):
        if main:
            s=(i*gap+(t%1000)*sp)%(gap*len(dots)); on=run_ and s<S
            if on:
                p=at(s); inside=next((j for j in(0,1) if abs(p[0]-(j*2-1)*DX)<.58 and p[2]>ZF-.2),None); q=.55 if inside==0 else .95 if inside==1 else 1.; o.location=p+np.array([0,-.0,0]); o.scale=(q,)*3
        else:
            j=i%2; n_=(7,13)[j]; i2=i//2; on=i2<n_; u=(i2/n_+t*.30)%1; z=11.4-u*(11.4-4.0); o.location=(X2+(j*2-1)*DX,0,max(z,2.95)); on=on and z>6.25; o.scale=(.9,)*3
        show(o,on)
    # Christmas lights
    gy=3.4*(1-sm(t,thwy-.25,.45))**2; gon=t>thwy-.3; pop_=dead+.25; al=t<kill-.02
    for o,z0 in zip(garl,gs): show(o,gon); o.location.z=z0+gy+.05*math.sin(max(0,t-thwy)*9)*math.exp(-2.2*max(0,t-thwy))
    for i,m in enumerate(gm):
        b=m.node_tree.nodes["Principled BSDF"].inputs; lit=(al and (i!=4 or t<pop_)) and t>thwy-.3; flick=.35+.65*abs(math.sin((t-pop_)*38)) if al and t>pop_ else 1.; b["Emission Strength"].default_value=(1.55*flick if lit else 0.); b["Base Color"].default_value=(.02,.02,.022,1) if i==4 and t>pop_ else lin(("#F2404F","#FFC93C","#3BD37A","#3FA0FF","#FF7AD0")[i%5]) if lit else tuple(.22*q for q in lin(("#F2404F","#FFC93C","#3BD37A","#3FA0FF","#FF7AD0")[i%5])[:3])+(1,)
    for i,o in enumerate(smk): u=(t-pop_-.06*i)/.9; on=0<u<1; show(o,on); (setattr(o,"location",(.05*math.sin(i*2.1+u*3),.9,6.42+.9*u)),setattr(o,"scale",(.5+1.6*u*(1.2-u)*1.5,)*3)) if on else None
    # cameras
    X=0 if main else X2; zi=sm(t,look-.1,.9) if t<C1 else 0.; zt=sm(t,thin-.15,.8)*(1-sm(t,unsc-.35,.6)); zo=sm(t,thwy-.5,.7)
    w=8.05-1.35*zi-3.5*zt+.35*zo-.20*sm(t,0,.9)*(t<look); el=math.radians(11+1.2*math.sin(t*.45)); az=math.radians(2.6*math.sin(t*.40+.3)); tg=np.array([X-DX*zt,0,2.62+.08*zi+.72*zt+.30*zo+(0 if main else 1.95)]); d=np.array([math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)]); camera(tuple(tg+24*d),tuple(tg),w)
    for i,b in enumerate(A): x=(i*2-1)*DX; anchor("f%d"%i,(x,0,ZF-.05+(1.0*out if i else 0))); anchor("s%d"%i,(x,-.82,.34)); anchor("g%d"%i,(x,0,4.75))
    for i in(0,1): x=X2+(i*2-1)*DX; anchor("h%d"%i,(x,0,6.35-ZF+.05)); anchor("t%d"%i,(x,0,1.35))
    anchor("L0",(A_L(A[0]),0,0)); anchor("L1",(A_L(A[1]),0,0)); anchor("L2",(A_L(BB[0]),0,0)); anchor("L3",(A_L(BB[1]),0,0)); anchor("gar",(0,1.0,5.7))
def A_L(b): return 0.
if __name__=="__main__": build(); run(pose)
