"""The Earth stops. Speeds to scale with the distance from the axis: equator 1,040 mph, New York 790 mph, North Pole 0."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from onebox import *
import party; party.RX=-.06
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
RE=2.85; EC=np.array([0.,0.,-.02]); PIT=math.radians(8); RF=.42; W=3*math.tau/(Q('go',6.46)+.12); LAT=(0.,math.radians(40.7)); L0=(-.52,-.12); NW=950; K=RE/1.18
def stop(): return Q("go")+.12
def away(): return Q("dont")+.05
def build():
    global earth,rng,A,B,C,eyes,mo,drops,D0,LO,wm
    reset("#16235C",.62,expo=.15); sun("sun",(.45,.85,-.55),3.4,5,"#FFF4E0"); area("fill",(5,-9,2),(0,0,0),7,360,"#BFD6FF"); stars()
    m=mat("earthm",rough=.42,tex="earth",spec=.4,coat=.4); T=m.node_tree; pr=next(q for q in T.nodes if q.type=="BSDF_PRINCIPLED"); im=next(q for q in T.nodes if q.type=="TEX_IMAGE"); i2=T.nodes.new("ShaderNodeTexImage"); i2.image=bpy.data.images.load(TEX+"earthdry.png",check_existing=True); T.links.new(im.inputs[0].links[0].from_socket,i2.inputs[0]); mx=T.nodes.new("ShaderNodeMix"); mx.data_type="RGBA"; tc=T.nodes.new("ShaderNodeNewGeometry"); sp=T.nodes.new("ShaderNodeSeparateXYZ"); nz=T.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=1.5; ad=T.nodes.new("ShaderNodeMath"); ad.operation="MULTIPLY_ADD"; ad.inputs[1].default_value=1.6; rng=T.nodes.new("ShaderNodeMapRange")
    T.links.new(tc.outputs["Position"],sp.inputs[0]); T.links.new(tc.outputs["Position"],nz.inputs["Vector"]); T.links.new(nz.outputs[0],ad.inputs[0]); T.links.new(sp.outputs[0],ad.inputs[2]); T.links.new(ad.outputs[0],rng.inputs["Value"]); rng.inputs["To Min"].default_value=1; rng.inputs["To Max"].default_value=0; T.links.new(rng.outputs[0],mx.inputs[0]); T.links.new(im.outputs[0],mx.inputs[6]); T.links.new(i2.outputs[0],mx.inputs[7]); T.links.new(mx.outputs[2],pr.inputs["Base Color"])      # the sea floor shows up from the left
    earth=globe(RE,m); earth.location=EC; eq=ring("eq",RE+.004,.016,mat("eqm","#FFE27A",.6,emit=.5),120,8); eq.location=EC
    ew,pm,lm=mat("eyew","#FFFFFF",.25,coat=.5),mat("pupil","#0B1020",.2,coat=.6),mat("pupil"); eyes=[(ball("eye",(0,0,0),.25*K,ew),ball("pup",(0,0,0),.14*K,pm),sg) for sg in(-1,1)]; mo=Friend("blue",*EC,RE,hat=None)
    A=Friend("yellow",0,0,0,RF,lean=.2); B=Friend("pink",0,0,0,RF,lean=-.2); C=Friend("green",0,0,0,RF,lean=.15)
    wm=mat("water","#2C8DF5",.08,spec=.7,coat=1.,emit=.16); o=mesh("pts",[(0,0,0)]*NW,[],mat("x")); o.instance_type="VERTS"; o.show_instancer_for_render=False; d=ball("drop",(0,0,0),.062,wm,10); d.parent=o; drops=o
    im=bpy.data.images.load(TEX+"earth.png",check_existing=True); w,h=im.size; px=np.array(im.pixels[:]).reshape(h,w,4); rg=np.random.default_rng(5); D0=[]; LO=[]
    while len(D0)<NW:      # drops start where the map is blue
        lo=rg.uniform(-1.35,1.0); z=rg.uniform(-.85,.85); la=math.asin(z); tl=(lo-math.pi/2-rot_at(stop()))%math.tau; u=((tl+math.pi)%math.tau)/math.tau; v=la/math.pi+.5; c=px[min(h-1,int(v*h)),min(w-1,int(u*w))]
        if c[2]>c[0]*2.2 and c[2]>c[1]*1.25: D0.append((math.cos(la)*math.sin(lo),-math.cos(la)*math.cos(lo),z)); LO.append(rg.uniform(0,1))
    D0=np.array(D0); LO=np.array(LO)
def rot_at(t): return -1.05+W*(min(t,stop())-stop())
def spin(t):
    u=t-stop(); return rot_at(t)+(.07*math.exp(-u*6)*math.sin(u*26) if u>0 else 0)
def far(t):
    """how far somebody on the equator has come since the stop: a jolt, slow motion while it is explained, then away"""
    u=t-stop()
    if u<=0: return 0.
    v=max(0.,t-away()); return .62*(1-math.exp(-u*6))+.075*u+2.2*v+9.*v*v
def pose(t):
    T=stop(); st=t>T; d=far(t); earth.rotation_euler=(0,0,spin(t)); tn=W*(min(t,T)-T)
    for i,f in enumerate((A,B)):
        lo=L0[i]+tn; la=LAT[i]; n=np.array([math.cos(la)*math.sin(lo),-math.cos(la)*math.cos(lo),math.sin(la)]); p=EC+n*(RE+RF*.86); cl=math.cos(la); e_=np.array([math.cos(lo),math.sin(lo),0]); p=p+e_*d*cl*1.0+np.array([0,-.25*min(1,d),.10*min(1,d)*(1 if d<1.5 else 1)]); front=n[1]<.25; seen=p[0]<6.5
        fr=min(1,d/.45); scare=st; f.pose(0.,tuple(p),(1,.1) if not st else (1,-.2),1. if not st else -1.,0.,(),1. if any(abs(t-b-.4*i)<.07 for b in(1.2,4.1,8.4,12.0)) else 0.,on=front and seen); f.h.rotation_euler=f.m.rotation_euler=(0,0,0)
        if fr>0: pv=Vector(tuple(p)); tilt(f,Matrix.Translation(pv)@Matrix.Rotation(1.05*fr+.05*math.sin(t*9+i),4,"Y")@Matrix.Translation(-pv))
        anchor("AB"[i],tuple(p)); anchor("AB"[i]+"on",(1 if front else 0,0,0))
    pc=EC+np.array([0,0,RE+RF-.03]); hc=sum(hop(t,Q("its_c")+.05+.42*k,.36,.30) for k in range(3)); ang=W*(min(t,T)-T)+(.25*math.exp(-(t-T)*3)*math.sin((t-T)*14) if st else 0); C.pose(0.,tuple(pc+np.array([0,0,hc])),(.3*math.sin(t*5),.1) if not st else ((.8,-.5) if t<Q("its_c")-.5 else (0,0)),1.,0.,(1.0,5.5,9.6,15.),0.,ang); anchor("C",tuple(pc))
    # the face of the Earth: dizzy, then a jolt
    u=t-T; jolt=math.exp(-u*3.2)*math.cos(u*11) if st else 0; tg=(.55*math.cos(t*7),.55*math.sin(t*7)) if not st else ((1.0*min(1,abs(jolt)+ (1 if t<away()+.5 else 0)*.8),-.05) if t<Q("c_",0)+.01 or t<away()+.6 else (0,1.) if t<Q("oceans")-.1 else (.9,.1)); bk=any(abs(t-b)<.07 for b in(9.7,13.4,17.6,20.3))
    for e,pu,sg in eyes:
        v=Vector((sg*.44,-1.02,.20)).normalized(); f=Vector(EC)+v*1.07*K; e.location=f; pu.location=f+(v+Vector((tg[0]*.62,0,tg[1]*.62))).normalized()*.150*K; s_=1+(.16*max(0,jolt) if st else 0); e.scale=(s_,s_,s_*(.06 if bk else 1)); show(pu,not bk)
    mo.pose(0.,tuple(EC),(0,0),.25 if not st else -1. if t<Q("its_c")-.2 else .8 if t<Q("oceans")-.1 else -.8); show(mo.h,False); [show(o,False) for g in mo.eyes for o in g[:3]]
    # the oceans keep going
    h=lerp(-RE-.4,RE+2.,sm(t,Q('oceans')+.15,2.3)); rng.inputs['From Min'].default_value=h; rng.inputs['From Max'].default_value=h+.5
    a=Q("oceans")+.05; w=t-a-.9*LO; on=w>0; P=EC+D0*(RE+.03); ee=np.stack([-D0[:,1],D0[:,0],0*D0[:,0]],1); k=np.clip(w,0,9)[:,None]; X=P+ee*(.5*k+3.6*k*k)+np.array([0,-1,0])*.25*np.minimum(k,1)+np.array([0,0,1])*(.9*k-.9*k*k)*(.4+LO[:,None]); X[~on]=(0,0,-90); move(drops,X); show(drops.children[0],bool(on.any()))
    e=np.array([0,-math.cos(PIT),math.sin(PIT)]); cc=np.array([0,0,.42]); camera(tuple(cc+e*26),tuple(cc),7.9)
if __name__=="__main__": build(); run(pose)
