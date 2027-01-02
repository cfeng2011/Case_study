"""A worn-out cross-head screw: the screwdriver slips out. A rubber band between them fills the gaps. Cut open: the walls of the cross are ramps, turning pushes the screwdriver up and out. Then without a rubber band: push hard, turn slowly."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.34
from party import *
from faces import Face
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["wrn","slp","wha","opa","opb","cd","go","a_","ins","rmp","hrd","clm","rub","hld","nob","psh","trn","total"]
wrn,slp,wha,opa,opb,cd,go,a_,ins,rmp,hrd,clm,rub,hld,nob,psh,trn,total=[Q(k,1e6) for k in E_]
rad=math.radians; TAU=math.tau; X2=400.; GT,GB,GD=1.30,.36,1.5; C2,C3=ins-.14,nob-.14; HT=.44; RH=1.62; AW,BW,DP=.72,.20,.74      # top of the screw's head, its radius; the cross of the screwdriver: half length and half width of an arm, depth
def out(t,T,d): u=max(0.,min(1.,(t-T)/d)); return 1-(1-u)**3
def pop_(t,T,d=.26): u=max(0.,min(1.,(t-T)/d)); return 1+1.2*(1-u)**2*(u>0) if u>0 else .01
def plus(a,b): return [(b,b),(a,b),(a,-b),(b,-b),(b,-a),(-b,-a),(-b,-b),(-a,-b),(-a,b),(-b,b),(-b,a),(b,a)]
def loft(name,L,m):
    """cross-shaped solid: L = [(arm, half width, z)…] from bottom to top"""
    bm=bmesh.new(); R=[[bm.verts.new((x,y,z)) for x,y in plus(a,b)] for a,b,z in L]; bm.faces.new(R[0]); bm.faces.new(R[-1][::-1])
    for p,q in zip(R,R[1:]): [bm.faces.new((p[i],p[(i+1)%12],q[(i+1)%12],q[i])) for i in range(12)]
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); d=bpy.data.meshes.new(name); bm.to_mesh(d); bm.free(); d.materials.append(m); return put(bpy.data.objects.new(name,d))
def carve(o,tool,name):
    k=o.modifiers.new("b","BOOLEAN"); k.operation="DIFFERENCE"; k.object=tool; k.solver="EXACT"; k.material_mode="TRANSFER"; bpy.context.view_layer.update(); g=bpy.context.evaluated_depsgraph_get(); e=bpy.data.meshes.new_from_object(o.evaluated_get(g)); bpy.data.objects.remove(tool); bpy.data.objects.remove(o); return put(bpy.data.objects.new(name,e))
def tipz(x,y):
    """height of the screwdriver's surface above its lowest point over the place (x,y); 9: not under it"""
    s=np.minimum(np.maximum(abs(x)/AW,abs(y)/BW),np.maximum(abs(x)/BW,abs(y)/AW)); return np.where(s>1,9.,np.clip((s-.42)/.58,0,1)*DP)
NX,NY=150,44; GX,GY=np.meshgrid(np.linspace(-2.15,2.15,NX),np.linspace(-.52,.52,NY),indexing="ij")
def strip(zt):
    """the rubber band over the head, pressed down by a tip whose lowest point is at height zt"""
    r=np.hypot(GX,GY); flat=HT+.05-np.clip(r-RH+.10,0,9)**1.35*1.3; z=np.minimum(flat,zt+tipz(GX,GY)-.035); return np.stack([GX,GY,z],2).reshape(-1,3)
def loop(rx,rz,w=.30,th=.05,n=72):
    a=np.arange(n)/n*TAU; c=np.stack([rx*np.cos(a),0*a,rz*np.sin(a)],1); nn=np.stack([np.cos(a)/rx,0*a,np.sin(a)/rz],1); nn/=np.linalg.norm(nn,axis=1)[:,None]; V=np.concatenate([c+nn*th+[0,-w,0],c+nn*th+[0,w,0],c-nn*th+[0,w,0],c-nn*th+[0,-w,0]]); F=[(k*n+i,k*n+(i+1)%n,((k+1)%4)*n+(i+1)%n,((k+1)%4)*n+i) for k in range(4) for i in range(n)]; return V,F
