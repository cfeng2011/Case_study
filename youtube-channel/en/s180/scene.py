"""Two linked rings of soft rubber that are grown together at one spot. The joint is stretched until it has two feet, one walks around the front of the other ring, one around the back, and the rings are no longer linked."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
RB,RA,TB,TA,DD,DL=1.32,1.16,.285,.235,.86,.62; RED=np.array(lin("#FF2F55")[:3]); BLU=np.array(lin("#1F8BFF")[:3]); U0=.27
ST=Q("stretch",8.4)-.05; F1,F2,ME=Q("f1",10.)-.05,Q("f2",12.)-.05,Q("meet",14.); BW=Q("backw",19.)-.15; LK=Q("linked",20.); UN=Q("unlinked",21.)-.12; WH=Q("what",23.)-.45
def half(u,cx,sg):
    """one half of ring A in the plane (outward, front) around the tube of ring B: its foot stands on the tube at angle pi (inner side) for u=0 and 0 (outer side) for u=1"""
    th=math.pi*(1-u); d0=np.array([math.cos(th),math.sin(th)]); q=np.array([cx-RA*math.cos(DL),RA*math.sin(DL)]); tq=np.array([math.sin(DL),math.cos(DL)]); s=np.linspace(0,1,30)[:,None]; L=1.9+.45*math.sin(math.pi*u); m0=d0*L; m1=tq*(1.20-.35*math.sin(math.pi*u)); H=(s**3-2*s**2+s)*m0+(-2*s**3+3*s**2)*q+(s**3-s**2)*m1; a=np.linspace(DL,math.pi,44)[1:]; C=np.stack([cx-RA*np.cos(a),RA*np.sin(a)],1); return np.vstack([H,C])*[1,sg]
def legs(t):
    """how far the two feet have walked (0 inner side, 1 outer side), and the turn of ring A into the plane of ring B"""
    def walk(k,n=5): k=min(1,max(0,k))*n; i=math.floor(k); f=k-i; return (i+f*f*(3-2*f)*.75+f*.25)/n if i<n else 1.
    if t<BW: o=U0*sm(t,ST+.25,.75); return lerp(o,1,walk((t-F1)/1.6)),lerp(o,1,walk((t-F2)/1.6)),sm(t,ME+.55,.75)
    a,b=LK-.02-BW,.95; k=3*(1-min(1,(t-BW)/a)) if t<UN-.05 else 3*min(1,(t-UN+.05)/b); f=lambda v:(lambda v:v*v*(3-2*v))(min(1,max(0,v))); return f(k),f(k-.9),f(k-2.1)
def toy(u1,u2,w):
    cx=RA+DD*(u1+u2-1); om=w*math.pi/2; o=[]
    for u,sg in((u1,1),(u2,-1)): P=half(u,cx,sg); o.append(np.stack([RB+P[:,0],-P[:,1]*math.cos(om),P[:,1]*math.sin(om)],1))
    a=np.linspace(0,math.tau,96,endpoint=False); return np.stack([RB*np.cos(a),0*a,RB*np.sin(a)],1),o,cx
RD=(TB,TA,TA)
def cuff(P):
    """a sleeve around the leg, a little above the foot"""
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; x=np.linspace(0,.21,7)+TB+.30; r=TA+np.array([.0,.040,.052,.055,.052,.040,.0]); return tube(np.stack([np.interp(x,s,P[:,k]) for k in range(3)],1),r,28)
def build():
    global raw,body,fr,sep,md,cf
    room(wall=9.6,bg="#8A93C0",wtex="wall2",frames=False); box("wl",(0,9.3,8),(70,.1,40),mat("wl","#D8C8A8",.95,"wall2",spec=.05),0,uvs=.14); box("skirt",(0,9.15,-2.85),(60,.3,1.1),mat("white","#F4EEE2",.5),.05); lights(2600,950,size=5); board(13.,8.0)
    B,(h1,h2),_=toy(0,0,0); V=[];F=[]; n=0
    for P,r,c in((B,TB,True),(h1,TA,False),(h2,TA,False)): v,f=tube(P,r,18,c); V.append(v); F+=[tuple(i+n for i in q) for q in f]; n+=len(v)
    raw=mesh("raw",np.vstack(V),F,mat("x")); m=raw.modifiers.new("r","REMESH"); m.mode="VOXEL"; m.voxel_size=.042; m.use_smooth_shade=True; s=raw.modifiers.new("s","SMOOTH"); s.factor=.5; s.iterations=18; raw.hide_render=True
    md=bpy.data.materials.new("rubber"); md.use_nodes=True; T=md.node_tree; b=T.nodes["Principled BSDF"]; at=T.nodes.new("ShaderNodeVertexColor"); at.layer_name="Col"; T.links.new(at.outputs[0],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=.30; b.inputs["Coat Weight"].default_value=.45; b.inputs["Specular IOR Level"].default_value=.5; T.links.new(at.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=.06
    body=put(bpy.data.objects.new("body",bpy.data.meshes.new("body0"))); cf=[mesh("cuff%d"%i,*cuff(P),mat("cu%d"%i,c,.45,coat=.3,emit=.05)) for i,(P,c) in enumerate(((h1,"#FFC22E"),(h2,"#FFFFFF")))]
    v,f=tube(B,TB,18,True); sep=[mesh("sB",v,f,mat("sb","#1F8BFF",.30,coat=.45,emit=.06))]; a=np.linspace(0,math.tau,80,endpoint=False); v,f=tube(np.stack([RA*np.cos(a),RA*np.sin(a),0*a],1),TA,18,True); sep.append(mesh("sA",v,f,mat("sa","#FF2F55",.30,coat=.45,emit=.06)))
    fr=[Friend("yellow",-1.95,2.2,.66,.66,lean=.05),Friend("mint",-.55,2.5,.60,.60,lean=.10)]
def melt(B,h1,h2):
    move(raw,np.vstack([tube(P,r,18,c)[0] for P,r,c in((B,TB,True),(h1,TA,False),(h2,TA,False))])); raw.hide_viewport=False; dg=bpy.context.evaluated_depsgraph_get(); e=raw.evaluated_get(dg); me=bpy.data.meshes.new_from_object(e,depsgraph=dg); n=len(me.vertices); X=np.empty(n*3,np.float32); me.vertices.foreach_get("co",X); X=X.reshape(-1,3); A=np.vstack([h1,h2]); dist=lambda P: np.min(np.linalg.norm(X[:,None]-P[None].astype(np.float32),axis=-1),1); away=np.linalg.norm(A-np.array([RB,0,0]),axis=1)>TB+.02; w=np.clip(((dist(B)-TB)-(dist(A[away])-TA))/.20+.5,0,1); w=w*w*(3-2*w); c=np.ones((n,4),np.float32); c[:,:3]=BLU*(1-w[:,None])+RED*w[:,None]; L=me.color_attributes.new("Col","FLOAT_COLOR","POINT"); L.data.foreach_set("color",c.ravel()); me.materials.clear(); me.materials.append(md); me.polygons.foreach_set("use_smooth",np.full(len(me.polygons),True)); old=body.data; body.data=me; bpy.data.meshes.remove(old)
Z0=3.05
def pose(t):
    if WIDE>1 and t>=Q("spot",1e9)-.10: t=3.2+t-Q("spot")+.10      # the film: back to the two rings that are joined
    u1,u2,k3=legs(t); x_=t>=WH; out=sm(t,WH-.35,.35); k2=(u1+u2)/2; show(body,not x_); raw.hide_render=True; B,(h1,h2),ca=toy(u1,u2,k3)
    mid=((-RB-TB)+(RB+ca+RA+TA))/2; yaw=lerp(math.radians(16)+.13*math.sin(.9*t),.07*math.sin(.9*t),k3); tl=lerp(math.radians(30),math.radians(7),k3); roll=math.radians(38)+.03*math.sin(1.3*t); C_=Matrix.Translation((.22*k2*(not x_),-.2,Z0+.05*math.sin(1.4*t))); M=C_@Matrix.Rotation(roll,4,"Y")@Matrix.Rotation(tl,4,"X")@Matrix.Rotation(yaw,4,"Z"); M=M@Matrix.Translation((-mid,0,0)); sq=1+.05*math.sin(15*(t-ME))*math.exp(-4*(t-ME)) if ME<t<BW else 1.; tg=sum((math.sin(math.pi*min(1,(t-a)/.28)) if t<a+.28 else -.45*math.sin(20*(t-a-.28))*math.exp(-6*(t-a-.28))) for a in(.06,.66) if t>a) if t<2.2 else 0.; M=M@Matrix.Diagonal((sq*(1+.17*tg),1-.06*tg,(1-.10*tg)/sq,1)); g_=1-out*.999*(not x_); body.matrix_world=M@Matrix.Diagonal((g_,g_,g_,1))
    if not x_: melt(B,h1,h2)
    cu=sm(t,ST+.55,.25)*(not x_)*(1-out)
    for o,P in zip(cf,(h1,h2)):
        show(o,cu>.01)
        if cu>.01: v,_=cuff(P); m_=v.reshape(7,28,3).mean(1,keepdims=True); move(o,(m_+(v.reshape(7,28,3)-m_)*(.80+.20*cu)).reshape(-1,3)); o.matrix_world=body.matrix_world
    [show(o,x_) for o in sep]
    if x_:
        g=sm(t,WH,.35); wb=.22*math.sin(1.9*(t-WH)); N_=C_@Matrix.Rotation(roll,4,"Y")@Matrix.Rotation(math.radians(30),4,"X")@Matrix.Rotation(math.radians(14)+.2*math.sin(.9*(t-WH)),4,"Z")@Matrix.Scale(max(g,.001),4)@Matrix.Translation((-.85,0,0)); sep[0].matrix_world=N_; sep[1].matrix_world=N_@Matrix.Translation((RB+.48+.17*math.sin(2.3*(t-WH)),0,0))@Matrix.Rotation(wb,4,"X")@Matrix.Rotation(.5*wb,4,"Y")
    happy=ME<t<WH; J=M@Vector((RB,0,0)); c=tuple(J)
    for i,f in enumerate(fr):
        h=hop(t,.08+.1*i,.34,.30)+hop(t,.68+.1*i,.34,.30)+hop(t,Q("yes",7.)+.05+.12*i,.38,.4)+hop(t,ME+.45+.12*i,.42,.5)+hop(t,ME+1.0+.12*i,.38,.4)+hop(t,LK+.1+.1*i,.34,.3)+hop(t,UN+.95+.1*i,.38,.45); f.pose(t,f.p,f.see(c),(1. if happy or t<.9 or t>Q("yes",7) and t<ST else .2 if t<Q("yes",7.) or t>=WH else .6),h,[b+.35*i for b in(1.3,3.9,6.6,9.4,12.9,15.6,18.4,21.2,24.,26.6)],turn=.16)
    near=sm(t,ST-.25,.8)*(1-sm(t,ME+.10,.75)); a_=sm(t,Q("soft",2.2)-1.0,.7)*(1-sm(t,Q("yes",7.)-.5,.6)); base=lerp(5.35,6.25,sm(t,ME+.05,.7)*(1-sm(t,BW+.2,LK-BW-.2))+sm(t,UN-.15,.55)*(1-sm(t,WH-.3,.5))); w=lerp(base,4.55,a_); w=lerp(w,3.75,near); far=np.array([.0,0,2.42]); J_=np.array([J.x,0,J.z]); k=max(near,.55*a_); to=far*(1-k)+J_*k; camera((.3*math.sin(t*.3)+to[0]*.6,-17.,6.2+(to[2]-2.4)*.6),tuple(to),w)
    P=lambda v: tuple(M@Vector(v))
    for n_,Pk in(("ft1",h1),("ft2",h2)): s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Pk,axis=0),axis=1))]; anchor(n_,P([np.interp(TB+.42,s,Pk[:,q]) for q in range(3)]))
    anchor("joint",P((RB-.45,0,0))); anchor("B",P((-RB,0,0))); anchor("mid",tuple(J))
if __name__=="__main__": build(); run(pose)
