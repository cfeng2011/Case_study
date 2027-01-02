"""One straight cut through a curved banana: three pieces. And through a sausage that is rolled up like a snail: eleven."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from bagel import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
RS=.236; PIT=.5; U0,U1=.35*math.pi,10.6*math.pi; rs=lambda u:.20+PIT*np.asarray(u,float)/TAU      # the sausage: half thickness, distance from turn to turn, start and end angle, radius of the spiral
snail=lambda u: np.stack([rs(u)*np.cos(u),rs(u)*np.sin(u),0*np.asarray(u,float)],-1)
RB=1.72; YB=-.62; bow=lambda u: np.stack([RB*np.cos(u),RB*np.sin(u),0*np.asarray(u,float)],-1)      # the banana: radius of its bend, height of the cut
def round_(s,L,ra,k=1.): q=np.minimum(s,L-s); return ra*np.sqrt(np.clip(1-(1-np.clip(q/(k*ra),0,1))**2,0,1))
def rope(name,P,ua,ub,rad,mats,cutA,cutB,y0=0.,step=.05,NV=18,rule=None,ridge=None):
    """the part of a bent rope from ua to ub; where it is cut (cutA, cutB) it ends exactly on the plane y=y0. rule(points) says which faces get the second material; the cut faces get the third"""
    d=1e-4; L=np.linalg.norm(P(np.linspace(ua,ub,400))[1:]-P(np.linspace(ua,ub,400))[:-1],axis=1).sum(); n=max(8,int(L/step)); u=np.linspace(ua,ub,n+1); C=P(u); T=P(u+d)-P(u-d); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.stack([-T[:,1],T[:,0],0*T[:,0]],1); B=np.array([0,0,1.]); a=np.arange(NV)/NV*TAU; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; R_=rad(u)[:,None]*(np.ones(NV) if ridge is None else ridge(a))[None]
    V=C[:,None]+R_[...,None]*(np.cos(a)[None,:,None]*N[:,None]+np.sin(a)[None,:,None]*B)
    for on,i,q in((cutA,0,s),(cutB,-1,s[-1]-s)):
        if on: dv=-(V[i,:,1]-y0)/T[i,1]; w=np.clip(1-q/.22,0,1); V=V+(w[:,None]*dv[None])[...,None]*T[:,None]
    F=[(i*NV+j,(i+1)*NV+j,(i+1)*NV+(j+1)%NV,i*NV+(j+1)%NV) for i in range(n) for j in range(NV)]; X=V.reshape(-1,3); M=np.zeros(len(F),int)
    if rule is not None: M=np.array(rule(np.array([X[list(f)].mean(0) for f in F]),np.repeat(u[:-1],NV))).astype(int)
    X=[X];M=list(M);k=(n+1)*NV
    for on,i in((cutA,0),(cutB,n)):
        if on: X.append(np.concatenate([V[i],V[i].mean(0)[None]])); F+=[((k+j,k+(j+1)%NV,k+NV) if i==0 else (k+(j+1)%NV,k+j,k+NV)) for j in range(NV)]; M+=[2]*NV; k+=NV+1
    o=mesh(name,np.concatenate(X),F,mats,mi=M); return o,C[n//2]
def grilled(m,dark,dist=.72,wide=.15):
    """dark stripes from the grill, straight across the whole sausage (from the places in the mesh, so they stay on the pieces)"""
    T=m.node_tree; N=T.nodes; L=T.links; b=N["Principled BSDF"]; c=N.new("ShaderNodeTexCoord"); d=N.new("ShaderNodeVectorMath"); d.operation="DOT_PRODUCT"; d.inputs[1].default_value=(.8,.6,0); q=N.new("ShaderNodeMath"); q.operation="PINGPONG"; q.inputs[1].default_value=dist/2; f=N.new("ShaderNodeMapRange"); f.inputs["From Min"].default_value=wide/2; f.inputs["From Max"].default_value=wide/2+.035; z=N.new("ShaderNodeSeparateXYZ"); g=N.new("ShaderNodeMapRange"); g.inputs["From Min"].default_value=.16; g.inputs["From Max"].default_value=.05; u=N.new("ShaderNodeMath"); u.operation="MAXIMUM"; x=N.new("ShaderNodeMix"); x.data_type="RGBA"; x.inputs[6].default_value=lin(dark); x.inputs[7].default_value=b.inputs["Base Color"].default_value
    L.new(c.outputs["Object"],d.inputs[0]); L.new(d.outputs["Value"],q.inputs[0]); L.new(q.outputs[0],f.inputs[0]); L.new(c.outputs["Object"],z.inputs[0]); L.new(z.outputs[2],g.inputs[0]); L.new(f.outputs[0],u.inputs[0]); L.new(g.outputs[0],u.inputs[1]); L.new(u.outputs[0],x.inputs[0]); L.new(x.outputs[2],b.inputs["Base Color"]); return m
def build():
    global G,SA,BA,kn,dash,dots,fr
    room(wall=9.6); lights(2700,700,size=5); board(9.8,8.6); prism("bd",[(x*3.3,y*2.3) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],0,.14,mat("walb",rough=.45,tex="walnut",rep=(.5,1.),coat=.2),None,.18,.06)
    sk=[grilled(mat("skin_s","#BC5A30",.34,spec=.5,coat=.35),"#4A1C0E"),mat("grill","#5E2413",.5,coat=.2),mat("meat","#F0A78F",.6,emit=.05)]; lenS=np.linalg.norm(np.diff(snail(np.linspace(U0,U1,4000)),axis=0),axis=1).sum(); cum=np.r_[0,np.cumsum(np.linalg.norm(np.diff(snail(np.linspace(U0,U1,4000)),axis=0),axis=1))]; su=lambda u: np.interp(u,np.linspace(U0,U1,4000),cum); rad=lambda u: round_(su(u),lenS,RS)+.012
    E=[U0]+[k*math.pi for k in range(1,11)]+[U1]; SA=[]
    for j,(a,b) in enumerate(zip(E,E[1:])): o,m=rope(f"s{j}",snail,a,b,rad,sk,j>0,j<10); SA.append((o,1 if math.sin((max(a,.01*j)+b)/2)>0 else -1,snail((a+b)/2) if 0<j<10 else m))
    bk=[mat("ban","#FFD02E",.45,spec=.4,coat=.25),mat("bant","#6B4A1E",.7),mat("flesh","#FFF1C4",.6,emit=.08)]; a0,a1=math.pi*.97,math.tau*1.015; ab=lambda u: np.interp(u,[a0,a0+.10,a0+.22,a0+.75,(a0+a1)/2,a1-.6,a1-.14,a1-.05,a1],[.10,.115,.20,.40,.47,.38,.17,.13,.05]); ca=math.pi-math.asin(YB/RB); cb=TAU+math.asin(YB/RB); BA=[]
    for j,(a,b) in enumerate(((a0,ca),(ca,cb),(cb,a1))): o,m=rope(f"b{j}",bow,a,b,ab,bk,j>0,j<2,YB,rule=lambda c,u: (u<a0+.13)|(u>a1-.07),ridge=lambda q: 1+.06*np.cos(5*q+.6),NV=25); BA.append((o,m))
    kn=Knife(7.0,1.0); gl=mat("gl0","#FFE14A",emit=8.); dash=[box("dash",(-3.35+.48*i,0,0),(.27,.07,.03),gl,.01) for i in range(15)]; dots=[ball("dot",((rs(k*math.pi)*(1 if k%2==0 else -1)),0,.10),.165,gl,20) for k in range(1,11)]
    G=group("G",[o for o,*_ in SA]+[o for o,_ in BA]+dash+dots); kn.g.parent=G; G.rotation_mode="ZYX"; fr=[Friend("yellow",-2.9,5.9,.35,1.2),Friend("pink",2.9,5.9,.35,1.2,lean=-.28)]
def chop(t,T): """height of the knife around a cut at T: waits above, falls through, comes back up"""; return 2.7*(1-sm(t,T-.13,.13)**2)+.0-.42*sm(t,T-.13,.13)+3.3*sm(t,T+.22,.45)
def pose(t):
    tria,saus,strt,mid_,howm,evry,onem,tenx,roll,work,go=[Q(k) for k in("tria","saus","strt","mid_","howm","evry","onem","tenx","roll","work","go")]; end=Q("total",30.); wob=(.05*math.sin(t*1.3),.05*math.sin(t*.9),.04*math.sin(t*.7)); up=.42*sm(t,roll-.1,.6); stage=np.array(scr(0,.05+up,2.))
    T1=.62; out=saus-.22; G.location=tuple(stage+np.array([0,0,.05*math.sin(t*1.7)])); G.scale=(.92-.07*sm(t,roll-.1,.6),)*3; G.rotation_euler=(.66+wob[0],wob[1],wob[2])
    # the banana: cut at once
    o=pop2((t-T1-.02)/.8); gone=sm(t,out,.42)
    for j,(q,m) in enumerate(BA): show(q,gone<1); d=np.array([(-.42,.62,0),(0,-.62,0),(.42,.62,0)][j])*o; q.scale=(1.36,)*3; q.location=tuple(d*1.2+np.array([-9.*gone*gone,.95,0])); q.rotation_euler=(0,0,(.22,0,-.22)[j]*o)
    # the sausage: falls in, waits, is cut, opens, closes again for the counting, opens once more
    T2=go+.10; on=t>out+.14; fall=drop(t,out+.10,5.,.40) if t<out+1.6 else 0.; o=max(pop2((t-T2-.02)/1.0)*(1-sm(t,evry-.15,.50)),pop2((t-roll+.05)/1.)); n={1:0,-1:0}
    for j,(q,sg,m) in enumerate(SA):
        k=n[sg]; n[sg]+=1; show(q,on); dy=sg*(.20+.155*k)*o+.0; q.location=(0,dy,fall); anchor(f"p{j}",tuple(G.matrix_basis@Vector((0. if 0<j<10 else float(m[0]),float(m[1])+dy,RS+.04)))) 
    kz=chop(t,T1) if t<out+.3 else chop(t,T2)-.55*sm(t,howm,.4)*(t<T2-.13); vis=(t<T1+.9) or (strt-.3<t<T2+.9); kn.pose((3.55,(YB*1.36+.95) if t<out+.3 else 0.,kz-.5+3.*(1-sm(t,strt-.3,.45))*(t>out+.3)),(0,0,math.pi),vis)
    a=sm(t,mid_-.1,.25)*(1-sm(t,T2-.05,.08)); [show(x,a>.02 and i/15<(t-mid_+.1)/.5) for i,x in enumerate(dash)]; [setattr(x,"location",(x.location[0],0,RS+.06)) for x in dash]
    for i,x in enumerate(dots):      # where the knife crosses, one after the other
        T=tenx+.02+.115*i if i>0 else evry+.55; g=pop_((t-T)/.22)*(1-sm(t,roll-.25,.2)); show(x,g>.02); x.scale=(max(.01,g),)*3; x.location=(x.location[0],0,RS*.55); anchor(f"d{i}",tuple(G.matrix_basis@Vector((x.location[0],0,RS+.1))))
    jy=lambda i:sum(hop(t,T_+.10*i,.38,h) for T_,h in((T1+.1,.4),(out+.45,.35),(T2+.15,.65),(T2+.8,.45),(work+.1,.5)))
    for i,q in enumerate(fr): q.at=np.array([*q.p]); q.pose(t,None,q.see(tuple(stage)),1.-.7*sm(t,howm,.25)*(1-sm(t,T2,.2)),jy(i),[x+.4*i for x in(1.5,3.9,6.8,10.1,13.7,17.4,20.8,24.6,28.1)],turn=(.22,-.22)[i])
    camera(tuple(T0+21.*np.array([.02*math.sin(t*.3),-math.cos(EL),math.sin(EL)])),tuple(T0),7.9)
if __name__=="__main__": build(); run(pose)
