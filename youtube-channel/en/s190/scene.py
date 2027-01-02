"""A broom balances on one finger. Sawed in two right there, the short piece with the brush is heavier: balance is weight times distance. Numbers: 1 unit = 20.6 cm; long piece 90 cm, 200 g, its middle 45 cm from the finger; short piece 300 g, its middle 30 cm from the finger."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
U=20.6; LL=90/U; LH=.90; LB=54/U; CX=.87; ZF=2.95; RS=.115
NOW=Q("now",2.2); C0=NOW+.42; C1=Q("there",3.3)+.38; UP=C1+.14; HG=UP+.78; GO=Q("go",7.); W0=Q("bal",9.6)-.25; XX=Q("itw",16.)-.14; TWI=Q("sit",18.)-.05
FL=(-1.75,-.15,.93); FR_=(2.62,-.15,.60); PB=np.array([0.,.55,6.25]); AR=2.05; TH=1.42; GR=-.16
def broomhead():
    """a bundle of straw that gets wider toward its end"""
    rg=np.random.default_rng(7); n,m=110,16; x0,x1=LH-.08,LB; a=np.arange(n)/n*math.tau; j=rg.uniform(-1,1,n); e=rg.uniform(-.16,.05,n); V=[]
    for i in range(m+1):
        u=i/m; r=.17+.50*(1-(1-u)**2.1); x=x0+(x1-x0)*u+e*u**6; rr_=r*(1+(.055*np.cos(a*22)+.045*j)*min(1,u*3)); V.append(np.stack([x+0*a,rr_*np.cos(a)*.78,rr_*np.sin(a)],1))
    V=np.concatenate(V); F=[(i*n+q,i*n+(q+1)%n,(i+1)*n+(q+1)%n,(i+1)*n+q) for i in range(m) for q in range(n)]; k=len(V); V=np.concatenate([V,[[x1-.28,0,0]]]); F+=[(m*n+q,m*n+(q+1)%n,k) for q in range(n)]; c=[(0 if (q//2)%3 else 1) for i in range(m) for q in range(n)]+[1]*n
    return mesh("straw",V,F,[mat("st0","#F2BE45",.85,sheen=.3),mat("st1","#D99A2B",.9,sheen=.2)],mi=c)
def stick(x0,x1,m,cap):
    """round stick along x with a light cut face"""
    n=28; a=np.arange(n)/n*math.tau; s_=1 if x1>x0 else -1; X=(x0,x1-s_*.05,x1); R=(RS,RS,RS*.72); V=np.concatenate([np.stack([x+0*a,r*np.cos(a),r*np.sin(a)],1) for x,r in zip(X,R)]); F=[(i*n+q,i*n+(q+1)%n,(i+1)*n+(q+1)%n,(i+1)*n+q) for i in range(2) for q in range(n)]+[tuple(range(n)),tuple(range(2*n,3*n))]; return crisp(mesh("stick",V,F,[m,cap],mi=[0]*(2*n)+[1,0]),40)
def oval(x,r,t,m): o=ring("band",r,t,m,40,10); o.rotation_euler=(0,math.pi/2,0); o.location=(x,0,0); return o
def build():
    global A,B,saw,dust,fing,arm,bal,beam,cords,see,plank,fr,big,sml,stand_
    room(wall=9.6,bg="#9C8FE0",wtex="wall",frames=False); box("walld",(0,9.3,14),(90,.1,60),mat("walld","#8F7FD6",.95,"wall",spec=.05),0,uvs=.14); box("skirt",(0,9.15,-2.85),(80,.3,1.1),mat("white"),.05); lights(2900,900,size=5); board(13.,8.6)
    red=mat("bred","#F2303F",.32,coat=.6,emit=.04); cw=mat("cutw","#F6DDB0",.8); blu=mat("bblu","#2459E8",.4,coat=.4); wh=mat("bwhite","#FFFFFF",.4,coat=.5)
    A=group("A",[stick(0,-LL,red,cw),oval(-LL+.34,RS+.004,.035,wh),oval(-LL+.56,RS+.004,.035,wh)]); b1=oval(LH+.16,.255,.055,blu); b2=oval(LH+.62,.47,.05,blu); b1.scale=(1,.80,1); b2.scale=(1,.80,1); B=group("B",[stick(0,LH+.1,red,cw),broomhead(),b1,b2])
    saw=Saw(3.2); d_=mat("dust","#F0D29A",.9); dust=[ball("dust",(0,0,-9),1.,d_,10) for _ in range(40)]
    w=mat("glove","#FFFFFF",.75,sheen=.3,spec=.25); P_=[]
    def rod(a,b,r_): P_.append(mesh("rod",*tube([a,b],r_,18),w)); P_.extend([ball("rk",a,r_,w,22),ball("rk",b,r_,w,22)])
    r=.185; rod((0,0,-r),(0,0,-1.45),r); P_.append(ball("palm",(.40,.03,-1.74),.70,w,36,(1.,.62,.84)))
    for p,q in(((.34,-.16,-1.50),(.34,-.34,-1.20)),((.64,-.14,-1.52),(.64,-.32,-1.24)),((.92,-.10,-1.60),(.90,-.26,-1.34))): rod(p,q,.20)
    rod((.02,-.30,-1.86),(.40,-.50,-1.60),.165); k=ring("cuff",.46,.14,w,40,12); k.location=(.40,0,-2.34); P_.append(k); fing=group("finger",P_); fing.scale=(.74,)*3; arm=mesh("arm",*tube([(0,0,i*.1) for i in range(10)],.3,20),mat("slvb","#8A4FE0",.85,sheen=.3))
    # a big balance with hooks, behind the table's middle
    wd=mat("wal",rough=.4,tex="walnut",rep=(.5,1.),coat=.4); br=mat("brass","#D9A441",.28,metal=.9,spec=.6); foot=lathe("foot",[(0,0),(.95,0),(.98,.07),(.92,.20),(.32,.30),(0,.30)],wd,48); foot.location=(0,1.75,0); post=box("post",(0,1.75,3.3),(.30,.30,6.3),wd,.06); top=ball("ptop",(0,1.75,6.55),.24,br,24); pin=mesh("pin",*tube([(0,1.75,PB[2]),(0,PB[1]-.16,PB[2])],.085,14),br); pinb=ball("pinb",(0,PB[1]-.16,PB[2]),.17,br,24)
    beam=group("beam",[box("bm",(0,0,0),(2*AR+.3,.17,.24),wd,.06,4)]+[ball("bk",(d*AR,0,-.10),.13,br,20) for d in(-1,1)]); cords=[mesh("cord",*tube([(0,0,i*.1) for i in range(3)],.035,8),mat("cord","#FFF4DE",.9)) for _ in range(2)]; bal=[foot,post,top,pin,pinb]+cords+list(beam.children)
    # seesaw
    plank=box("plank",(0,0,0),(7.3,1.25,.17),mat("plk","#FFC21F",.4,coat=.5),.05,4); hl=[box("ph",(d*3.45,0,.012),(.40,1.262,.17),mat("plkr","#F2303F",.4,coat=.5),.05,4) for d in(-1,1)]; tk=[box("pt",(d*q,0,.088),(.07,1.0,.012),mat("bwhite"),0) for d in(-1,1) for q in(1.4,2.8)]; see=group("see",[plank]+hl+tk)
    stand_=[prism("ful",[(-.62,0),(.62,0),(.10,TH-.10),(-.10,TH-.10)],-.55,.55,mat("fulm","#2459E8",.4,coat=.4))]; stand_[0].rotation_euler=(math.pi/2,0,0); stand_[0].location=(0,.0,0)
    fr=[Friend("yellow",*FL[:2],FL[2]+.02,FL[2],hat="",lean=-.1),Friend("mint",*FR_[:2],FR_[2]+.02,FR_[2],hat="",lean=.1)]; sml=Friend("yellow",0,0,0,.78,lean=-.2); big=Friend("mint",0,0,0,.983,lean=.2)
def smo(t,a,d): return sm(t,a,d)
def tilt_(t):
    """rocking of the broom on the finger"""
    a=.13*math.exp(-1.1*max(0,t-.3))*math.cos(3.6*(t-.3)) if t<W0 else .11*math.exp(-.9*max(0,t-W0-.6))*math.cos(3.4*(t-W0-.6)); return a+.012*math.sin(1.7*t)
def seang(t):
    """tilt of the seesaw: right side down is positive"""
    a0=math.asin((TH-.09)/3.65)*.98
    if t<TWI+.62: return a0-.0
    u=t-TWI-.62; return a0*math.exp(-3.2*u)*math.cos(5.2*u)*(1 if u<9 else 0)
def pose(t):
    w=W0-.05<=t<XX; x_=t>=XX; on=not x_
    th=tilt_(t); z=ZF+drop(t,-.28,2.6,.34)*(t<1.2) if t<1.2 else ZF; dn=sm(t,NOW-.02,.34)*(t<W0); back=sm(t,W0,.62)
    zb=2.03 if t<C1 else 2.03; base=np.array([CX,0.,lerp(z,zb,dn)]); rk=th*(1-dn)
    # the two pieces: together, parted, hanging, together again
    AN=PB+np.array([0,0,0.]); g=HG; u=t-GO; ba=.235*step(t,GO+.02,6.2,2.3) if t>GO else 0.; ba*=1-sm(t,W0-.02,.35); ends=[(AN[0]+d*AR*math.cos(ba),AN[1]-.0,AN[2]-.10-d*AR*math.sin(ba)) for d in(-1,1)]
    for i,(o,d) in enumerate(((A,-1),(B,1))):
        h=np.array(ends[i])+np.array([0,0,-.62]); k=sm(t,UP+.05*i,.70)*(1-back); hz=base+np.array([d*.16*sm(t,C1,.2)*(1-k)*(t<W0),0,0]); p=hz*(1-k)+h*k; p[1]-=1.1*math.sin(math.pi*k)*(t<W0+2); p[2]+=.4*math.sin(math.pi*k)
        sw=.10*math.exp(-1.3*max(0,t-HG))*math.sin(4.2*(t-HG))*(t>HG)+(.10*math.exp(-1.2*u)*math.sin(5*u) if u>0 else 0); o.location=p; o.rotation_euler=(0,rk*(1-k)+(-d*-1)*0+d*math.pi/2*k+sw*k*(1-back),0); [show(q,on) for q in o.children]
        kt=sm(t,UP+.55,.15)*(1-sm(t,W0-.02,.12)); e=np.array(ends[i]); q=e+(h-e)*max(.02,kt); move(cords[i],tube([tuple(e),tuple((e+q)/2),tuple(q)],.035 if kt>0 else .001,8)[0])
    beam.location=PB; beam.rotation_euler=(0,ba,0); bz=5.2*(1-sm(t,C1-.10,.50))+5.2*sm(t,W0+.25,.5); bon=on and bz<5.1
    for o in bal: show(o,bon)
    for o in bal[:5]: o.location.z=o.get("z0",None) if False else o.location.z
    for o,z0 in zip(bal[:5],(0,3.3,6.55,0,PB[2])): o.location.z=z0+bz
    beam.location=PB+np.array([0,0,bz]); [setattr(c,"location",(0,0,bz)) for c in cords]
    # finger
    fo=t<NOW+.9 or w; away=sm(t,NOW+.05,.55) if t<W0 else 1-sm(t,W0+.10,.45); imp=.16*math.exp(-9*max(0,t-.06))*math.sin(min(math.pi,18*max(0,t-.06))) if t<.5 else 0
    tp=np.array([CX,-.0,ZF-RS-.02-imp])+np.array([.3,-2.2,-2.6])*away; fing.location=tp; fing.rotation_euler=(.32,0,math.pi); [show(o,on and fo) for o in fing.children]; show(arm,on and fo)
    wr=tp+np.array([-.296,-.50,-1.66]); e=np.array([1.3,-8.4,.5]); uu=np.linspace(0,1,10)[:,None]; move(arm,tube((1-uu)**2*wr+2*uu*(1-uu)*(wr+np.array([.05,-1.7,-1.0]))+uu*uu*e,np.linspace(.33,.62,10),20)[0])
    # saw and dust
    so=C0-.45<t<C1+.45; inn=(1-sm(t,C0-.45,.42))+sm(t,C1+.02,.40); pr=sm(t,C0,C1-C0); an=math.radians(62); st=.42*math.sin((t-C0)*27)*(C0<t<C1); dr=np.array([math.cos(an),math.sin(an),0]); q=np.array([CX,0,2.03+RS+.03-(2*RS+.06)*pr])-dr*(1.55+st)+np.array([.8,-1.4,2.8])*inn; saw.pose(tuple(q),(0,-.10,an),on and so)
    for i,o in enumerate(dust):
        rg=np.random.default_rng(i); t0=C0+(C1-C0)*rg.uniform(0,1); v=t-t0; ok=0<v<1.3; show(o,on and ok)
        if ok: vx,vy=rg.uniform(-1.1,1.1),rg.uniform(-1.3,.3); zz=2.0+1.2*v-5.2*v*v; o.location=(CX+vx*v,vy*v,max(.03,zz)); o.scale=(.045*(1 if zz>0 else max(0,1-(v-.75)/.55)),)*3
    # friends: first under the table edge, then they carry the broom on their heads
    res=dn*(t<UP+.2); wa=sm(t,UP+.05,.6)*(1-sm(t,W0,.6)); hide=sm(t,W0+.1,.5)
    for i,(f,p,q) in enumerate(zip(fr,(FL,FR_),((-3.05,1.3),(3.0,1.0)))):
        px,py=lerp(p[0],q[0],wa),lerp(p[1],q[1],wa)
        if t>=W0: px,py=lerp(px,(-2.9,2.9)[i],hide),lerp(py,1.9,hide)
        pc=(CX,0,ZF) if t<HG else tuple((A if i==0 else B).location) if t<W0 else (CX,0,ZF); saww=C0-.2<t<C1+.1; f.pose(t,(px,py),f.see(pc,5.),-.5 if saww else (1. if t<HG or t>GO+.35 else .15),hop(t,UP+.05,.55,.5)+hop(t,GO+.45+.06*i,.40,.5)*(1)+hop(t,W0+.1,.5,.4)-.04*res*(1+math.sin(t*50)*saww),[1.5+.2*i,4.6+.3*i,6.4+.2*i,9.3,11.4+.2*i,13.8],turn=(.16,-.16)[i],on=on)
    # seesaw
    [show(o,x_) for o in list(see.children)+stand_]; a=seang(t); dy=0.
    if x_:
        see.location=(0,0,TH); see.rotation_euler=(0,a,0); k=sm(t,TWI+.14,.48); da=1.4*(1+k); n=np.array([math.sin(a),0,math.cos(a)]); ex=np.array([math.cos(a),0,-math.sin(a)]); c0=np.array([0,0,TH])
        ps=c0-ex*da+n*(.09+.02); pb=c0+ex*1.4+n*(.09+.02); jh=1.05*4*k*(1-k); dr_=drop(t,XX-.25,1.6,.30)*(t<XX+.8)
        H=lambda f,r,p,up: f.pose(t,(p[0],p[1],p[2]+r),None or (0,0),1,0)
        up1=jh+min(dr_,3.); sml.pose(t,(ps[0],0,ps[2]+.78),sml.see((1.5,0,2.5) if t<TWI else (pb[0],0,pb[2]+1.),4.),1. if t>TWI+.5 or t<TWI-.6 else .1,up1,[XX+.9,TWI+1.9],on=True); big.pose(t,(pb[0],0,pb[2]+.983),big.see((ps[0],0,ps[2]+1),4.),1. if t<TWI+.7 or t>TWI+1.5 else .0,min(dr_,3.),[XX+1.2,TWI+2.3],on=True)
        for f in(sml,big): anchor("s" if f is sml else "b",tuple(f.at))
        anchor("fp",(0,-.6,TH)); anchor("d1",tuple(c0-ex*da+np.array([0,-.7,0]))); anchor("d2",tuple(c0+ex*1.4+np.array([0,-.7,0]))); anchor("d0",(0,-.7,TH))
    else: [f.pose(t,(0,0,-30),on=False) for f in(sml,big)]
    z1=sm(t,UP-.05,.8)*(1-sm(t,W0,.7)); wd=lerp(7.9,8.0,z1); tz=lerp(2.55,3.15,z1)
    if x_: wd,tz=8.1,2.15
    camera((.5*math.sin(.3*t),-17.,tz+7.6),(0,0,tz),wd)
    if on:
        c=math.cos(rk); s_=math.sin(rk); f=lambda d: (base[0]+d*c,0,base[2]-d*s_)
        anchor("cut",tuple(base)); anchor("ma",f(-45/U)); anchor("mb",f(30/U)); anchor("ha",tuple(np.array(A.location)+np.array([0,0,-2.2]))); anchor("hb",tuple(np.array(B.location)+np.array([0,0,-1.5])))
if __name__=="__main__": build(); run(pose)
