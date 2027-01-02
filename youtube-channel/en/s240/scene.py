"""A truck with its last wheels in the air (lift axle): it is empty. Loaded, the wheels come down and share the weight; empty, they would only wear out, so an airbag lifts them. Seen from behind and from the side, the world rolls past."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.16
from places import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["why_","A_","B__","C_","a_","thos","fill","down","more","less","save","tire","but_","rub_","airb","now_","whup","hard","total"]
why_,pA,pB,pC,a_,thos,fill,down,more,less,save,tire,but_,rub_,airb,now_,whup,hard,total=[Q(k,1e6) for k in E_]
TAU=math.tau; RW=.58; FL=1.74; TOP=4.50; WY=1.28; XF,XD,XT=2.62,-1.02,-2.82; UP=.47; BX0,BX1=-3.62,1.42; PER=30.
def speed(t):
    if t<fill-.95: return 8.
    if t<fill-.10: return 8.*(1-sm(t,fill-.95,.85))
    if t<save-.15: return 0.
    return 8.*sm(t,save-.15,1.0)
DT=1/240; TG=np.arange(0,60,DT); SG=np.r_[0,np.cumsum([speed(t)*DT for t in TG])][:-1]; way=lambda t: float(np.interp(t,TG,SG))
def lift(t): return UP*(1-sm(t,down+.30,.40)+sm(t,airb+.45,.75)) if t<1e5 else UP
def wheel(name,w=.40):
    tr=mat("tyre","#23262F",.85); rm=mat("rim","#E8ECF3",.25,metal=.5,spec=.6); hl=mat("rhole","#3A4150",.7); bo=mat("bolt","#FFC21F",.3,metal=.3); o=[lathe("ty",[(.34,-w/2),(.50,-w/2),(.565,-w/2+.05),(RW,-w/2+.11),(RW,w/2-.11),(.565,w/2-.05),(.50,w/2),(.34,w/2)],tr,56),lathe("rm",[(0,w/2-.03),(.13,w/2-.03),(.15,w/2-.10),(.30,w/2-.10),(.345,w/2+.005),(.37,w/2+.005),(.37,-w/2),(0,-w/2)],rm,48),lathe("hb",[(0,w/2+.05),(.09,w/2+.05),(.11,w/2+.02),(.11,w/2-.10),(0,w/2-.10)],bo,28)]
    for i in range(6): a=i*TAU/6; c=lathe("ho",[(0,0),(.052,0),(.052,.004),(0,.004)],hl,18); c.location=(.225*math.cos(a),.225*math.sin(a),w/2-.098); o.append(c)
    g=group(name,o); return g      # axis z, outer side +z
def build():
    global roll,wh,tg,walls,wm,crates,fr,bag,arm,glow,gm,crumbs,body_,shift,tagL,plate_
    garden(lambda x,y:0.,size=60.,n=90,trees=False); rg=np.random.default_rng(5); asp=mat("asp","#4A5060",.95); wl=mat("wline","#FFFFFF",.7); leaf=[mat("lf%d"%i,c,.85) for i,c in enumerate(("#3F9B4F","#55AE55","#2F8750"))]; trunk=mat("trunk","#7A5236",.85)
    box("road",(0,.1,.0),(130,6.4,.06),asp,.01); [box("edge",(0,y,.035),(130,.11,.012),wl,0) for y in(-2.75,3.0)]; shift=[]
    for i in range(26): shift.append((box("dash",(0,-4.2+6.55,.036),(1.2,.13,.012),wl,0),2.4*i-31,2.35,62.4))
    for i in range(21):
        x=-31+2.97*i; shift.append((group("post",[box("po",(0,0,.45),(.14,.11,.95),wl,.02),box("pr",(0,-.06,.70),(.15,.05,.18),mat("prd","#F2404F",.5),0)]),x,3.9,62.4)); y=rg.uniform(7.5,17); s=rg.uniform(1.3,2.1)
        P_=[lathe("tr",[(0,0),(.20,0),(.15,1.5),(0,1.5)],trunk,10)]+[ball("lv",(dx,dy,dz),r,leaf[(i+j)%3],20) for j,(dx,dy,dz,r) in enumerate(((0,0,2.2,1.05),(.6,.1,1.8,.75),(-.6,-.1,1.85,.78)))]; g=group("tree",P_); g.scale=(s,s,s); shift.append((g,x+rg.uniform(-.9,.9),y,62.4))
        if i%2: q=group("bush",[ball("bs",(dx,0,.25),r,leaf[(i+1)%3],16) for dx,r in((0,.5),(.45,.36),(-.42,.33))]); shift.append((q,x+1.3,-4.6-rg.uniform(0,1.6),62.4))
    # the truck: frame, cab, box
    dk=mat("frm","#2C3242",.6); cb=mat("cab","#FF8A1F",.25,coat=.9); cr=mat("crm","#FFF3DA",.45,coat=.2); gl=mat("carw","#BFE9FF",.08,spec=.9,coat=.8,emit=.10); ch=mat("bkm","#DCE2EC",.22,metal=.85); st=mat("strp","#FF8A1F",.45,coat=.2); O=[]
    O+=[box("fr",(-.1,y,1.30),(7.2,.20,.24),dk,.03) for y in(-.48,.48)]+[box("fx",(x,0,1.28),(.16,1.1,.16),dk,.02) for x in(-3.4,-1.9,.4,2.0)]+[box("fl",((BX0+BX1)/2,0,FL-.07),(BX1-BX0,2*WY,.14),dk,.02)]
    O+=[rslab("cb",[(1.72,.86),(3.86,.86),(3.92,1.9),(3.62,3.42),(1.72,3.42)],2*WY,cb,.14),slab("wn",[(2.35,2.12),(2.35,3.12),(3.28,3.12),(3.46,2.12)],.04,gl,.01),box("bp",(3.90,0,.84),(.18,2.5,.34),ch,.06),box("hd",(2.20,-WY-.03,1.95),(.26,.06,.07),ch,.02),box("st",(2.62,-WY+.02,1.28),(1.30,.10,.10),ch,.03)]; O[-4].location.y=-WY-.01
    O+=[box("mw",(x,-WY+.20,RW+.66),(1.36,.44,.06),dk,.03) for x in(XF,)]+[box("tl",(BX0-.03,y,1.30),(.08,.34,.16),mat("tlm","#FF3B30",.3,emit=.9),.03) for y in(-.95,.95)]
    O+=[box("bb",((BX0+BX1)/2,WY-.04,(FL+TOP)/2),(BX1-BX0,.08,TOP-FL),cr,0),box("bf",(BX1-.04,0,(FL+TOP)/2),(.08,2*WY,TOP-FL),cr,0)]; wm=[mat("wlA","#FFF3DA",.45,coat=.2),mat("wlB","#FF8A1F",.45,coat=.2)]; L_=BX1-BX0; xm=(BX0+BX1)/2
    walls=[box("wn",(xm,-WY+.03,(FL+TOP)/2),(L_,.06,TOP-FL),wm[0],0),box("wr",(BX0+.03,0,(FL+TOP)/2),(.06,2*WY-.12,TOP-FL),wm[0],0),box("wt",(xm,0,TOP-.03),(L_,2*WY-.12,.06),wm[0],0),box("ws",(xm,-WY-.012,FL+.30),(L_-.1,.02,.30),wm[1],0),box("dl",(BX0-.012,0,(FL+TOP)/2),(.02,.05,TOP-FL-.2),mat("dlin","#C9BFA6",.6),0)]
    for a,b in(((BX0,-WY,FL),(BX0,-WY,TOP)),((BX0,WY,FL),(BX0,WY,TOP)),((BX1,-WY,FL),(BX1,-WY,TOP)),((BX0,-WY,TOP),(BX1,-WY,TOP)),((BX0,WY,TOP),(BX1,WY,TOP)),((BX0,-WY,TOP),(BX0,WY,TOP)),((BX0,-WY,FL),(BX1,-WY,FL)),((BX0,-WY,FL),(BX0,WY,FL))): O.append(mesh("eg",*tube([a,b],.055,8),st))
    body_=group("truck",O+walls); wh=[]
    for x in(XF,XD,XT):
        for s in(-1,1): w=wheel("wh"); wh.append((w,x,s))
    # the arm of the last axle and its airbag
    arm=group("arm",[box("am",(-.62,0,0),(1.40,.14,.14),mat("armm","#8C97A8",.3,metal=.6),.03)]); rb=mat("bagm","#FF3B4E",.45,coat=.4); bag=lathe("bag",[(0,0),(.21,0),(.285,.10),(.23,.20),(.285,.30),(.23,.40),(.285,.50),(.21,.60),(0,.60)],rb,40); plate_=group("plt",[box("pp",(0,0,0),(.62,.62,.06),dk,.02),box("ps",(.24,.0,.38),(.07,.07,.76),dk,.01)])
    cols=["#F2404F","#2F7BEA","#FFC21F","#2FBF6B","#FF7AB8","#8C5BE8","#22B8C6"]; tp=mat("tape","#F8E3B8",.6); crates=[]
    for z in(0,1):
        for i,x in enumerate((-2.98,-1.74,-.50,.74)):
            for y in(-.60,.60): k=len(crates); m=mat("crt%d"%(k%7),cols[(k*3)%7],.6); g=group("crate",[box("cr",(0,0,0),(1.16,1.10,1.18),m,.05),box("tp",(0,0,0),(.22,1.115,1.195),tp,.05)]); crates.append((g,(x,y,FL+.60+1.20*z),z*.42+.05*i+.02*(y>0)))
    fr=[Friend("pink",0,0,0,.66),Friend("green",0,0,0,.55)]; gm=[]; glow=[]
    for i in range(3): m=mat("glw%d"%i,"#FF2F2F",.6,emit=1.); gm.append(m); g=lathe("gl",[(0,0),(.5,0),(.5,.01),(0,.01)],m,40); glow.append(g)
    crumbs=[ball("cm",(0,0,0),.045,mat("tyre"),8) for _ in range(34)]
def pose(t):
    S_=way(t); v=speed(t); bl=[1.6,4.2,6.9,9.6,12.7,15.9,19.2,22.3,25.6,28.7]
    for o,x,y,per in shift: o.location=((x-S_+per/2)%per-per/2,y,o.location[2] if o.type=="MESH" else 0)
    emp=sm(t,but_-.05,.25); nl=[0. if t<fill-.05+d else (1 if t<but_-.05 else 1-emp) for _,_,d in crates]; load=sum(1 for k in nl if k>.5)/len(nl) if t<but_ else 1-emp; sink=-.10*load; bob=.018*math.sin(t*9.)*(v/8)+.012*math.sin(t*23.)*(v/8); body_.location=(0,0,sink+bob); body_.rotation_euler=(0,-.012*load+.004*math.sin(t*7)*(v/8)-.030*(speed(t+.05)-speed(t-.05))/.1/12,0)
    lf=lift(t); gl=sm(t,thos-.25,.35)*(1-sm(t,now_-1.2,.4)) if t<now_-.2 else sm(t,now_+.65,.45); al=1-.955*gl
    for m in wm: I=m.node_tree.nodes["Principled BSDF"].inputs; I["Alpha"].default_value=al; I["Coat Weight"].default_value=.2*(1-gl)
    show(walls[4],gl<.5)
    for w,x,s in wh:
        up=lf if x==XT else 0.; k=1.; rot=-S_/RW
        if x==XT:      # the last axle only turns while it touches the road
            s0=way(down+.5); rot=-(max(s0,min(S_,way(airb+.55)))-s0)/RW-.25*math.sin(t*1.3)*(up>.1)*.2
        w.matrix_basis=Matrix.Translation((x,s*(WY-.20),RW+up+(bob*.3 if up<.05 else bob*1.5)))@Matrix.Rotation(-rot,4,"Y")@Matrix.Rotation(math.pi/2*(1 if s<0 else -1),4,"X")
    ang=math.asin(min(1,lf/1.25)); hz=RW+.02; arm.location=(XT+1.25,-.98,hz+.02); arm.rotation_euler=(0,ang,0); zb=.17; xb=XT+.84; k_=1+.16*lf/UP; plate_.location=(xb,-.98,zb); bag.location=(xb,-.98,zb+.03); bag.scale=(k_,k_,max(.15,(hz+.41*math.sin(ang)-.05-zb-.03)/.60))
    for (g,p,d),k in zip(crates,nl):
        h=drop(t,fill-.05+d-.28,3.2,.28); on=t>fill-.33+d and h<50 and t<but_+.25; q=1-emp if t>but_-.05 else 1.; [show(o,on and q>.03) for o in g.children]
        if on: g.location=(p[0],p[1],p[2]+max(0,h)+sink+bob+3.5*emp); g.scale=(max(.02,q),)*3
    # the friends: one travels in the empty box, one on the roof
    ins=t<fill-.25 or t>but_+.15; J=sum(hop(t,T_,.36,.55) for T_ in(a_+.1,a_+.5,now_+1.,whup+.1,whup+.55)); u=sm(t,fill-.55,.45)*(1-sm(t,but_-.05,.45)); z0,z1=FL+.68,TOP+.66; zz=z0+(z1-z0)*u+1.2*math.sin(math.pi*u); fr[0].pose(t,(-1.9,-.25,zz+bob+sink),(.35 if t<fill else .5,-.3),1.,J if u<.02 else 0.,bl,on=gl>.15 or u>.3); fr[1].pose(t,(2.75,-.45,2.62+bob),(.9,0),1.,0,bl,on=False)
    # how hard each wheel presses on the road
    a=sm(t,fill+.25,.25)*(1-sm(t,save+1.2,.4)); sh=sm(t,down+.55,.55)
    for i,(o,m,x) in enumerate(zip(glow,gm,(XF,XD,XT))):
        f=(1.25-.45*sh) if i<2 else .8*sh; r=max(.01,f*a*(1+.06*math.sin(t*9)*(1-sh))); o.location=(x,-WY-.30,.045); o.scale=(1.75*r,1.35*r,1); show(o,r>.05); u=max(0,min(1,(f-.8)/.45)); c=np.array(lin("#3BE07A"))*(1-u)+np.array(lin("#FF2A2A"))*u; I=m.node_tree.nodes["Principled BSDF"].inputs; I["Base Color"].default_value=tuple(c); I["Emission Color"].default_value=tuple(c)
    # rubber wearing off the last wheel
    for i,o in enumerate(crumbs):
        per=.75; u=((t-rub_)/per-i/len(crumbs)); k=math.floor(u); u-=k; on=t>rub_ and k>=0 and t<airb+.75; show(o,on)
        if on: o.location=(XT-.15-3.2*u,-WY-.05-.35*math.sin(i*2.1)-.3*u,.10+(.9+.7*math.sin(i*1.7)**2)*u*(1-u)*2.2+.05); o.scale=((1.5-.9*u),)*3
    # camera: close to the hanging wheel, then the whole truck, later close to the airbag
    z1=1-sm(t,why_-.55,.9); z2=sm(t,rub_-.35,.8)*(1-sm(t,now_-.55,.8)); z3=sm(t,whup-.2,.6)*0; c=max(z1,z2); ph=math.radians(36-10*z2+2.5*math.sin(t*.5)); el=math.radians(11-4*c); w=8.35-3.85*c; A=np.array([-.05,0,2.66])*(1-c)+np.array([XT+.75,-.9,1.42 if z1>z2 else 1.05])*c
    camera(tuple(A+27*np.array([-math.sin(ph)*math.cos(el),-math.cos(ph)*math.cos(el),math.sin(el)])),tuple(A),w)
    W=lambda n,x,y,z: anchor(n,(x,y,z)); W("gap",XT,-WY,.02+lf*.4); W("tagw",XT,-WY,RW+lf); W("drv",XD,-WY,RW); W("fro",XF,-WY,RW); W("bag",XT+.84,-1.1,.45); [W("o%d"%i,-.85,-WY,3.96-.90*i) for i in range(3)]; W("ins",-.2,-WY,3.2); W("wm",-1.1,-WY,2.75); W("g0",XF,-WY-.3,.05); W("g1",XD,-WY-.3,.05); W("g2",XT,-WY-.3,.05)
if __name__=="__main__": build(); run(pose)
