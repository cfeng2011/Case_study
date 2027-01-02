"""The Earth turns into a donut. Cut open you see the hole from the side: a friend stands on its inner wall, the picture rolls by 90 degrees and "sideways" becomes "upright"; the people on the other side hang upside down above him. At the end a little moon bobs up and down through the hole.
The shape is a ring torus with an elliptic tube (major radius R0, half width AA, half height BB); for the first second it grows out of a ball (R from 0 to R0)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party
from giants import *
import onebox as ob
from onebox import tilt
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q_=lambda k,d=0.: B_.get(k,d); E_=["don","stp","oa","ob","oc","cd","go","a_","jus","grd","clo","har","now","six","opp","ups","thr","pul","wei","les","moo","bob_","rig","total"]
don,stp,oa,ob_,oc,cd,go,a_,jus,grd,clo,har,now,six,opp,ups,thr,pul,wei,les,moo,bob_,rig,total=[Q_(k,1e6+i) for i,k in enumerate(E_)]
R0,AA,BB=2.10,1.05,.88; RS=2.45; NU,NV=168,72; HO=R0-AA      # the hole is 2·HO wide
OP0=stp-.10 if stp<1e5 else 1e6; OP1=moo-.10 if moo<1e5 else 1e6      # the front half is away from OP0 to OP1
OFF=math.radians(246)      # which longitude is in front
def shape(t):
    """(R, half width, half height) while the ball turns into a donut"""
    u=(t-.18)/.74; u=max(0.,min(1.,u)); w=u*u*(3-2*u); w+=.07*math.sin(max(0,t-.92)*16)*math.exp(-5*max(0,t-.92))*(t>.92); return lerp(.03,R0,w),lerp(RS,AA,w),lerp(RS,BB,w)
def pt(th,ph,S=(R0,AA,BB),h=0.):
    """(place, outward direction) on the surface: th around the hole (0 right, -90 front), ph around the tube (0 outside, 90 top, 180 in the hole)"""
    R,a,b=S; c,s=math.cos(ph),math.sin(ph); n=Vector((c/a,0,s/b)).normalized(); e=Vector((math.cos(th),math.sin(th),0)); N_=e*n.x+Vector((0,0,n.z)); return e*(R+a*c)+Vector((0,0,b*s))+N_*h,N_
def grid(th0,th1,S,n=NU//2):
    R,a,b=S; th=np.linspace(th0,th1,n+1); ph=np.linspace(-math.pi,math.pi,NV+1); T,P_=np.meshgrid(th,ph,indexing="ij"); r=R+a*np.cos(P_); return np.stack([(r*np.cos(T)).ravel(),(r*np.sin(T)).ravel(),(b*np.sin(P_)).ravel()],1)
def skin(name,th0,th1,m,n=NU//2):
    V=grid(th0,th1,(R0,AA,BB),n); F=[];uv=[]; U=lambda i:(th0+(th1-th0)*i/n+OFF)/math.tau; W=lambda j:.5+(j/NV-.5)*.94
    for i in range(n):
        for j in range(NV): F.append((i*(NV+1)+j,(i+1)*(NV+1)+j,(i+1)*(NV+1)+j+1,i*(NV+1)+j+1)); uv+=[(U(i),W(j)),(U(i+1),W(j)),(U(i+1),W(j+1)),(U(i),W(j+1))]
    return mesh(name,V,F,m,uv)
def lava(name,a,b,k,sc=2.2):
    """two colours flowing into each other, glowing"""
    m=mat(name,a,.75,emit=k,spec=.25); T=m.node_tree; N=T.nodes; L=T.links; c=N.new("ShaderNodeTexCoord"); z=N.new("ShaderNodeTexNoise"); z.inputs["Scale"].default_value=sc; z.inputs["Detail"].default_value=5.; r=N.new("ShaderNodeMapRange"); r.inputs["From Min"].default_value=.35; r.inputs["From Max"].default_value=.65; x=N.new("ShaderNodeMix"); x.data_type="RGBA"; x.inputs[6].default_value=lin(a); x.inputs[7].default_value=lin(b); I=N["Principled BSDF"]
    L.new(c.outputs["Object"],z.inputs["Vector"]); L.new(z.outputs[0],r.inputs[0]); L.new(r.outputs[0],x.inputs[0]); L.new(x.outputs[2],I.inputs["Base Color"]); L.new(x.outputs[2],I.inputs["Emission Color"]); return m
LAY=[(0.,.24,"#FFE98A","#FFD24A",1.15),(.24,.56,"#FFB02C","#FF8A1C",.80),(.56,.93,"#F0602A","#C93C1E",.46),(.93,1.,"#7A4A2C","#5E3520",.06)]
def faces(y,back):
    """the two cut faces: rings of rock, the core in the middle"""
    o=[]
    for sx in(-1,1):
        for i,(k0,k1,c,d,g) in enumerate(LAY):
            n=72; A=np.arange(n)/n*math.tau; V=[(sx*R0+AA*k*math.cos(a),y,BB*k*math.sin(a)) for k in(max(k0,.001),k1) for a in A]; F=[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]; F=[f[::-1] for f in F] if back else F; o.append(mesh("cut",V,F,lava("lv"+c,c,d,g),smooth=False))
    return o
def tree_(c): l=mat("tl"+c,c,.85); return group("tree",[lathe("tr",[(0,0),(.062,0),(.046,.46),(0,.46)],mat("trunk","#7A5236",.85),10)]+[ball("lv",(x,y,z),r,l,18) for x,y,z,r in((0,0,.68,.32),(.18,.03,.55,.23),(-.18,-.03,.57,.24))])
def house_(col="#F2404F"):
    c=mat("hw","#FFF1D6",.7); f=mat("hr"+col,col,.5,coat=.3); g=mat("winb","#8FD8FF",.15,coat=.8,emit=.25); w,d,h=.90,.70,.56; x,y=w/2+.06,d/2+.06; V=[(-x,-y,h-.02),(x,-y,h-.02),(x,y,h-.02),(-x,y,h-.02),(-x+.07,0,1.),(x-.07,0,1.)]
    return group("house",[box("bd",(0,0,h/2),(w,d,h),c,.01,2),mesh("rf",V,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(3,2,1,0)],f,smooth=False),box("dr",(0,-d/2-.005,.13),(.13,.02,.26),mat("door","#8A4B2D",.5),.005,2)]+[box("wn",(x_,-d/2-.005,z),(.14,.02,.13),g,.005,2) for x_,z in((-.29,.42),(.29,.42),(-.29,.17),(.29,.17))])
def cloud_(): m=mat("cloudw","#FFFFFF",1.,emit=.35); return group("cloud",[ball("cl",(dx*.3,dy*.3,dz*.3),r*.3,m,20,(1.2,.8,.8)) for dx,dy,dz,r in((0,0,0,1.),(1.0,.1,-.12,.75),(-1.0,-.1,-.15,.72),(.45,-.2,.42,.68),(-.45,.1,.35,.6))])
def frame(p,n,f):
    """4x4: origin p, up n, front as close to f as possible (front of everything = -y)"""
    n=Vector(n).normalized(); f=Vector(f); f=(f-n*f.dot(n)).normalized(); r=(-f).cross(n); return Matrix(((r.x,-f.x,n.x,p[0]),(r.y,-f.y,n.y,p[1]),(r.z,-f.z,n.z,p[2]),(0,0,0,1)))
def put_on(f,t,p,n,front=(0,-1,0),**k):
    """friend f stands at p with its head in direction n"""
    for o in ob.body(f): o.scale=(1,1,1)
    f.pose(t,(0,0,0),**k); tilt(f,frame(p,n,front)); f.at=np.array(p,float)
def cam(at,to,wide,roll):
    """camera() with the picture turned: roll 90 = what was right is now below"""
    camera(tuple(at),tuple(to),wide); o=bpy.context.scene.camera; f=(Vector(to)-Vector(at)).normalized(); u=Vector((-math.sin(roll),0,math.cos(roll))); r=f.cross(u).normalized(); u=r.cross(f); M=Matrix((r,u,-f)).transposed(); o.rotation_euler=M.to_euler()
def build():
    global bk,fr,cb,cf,fe,ef,you,ups_,out_,moon,deco,dst,cl,st_,crt
    party.RX=-.10; reset("#131E52",.62,expo=.36); st_=ob.stars(260,6,30,20,26); area("key",(-7,-11,11),(0,0,0),7,2100,"#FFF0DA"); area("fill",(11,-9,4),(0,0,0),8,620,"#BFD6FF"); area("rim",(3,9,10),(0,0,0),6,900,"#9FC4FF")
    m=mat("earthm","#FFFFFF",.5,"earth",spec=.3,coat=.3,emit=.10); bk=skin("back",0.,math.pi,m); fr=skin("front",math.pi,math.tau,m); cb=faces(-.002,True); cf=group("cf",faces(.002,False))
    fe=group("fe",[]); ef=Eyes(fe,Matrix.Identity(4),gap=.40); you=Friend("yellow",0,0,0,.35); ups_=[Friend(c,0,0,0,r,hat="cap") for c,r in(("pink",.22),("mint",.20),("purple",.21),("red",.19))]; out_=[Friend(c,0,0,0,r) for c,r in(("orange",.17),("blue",.17),("green",.16))]
    moon=Friend("white",0,0,0,.36,hat=None); cr_=mat("crater","#C4CBDD",.8); crt=[]
    for a,e,r in((-.9,.5,.10),(.75,.85,.12),(-.35,1.15,.07),(1.1,.1,.08),(-1.25,-.2,.09),(.2,-1.0,.09)):
        d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e))); q=ball("cr",(0,0,0),r,cr_,16,(1,1,.25)); q.rotation_mode="QUATERNION"; q.rotation_quaternion=d.to_track_quat("Z","Y"); crt.append((q,d))
    deco=[]; rg=np.random.default_rng(5)
    for i,(th,ph,k,h) in enumerate(((14,180,"h",.24),(166,180,"t",.26),(34,168,"t",.24),(148,192,"t",.22),(52,184,"t",.24),(128,176,"h",.22),(75,186,"t",.22),(103,174,"t",.24),(24,118,"t",.22),(60,104,"h",.24),(112,96,"t",.24),(155,112,"t",.22),(200,62,"t",.22),(232,80,"h",.24),(312,76,"t",.24),(338,58,"t",.22),(250,108,"t",.20),(292,112,"t",.20),(84,76,"t",.2),(350,20,"t",.2),(188,18,"h",.2))):
        o=tree_(("#3F9B4F","#57B04A","#2F8F57")[i%3]) if k=="t" else house_(("#F2404F","#3E7BFA","#FF8A2B")[i%3]); deco.append((o,math.radians(th),math.radians(ph),h))
    cl=[(cloud_(),math.radians(a),math.radians(b),s_) for a,b,s_ in((215,40,.55),(318,48,.5),(262,118,.42),(20,70,.5),(95,110,.5),(160,55,.5))]
def spin(t):
    """the slow turn of the planet: none while it is open"""
    return -.34*max(0.,OP0-t) if t<OP1 else .22*max(0.,t-OP1-.55)
def pose(t):
    S=shape(t); mor=t<1.9; ans=t>=a_-.02; opn=sm(t,OP0,.50)*(1-sm(t,OP1,.55)); sp=spin(t); dn=Vector((0,-2.4*opn,-11*opn*opn)); away=opn>.985
    # the planet
    if mor: move(bk,grid(0.,math.pi,S)); move(fr,grid(math.pi,math.tau,S))
    elif not getattr(bk,"hide_select",False): pass
    bk.rotation_euler=(0,0,sp); fr.rotation_euler=(0,0,sp); fr.location=dn; show(fr,not away)
    for o in cb: show(o,opn>.002)
    vis(cf,.002<opn<.985); cf.location=dn
    p,n=pt(-math.pi/2,math.radians(38 if t<OP1 else 33),S,.01); M=frame(p+dn,n,(0,0,-1)); wow=t>.42; big=lerp(1.05,.80,sm(t,.3,.7)); zz=moonz(t); bl=((t+1.3)%2.9)<.12
    # the face hangs on the front: its plate looks outwards (-y of the face = n)
    f=Vector(n); r=Vector((1,0,0)); u=f.cross(r)*-1; u=u if u.z>0 else -u; fe.matrix_world=Matrix(((r.x,-f.x,u.x,0),(r.y,-f.y,u.y,0),(r.z,-f.z,u.z,0),(0,0,0,1))); fe.matrix_world=Matrix.Translation(p+dn)@fe.matrix_world@Matrix.Scale(big,4)
    ef.pose(((.5*math.sin(t*3),.7) if t<OP1 else (0,max(-1,min(1,zz*.55)))),oh=(.42<t<1.6) or (t>OP1 and abs(zz)<.5),closed=bl and not wow,on=not away)
    for o,th,ph,h in deco:
        half=math.sin(th)<0; p,n=pt(th+sp,ph,S,-.01); M=frame(p+(dn if half else Vector()),n,(0,-1,.2)); g=sm(t,.95+.25*(math.cos(th*3)+1),.3); on=g>.02 and not(half and away); vis(o,on); o.matrix_world=M@Matrix.Scale(h*max(g,.02),4)
    for o,th,ph,k in cl:
        half=math.sin(th+sp*.4)<0; p,n=pt(th+sp*1.4,ph,S,.30 if t>1 else .26); vis(o,not(opn>.3 and math.sin(th+sp*1.4)<.05)); o.matrix_world=frame(p+dn*(1. if half else 0.),n,(0,-1,.2))@Matrix.Scale(k,4)
    # friends all around the outside
    for i,(q,th,ph) in enumerate(zip(out_,(-142,-38,52),(28,34,92))):
        th=math.radians(th)+sp; half=math.sin(th)<0; p,n=pt(th,math.radians(ph),S,q.r*.96); put_on(q,t,tuple(p+(dn if half else Vector())),n,(0,-1,.1),look=(.3*math.sin(t+i),.2),mood=1.,blinks=(3.1+i,24.3+i),on=t>1.0 and not(half and opn>.3))
    # the one in the question
    yr=you.r; E1=pt(0.,math.radians(118),h=yr); wall=(HO-yr,0.,0.); look=(0,-.3); mood=.6; on=t>1.05; up=Vector((0,0,1)); p=E1[0]; n=E1[1]; cl_=0.
    if t<stp: p,n=E1; p=p+Vector((0,0,1))*hop(t,1.05,.35,.5); look=(-.8,-.5)
    elif t<oa-.05: p,n=E1; p=p+n*hop(t,stp+.1,.35,.25); look=(-.9,-.6)
    elif t<ob_-.06:      # A: falls through
        u=(t-oa+.05)/.55; p=Vector((lerp(E1[0].x,0,min(1,u*2.2)),0,E1[0].z+.9*min(1,u*2.2)*max(0,1-u)-5.5*max(0,u-.12)**2)); n=Vector((math.sin(u*2.),0,math.cos(u*2.))); look=(0,.8); mood=-1.
    elif t<oc+.02:      # B: floats in the middle
        u=t-ob_; a=.5+.9*u; p=Vector((0,0,.05+.12*math.sin(u*3))); n=Vector((math.sin(a),0,math.cos(a))); look=(.5,.5); mood=.2
    elif t<cd-.05:      # C: stands on the wall
        p,n=Vector(wall),Vector((-1,0,0)); k=sm(t,oc+.02,.22); p=p+n*.5*(1-k); look=(0,-.3); mood=1.
    elif not ans: p,n=E1; look=(-.9*math.cos(t*2.),-.5); mood=.1
    else:
        p,n=Vector(wall),Vector((-1,0,0)); k=sm(t,a_,.25); p=p+n*.75*(1-k); look,mood=(0,.1),1.
        if now-.05<t<wei-.1: look=(0,1.)
        if t>=wei-.05: J=.52; h=hop(t,wei+.05,1.30,J)+hop(t,wei+1.45,.85,.30); p=p+n*h; look=(0,-.5 if h>.3 else .2)
        if t>OP1: look=(.2,.1)
    put_on(you,t,tuple(p),n,look=look,mood=mood,blinks=(a_+1.5,grd+2.2,thr+.9),on=on)
    # the others on the far side
    for i,(q,z) in enumerate(zip(ups_,(.34,-.36,.69,-.67))):
        ph=math.pi-math.asin(z/BB); p_,n_=pt(math.pi,ph,h=q.r*.97); g=sm(t,now-.4+.12*i,.3) if not ans or t<OP1 else 1.; h=hop(t,opp+.1+.16*i,.34,.16)+hop(t,ups+.16*i,.34,.16)+hop(t,thr+.3+.1*i,.3,.1); on=ans and t>now-.5
        put_on(q,t,tuple(p_+n_*h),n_,look=(0,.9 if t<wei else .5),mood=1.,blinks=(opp+.9+.5*i,pul+.6+.3*i),on=on and opn>.4)
    # the little moon
    on=t>OP1+.05; z=zz; moon.pose(t,(0,0,z),look=(0,.8 if vz(t)>0 else -.8),mood=1.,on=on)
    for q,d in crt: show(q,on); q.location=Vector(moon.h.location)+d*moon.r*.985
    # camera
    ro=math.radians(90)*sm(t,jus-.05,.95)*(1-sm(t,OP1-.15,.75)); el=math.radians(lerp(36 if t<OP1-1 else 28,9,sm(t,OP0-.05,.65)*(1-sm(t,OP1-.1,.8)))); w=8.05
    w=lerp(w,4.9,sm(t,OP0,.7)); w=lerp(w,3.35,sm(t,a_-.15,.8)); w=lerp(w,3.55,sm(t,now-.1,.7)); w=lerp(w,3.25,sm(t,wei-.2,.6)); w=lerp(w,8.0,sm(t,OP1-.15,.85)); w*=1-.03*sm(t,0,1.2)
    tx=lerp(0,.30,sm(t,jus,.8)); tx=lerp(tx,.44,sm(t,grd-.1,.6)); tx=lerp(tx,.08,sm(t,now-.1,.7)); tx=lerp(tx,.44,sm(t,wei-.2,.6)); tx=lerp(tx,0,sm(t,OP1-.15,.8)); tz=lerp(-.05,.12,sm(t,OP0,.6)*(1-sm(t,a_-.15,.6))); tz=lerp(tz,-.42,sm(t,OP1-.1,.8))
    d=Vector((0,-math.cos(el),math.sin(el))); to=Vector((tx,0,tz)); cam(to+d*22,to,w,ro)
    anchor("you",tuple(you.at)); anchor("feet",(HO,0,0)); anchor("head",tuple(p+Vector(n)*(yr*2.05))); anchor("far",(-HO,0,0)); anchor("core",(R0,0,0)); anchor("core2",(-R0,0,0)); anchor("mid",(0,0,0)); anchor("moon",(0,0,zz)); anchor("top",(0,0,1.6)); anchor("bot",(0,0,-1.6)); anchor("p1",tuple(ups_[0].at)); anchor("w0",(HO,0,.0)); anchor("w1",(-HO,0,.0))
def moonz(t):
    """up and down through the hole like a pendulum"""
    return 3.0*math.cos(math.tau*(t-bob_-.05)/2.5) if t<1e5 else 0.
def vz(t): return -math.sin(math.tau*(t-bob_-.05)/2.5)
if __name__=="__main__": build(); run(pose)
