"""How a gas pump knows that the tank is full. A cut through the nozzle: the gas flows through the spout, next to it runs a thin tube (the straw) from a small hole at the tip to a chamber with a thin skin in the handle. As long as air comes in, the skin hangs still. When the gas covers the hole the suction pulls up the skin, a pin comes free and a spring closes the valve. Everything is cut open at y=0."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.14
from places import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["soho","know","cd","a_","stra","tiny","whil","suck","butw","nomo","pull","skin","spri","clic","off_","nose","ifit","spla","total"]
soho,know,cd,a_,stra,tiny,whil,suck,butw,nomo,pull,skin_,spri,clic,off_,nose,ifit,spla,total=[Q(k,1e6) for k in E_]
TAU=math.tau; ZF=-3.55; TB,TT=-3.17,-.60; X0,X1=-3.80,.02; HOLE=-.98; T1=clic+.02; T2=spla+.42; C2=nose-.10
def bez(P,n=90): u=np.linspace(0,1,n)[:,None]; P=[np.array(p,float) for p in P]; return (1-u)**3*P[0]+3*u*(1-u)**2*P[1]+3*u*u*(1-u)*P[2]+u**3*P[3]
def smooth(P,n=120):
    """a rounded curve through points"""
    P=np.array(P,float); 
    for _ in range(3): P=np.concatenate([[P[0]],np.stack([.75*P[:-1]+.25*P[1:],.25*P[:-1]+.75*P[1:]],1).reshape(-1,P.shape[1]),[P[-1]]])
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,d[-1],n); return np.stack([np.interp(q,d,P[:,i]) for i in range(P.shape[1])],1)
def frame2(P): T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; return T,np.stack([T[:,1],-T[:,0]],1)      # the normal points up at the handle and to the left at the tip
def shell(name,P,prof,m,deg=40):
    """profile (u along the normal, v into the picture) along a curve in the picture plane"""
    T,N=frame2(P); k=len(prof); V=[(p[0]+n[0]*u,v,p[1]+n[1]*u) for p,n in zip(P,N) for u,v in prof]; F=[(i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k) for i in range(len(P)-1) for j in range(k)]; F+=[tuple(range(k)),tuple(range(len(P)*k-1,(len(P)-1)*k-1,-1))]; o=mesh(name,V,F,m); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return crisp(o,deg)
half=lambda r0,r1,n=12: [(r1*math.cos(a),r1*math.sin(a)) for a in np.linspace(0,math.pi,n)]+[(r0*math.cos(a),r0*math.sin(a)) for a in np.linspace(math.pi,0,n)]
band=lambda w,y0,y1: [(-w/2,y0),(w/2,y0),(w/2,y1),(-w/2,y1)]
SP=bez([(1.42,1.76),(-.35,1.86),(-1.05,1.0),(-1.42,-1.14)]); TS,NS=frame2(SP); OFF=.215; ST=(SP+OFF*NS)[:-5]; STRAW=np.concatenate([np.array([(2.25,3.12),(1.95,3.20),(1.66,2.98),(1.56,2.45),(1.50,2.08)]),ST[::1]])
STR=smooth(STRAW[:5],30); WAY=np.concatenate([ST[::-1],STR[::-1]])      # from the hole at the tip up to the chamber
WL=np.r_[0,np.cumsum(np.linalg.norm(np.diff(WAY,axis=0),axis=1))]
FL_=np.concatenate([np.array([(3.95,1.52),(3.3,1.57),(2.6,1.64),(2.0,1.70)]),SP-.10*NS]); FD=np.r_[0,np.cumsum(np.linalg.norm(np.diff(FL_,axis=0),axis=1))]
def along(P,D,s): return np.array([np.interp(s,D,P[:,0]),np.interp(s,D,P[:,1])])
def level(t):
    if t<C2: 
        if t<butw: return -2.95+1.35*t/max(1e-3,butw)
        u=min(1.,(t-butw)/(nomo+.10-butw)); return -1.60+(HOLE+.05+1.60)*u if t<nomo+.10 else HOLE+.05+.20*min(1,(t-nomo-.10)/(T1-nomo-.10))
    return -2.35+.12*(min(t,T2)-C2)
def flow(t): return 1. if (t<T1 or C2<t<T2) else 0.
def build():
    global fuel,stream,streak,air,mem,pin,plug,spring,lever,fr,drops,surf,bub,SM,hose,glowr
    room(wall=9.,z=ZF,frames=False,col="#9C86F2"); lights(2500,760,size=6); area("in",(-2,-9,-2),(-1,0,-1),6,260,"#FFF1DE"); blu=mat("carb","#2F7BEA",.3,coat=.8); inn=mat("inn","#DCE8FF",.8); gr=mat("grey","#C9D2E0",.35,metal=.3,spec=.6); dk=mat("dark","#3A4258",.6); red=mat("nozr","#F2354A",.35,coat=.6); stl=mat("steel","#E3E9F2",.22,metal=.75,spec=.7); nv=mat("navy","#1B2447",.6); gas=mat("gas","#FFB81F",.25,spec=.5,emit=.16); gasl=mat("gasl","#FFE08A",.4,emit=.45)
    # the car, cut open: roof, side with the opening, floor, and the room inside
    shell("roof",smooth([(-5.2,3.62),(-1.6,3.58),(-.55,3.28),(.10,2.75),(.34,2.42)]),band(.24,0,1.7),blu); shell("side",smooth([(.44,.86),(.48,-.2),(.47,-2.5),(.30,-3.36),(-.5,-3.40),(-5.2,-3.40)],160),band(.20,0,1.7),blu); mesh("iw",[(-5.2,1.68,-3.4),(.42,1.68,-3.4),(.42,1.68,2.4),(-.5,1.68,3.3),(-5.2,1.68,3.6)],[(0,1,2,3,4)],inn,smooth=False); box("flr",(-2.6,.85,-.34),(5.0,1.6,.14),dk,.03); box("seat",(-3.45,1.05,.35),(2.1,1.0,1.1),mat("seat","#FF8FB1",.85,sheen=.4),.25); box("sb",(-3.45,1.45,1.3),(2.1,.45,2.0),mat("seat"),.2)
    # the tank and its neck
    TK=[(-2.06,TT),(-3.92,TT),(-3.92,TB-.10),(.14,TB-.10),(.14,TT),(-.76,TT)]; tkp=np.concatenate([np.linspace(a,b,12)[:-1] for a,b in zip(TK,TK[1:])]+[[TK[-1]]]); shell("tk",tkp,band(.16,0,1.5),gr,30); box("tb",((X0+X1)/2,1.48,(TB+TT)/2),(3.9,.05,TT-TB+.1),mat("tback","#8792AB",.7),0)
    NK=bez([(.46,1.66),(-.50,1.66),(-1.16,.95),(-1.42,-.58)],60); shell("neck",NK,half(.66,.75),gr); nr=ring("nr",.72,.085,blu,40,10); nr.rotation_euler=(0,math.pi/2,0); nr.scale=(1,.02,1); nr.location=(.46,.0,1.66); show(nr,False)
    fuel=box("fuel",((X0+X1)/2,.74,0),(X1-X0,1.40,1.),gas,0); surf=box("surf",((X0+X1)/2,.73,0),(X1-X0,1.42,.05),gasl,0)
    # the nozzle: spout (half a pipe), gas inside, the straw
    shell("sp",SP,half(.35,.43),stl); shell("gs",SP,[(.34*math.cos(a),.34*math.sin(a)) for a in np.linspace(0,math.pi,14)],gas); SM=mat("straw","#39D6F2",.3,coat=.5,emit=.25); shell("st",ST,[(u_,v_-.016) for u_,v_ in half(.062,.115,10)],SM); shell("sta",ST,[(.064*math.cos(a),.064*math.sin(a)-.010) for a in np.linspace(0,math.pi,8)],nv)
    bd=[(1.12,1.26),(1.9,1.08),(3.5,.98),(3.86,1.16),(3.9,1.92),(3.35,2.24),(3.05,2.5),(3.0,2.95),(2.72,3.38),(2.25,3.54),(1.78,3.42),(1.36,3.02),(1.20,2.4)]; b=rslab("body",bd,.9,red,.10); b.location.y=.47
    pt=lambda n,P,y,m: mesh(n,[(x,y,z) for x,z in P],[tuple(range(len(P)))],m,smooth=False)
    ch=[(3.98,1.90),(3.3,1.97),(2.42,2.03),(2.10,1.90),(1.92,1.92),(1.42,2.10),(1.42,1.42),(1.92,1.45),(2.10,1.47),(2.42,1.26),(3.3,1.18),(3.98,1.20)]; pt("ce",[(2.65+(x-2.65)*1.0,z+(.05 if z>1.6 else -.05)) for x,z in ch],-.004,nv); pt("cg",ch,-.012,gas)
    dm=[(2.25+.62*math.cos(a),2.60+.66*math.sin(a)) for a in np.linspace(0,math.pi,40)]; pt("dm",[(2.90,2.42),*dm,(1.60,2.42)],-.008,nv); shell("st2",STR,band(.23,-.016,.02),SM); shell("st3",STR,band(.12,-.022,.02),nv); pt("slt",[(2.18,2.45),(2.32,2.45),(2.32,2.0),(2.18,2.0)],-.010,nv)
    mem=mesh("mem",*tube([(1.63+i*.0775,-.06,2.6) for i in range(17)],.055,10),mat("memb","#FF6FB5",.5,coat=.3,emit=.15)); pin=group("pin",[box("pn",(0,-.07,0),(.085,.085,1.05),stl,.02),ball("pb",(0,-.07,.52),.10,stl,16)])
    plug=group("plug",[lathe("pl",[(0,-.34),(.16,-.30),(.33,.02),(.33,.12),(.13,.14),(.085,.16),(.085,.80),(0,.80)],stl,36)]); plug.children[0].rotation_euler=(0,math.pi/2,0); spring=mesh("spr",*tube([(3+i*.001,-.07,1.6) for i in range(120)],.032,8),mat("sprm","#FFD21F",.3,metal=.4)); box("stp",(3.52,-.06,1.58),(.10,.14,.62),stl,.02)
    lever=group("lev",[mesh("lv",*tube(smooth([(0,0),(.5,-.18),(1.4,-.22),(2.1,-.12),(2.28,.06)],40)[:,[0,0,1]]*np.array([1,0,1])+np.array([0,.30,0]),.115,12),dk)]); lever.location=(1.36,0,1.02); hose=mesh("hose",*tube(np.insert(smooth([(3.85,1.55),(4.5,1.5),(5.2,1.1),(5.6,.2)],40),1,.45,axis=1),.34,18),dk)
    stream=lathe("strm",[(0,0),(.20,0),(.235,1.),(0,1.)],gas,24); streak=[ball("sk",(0,0,0),.055,gasl,10,(2.3,1,1)) for _ in range(34)]; am=mat("airm","#E9FDFF",.3,emit=1.3); air=[ball("air",(0,0,0),.056,am,12) for _ in range(46)]; drops=[ball("dr",(0,0,0),.07,gas,12) for _ in range(30)]; bub=[ball("bb",(0,0,0),.06,gasl,10) for _ in range(12)]; fr=[Friend("yellow",-3.05,.55,1.62,.82,lean=.2),Friend("mint",2.72,-.3,-2.62,.86,lean=-.25)]
def pose(t):
    bl=[1.6,4.2,6.9,9.6,12.7,15.9,19.2,22.3,25.6,28.7]; L=level(t); fl=flow(t); fuel.location.z=(TB+L)/2; fuel.scale=(1,1,L-TB); surf.location.z=L; tip=SP[-1]
    free=L<HOLE and t<T2 and not(T1<t<C2); covered=(nomo+.05<t<C2) or t>T2-.05
    # the stream between the tip and the surface, and its splashes
    d=max(.01,tip[1]-L+.02); show(stream,fl>0 and d>.13); stream.location=(tip[0]-.02,.26,L-.02); stream.scale=(1+.05*math.sin(t*31),1+.05*math.sin(t*31),d+.10)
    for i,o in enumerate(drops):
        if t<T2-.62 or t>T2+1.2: per=.52; u=((t+i*.0173*3)/per)%1; k=math.floor((t+i*.0173*3)/per)+i*7; on=fl>0 and d>.25; a=math.sin(k*12.9)*1.; show(o,on); o.location=(tip[0]-.02+a*.62*u,-.02-.05*(i%3),L+.05+1.5*(.55+.45*math.sin(k*4.1)**2)*u*(1-u)); o.scale=(.62,)*3
        else:       # a big splash that reaches the hole
            r1,r2,r3,r4=((math.sin(i*k)*43758.5)%1 for k in(12.9898,78.233,37.719,4.137)); u=(t-(T2-.62)-.16*r1)/(.95+.25*r2); show(o,0<u<1 and L<-1); h=(HOLE-L+.10)*(.55+.65*r3) if i%3 else (HOLE-L+.34); x=tip[0]+(-.75*r4-.12 if i%4 else .55*r4+.1)*min(1.,u*1.8); o.location=(x,-.06-.10*r2,L+4*h*max(0,u)*(1-u)); o.scale=(.55+1.25*r2*r2+.45*(i%3==0),)*3
    # gas moving through handle and spout
    for i,o in enumerate(streak): s=((i/len(streak))*FD[-1]+(2.6*(min(t,T1) if t<C2 else t-C2+.4 if t<T2 else T2-C2+.4)))%FD[-1]; p=along(FL_,FD,s); q=along(FL_,FD,min(FD[-1],s+.05)); o.location=(p[0]+.0,-.03,p[1]+.13*math.sin(i*2.4)*(1 if s>1.9 else 1.4)); o.rotation_euler=(0,-math.atan2(q[1]-p[1],q[0]-p[0]),0); show(o,True)
    # air through the straw: from the left into the hole, up into the handle
    hx,hz=ST[-1]; AP=1.5; LT=AP+WL[-1]; on_=a_+.05<t or t<0
    for i,o in enumerate(air):
        tt=min(t,nomo+.05) if t<C2 else min(t,T2)-C2; s=((i/len(air))*LT+2.0*tt)%LT; u=s/AP
        if s<AP: ang=2.5+.9*math.sin(i*2.1); r=(1-u)**1.1*1.45; p=(hx+r*math.cos(ang)*1.0-.0,hz-.02+r*math.sin(ang)*.62); sc=min(1,u*3)
        else: p=along(WAY,WL,s-AP); sc=1.
        vis=on_ and not(covered and (s<AP)) and not(covered and p[1]<2.3); show(o,vis); o.location=(p[0],-.05 if s>=AP else -.10,p[1]); o.scale=(sc*(1 if s>=AP else .9),)*3
    gl=.25+.85*sm(t,a_,.25)*(1-sm(t,tiny,.5))+.35*(t>tiny); SM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=min(1.1,gl)
    # skin, pin, valve, spring, lever
    b=sm(t,pull+.10,max(.15,clic-pull-.15))*(1-sm(t,C2-.05,.05)) if t<C2 else sm(t,T2+.02,.12); shut=(sm(t,T1-.02,.08) if t<C2 else sm(t,T2+.14,.08)); wob=.02*math.sin(t*22)*(1-b)*fl; bb=b*.44+wob
    move(mem,tube([(1.63+i*.0775,-.06,2.585+bb*(1-((i-8)/8)**2)) for i in range(17)],.055,10)[0]); pin.location=(2.25,0,2.10+bb); px=2.72-.34*shut; plug.location=(px,-.07,1.655); z=np.linspace(0,1,120); xa,xb=px+.16,3.47; move(spring,tube(np.stack([xa+(xb-xa)*z,-.07+.19*np.cos(z*TAU*6),1.645-.03*z+.19*np.sin(z*TAU*6)],1),.032,8)[0]); lever.rotation_euler=(0,.02+.20*shut+.05*math.sin(40*max(0,t-T1))*math.exp(-9*max(0,t-T1))*(T1<t<C2),0)
    # a few bubbles in the tank
    for i,o in enumerate(bub): u=((t*.9+i*.37)%1.); show(o,fl>0 and L>TB+.3); o.location=(tip[0]+.55*math.sin(i*2.6)*(1-.3*u),.02,max(TB+.1,L-.9*(1-u))); o.scale=(.4+.6*u,)*3
    J=sum(hop(t,T_,.36,.45) for T_ in(a_+.1,clic+.12,clic+.55,spla+.75)); wonder=sm(t,soho,.3)*(1-sm(t,a_,.2)); wq=max(sm(t,tiny-.35,.5)*(1-sm(t,pull-.25,.5)),sm(t,ifit-.3,.5)); fr[0].pose(t,(fr[0].p[0]-2.1*wq,fr[0].p[1],fr[0].p[2]),(.55,-.75),1.-1.0*wonder,J,bl); fr[1].pose(t,fr[1].p,(-.55,.45),1.-1.0*wonder,J,[b_+.35 for b_ in bl])
    # camera: everything, the tip, the handle, everything again with the tip
    w1=sm(t,tiny-.35,.8)*(1-sm(t,pull-.35,.7)); w2=sm(t,pull-.35,.7)*(1-sm(t,C2-.25,.6)); w3=sm(t,ifit-.3,.8); w=8.25-.25*sm(t,0,1.2)-4.05*w1-3.95*w2-2.9*w3; A=np.array([-.10,0,.12]); A=A+w1*(np.array([-1.55,0,-.72])-A); A=A+w2*(np.array([2.35,0,2.02])-A); A=A+w3*(np.array([-1.35,0,-1.05])-A); el=math.radians(7); az=math.radians(3.0*math.sin(t*.42)); camera(tuple(A+27*np.array([-math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])),tuple(A),w)
    anchor("hole",(hx,0,hz)); anchor("tank",(-2.9,0,-2.0)); q=ST[len(ST)//3]; anchor("str",(q[0],0,q[1])); anchor("mem",(2.25,0,2.60+bb)); anchor("spr",(3.15,0,1.62)); anchor("lvl",(-3.0,0,L)); anchor("plug",(px,0,1.64)); anchor("lev",(2.6,0,.85)); anchor("splash",(tip[0]-.5,0,L+.6)); anchor("qm",(-1.95,0,-1.95))
if __name__=="__main__": build(); run(pose)
