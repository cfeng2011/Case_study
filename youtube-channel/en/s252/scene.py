"""A car's rear axle with an open differential: pinion, ring gear with cage, two side gears (one on each half shaft), two little gears on a pin in the cage. All bevel gears have their tip in the middle of the axle and really mesh: cage = average of both wheels."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.92
from places import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["eng","cur","otr","how","cd","go","a_","mid","stg","two","cry","inn","slo","rol","han","los","get","ice","spi","oni","sit","total"]
eng,cur,otr,how,cd,go,a_,mid,stg,two,cry,inn,slo,rol,han,los,get,ice,spi,oni,sit,total=[Q(k,1e6) for k in E_]
TAU=math.tau; rad=math.radians; RW=2.15; HT=2.75; NS,NP,NR,NO=16,10,36,12; CUTX=ice-.34; XR=-.62; BL,OR,YE,PU="#2E9BFF","#FF7A2F","#FFD23F","#8C6BF0"
def bevel(name,N,gam,R0,R1,d,m,hub,xb,phase=0.,M=None):
    """axis +x, tip of the cone at the origin"""
    p=TAU/N; O=[(k*p+a*p+phase,gam+h*d) for k in range(N) for a,h in((-.5,-1.15),(-.31,-1.15),(-.16,1.),(.16,1.),(.31,-1.15))]; n=len(O); g0=gam-1.15*d; rb=R1*math.sin(g0)*.90
    R=[[(R0*math.cos(gam)*.985,hub*math.cos(t),hub*math.sin(t)) for t,_ in O],[(R0*math.cos(g),R0*math.sin(g)*math.cos(t),R0*math.sin(g)*math.sin(t)) for t,g in O],[(R1*math.cos(g),R1*math.sin(g)*math.cos(t),R1*math.sin(g)*math.sin(t)) for t,g in O],[(R1*math.cos(g0)+.05,rb*math.cos(t),rb*math.sin(t)) for t,_ in O],[(R1*math.cos(g0)+xb,hub*1.5*math.cos(t),hub*1.5*math.sin(t)) for t,_ in O],[(R1*math.cos(g0)+xb,0,0)]*n]
    V=[v for r in R for v in r]; F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(R)-1) for i in range(n)]; o=mesh(name,V,F,m); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); crisp(o,30)
    if M is not None: o.data.transform(M)
    return o
GS=math.atan2(NS,NP); GP=math.pi/2-GS; GR_=math.atan2(NR,NO); GO=math.pi/2-GR_; D1=.115; X2Z=Matrix(((0,1,0,0),(0,0,1,0),(1,0,0,0),(0,0,0,1))); X2Y=Matrix(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1)))
def rodx(name,x0,x1,r,m,n=32): o=lathe(name,[(0,x0),(r,x0),(r,x1),(0,x1)],m,n); o.data.transform(Matrix.Rotation(math.pi/2,4,"Y")); return crisp(o,40)
# ------------------------------------------------ how the car drives: speed, curvature, share of ice
def vel(t):
    if t<CUTX: return 4.6*(1-sm(t,ice-1.25,.8))*(1-.42*sm(t,rol-.2,.5)*(1-sm(t,los-.35,.5)))
    return 0.
def curv(t):
    c=sm(t,cur-.05,.7)*(1-sm(t,stg-.7,.5))+sm(t,inn-.05,.9)*(1-sm(t,ice-1.3,.6)); return c*(1/3+.22*sm(t,rol-.2,.5)*(1-sm(t,los-.35,.5)))/HT
def fdif(t): return curv(t)*HT if t<CUTX else -1.
def wcage(t): return vel(t)/RW if t<CUTX else 1.9*sm(t,CUTX+.1,.4)+2.6*sm(t,spi-.1,.5)
DT=1/240; TG=np.arange(0,(total+1 if total<1e5 else 2),DT); f_=lambda g: np.array([g(t) for t in TG]); VV,KK,FF,WW=f_(vel),f_(curv),f_(fdif),f_(wcage); cum=lambda x: np.r_[0,np.cumsum(x)*DT][:-1]
PSI=cum(-VV*KK); PX=cum(VV*-np.sin(PSI)); PY=cum(VV*np.cos(PSI)); SS=cum(VV); PC=cum(WW); PD=cum(np.where(FF<-.5,-WW,WW*FF)); ip=lambda A,t: float(np.interp(t,TG,A))
# the path goes on straight before the start and after the end
KS=np.arange(-14.,SS[-1]+22.,1.05)
def path(s):
    if s<0: return 0.,s,0.
    if s>=SS[-1]: q=s-SS[-1]; a=PSI[-1]; return PX[-1]-q*math.sin(a),PY[-1]+q*math.cos(a),a
    i=min(np.searchsorted(SS,s),len(SS)-1); return PX[i],PY[i],PSI[i]
PP=[path(s) for s in KS]
def build():
    global cage,sg,spd,pin_,wl,shell,casing,curb,icep,snow,fr,engb,pist,chas,shade_
    reset("#9EC4FF",.72,expo=.12); area("key",(-9,-9,20),(0,2,2),7,3600,"#FFF1DC"); area("fill",(12,-4,16),(0,2,2),9,1300,"#D7E4FF"); area("low",(0,-12,9),(0,0,2),7,700,"#FFFFFF")
    box("road",(0,2,-.25),(70,70,.5),mat("asp","#525B73",.92),0); st=mat("steel","#D9E0EE",.26,metal=.8); dk=mat("dksteel","#3A4358",.45,metal=.4); blk=mat("tyre","#262B38",.75); bl2=mat("tyre2","#363D4F",.75); wh=mat("whi","#FFFFFF",.45); ye=mat("yel",YE,.32,coat=.5); mb,mo=mat("cblue",BL,.28,coat=.6),mat("corange",OR,.28,coat=.6); pu=mat("purp",PU,.32,coat=.5)
    # both halves of the axle: wheel, shaft and side gear in one color
    wl=[]; 
    for s,m in((-1,mb),(1,mo)):
        ty=turned("ty",[(RW-.66,-.40),(RW-.10,-.44),(RW,-.30),(RW,.30),(RW-.10,.44),(RW-.66,.40)],[blk,bl2],lambda i,a: int(i==2 and int(a*28)%2==0),112); rim=turned("rim",[(0,-.16),(RW-.95,-.16),(RW-.62,-.36),(RW-.62,.36),(RW-.95,.16),(0,.16)],[m],lambda i,a:0,64); hb=turned("hb",[(0,-.34),(.36,-.34),(.36,.34),(0,.34)],[st],lambda i,a:0,32); P=[ty,rim,hb]
        for k in range(5): a=TAU*k/5; b=box("sp",(0,0,0),(.26,.50,RW-1.30),mat("spk","#FFFFFF",.35,coat=.4),.04); b.data.transform(Matrix.Rotation(a,4,"Y")@Matrix.Translation((0,0,.90))); P.append(b)
        mk=box("mk",(0,0,0),(.30,.80,.05),wh,.0); mk.data.transform(Matrix.Translation((0,0,RW+.005))); m2=box("mk",(0,0,0),(.30,.80,.05),wh,.0); m2.data.transform(Matrix.Rotation(math.pi,4,"Y")@Matrix.Translation((0,0,RW+.005))); P+=[mk,m2]; [o.data.transform(Matrix.Rotation(math.pi/2,4,"Z")) for o in P]; w=group("wheel",P); w.location=(s*HT,0,RW)
        g=bevel("side",NS,GS,.60,1.16,D1,m,.16,.22,0.,None if s>0 else Matrix.Rotation(math.pi,4,"Z")); sh=rodx("shaft",*((.62,HT) if s>0 else (-HT,-.62)),.20,m); k=box("dot",(s*.86,0,.0),(.05,.16,.5),wh,.0); q=group("half",[g,sh,k]); q.location=(0,0,RW); wl.append((w,q))
    # the cage with the ring gear, turned by the engine
    rg=bevel("ring",NR,GR_,1.52,1.98,.055,mat("ringg","#C8D1E4",.25,metal=.7,coat=.3),1.25,.20,0.,Matrix.Translation((XR,0,0))@Matrix.Rotation(math.pi,4,"Z")); pn=lathe("pin",[(0,-1.42),(.14,-1.42),(.14,1.42),(0,1.42)],st,28); cm=mat("cage","#B9C4DB",.3,metal=.6); P=[rg,pn]+[box("arm",(-.17,0,z*1.37),(2.26,.36,.13),cm,.04) for z in(-1,1)]; h=ring("rim",1.37,.085,cm,60,10); h.data.transform(Matrix.Rotation(math.pi/2,4,"Y")); h.location=(.92,0,0); P.append(h); cage=group("cage",P); cage.location=(0,0,RW); spd=[]
    for k in(0,1):
        g=bevel("spider",NP,GP,.60,1.16,D1,ye,.15,.12,TAU/NP/2); d=lathe("sd",[(0,0),(.11,0),(.11,.03),(0,.03)],mat("sdot","#B3261E",.5),20); d.data.transform(Matrix.Translation((1.075,.34,0))@Matrix.Rotation(math.pi/2,4,"Y")); q=group("sp%d"%k,[g,d]); q.parent=cage; spd.append((q,(Matrix.Rotation(math.pi,4,"X") if k else Matrix.Identity(4))@X2Z))
    po=bevel("pinion",NO,GO,1.52,1.98,.055,pu,.10,.10,TAU/NO/2); sh=rodx("ps",1.95,4.3,.17,pu); mk=box("pm",(3.1,0,.17),(1.1,.09,.04),wh,0); pin_=group("pinion",[po,sh,mk]); pin_.location=(0,0,RW)
    # the engine, the frame, two passengers
    P=[box("en",(-.10,5.05,RW+.1),(2.6,1.75,1.55),pu,.16),box("enh",(-.10,5.05,RW+.95),(2.2,1.35,.34),dk,.08)]; pist=[lathe("ps",[(0,0),(.22,0),(.22,.42),(0,.42)],st,24) for _ in range(4)]; [setattr(o,"location",(-.82+.48*i,5.05,RW+1.05)) for i,o in enumerate(pist)]; engb=group("eng",P)
    fm=mat("frame","#E9EEFA",.4,coat=.3); P=[box("ra",(s*1.95,3.45,RW-.55),(.34,5.3,.34),fm,.10) for s in(-1,1)]+[box("rb",(0,6.0,RW-.55),(4.2,.34,.34),fm,.10),box("rc",(0,2.35,RW-.62),(4.0,.30,.22),fm,.08)]
    for s in(-1,1):
        ty=turned("fty",[(1.0,-.34),(1.50,-.36),(1.58,-.24),(1.58,.24),(1.50,.36),(1.0,.34)],[blk,bl2],lambda i,a: int(i==2 and int(a*24)%2==0),96); rim=turned("frm",[(0,-.14),(1.05,-.3),(1.05,.3),(0,.14)],[st],lambda i,a:0,48); q=group("fw",[ty,rim]); q.location=(s*HT,6.0,1.58); q.rotation_euler=(0,0,math.pi/2); wl.append((q,None))
    chas=group("chas",P); fr=[Friend("yellow",-1.95,2.9,RW+.30,.66,hat=None),Friend("mint",1.95,2.9,RW+.30,.66,hat=None)]
    # the car body on top of it, seen in the question
    rd=mat("body","#F2404F",.22,coat=.9); gl=mat("glas","#8FD8FF",.08,spec=.9,coat=.8,emit=.10); P=[box("bd",(0,2.35,2.55),(5.3,10.2,1.9),rd,.62,6),box("cb",(0,1.1,3.95),(4.6,5.6,1.5),gl,.55,6),box("rf",(0,.85,4.74),(3.9,3.7,.26),rd,.12)]+[box("st",(x,5.35,3.50),(.46,3.3,.05),wh,.02) for x in(-.55,.55)]+[box("st",(x,.85,4.88),(.46,3.6,.05),wh,.02) for x in(-.55,.55)]+[ball("hl",(x,7.28,2.75),.42,mat("hlm","#FFF3B8",.2,emit=1.2),24,(1,.5,.8)) for x in(-1.9,1.9)]+[ball("tl",(x,-2.60,2.9),.34,mat("tlm","#FF8A3D",.3,emit=.9),20,(1.2,.4,.7)) for x in(-1.95,1.95)]; shell=group("shell",P)
    cs=ball("case",(-.25,0,RW),2.12,mat("casem","#20283C",.35,coat=.6),56,(.98,1.02,1.02)); casing=group("casing",[cs,rodx("cx",-2.28,2.1,.62,mat("casem"),36)]); casing.children[1].location=(0,0,RW)
    r_,w_=mat("curbr","#F2404F",.6),mat("curbw","#FFFFFF",.6); curb=[[box("cu",(0,0,0),(.55,1.02,.16),(r_,w_)[k%2],.04) for s in(-1,1)] for k in range(len(KS))]
    icep=[mesh("ice",[((1.9+.25*math.sin(5*a)+.18*math.sin(3*a+1))*math.cos(a)*1.02+HT,(2.5+.3*math.sin(4*a))*math.sin(a)*1.0,z) for z in(.0,.05) for a in np.linspace(0,TAU,64,endpoint=False)],[tuple(range(64,128))]+[(i,(i+1)%64,64+(i+1)%64,64+i) for i in range(64)],mat("icem","#BFE9FF",.06,spec=.9,coat=.9,emit=.12),smooth=False)]; sn=mat("snow","#FFFFFF",.9,emit=.15); snow=[ball("fl",(0,0,0),1.,sn,10) for _ in range(46)]
def pose(t):
    b=[1.5,3.9,6.6,9.9,13.3,16.4,19.7,22.9,26.,29.]; pc,pd=ip(PC,t),ip(PD,t); aL,aR=-(pc+pd),-(pc-pd); A=-pc; X,Y,a0=ip(PX,t),ip(PY,t),ip(PSI,t); ic=t>=CUTX; f=fdif(t); w=wcage(t)
    for (wh,half),a in zip(wl[:2],(aL,aR)): wh.rotation_euler=(a,0,0); half.rotation_euler=(a,0,0)
    st_=-.55*math.atan(6.0*curv(t)) if not ic else 0.
    for (q,_),s in zip(wl[2:],(-1,1)): q.rotation_mode="XYZ"; q.matrix_basis=Matrix.Translation((s*HT,6.0,1.58))@Matrix.Rotation(st_,4,"Z")@Matrix.Rotation(-ip(SS,t)/1.58,4,"X")@Matrix.Rotation(math.pi/2,4,"Z")
    [show(o,t>how-.08) for o in pist]; cage.rotation_euler=(A,0,0); sg_=-(aR-A)*NS/NP
    for q,M in spd: q.matrix_basis=M@Matrix.Rotation(sg_,4,"X")
    pin_.matrix_basis=Matrix.Translation((XR,0,RW))@Matrix.Rotation(3*A,4,"Y")@Matrix.Rotation(math.pi/2,4,"Z"); [setattr(o.location,"z",RW+1.02+.14*math.sin(3*A+i*math.pi*(1 if i%2 else 0)+i*1.3)) for i,o in enumerate(pist)]; shk=.012*math.sin(t*47)*min(1,w); engb.location=(0,0,shk)
    # the body lifts off, then the casing
    up=sm(t,how-.10,.75); shell.location=(0,2.5*up,15.*up**1.6+.5*shk); shell.rotation_euler=(.5*up,0,0); [show(o,up<.98) for o in shell.children]; u2=sm(t,a_-.10,.50); casing.location=(0,1.2*u2,10.*u2**1.5); casing.rotation_euler=(.9*u2,.2*u2,0); [show(o,u2<.97) for o in casing.children]
    for i,o in enumerate(fr): dz=.03*abs(math.sin(t*9+i)) if w>.1 and not ic else 0.; worry=sm(t,how,.3)*(1-sm(t,a_,.3))+(1. if ic else 0.); roll=.10*f*(1 if not ic else 0); o.pose(t,(o.p[0]-.16*max(0,f)*(not ic),o.p[1],o.p[2]+dz),((.8-1.6*i)*.7,-.9 if t>how else .2),1.-1.1*worry,sum(hop(t,T+.1*i,.34,.4) for T in(a_+.3,get+.3)),[x+.5*i for x in b])
    # the road runs below
    c,s=math.cos(-a0),math.sin(-a0)
    s_=ip(SS,t)
    for (px,py,pa),pr,ks in zip(PP,curb,KS):
        dx,dy=px-X,py-Y; x,y=dx*c-dy*s,dx*s+dy*c; on=-9<y<17 and abs(x)<22 and abs(ks-s_)<13.5; kc=0. if ks<0 or ks>SS[-1] else float(np.interp(ks,SS,KK))
        for o,sd in zip(pr,(-1,1)):
            show(o,on)
            if on: g=pa-a0; o.location=(x+sd*4.35*math.cos(g),y+sd*4.35*math.sin(g),.06); o.rotation_euler=(0,0,g); o.scale=(1,max(.12,1+sd*-1*kc*4.35*(1)),1)
    [show(o,ic) for o in icep]; rr=np.random.default_rng(5); ts=spi-.05
    for i,o in enumerate(snow):
        T=ts+.045*i; q=(t-T)%(.045*46) if t>T else -1; vy,vx,vz,r=rr.uniform(-7,-3.5),rr.uniform(-1.3,1.3),rr.uniform(2.,5.5),rr.uniform(.05,.14); on=ic and 0<=q<.9; show(o,on)
        if on: o.location=(HT+vx*q+rr.uniform(-.3,.3),-.9+vy*q,max(.08,.25+vz*q-7*q*q)); o.scale=(r,)*3
    # tags and camera
    for n_,p in dict(L=(-HT,-.2,2*RW+.05),R=(HT,-.2,2*RW+.05),L0=(-HT,-1.6,1.2),R0=(HT,-1.6,1.2),case=(0,-.9,RW+1.4),eng=(0,5.05,RW+1.3),fl=(-HT,2.35,2.4),fr=(HT,2.35,2.4),sl=(-.66,-.62,RW+.42),sr=(.74,-.62,RW+.42)).items(): anchor(n_,p)
    for k in(0,1): v=Matrix.Rotation(A,4,"X")@Vector((0,0,(1,-1)[k]*1.25)); anchor("p%d"%k,(v.x,v.y,v.z+RW))
    zc=sm(t,a_-.05,.6)*(1-sm(t,stg-.45,.6)); zr=sm(t,rol-.25,.6)*(1-sm(t,los-.40,.6)); zo=sm(t,how+.1,1.0)*(1-sm(t,a_-.1,.3)); zx=1. if ic else 0.; mn=sm(t,stg-.45,.6)*(1-zr)*(1-zx)
    el=rad(57-5*zc-3*zr); Z=np.array([0,1.75,1.6])*(1-zc)*(1-zr)*(1-mn)*(1-zo*.5)+np.array([0,.15,RW])*max(zc,zr)+np.array([0,.95,RW])*mn; wide=9.9-.35*sm(t,0,1.)-1.1*zo; wide=wide*(1-max(zc,zr,mn))+5.0*zc+4.3*zr+7.6*mn*(1-zc); wide=8.6 if ic else wide; Z=np.array([0,1.35,1.7]) if ic else Z; cam=Z+30*np.array([.02*math.sin(t*.5),-math.cos(el),math.sin(el)]); camera(tuple(cam),tuple(Z),wide)
if __name__=="__main__": build(); run(pose)
