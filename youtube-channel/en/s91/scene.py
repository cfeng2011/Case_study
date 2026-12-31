"""Napkin rings: what is left of a drilled ball depends only on its height h: pi h^3 / 6, the ball with diameter h. The rings here really have the same volume, whatever R is."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
H=1.70; RO,RE=1.45,3.05; NA=96; NO,NI=26,5
def prof(R):
    z=np.linspace(-H/2,H/2,NO); o=np.stack([np.sqrt(np.maximum(R*R-z*z,0)),z],1); i=math.sqrt(max(R*R-H*H/4,1e-5)); zi=np.linspace(H/2,-H/2,NI+2)[1:-1]; return np.concatenate([o,np.stack([np.full(NI,i),zi],1)])
def ringv(R): p=prof(R); a=np.arange(NA)/NA*math.tau; return np.stack([(p[:,0,None]*np.cos(a)).ravel(),(p[:,0,None]*np.sin(a)).ravel(),np.repeat(p[:,1],NA)],1)
def uvs(R,n):
    p=prof(R); z=np.clip(p[:,1]/R,-1,1); return .5+np.arcsin(z)/math.pi
class Ring_:
    def __init__(s,R,skin,flesh,name):
        k=NO+NI; F=[];MI=[];s.I=[]
        for j in range(k):
            for a in range(NA): F.append((j*NA+a,j*NA+(a+1)%NA,((j+1)%k)*NA+(a+1)%NA,((j+1)%k)*NA+a)); MI.append(0 if j<NO-1 else 1); s.I.append((j,a))
        s.R=R; s.o=mesh(name,ringv(R),F,[skin,flesh],np.zeros((len(F)*4,2)),MI); s.F=F; s.L=np.array([[(j,a),(j,a+1),((j+1)%k,a+1),((j+1)%k,a)] for j,a in s.I]); s.set(R)
        n=s.o.data.polygons; n.foreach_set("use_smooth",np.array([m==0 for m in MI]))
    def set(s,R):
        move(s.o,ringv(R)); v=uvs(R,0); L=s.L; u=np.stack([L[:,:,1]/NA,np.where(L[:,:,0]<NO,v[np.minimum(L[:,:,0],NO-1)],.5)],-1).astype(np.float32); s.o.data.uv_layers[0].data.foreach_set("uv",u.ravel()); s.R=R
def vol(R): p=prof(R); r,z=p.T; r2,z2=np.roll(r,-1),np.roll(z,-1); return abs(((r*r+r*r2+r2*r2)*(z2-z)).sum()*math.pi/3)
def core_prof(R): i=math.sqrt(R*R-H*H/4)-.012; a=math.asin(H/2/R); b=np.linspace(-math.pi/2,-a,24); return [(max(0,R*math.cos(x)*.996),R*math.sin(x)) for x in b]+[(i,-H/2),(i,H/2)]+[(max(0,R*math.cos(x)*.996),R*math.sin(x)) for x in np.linspace(a,math.pi/2,24)]
def build():
    global ro,re_,co,ce,wo,we,tube_,fr,key,fill,bars
    room(wall=11.4); key,fill=lights(3300,900,key=(-8,-9,19),size=6); board(10.6,13.6,mat("waltop",rough=.45,tex="walnut",rep=(.40,1.),spec=.35,coat=.2))
    peel=mat("peel","#FF8A1F",.38,tex="bagel",rep=(9,9),spec=.45,coat=.25); T=peel.node_tree; n=[x for x in T.nodes if x.type=="TEX_IMAGE"][0]; b=T.nodes["Principled BSDF"]; [T.links.remove(l) for l in list(b.inputs["Base Color"].links)]; b.inputs["Base Color"].default_value=lin("#FF8A1F"); u=T.nodes.new("ShaderNodeTexNoise"); u.inputs["Scale"].default_value=14; c=T.nodes.new("ShaderNodeTexCoord"); k=T.nodes.new("ShaderNodeBump"); k.inputs["Strength"].default_value=.32; k.inputs["Distance"].default_value=.05; T.links.new(c.outputs["Object"],u.inputs["Vector"]); T.links.new(u.outputs[0],k.inputs["Height"]); T.links.new(k.outputs[0],b.inputs["Normal"])
    flesh=mat("flesh","#FFC45A",.5,spec=.4,emit=.10); ea=mat("earthm",rough=.55,tex="earth",spec=.4,coat=.1); mag=mat("magma","#FF5A1E",.55,emit=.22)
    ro=Ring_(RO,peel,flesh,"ro"); re_=Ring_(RE,ea,mag,"re"); print("volumes",round(vol(RO),4),round(vol(RE),4),round(vol(H/2+1e-6),4),"pi h^3/6",round(math.pi*H**3/6,4))
    def core(R,skin,fl,name):
        P_=core_prof(R); o=lathe(name,P_,[skin,fl],NA); m=len(P_); o.data.polygons.foreach_set("material_index",np.repeat([1 if j==24 else 0 for j in range(m-1)],NA).astype(np.int32)); L=o.data.uv_layers.new(); uv=[]
        for j in range(m-1):
            for a in range(NA): v=[.5+math.asin(max(-1,min(1,P_[q][1]/R)))/math.pi for q in(j,j+1)]; uv+=[(a/NA,v[0]),((a+1)/NA,v[0]),((a+1)/NA,v[1]),(a/NA,v[1])]
        L.data.foreach_set("uv",np.array(uv,np.float32).ravel()); return o
    co=core(RO,peel,flesh,"co"); ce=core(RE,ea,mag,"ce"); st=mat("steel","#DCE4EE",.25,metal=.85,spec=.6); tube_=[]
    for R in(RO,RE): i=math.sqrt(R*R-H*H/4); tube_.append(group("corer",[lathe("cy",[(i-.02,0),(i+.03,0),(i+.03,2.6*R),(i-.02,2.6*R)],st,72),lathe("lid",[(0,2.6*R),(i+.03,2.6*R),(i+.10,2.6*R+.12),(0,2.6*R+.16)],mat("red_","#E5302F",.35,coat=.4),72)]))
    g=mat("glow","#FFE14A",emit=7.); bars=[mesh(f"br{i}",*tube([(.22,0,0),(0,0,0),(0,0,H),(.22,0,H)],.045,8),g) for i in(0,1)]
    fr=[Friend("green",-3.15,7.2,.3,1.15),Friend("pink",0,7.8,.3,1.15),Friend("yellow",3.15,7.2,.3,1.15,lean=-.28)]
def pose(t):
    drill,tall,now,earth,which,neither,both,bigger,thinner,real_,atom,so=[Q(k) for k in("drill","tall","now","earth","which","neither","both","bigger","thinner","real_","atom","so")]; end=Q("total",30.); OC=np.array([0,.6]); OF=np.array([0.,-3.35]); EC=np.array([0,1.55])
    v=sm(t,now-.25,.7); o=OC*(1-v)+OF*v; S0,S1=neither+.10,.85      # orange first in the middle, then in front
    # orange: corer down, core out
    a0=drill+.15; up=lambda t0,T:sm(t,t0,T); zc=lerp(5.0,-.02,up(a0,.45)) if t<a0+.55 else lerp(-.02,9.5,((t-a0-.55)/.75)**1.7 if t<a0+1.3 else 1); lift=RO-H/2; dn=up(a0+1.0,.35); zo=RO-lift*dn
    k=up(S0,S1); g=sm(t,bigger,1.6); side=sm(t,S0+S1-.10,.6)*(1-sm(t,bigger-.25,.6)); R1=lerp(RO,H/2+1e-4,k); ro.set(R1); h=hop(t,which+.85,.42,.45)+hop(t,both+.55,.42,.5); p=o*(1-side)+np.array([-1.32,-1.2])*side; ro.o.location=(*p,(zo if t<neither-.5 else H/2)+h); ro.o.rotation_euler=(0,0,.25*t)
    tube_[0].location=(*o,zc); [show(x,a0-.05<t<a0+1.3) for x in tube_[0].children]; co.location=(*o,RO+(zc if t>a0+.55 else 0)); co.rotation_euler=(0,0,.25*t); show(co,t<a0+1.3)
    # Earth: falls in, corer, core out, ring settles
    b0=earth+.60; fall=max(0,1-((t-(now+.25))/.42)); ze=RE+9*fall*fall if t>now+.2 else 60; zt=lerp(9.5,-.02,up(b0-.25,.45)) if t<b0+.28 else lerp(-.02,13,((t-b0-.28)/.8)**1.7 if t<b0+1.08 else 1); dn=up(b0+.75,.45); on=t>now+.2
    R2=lerp(lerp(RE,H/2+1e-4,k),RE,g); re_.set(R2); p=EC*(1-side)+np.array([1.32,-1.2])*side; re_.o.location=(*p,(ze-(RE-H/2)*dn if t<neither-.5 else H/2)+hop(t,which+1.0,.42,.45)+hop(t,both+.65,.42,.5)); sp=.35+.22*t; re_.o.rotation_euler=(0,0,sp); show(re_.o,on)
    tube_[1].location=(*EC,zt); [show(x,b0-.3<t<b0+1.08) for x in tube_[1].children]; ce.location=(*EC,ze+(zt if t>b0+.28 else 0)); ce.rotation_euler=(0,0,sp); show(ce,on and t<b0+1.08)
    show(ro.o,True); q=1-sm(t,bigger-.2,.5) if t<real_ else 0
    for i,(b,c,r,t0,t1) in enumerate(((bars[0],o,RO,tall+.35,now-.25),(bars[1],EC,RE,b0+1.25,neither))): show(b,t0<t<t1 or (i==0 and which+.7<t<neither)); b.location=(c[0]-r-.42,c[1],0)
    if t>bigger: ro.o.location=(*(np.array([-1.32,-1.2])*(1-sm(t,bigger-.25,.6))+OF*sm(t,bigger-.25,.6)),H/2+h)
    b_=(1.6,4.3,7.1,10.3,13.6,17.2,20.9,24.4,28); tg=(*o,1.) if t<now else (*EC,2.5)
    for i,f in enumerate(fr): jy=hop(t,now+.67+.05*i,.42,.75)+hop(t,both+.6+.1*i,.42,.6)+hop(t,atom+.4+.1*i,.42,.6); f.pose(t,None,f.see(tg),1.-.0,jy,[b+.45*i for b in b_],turn=(.15,0,-.15)[i])
    z=sm(t,now-.3,.9); camera((.3*math.sin(t*.25),-13.2,20.8),(0,lerp(2.35,1.75,z),0.),lerp(7.6-.3*sm(t,0,3),10.3,z)-1.0*side); anchor("oh",(o[0]-RO-1.15,o[1],H/2)); anchor("eh",(EC[0]-RE-.2,EC[1]-1.4,H/2)); anchor("ob",tuple(np.array(ro.o.location)+np.array([0,0,H/2+.5]))); anchor("eb",tuple(np.array(re_.o.location)+np.array([0,0,H/2+.5]))); anchor("ec",(EC[0],EC[1]-RE,.6)); anchor("mid",(0,-1.2,H/2+.2)); anchor("ein",(EC[0],EC[1]+.2,.2))
if __name__=="__main__": build(); run(pose)