def driver(tip,st,low=DP):
    """screwdriver, lowest point at z=0, handle 2.66 … 5.76"""
    hn=mat("hnd","#FFC928",.30,coat=.7,spec=.5); rd=mat("hnr","#F2404F",.35,coat=.6)
    return group("drv",[tip,lathe("sh",[(0,low-.10),(.30,low-.10),(.74,low+.34),(.74,2.75),(0,2.75)],st,48),lathe("hn",[(0,2.66),(.86,2.66),(1.02,2.80),(1.10,3.10),(1.16,3.7),(1.18,4.9),(1.10,5.35),(.86,5.62),(.45,5.74),(0,5.76)],hn,56),lathe("hr",[(1.14,2.96),(1.20,3.02),(1.20,3.22),(1.15,3.28)],rd,56),lathe("hr2",[(1.10,5.06),(1.215,5.08),(1.20,5.26),(1.05,5.34)],rd,56)])
def build():
    global drv,face,scr,band,lp,fr,bl,fb,blk,rb,rl,fr2,chips
    room("#2BB6A8",.66,.30,z=0.,wall=6.5,col="#FFFFFF",wtex=None) if False else reset("#CFEFFF",.72,expo=.12)
    for X in(0,X2): area("k%d"%X,(X-7,-10,13),(X,0,1),6,2100,"#FFF0DA"); area("f%d"%X,(X+10,-11,7),(X,0,1),9,800,"#D5E2FF")
    box("wall",(0,7.2,6),(60,.4,30),mat("wlm","#3FC1B0",.9),0); [ball("dt",(x*2.1+(1.05 if j%2 else 0),6.96,1.2+j*1.8),.12,mat("dtm","#7ADBCD",.9,emit=.1),12,(1,.3,1)) for j in range(8) for x in range(-4,5)]
    w=mat("oakb",rough=.45,tex="oak",rep=(1.,1.),spec=.3,coat=.15); mesh("top",[(-12,-12,0),(12,-12,0),(12,7,0),(-12,7,0)],[(0,1,2,3)],w,[(0,0),(3.2,0),(3.2,2.5),(0,2.5)])
    st=mat("steel","#C9D2E0",.30,metal=.45,coat=.4); dk=mat("recess","#75819A",.5,metal=.3); hd=lathe("hd",[(0,0),(RH-.04,0),(RH,.05),(RH,HT-.20),(RH-.06,HT-.08),(RH-.20,HT),(0,HT)],st,96); hd=carve(hd,loft("t1",[(.36,.14,HT-.80),(.90,.36,HT+.02),(.98,.40,HT+.2)],dk),"hd"); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=48,radius1=.20,radius2=.72,depth=.84,matrix=Matrix.Translation((0,0,HT-.36))); d=bpy.data.meshes.new("c"); bm.to_mesh(d); bm.free(); d.materials.append(dk); hd=crisp(carve(hd,put(bpy.data.objects.new("c",d)),"hd"),35)
    a=np.linspace(0,9*TAU,9*28); th=mesh("thr",*tube(np.stack([.66*np.cos(a),.66*np.sin(a),-.05-a/TAU*.44],1),.10,8),st); scr=group("screw",[hd,lathe("shf",[(0,-4.2),(.62,-4.2),(.62,.02),(0,.02)],st,40),th])
    drv=driver(crisp(loft("tip",[(AW*.42,BW*.42,0),(AW,BW,DP),(AW,BW,DP+.22)],mat("tipm","#56627C",.35,metal=.5,coat=.3)),20),st); face=Face(1.05)
    rm=mat("rubm","#FF4D6A",.55,spec=.35,coat=.12); V=strip(9.); F=[(i*NY+j,(i+1)*NY+j,(i+1)*NY+j+1,i*NY+j+1) for i in range(NX-1) for j in range(NY-1)]; band=mesh("strip",V,F,rm); so=band.modifiers.new("s","SOLIDIFY"); so.thickness=.05; so.offset=1; lp=mesh("loop",*loop(.95,.55),rm); crisp(lp,40)
    fr=[Friend("mint",-2.64,.35,.84,.84,hat=None),Friend("orange",2.64,.35,.84,.84,hat=None)]
    # cut open: one arm of the cross from the side
    box("wall2",(X2,7.2,2),(60,.4,50),mat("wlm2","#8C7BE8",.9),0); [ball("dt",(X2+x*2.1+(1.05 if j%2 else 0),6.96,-10+j*1.8),.12,mat("dtm2","#AFA2F5",.9,emit=.1),12,(1,.3,1)) for j in range(14) for x in range(-4,5)]
    cs=mat("cuts","#B4C2D8",.42,metal=.15,coat=.25); G=[(-2.6,-1.9),(-2.6,-.35),(-2.36,-.08),(-2.1,0),(-GT,0),(-GB,-GD),(GB,-GD),(GT,0),(2.1,0),(2.36,-.08),(2.6,-.35),(2.6,-1.9)]; T_=[(.95,-1.8)]
    for i in range(11): z=-2.05-.56*i; T_+=[(.95,z),(1.30,z-.16),(1.30,z-.22),(.95,z-.38)]
    T_+=[(.95,-8.6)]; sc=[slab("h2",G,2.2,cs,.03),slab("s2",T_+[(-x,z) for x,z in T_[::-1]],1.9,cs,.02)]; sc[0].location.y=1.1; sc[1].location.y=.97; R_=[(-2.34,.24),(-2.34,0),(-GT,0),(-GB,-GD),(GB,-GD),(GT,0),(2.34,0),(2.34,.24),(.92,.24),(.30,-GD+.30),(-.30,-GD+.30),(-.92,.24)]; rb=slab("rubs",R_,2.3,rm,.02); rb.location.y=1.08; blk=group("blk",sc); gl=mat("gly","#FFD23C",.4,emit=3.2); rl=[mesh("rl",*tube([(d*(GB+.03),-.03,-GD+.04),(d*(GT-.01),-.03,-.02)],.075,10),gl) for d in(-1,1)]
    for k_,x0,x1 in((0,-12,0),(1,0,12)): mesh("wd",[(X2+x0,.10,-12),(X2+x1,.10,-12),(X2+x1,.10,-1.9),(X2+x0,.10,-1.9)],[(0,1,2,3)],w,[(x0/7.5,-12/9.6),(x1/7.5,-12/9.6),(x1/7.5,-1.9/9.6),(x0/7.5,-1.9/9.6)])
    mesh("wt",[(X2-12,.10,-1.9),(X2+12,.10,-1.9),(X2+12,7,-1.9),(X2-12,7,-1.9)],[(0,1,2,3)],w,[(0,0),(3.2,0),(3.2,.9),(0,.9)]); bl=driver(slab("bld",[(-.27,0),(.27,0),(.74,1.42),(.74,1.75),(-.74,1.75),(-.74,1.42)],1.1,mat("tipm"),.03),st,1.42); fb=Face(1.05); fr2=Friend("mint",X2+3.60,1.2,-1.28,.60,hat=None)
    chips=[box("chip",(0,0,-60),(.13,.05,.09),mat("chm","#E8EEF8",.3,metal=.5,emit=.15),.01) for _ in range(9)]
