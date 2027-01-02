"""A pen with two tiny holes: A at the end of the cap, B in the side of the body. A lets air through if somebody breathes in the cap; B lets air into the body while the ink runs out. At the end three pens, one of them without a hole in its cap."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.36
from places import *
from faces import Face
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["one_","whi","la","lb","cd","go","a_","cap","lot","bre","air_","anb","ink","out_","inn","fam","nin","doe","total"]
one_,whi,la,lb,cd,go,a_,cap,lot,bre,air_,anb,ink,out_,inn,fam,nin,doe,total=[Q(k,1e6) for k in E_]
rad=math.radians; TAU=math.tau; X2,X3=400.,800.; C2,C3,C4=lot-.14,anb-.14,fam-.14
RH=.25      # radius of the hole in the cap
def capmesh(name,m,hole=True,z0=0.,k=1.):
    """a cap: open end at z0, closed end 2.74 higher"""
    p=[(RH,2.40),(RH,2.74)] if hole else [(0,2.74)]; p+=[(.70,2.74),(.84,2.66),(.92,2.48),(1.07,.05),(1.04,0),(.95,0),(.80,2.40)]+([(RH,2.40)] if hole else []); return lathe(name,[(r*k,z0+z*k) for r,z in p],m,56)
def capparts(col,hole=True,z0=0.):
    c=mat("pc"+col,col,.30,coat=.7,spec=.5); o=[capmesh("cap",c,hole,z0),rslab("clip",[(-.93,z0+2.46),(-1.30,z0+2.46),(-1.30,z0+.36),(-1.20,z0+.16),(-1.12,z0+.36),(-1.12,z0+2.20),(-.93,z0+2.20)],.36,c,.05)]
    if hole: r=ring("rimh",RH+.03,.035,mat("rimh","#FFFFFF",.3,coat=.5),40,10); r.location.z=z0+2.745; o+=[r,lathe("dkh",[(0,z0+2.30),(.60,z0+2.30)],mat("hdk","#050A1E",1.,spec=.02),30)]
    return o
class Pen:
    """a pen that stands on its end, the cap on top"""
    def __init__(s,x,col,cp,hole=True,fc=True):
        b=mat("pb"+col,col,.28,coat=.7,spec=.5); c=mat("pc"+cp,cp,.30,coat=.7,spec=.5); s.x=x; o=[crisp(lathe("bar",[(0,.30),(.90,.30),(.96,.37),(.96,4.2),(0,4.2)],b,6),20),lathe("plg",[(0,0),(.62,0),(.70,.07),(.72,.31),(0,.31)],c,40),*capparts(cp,hole,3.62)]
        q=lathe("hbd",[(0,0),(.155,0)],mat("hdk","#050A1E",1.,spec=.02),30); q.rotation_euler=(math.pi/2,0,0); q.location=(0,-.836,3.02); w=hoop("hbr",.165,.032,mat("rimh"),40,10); w.location=(0,-.835,3.02); o+=[q,w]; s.g=group("pen",o); s.f=Face(1.)
    def pose(s,t,z=0.,sq=1.,look=(0,.6),mood=1.,closed=0.,on=True,oh=False,lean=0.):
        s.g.location=(s.x,0,z); s.g.scale=(2-sq,2-sq,sq); s.g.rotation_euler=(0,lean,0); [show(o,on) for o in s.g.children]; s.f.pose((s.x+lean*1.5,-.832+.76,1.52*sq+z),.90,look,mood,closed,on,-.18,oh=oh)
def zto(v):
    """rotation that turns the z axis to v"""
    return Vector((0,0,1)).rotation_difference(Vector(v)).to_matrix().to_4x4()
MO=np.array([X2,-1.60,1.28]); DA=np.array([-.34,-.88,.10]); DA/=np.linalg.norm(DA); DP=np.array([.66,-.50,-.36]); DP/=np.linalg.norm(DP); KC=.66      # mouth, where the cap points at the end, where the pen points while it is chewed, size
def build():
    global pen,pr,pl,fr,big_,cg,bg,air,fr3,cut,ik,ln,air3,tipb
    reset("#FFD9E2",.72,expo=.10)
    for X in(0,X2,X3): area("k%d"%X,(X-8,-13,14),(X,0,2),6,2700,"#FFF0DA"); area("f%d"%X,(X+10,-12,7),(X,0,2),9,1000,"#D5E2FF")
    def place(X,wc,dc,fc,i):
        box("wall%d"%i,(X,7,9),(60,.4,40),mat("wl%d"%i,wc,.9),0); mesh("fl%d"%i,[(X-24,-20,0),(X+24,-20,0),(X+24,7,0),(X-24,7,0)],[(0,1,2,3)],mat("flm%d"%i,fc,.45,"tiles",(1,1),spec=.35),[(-24/5,-20/5),(24/5,-20/5),(24/5,7/5),(-24/5,7/5)]); box("sk",(X,6.75,.45),(60,.14,.9),mat("sk1","#FFFFFF",.6),0); [ball("dt",(X+x*2.1+(1.05 if j%2 else 0),6.78,2.1+j*1.8),.11,mat("dt%d"%i,dc,.9,emit=.1),12,(1,.3,1)) for j in range(8) for x in range(-4,5)]
    place(0,"#FF8FAB","#FFB3C6","#C9B6FF",1); place(X2,"#7CC4FF","#A6D8FF","#FFE39A",2)
    pen=Pen(0,"#FFC928","#2F6BE8"); pr=Pen(2.75,"#FF8A2B","#E8384F",hole=False); pl=Pen(-2.75,"#8BE07A","#17A37F"); fr=[Friend("mint",-2.75,-.2,.95,.95,hat=None),Friend("purple",2.75,-.2,.95,.95,hat=None)]
    # the friend that chews on a pen
    big_=Friend("pink",X2,0,1.80,1.75,hat=None); cg=group("capg",capparts("#2F6BE8",True,0.)); b=crisp(lathe("bar2",[(0,-3.32),(.90,-3.32),(.96,-3.25),(.96,.58),(0,.58)],mat("pb#FFC928"),6),20); pg=lathe("plg2",[(0,-3.63),(.62,-3.63),(.70,-3.56),(.72,-3.31),(0,-3.31)],mat("pc#2F6BE8"),40); bg=group("barg",[b,pg]); am=mat("airm","#E9F8FF",.5,emit=.9); air=[ball("air",(X2,0,-60),1.,am,16) for _ in range(22)]
    # cut open: the ink runs down, air comes in through the hole B
    box("wall3",(X3,7,4),(60,.4,40),mat("wl3","#FFE6A0",.9),0); [ball("dt",(X3+x*2.1+(1.05 if j%2 else 0),6.78,-5+j*1.8),.11,mat("dt3","#FFF2C9",.9,emit=.1),12,(1,.3,1)) for j in range(13) for x in range(-4,5)]; box("pap",(X3,-6,-.25),(60,26,.5),mat("pap","#FFFFFF",.85),0); [box("ru",(X3,y,.006),(60,.03,.012),mat("ru","#C9D9F2",.9),0) for y in(-3.2,-1.6,0,1.6,3.2,4.8)]
    ye=mat("pb#FFC928"); yl=mat("yin","#FFE58C",.6); blu=mat("pc#2F6BE8"); cf=mat("cutf","#FFD95C",.5); R,r=1.30,1.10; a=np.linspace(0,math.pi,41); k=len(a)
    def half(q,z0,z1,m): return mesh("hf",[(q*math.cos(u),q*math.sin(u),z) for z in(z0,z1) for u in a],[(i,i+1,i+1+k,i+k) for i in range(k-1)],m)
    fl=lambda x0,x1,z0,z1,m,y=.0,d=.14: box("fc",((x0+x1)/2,y+d/2,(z0+z1)/2),(abs(x1-x0),d,z1-z0),m,.02,2)
    G=[half(R,1.75,7.2,ye),half(r,1.75,7.2,yl),fl(-R,-r,1.75,7.2,cf),fl(r,R,1.75,5.05,cf),fl(r,R,5.55,7.2,cf)]; cn=lathe("cone",[(.30,.62),(.42,.62),(1.30,1.75),(1.30,1.95),(1.0,1.95),(.42,1.0),(.30,.62)],blu,48); tp=lathe("tp",[(0,1.0),(.20,1.0),(.17,.34),(.10,.22),(0,.22)],mat("brass","#E3A93E",.25,metal=.85),28); tipb=ball("tb",(0,0,.15),.14,mat("ste","#E3E9F4",.2,metal=.7,coat=.4),20); pg3=lathe("pg3",[(0,7.1),(1.06,7.1),(1.06,7.2),(1.34,7.2),(1.30,7.55),(0,7.55)],blu,44)
    gl=mat("tub","#DDEBFF",.5,spec=.05,alpha=.16); tu=lathe("tube",[(.47,1.0),(.47,6.3),(.41,6.3),(.41,1.0)],gl,36); G+=[cn,tp,tipb,pg3,tu,hoop("tr",.44,.03,mat("trm","#BFD3F2",.4),40,8)]; G[-1].rotation_euler=(math.pi/2,0,0); G[-1].location.z=6.3; ik=lathe("inkc",[(0,0),(.40,0),(.40,1.),(0,1.)],mat("inkm","#1E49D8",.25,coat=.6,emit=.12),36); G.append(ik); cut=group("cut",G); ln=mesh("line",*tube(line(0.),.07,8),mat("inkl","#1E49D8",.5)); am3=mat("air3","#8EDBFF",.35,coat=.5,emit=.55); air3=[ball("a3",(X3,0,-60),1.,am3,16) for _ in range(26)]; fr3=Friend("mint",X3-3.0,-1.3,.80,.80,hat=None)
def px(t): return -1.0+2.1*min(1.,max(0.,(t-C3)/(C4-C3)))      # where the writing pen is
def line(x1,x0=-4.2,n=150): u=np.linspace(0,1,n); x=x0+(x1-x0)*u; return np.stack([X3+x,-.0+.42*np.sin(3.1*x)*1.0,0*x+.045],1)
def out(t,T,d): u=max(0.,min(1.,(t-T)/d)); return 1-(1-u)**3
def pop_(t,T,d=.26): u=max(0.,min(1.,(t-T)/d)); return 1+1.2*(1-u)**2*(u>0) if u>0 else .01
def hmp(t,a,d): u=(t-a)/d; return math.sin(math.pi*u) if 0<u<1 else 0.
def pose(t):
    pl_=1 if t<C2 or t>=C4 else 2 if t<C3 else 3; bk=[2.4,4.9,7.4,10.3,13.1,16.0,18.8,21.9,24.6]; cl=lambda d=0.: 1. if any(abs(t-x-d)<.07 for x in bk) else 0.; end=t>=C4; sh=1 if pl_==1 else 0
    # ---- the pen with its two holes
    z=hop(t,-.17,.44,1.05)+hop(t,.34,.40,.55)+hop(t,a_+.02,.40,.7)+hop(t,cap+.1,.36,.4)+(hop(t,nin-.05,.38,.5)+hop(t,doe+.55,.36,.45)+hop(t,doe+1.0,.36,.45) if end else 0); sq=1-.09*hmp(t,.27,.16)-.06*hmp(t,.74,.14)-.06*hmp(t,a_+.42,.14); bow_=.16*hmp(t,la-.10,.55) if t<C2 else 0.
    pen.pose(t,z,sq,(0,1.1) if la-.1<t<lb else (.0,-.2) if lb<t<a_ else (0,.5),1. if not(cd<t<go) else .1,cl(),pl_==1)
    for i,(p,T) in enumerate(((pl,doe-.16),(pr,doe+.02))): u=out(t,T,.42); p.x=(-2.75,2.75)[i]*(1+1.9*(1-u)); p.pose(t,hop(t,T,.42,1.0)+hop(t,doe+.75+.2*i,.36,.4),1.,((.8,.4),(-.9,.9))[i],(1.,-.75)[i],cl(.3+.2*i),pl_==1 and end and t>T)
    for i,f in enumerate(fr): f.pose(t,None,f.see((0,0,6.0 if t<la or a_<t else 3.0 if t>lb else 6.)) if not(cd+.2<t<go-.2) else (.5*(1-2*i),.2),1. if not(cd<t<go) else .2,sum(hop(t,x+.1*i,.38,.5) for x in(.05,a_+.10,a_+.55)),[x+.3*i for x in bk],turn=(.22,-.22)[i],on=pl_==1 and not end)
    anchor("ha",(0,0,6.36*sq+z)); anchor("hb",(0,-.85,3.02*sq+z)); anchor("hr",(2.75,0,6.4)); anchor("hl",(-2.75,0,6.4))
    # ---- chewing, and the cap in the mouth
    on=pl_==2; u=max(0.,min(1.,(t-bre-.02)/.52)); w=rad(7)*math.sin(21*t)*(t<bre); dp=np.array([DP[0],DP[1],DP[2]+w]); dp/=np.linalg.norm(dp); go_=sm(t,bre-.02,.34)**1.4*8.; base=MO-.55*DP*KC+np.array([0,0,0]); q0=base+dp*2.74*KC      # open end of the cap while chewing
    M=Matrix.Translation(Vector(q0+DP*go_))@zto(-dp)@Matrix.Scale(KC,4); bg.matrix_basis=M; [show(o,on and go_<7.5) for o in bg.children]
    A0=-dp; ang=math.acos(max(-1,min(1,float(A0@DA)))); ax=np.cross(A0,DA); ax/=np.linalg.norm(ax)+1e-9; v=u*u*(3-2*u); A1=Matrix.Rotation(ang*v,3,Vector(ax))@Vector(A0); q1=MO-.62*DA*KC; pos=q0*(1-v)+q1*v+np.array([0,-.5,2.5])*math.sin(math.pi*u); cg.matrix_basis=Matrix.Translation(Vector(pos))@zto(A1)@Matrix.Scale(KC,4); [show(o,on) for o in cg.children]
    br=math.sin(3.4*(t-air_)) if t>air_ else 0.; sw=.05*(1-math.cos(3.4*(t-air_)))/2*(t>air_); gulp=hmp(t,bre+.50,.22); big_.h.scale=(1+sw,1+sw,1+sw); worry=sm(t,bre,.2)*(1-sm(t,air_+.15,.3)); big_.pose(t,(X2,0,1.80-.10*gulp),(.0,1.5) if 0<u<1 else (-.35,-.9) if t>bre else (.45,-.85),1-1.6*worry,.07*abs(math.sin(10.5*t))*(t<bre),[bre+.9,anb-.5] if t>bre else [],closed=1. if t<bre-.35 and int((t-C2)*1.1)%2==0 else 0.,on=on); show(big_.m,False)
    tip=q1+DA*2.80*KC
    for i,o in enumerate(air):
        rg=((i*.618)%1,(i*.377)%1,(i*.755)%1); S_=1.05*math.sin(3.4*(t-air_)-math.pi/2)+1.05; p=(rg[0]+S_)%1.; far=tip+DA*3.0+np.array([1.9*(rg[1]-.5),-.2,2.4*(rg[2]-.5)]); f=far*(1-p)+tip*p; f=f+(tip+DA*1.2-f)*(.30*math.sin(math.pi*p)); show(o,False); o.location=tuple(f); r=(.05+.055*rg[1])*min(1.,p*6,1)*(1.15-.5*p); o.scale=(max(.004,r),)*3
    anchor("tip",tuple(tip)); anchor("air",tuple(tip+DA*3.2)); anchor("ft",(X2,0,3.6))
    # ---- ink out, air in
    on=pl_==3; x=px(t); yw=.42*math.sin(3.1*x); cut.location=(X3+x,yw,0); [show(o,on) for o in cut.children]; L=5.35-2.35*min(1.,max(0.,(t-C3)/(C4-C3))); ik.location.z=1.0; ik.scale=(1,1,L-1.0); move(ln,tube(line(x),.07,8)[0]); show(ln,on)
    P=np.array([(3.9,-.35,5.9),(2.5,-.25,5.45),(1.45,-.12,5.30),(.88,-.12,5.45),(.72,-.12,6.1),(.60,-.10,6.72),(.22,-.10,6.86),(.02,-.12,6.5),(.0,-.16,5.9),(.0,-.16,0.)]); P[-1,2]=L+.14; P[-2,2]=max(5.9,L+.2); ds=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; n=len(air3); a0=inn-.12
    for i,o in enumerate(air3):
        d_=3.1*(t-a0)-i*.34; lp=ds[-1]; c_=d_%(.34*n) if d_>0 else -1; q=min(c_,lp); ok=on and d_>0 and c_<lp; show(o,ok); j=.06*math.sin(i*2.1); f=[float(np.interp(q,ds,P[:,k_])) for k_ in range(3)]; o.location=(X3+x+f[0],yw+f[1]-.02,f[2]+j); o.scale=((.095+.03*((i*.37)%1))*min(1.,max(.05,(lp-q)/.5)),)*3
    fr3.pose(t,None,fr3.see((X3+x,0,4.5)) if t<inn else (.9,.9),1.,hop(t,inn+.1,.38,.45),[c_+.2 for c_ in bk],turn=.35,on=on); anchor("gap",(X3+x+1.30,-.1,5.30)); anchor("nib",(X3+x,-.3,.9)); anchor("inkm",(X3+x,-.5,3.0)); anchor("a3",(X3+x+2.9,-.3,5.6))
    # ---- the camera
    if pl_==1 and not end: z_=sm(t,a_-.05,.5)*(1-0); w=8.3-1.35*z_; el=rad(30+6*z_); c=np.array([0,0,3.05+.45*z_]); yw_=.05*math.sin(t*.6)
    elif pl_==1: k=sm(t,doe-.18,.5); w=6.6+2.6*k; el=rad(36-3*k); c=np.array([0,0,4.1-.95*k]); yw_=.03*math.sin(t*.5)
    elif pl_==2: k=sm(t,air_-.15,.6); w=7.0-.9*k; el=rad(12); c=np.array([X2-.25*k,0,1.75-.10*k]); yw_=.05*math.sin(t*.5)
    else: k=sm(t,out_-.1,.5)*(1-sm(t,inn-.16,.45)); k2=sm(t,inn-.16,.5); w=8.2-2.3*k-.8*k2; el=rad(11); c=np.array([X3+.25+.0*k+.45*k2+.5*x*k,0,3.75-1.75*k+.75*k2]); yw_=.03*math.sin(t*.5)
    camera(tuple(c+28*np.array([math.sin(yw_)*math.cos(el),-math.cos(yw_)*math.cos(el),math.sin(el)])),tuple(c),w)
if __name__=="__main__": build(); run(pose)
