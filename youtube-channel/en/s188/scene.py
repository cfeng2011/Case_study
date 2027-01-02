"""A magnet falls through a plastic pipe and through a copper pipe: in copper, it sinks slowly, because the currents it makes in the copper push back. Many drop towers brake like this, without electric power."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
XP=1.55; ZB_,ZT=2.0,6.05; RO,RI=.66,.53; RM,HM=.40,.74; GO=Q("go",8.7); ISN=Q("isnt",4.); EX=Q("harder",19.)+.62; W0=Q("falling",12.5); CUR=Q("currents",13.5); PUS=Q("push",16.5); TW=Q("towers",20.5)-.38; EV=Q("even",23.)-.05; PO=Q("power",24.)
def shell(name,r0,r1,z0,z1,a0,a1,m,n=72):
    """a pipe with thick walls, or a part of it between two angles"""
    full=a1-a0>math.tau-1e-6; k=n if full else n+1; a=a0+(a1-a0)*np.arange(k)/n; c,s=np.cos(a),np.sin(a); V=np.concatenate([np.stack([r*c,r*s,0*a+z],1) for r,z in((r1,z0),(r1,z1),(r0,z1),(r0,z0))]); F=[]
    for i in range(n if full else n):
        j=(i+1)%k
        for q in range(4): p=(q+1)%4; F.append((q*k+i,q*k+j,p*k+j,p*k+i))
    if not full: F+=[(0,k,2*k,3*k),(k-1,4*k-1,3*k-1,2*k-1)]
    return crisp(mesh(name,V,F,m),40)
def magnet(name): b=lathe(name+"a",[(0,-HM/2),(RM-.05,-HM/2),(RM,-HM/2+.05),(RM,0),(0,0)],mat("mblue","#2F7BFF",.28,coat=.6),44); r=lathe(name+"b",[(0,0),(RM,0),(RM,HM/2-.05),(RM-.05,HM/2),(0,HM/2)],mat("mred","#F2303F",.28,coat=.6),44); w=lathe(name+"c",[(RM*.9,-.035),(RM+.006,-.035),(RM+.006,.035),(RM*.9,.035)],mat("white"),44); return group(name,[b,r,w])
NB=14
def build():
    global mg,rig,cop,fr,glow,beads,key,fill,twr,gon,fins,bulbs,tf,tr_,bg
    room(wall=9.6,bg="#9C8FE0",wtex="wall",frames=False); box("walld",(0,9.3,14),(90,.1,60),mat("walld","#8F7FD6",.95,"wall",spec=.05),0,uvs=.14); box("skirt",(0,9.15,-2.85),(80,.3,1.1),mat("white"),.05); key,fill=lights(2900,900,size=5); board(13.,8.6)
    wd=mat("walr",rough=.45,tex="walnut",rep=(.35,1.),coat=.3); br=mat("brass","#D9A441",.3,metal=.9); rig=[box("post",(d*3.05,1.35,3.4),(.34,.34,6.8),wd,.05) for d in(-1,1)]+[box("rail",(0,1.35,z),(6.4,.28,.42),wd,.05) for z in(2.85,5.35)]+[box("arm",(d*XP,.95,z),(.20,.7,.20),br,.03) for d in(-1,1) for z in(2.85,5.35)]
    for d in(-1,1):
        for z in(2.85,5.35): r=ring("clamp",RO+.05,.06,br,48); r.location=(d*XP,0,z); rig.append(r)
    pl=shell("plast",RI,RO,ZB_,ZT,0,math.tau,mat("plast","#BFE6FF",.08,spec=.6,coat=1.,alpha=.26)); pl.location.x=-XP; e=[ring("prim",(RI+RO)/2,.075,mat("prim","#8FD0FF",.2,coat=1.,alpha=.75),60) for _ in range(2)]; [setattr(q,"location",(-XP,0,z)) for q,z in zip(e,(ZB_,ZT))]; rig+=[pl,*e]
    cm=mat("copper","#F58B4A",.30,metal=.55,spec=.8,coat=.35,emit=.05); cop=shell("cop",RI,RO,ZB_,ZT,math.radians(-90+47),math.radians(270-47),cm); cop.location.x=XP; rig.append(cop)
    mg=[magnet("ma"),magnet("mb")]; gl=mat("cur","#FFE45C",emit=5.); glow=[ring("cr%d"%i,RO+.045,.035,gl,64) for i in range(2)]; beads=[[ball("bd",(0,0,-90),.085,mat("curb","#FFFBE0",emit=9.),14) for _ in range(NB)] for _ in range(2)]
    # the drop tower: column, gondola with friends, copper fins at the foot
    c0=mat("tw0","#F4EEE2",.4,coat=.4); c1=mat("tw1","#F2404F",.35,coat=.5); twr=[lathe("col%d"%i,[(0,i*1.6-3.4),(.62,i*1.6-3.4),(.62,i*1.6-1.8),(0,i*1.6-1.8)],(c0,c1)[i%2],40) for i in range(13)]; fins=[box("fin",(.80*math.cos(a),.80*math.sin(a),1.55),(.36,.07,4.0),cm,.01) for a in [math.radians(x) for x in(-150,-110,-70,-30,20,90,160)]]
    for a,f in zip([math.radians(x) for x in(-150,-110,-70,-30,20,90,160)],fins): f.rotation_euler=(0,0,a)
    bulbs=[ball("bulb",(.70*math.cos(a),.70*math.sin(a),z),.10,mat("bulb","#FFE9A0",emit=7.),14) for z in np.arange(4.2,15,1.) for a in(math.radians(-125),math.radians(-55))]
    gm=mat("gon","#2F9BFF",.35,coat=.6); g=[shell("gr",1.0,2.25,-.16,.10,0,math.tau,gm),shell("gb",1.0,1.18,-.1,1.9,0,math.tau,gm)]; yb=mat("bar","#FFC21F",.3,coat=.5); SA=[math.radians(x) for x in(-90-52,-90,-90+52)]
    for a in SA: V,F=tube([(1.2*math.cos(a+d),1.2*math.sin(a+d),1.5) if k==0 else (2.62*math.cos(a+d*.62),2.62*math.sin(a+d*.62),.9) for d in(-.33,.33) for k in((0,1) if d<0 else (1,0))],.075,10); g.append(mesh("bar",V,F,yb))
    for a in(-120,-60,0,60,120,180): a=math.radians(a); g.append(box("gm",(1.0*math.cos(a),1.0*math.sin(a),-.42),(.26,.26,.5),mat("mred"),.03))
    gon=group("gon",g); gon["sa"]=0
    tf=[Friend(n,0,0,0,.66,hat="") for n in("mint","yellow","pink")]
    fr=[Friend("yellow",-XP-.15,2.2,.8,.8,lean=-.1),Friend("mint",XP+.15,2.2,.8,.8,lean=.1)]; bg=bpy.context.scene.world.node_tree.nodes.get("Background")
E0=None
def pose(t):
    global E0
    if E0 is None: E0=(key.data.energy,fill.data.energy,bg.inputs[1].default_value if bg else 1.)
    t2=t>=TW; [show(o,not t2) for o in rig]; [show(o,t2) for o in twr+fins+[c for c in gon.children]]
    # magnets
    hov=ZT+.95; en=sm(t,-.55,.85); vt=None
    for k,(g,d) in enumerate(zip(mg,(-1,1))):
        x,y,z=d*XP,0.,hov+.06*math.sin(2.4*t+k*1.3); rx=0.; rz=.5*t
        if t<.30: x=d*(XP+5.5*(1-en)); z+=1.6*math.sin(math.pi*en)*.5; rx=d*2*math.pi*(1-en)
        if k==1:      # it doesn't stick to the copper
            a=sm(t,ISN-.72,.55)*(1-sm(t,ISN+.62,.55)); kn=.16*abs(math.sin(9*(t-ISN)))*(ISN<t<ISN+.35); x+=a*(RO+HM/2+.05+kn); z-=a*2.3; y-=.25*math.sin(math.pi*a); rx=a*math.pi/2
        u=t-GO-.04
        if u>0:
            g_=34.; z0=hov
            if k==0:
                z=z0-g_*u*u/2; zf=HM/2; uf=math.sqrt(2*(z0-zf)/g_)
                if u>uf: w=u-uf; z=zf+(1.1*4*(w/.34)*(1-w/.34) if w<.34 else .25*4*((w-.34)/.17)*(1-(w-.34)/.17) if w<.51 else 0.); rx=0
            else:
                ut=math.sqrt(2*(z0-ZT-.1)/g_); v=(ZT+.1-ZB_+.25)/(EX-GO-.04-ut)
                z=z0-g_*u*u/2 if u<ut else ZT+.1-v*(u-ut)
                if t>EX: w=t-EX; zs=ZB_-.25; uf=math.sqrt(2*(zs-HM/2)/g_); z=zs-g_*w*w/2 if w<uf else HM/2+(.6*4*((w-uf)/.28)*(1-(w-uf)/.28) if w<uf+.28 else 0.)
                vt=z
        g.location=(x,y,z); g.rotation_euler=(0,rx,rz if u<0 else rz*.3); [show(o,not t2) for o in g.children]
    # the currents: one ring in front of the magnet, one behind it, in opposite directions
    on=vt is not None and CUR-.15<t<EX+.05 and not t2; br=on and sm(t,CUR-.15,.3)*(1-sm(t,EX-.2,.25))
    fl=gz(t); bt=t2 and brake(t)>.04
    for i,(r,bs) in enumerate(zip(glow,beads)):
        if on: z=vt+(.62,-.62)[i]; c=(XP,0); R=RO+.05; k=br*(1+.25*math.sin(9*t+i)); vis=ZB_<z<ZT
        elif bt: z=fl-.42+(.38,-.38)[i]; c=(0,0); R=1.02; k=min(1,brake(t)); vis=True
        else: vis=False; z,c,R,k=-90,(0,0),1.,0.
        show(r,vis); r.location=(*c,z); s_=R/(RO+.045); r.scale=(s_,s_,max(.05,k))
        for j,b in enumerate(bs): a=j/NB*math.tau+(1,-1)[i]*3.2*t; b.location=(c[0]+R*math.cos(a),c[1]+R*math.sin(a),z); b.scale=(max(k,.05),)*3; show(b,vis)
    # friends below the pipes
    bl=(1.3,3.9,6.6,9.9,12.6,15.1,17.9,20.6)
    for i,f in enumerate(fr):
        z=mg[i].location.z; hit=GO+.72 if i==0 else EX+.36; wait=i==1 and GO+1.6<t<EX; f.pose(t,(f.p[0],f.p[1]),f.see((mg[i].location.x,0,z)) if t<GO or i==1 or t<GO+1.3 else f.see((XP,0,mg[1].location.z)),.1 if GO<t<hit-.3 or wait else 1.,hop(t,hit,.40,.55)+hop(t,hit+.45,.36,.35)+hop(t,.55+.1*i,.36,.3),[b+.45*i for b in bl],turn=(.10,-.10)[i],on=not t2)
    # drop tower
    gon.location=(0,0,fl); SA=[math.radians(x) for x in(-90-52,-90,-90+52)]; gv=gz(t+.03)-gz(t-.03)
    for i,f in enumerate(tf): a=SA[i]; f.pose(t,(1.86*math.cos(a),1.86*math.sin(a),fl+.78),(0,.75 if gv<-.12 else -.2),-.9 if gv<-.12 else 1.,0,[b+.3*i for b in(20.9,22.4,24.6)],turn=(a+math.pi/2)*.8,on=t2)
    dk=sm(t,EV,.16) if t2 else 0.; key.data.energy=E0[0]*(1-.82*dk); fill.data.energy=E0[1]*(1-.72*dk)
    if bg: bg.inputs[1].default_value=E0[2]*(1-.72*dk)
    [show(o,t2 and dk<.5) for o in bulbs]
    z1=sm(t,W0-.15,.8)*(1-sm(t,EX-.75,.6)); zm=vt if vt is not None else 5.
    if t2: camera((1.1*math.sin(.35*(t-TW)-.3),-17.,7.2),(0,0,3.35),7.9)
    else: camera((.5*math.sin(t*.25),-17.,lerp(5.2,5.6,z1)),(lerp(0,XP*.80,z1),0,lerp(3.5,zm*.60+3.5*.40-.10,z1)),lerp(7.35,4.5,z1))
    anchor("p0",(-XP,-RO,ZB_+.9)); anchor("p1",(XP,-RO,ZB_+.9)); anchor("m",tuple(mg[1].location)); anchor("m0",tuple(mg[0].location)); anchor("top0",(-XP,0,ZT)); anchor("top1",(XP,0,ZT)); anchor("side",(XP-RO,0,zm)); anchor("g",(0,-2.2,fl)); anchor("fin",(.9,-.5,2.6))
# the gondola: falls twice, the second time in the dark
F1=TW+.20; F2=EV-.02; HI,LO=10.2,.95; A_=30.; ZK=3.9      # ZK: where the brake begins
def fall(u):
    tk=math.sqrt(2*(HI-ZK)/A_); v=A_*tk
    if u<0: return HI
    if u<tk: return HI-A_*u*u/2
    q=(ZK-LO)/v; return LO+(ZK-LO)*math.exp(-(u-tk)/q)
def gz(t): return fall(t-F1) if t<F2-.62 else lerp(fall(F2-.62-F1),HI,sm(t,F2-.62,.50)) if t<F2 else fall(t-F2)
def brake(t):
    v=(gz(t-.02)-gz(t+.02))/.04; z=gz(t); return max(0.,min(1.2,v/6.)) if z<ZK+.1 and v>0 else 0.
if __name__=="__main__": build(); run(pose)