TRY=[(-.36,.50,1.)]
def tries():
    """start, length and strength of every slip"""
    L=[(-.34,.46,1.),(.58,.52,1.),(slp+.02,.50,1.),(slp+.98,.46,1.)]; L=[x for i,x in enumerate(L) if i==0 or x[0]>L[i-1][0]+L[i-1][1]+.36]; x=opa+.04
    while x<opb-.05: L.append((x,.20,1.35)); x+=.46
    return L+[(cd+.55,.52,1.),(cd+1.5,.40,1.)]
def slip(t):
    """(angle, up, tilt) of the screwdriver that slips"""
    for T,D,k in tries():
        if T<=t<T+D: u=(t-T)/D; return 40*u**1.3,.50*k**.5*u*u,-3*u
        if T+D<=t<T+D+.34: v=(t-T-D)/.34; return 40+50*v,.50*k**.5*(1-v)+1.15*k*v*(1-v),-3*(1-v)+9*math.sin(math.pi*v)
    return 0.,0.,0.
def hmp(t,a,d): u=(t-a)/d; return math.sin(math.pi*u) if 0<u<1 else 0.
def pose(t):
    pl=1 if t<C2 or t>=C3 else 2; end=t>=C3; on=pl==1; bk=[2.2,5.0,8.1,10.9,13.4,16.2,18.9,21.7]; cl=1. if any(abs(t-x)<.07 for x in bk) else 0.
    IN=HT-.72      # lowest point of the tip when it is in the cross
    ph,dz,ti=(0.,0.,0.); sp=0.; su=0.; rubber=False
    if t<a_-.05: ph,dz,ti=slip(t)
    elif t<C2:
        dz=1.05*sm(t,a_-.05,.24)*(1-sm(t,a_+.52,.24)); w=max(0.,t-a_-.86); tu=.95*w*min(1,w/.5)**.5; ph=sp=360*tu; su=.44*tu*1.35; rubber=t>a_+.42; dz+=su+.07*(t>a_+.6)
    elif end: w=max(0.,t-trn+.05); tu=.30*w; ph=sp=360*tu; su=.44*tu*1.35; dz=su-.06*hmp(t,psh+.38,.3)
    drv.location=(0,0,IN+dz); drv.rotation_euler=(0,rad(ti),rad(ph)); [show(o,on) for o in drv.children]; scr.location=(0,0,su); scr.rotation_euler=(0,0,rad(sp)); [show(o,on) for o in scr.children]
    good=a_+.5<t<C2 or t>trn; fz=IN+dz+4.18; lx=math.sin(rad(ti))*4.2; bad=max((1-abs(t-T-D-.1)/.45 for T,D,k in tries()),default=0) if t<a_ else 0
    face.pose((lx,-1.17+.82,fz),1.0,(0,-.9) if not good else (0,.15),.9 if good or end else -.25-.75*max(0,bad),cl,on,-.34,oh=t<a_ and bad>.35)
    show(band,on and rubber)
    if on and rubber: move(band,strip(IN+dz-su)+np.array([0,0,0])); band.location=(0,0,su); band.rotation_euler=(0,0,rad(sp)+.35)
    pt=[T+D for T,D,k in tries() if T+D<=t]
    for i,o in enumerate(chips):
        u=t-pt[-1] if pt and t<a_ else 9.; q=i*2.4+len(pt); v=1.2+.35*(i%4); ok=on and u<.55; show(o,ok)
        if ok: o.location=(math.cos(q)*(.75+v*u),-.3+math.sin(q)*(.55+v*u)*.8,HT+.10+(3.1+.5*(i%3))*u-8.2*u*u); o.rotation_euler=(9*u+i,7*u,5*u)
    # the loop of rubber: hops in, then over the screw
    q=out(t,opb-.10,.50); u=max(0.,min(1.,(t-a_+.02)/.44)); ok=on and opb-.10<t<a_+.43; show(lp,ok)
    if ok: wob=.16*math.exp(-3.2*max(0,t-opb-.34))*math.sin(17*(t-opb-.34))*(t>opb+.34); P0=np.array([5.2-3.25*q,-2.15,.62+1.3*4*q*(1-q)*.8+hop(t,cd+.3,.4,.35)]); P1=np.array([0,0,HT+.12]); p=P0*(1-u)+P1*u+np.array([0,0,1.1*4*u*(1-u)*.55]); lp.location=tuple(p); lp.scale=((1+wob)*(1+1.1*u),1+.6*u,(1-wob)*(1-.90*u)); lp.rotation_euler=(0,0,.35*u-.25*(1-u))
    jump=sm(t,psh-.10,.02) if end else 0
    for i,f in enumerate(fr):
        h=hop(t,a_+.55+.12*i,.38,.45)+hop(t,a_+1.0+.12*i,.38,.35); p=None; top=IN+dz+5.76+.80
        if end and i==0 and t>psh-.12: v=max(0.,min(1.,(t-psh+.12)/.50)); p=np.array([-2.64*(1-v),.35*(1-v)-.0*v,.84*(1-v)+top*v+1.5*4*v*(1-v)*.5]); p=p if v<1 else np.array([0,0,top+.0])
        sad=t<a_ and bad>.2; f.pose(t,None if p is None else tuple(p),f.see((0,-.5,1.6)) if p is None else (0,-.6),1. if not sad else -.3,h if p is None else 0.,[x+.35*i for x in bk],turn=(.25,-.25)[i] if p is None else 0.,on=on)
    anchor("hd",(0,0,fz)); anchor("scw",(0,-RH,HT+su)); anchor("crs",(0,0,HT+su)); anchor("lp",(1.95,-2.2,1.35)); anchor("tp",(0,0,IN+dz+5.76)); anchor("lf",(-1.2,-.3,fz)); anchor("rt",(1.2,-.3,fz))
    # ---- cut open
    on=pl==2; sl=max(0.,min(1.,(t-hrd-.10)/(rub-.46-hrd-.10))); back=sm(t,rub-.38,.30); k=sl**1.5; gr=sm(t,rub-.08,.24); up=.95*sm(t,hld-.05,1.5); sx,sz=GT-GB,GD; x_=.09*k**.3+sx*k*1.06; z_=sz*k*1.06; dx=x_*(1-back); dzb=-GD+.02+(z_*(1-back) if t<rub else 0)+.34*hmp(t,rub-.38,.34)+.29*gr+up; pr=.02*math.sin(24*t)*(hrd<t<rub-.45)
    bl.location=(X2+dx+pr,.52,dzb); [show(o,on) for o in bl.children]; bl.rotation_euler=(0,0,0); fb.pose((X2+dx+pr,.52-1.17+.82,dzb+4.18),1.0,(.9,-.6) if t<rub-.3 else (0,.1),.8 if t>rub or t<hrd else -.6,cl,on,-.16,oh=hrd+.5<t<rub-.35); blk.location=(X2,0,up); [show(o,on) for o in blk.children]; rb.location=(X2,1.08,up); show(rb,on and t>rub-.08); rb.scale=(1,1,max(.05,gr))
    for o in rl: o.location=(X2,0,0); show(o,on and rmp-.10<t<rub-.42)
    fr2.pose(t,(X2+3.60,1.2,-1.28),fr2.see((X2+dx,0,1.6)),1. if t<hrd or t>rub else -.2,hop(t,hld+.25,.36,.45)+hop(t,hld+.75,.36,.35),[x+.2 for x in bk],turn=-.3,on=on); anchor("blh",(X2+dx-1.2,-.3,dzb+4.0)); anchor("bhr",(X2+dx+1.2,-.3,dzb+4.0)); anchor("bls",(X2+dx,-.3,dzb+2.45))
    # ---- camera
    if on: z_=sm(t,C2,2.2); b=.05*math.sin(t*.5); el=rad(8); c=np.array([X2+.05,0,1.28]); w=8.9-.5*z_
    elif not end: z_=sm(t,a_-.1,.5); b=.06*math.sin(t*.6); el=rad(31); c=np.array([0,0,2.58+.29*z_+.34*(1-sm(t,1.25,.9))]); w=7.3+.75*z_
    else: b=.06*math.sin(t*.5); el=rad(29); c=np.array([0,0,3.15]); w=9.3
    camera(tuple(c+28*np.array([math.sin(b)*math.cos(el),-math.cos(b)*math.cos(el),math.sin(el)])),tuple(c),w)
if __name__=="__main__": build(); run(pose)
