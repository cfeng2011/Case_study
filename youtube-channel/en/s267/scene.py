"""The brushes along an escalator: everybody gets a free shoe polish there, but they are meant to keep feet away from the gap between the moving steps and the wall that stands still.
The escalator goes down towards the camera (30 degrees). The camera rides along with the steps, so the wall with its brush slides past; only when the steps are said to move does the camera stand still with the building."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party
from bike import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["bru","wha","oa","ob","oc","cd","go","a_","mov","wal","gap","grb","lac","fee","awa","pol","whe","total"]
bru,wha,oa,ob,oc,cd,go,a_,mov,wal,gap,grb,lac,fee,awa,pol,whe,total=[Q(k,1e6) for k in E_]
rad=math.radians; TAU=math.tau; C2,CB,CG,C4=a_-.12,mov-.14,gap-.16,pol-.14
bk=[2.9,5.1,7.9,10.3,12.7,19.9,22.4,25.2]; cl=lambda t,d=0.: 1. if any(abs(t-x-d)<.07 for x in bk) else 0.
def hmp(t,a,d): u=(t-a)/d; return math.sin(math.pi*u) if 0<u<1 else 0.
AL=rad(30); CA,SA=math.cos(AL),math.sin(AL); G=2.4; H=G*math.tan(AL); XS=2.0; GAP=.20; XW=XS+GAP; VE=.95      # depth and height of a step, half its width, gap, place of the wall, speed
inc=lambda x,u,v: (x,u*CA-v*SA,u*SA+v*CA)      # x, along the slope (up), away from the slope
def ibox(name,x0,x1,v0,v1,m,bev=0.,U=46.,u=0.): o=box(name,inc((x0+x1)/2,u,(v0+v1)/2),(x1-x0,U,v1-v0),m,bev); o.rotation_euler=(AL,0,0); return o
def stepmesh():
    """one step: ribbed tread and ribbed riser, yellow lines at the sides and at the edge"""
    p,w,d=.16,.088,.085; X=[(-XS,0.),(-XS+.17,0.)]; x=-XS+.17+p*.25
    while x+w<XS-.17: X+=[(x,d),(x,0.),(x+w,0.),(x+w,d)]; x+=p
    X+=[(XS-.17,0.),(XS,0.)]; n=len(X); R=[[(a,G+.12,-b) for a,b in X],[(a,.15,-b) for a,b in X],[(a,.03+.8*b,-b) for a,b in X],[(a,.0+.8*b,-b-.04) for a,b in X],[(a,.8*b,-H-.1) for a,b in X]]; V=[v for r in R for v in r]; F=[]; M=[]
    for k in range(4):
        for i in range(n-1): F.append((k*n+i,(k+1)*n+i,(k+1)*n+i+1,k*n+i+1)); side=i in(0,n-2); M.append(1 if (side and k<3) or k in(1,2) else 0)
    for s_ in(-1,1): b=len(V); V+=[(s_*XS,y,z) for y,z in((0,-.04),(.03,0),(G+.12,0),(G+.12,-.3),(.3,-H),(0,-H))]; F.append(tuple(range(b,b+6))[::s_]); M.append(2)
    return crisp(mesh("step",V,F,[mat("stepm","#8D99B2",.42,metal=.35,spec=.5),mat("stepy","#FFC21C",.5,coat=.2),mat("stepd","#4A5470",.6)],None,M),30)
# ---- a sneaker, toe to the south, sole on z=0
SY=np.array([.76,.70,.50,.25,0.,-.25,-.45,-.62,-.74,-.80]); SW=np.array([.13,.24,.285,.27,.26,.29,.315,.29,.20,.06]); SH=np.array([.36,.54,.60,.55,.45,.35,.29,.25,.17,.07])
def shoe(col):
    w1=mat("shoew","#FFFFFF",.5,coat=.2); c=mat("shoe"+col,col,.55,coat=.15); m=24; V=[]; F=[]; M=[]; n=len(SY)
    for y,w,h in zip(SY,SW,SH):
        for i in range(m): a=i/m*TAU; ca,sa_=math.cos(a),math.sin(a); V.append((w*math.copysign(abs(ca)**.8,ca),y,.11+(h*abs(sa_)**.75 if sa_>0 else 0.)))
    for k in range(n-1):
        for i in range(m): j=(i+1)%m; F.append((k*m+i,(k+1)*m+i,(k+1)*m+j,k*m+j)); M.append(1 if k>=6 else 0)
    F+=[tuple(range(m)),tuple((n-1)*m+i for i in range(m))[::-1]]; M+=[0,1]; up=mesh("shu",V,F,[c,w1],None,M); ol=[(x+math.copysign(.035,x),y) for x,y in [(w,y) for w,y in zip(SW,SY)]+[(-w,y) for w,y in zip(SW[::-1],SY[::-1])]]; so=prism("sole",ol,0.,.15,w1,bev=.03); o=[up,so]; hz=lambda y: .11+float(np.interp(-y,-SY,SH))
    for y in(-.02,-.17,-.32): z=hz(y); o.append(mesh("lc",*tube([(.17*q,y+.02*q,z+.015-.10*q*q) for q in np.linspace(-1,1,7)],.030,8),w1))
    for s_ in(-1,1): r=ring("bow",.085,.024,w1,20,8); r.location=(s_*.09,.06,hz(.06)+.04); r.rotation_euler=(.5,s_*.5,0); o.append(r)
    k=ring("col",.19,.05,w1,28,10); k.location=(0,.36,.66); o.append(k); return group("shoe",o)
OUT=(SW+.035)
class Rider:
    """a friend with two sneakers on step k"""
    def __init__(s,name,col,k,x,r=.85):
        s.f=Friend(name,0,0,0,r,hat=None); s.sh=[shoe(col) for _ in(0,1)]; s.lg=[mesh("leg",*tube(np.zeros((6,3))+np.arange(6)[:,None]*[0,0,.1],.13,12),mat("sock","#FFFFFF",.8)) for _ in(0,1)]; s.k,s.x,s.r=k,x,r; s.P=[None,None]
    def pose(s,t,look,mood,up=0.,feet=((0,0,0,0,0),(0,0,0,0,0)),dx=0.,closed=0.,lean=0.,on=True,turn=0.):
        """feet left and right: shift in x and y, lift, turn, tilt"""
        z0,y0=-s.k*H,-s.k*G; c=np.array([s.x+dx+lean,y0+.98,z0+.60+s.r*.92+up]); s.f.pose(t,tuple(c),look,mood,0.,(),closed,turn=turn,on=on)
        for i,(fx,fy,fz,ro,ti) in enumerate(feet):
            p=np.array([s.x+dx+(-.40 if i==0 else .40)+fx,y0+.86+fy,z0+fz+up*.9]); o=s.sh[i]; o.location=tuple(p); o.rotation_euler=(0,ti,ro); [show(q,on) for q in o.children]; a=p+np.array([-.36*math.sin(ro),.36*math.cos(ro),.55]); b=c+np.array([(-.30 if i==0 else .30),0,-s.r*.80]); move(s.lg[i],tube([a+(b-a)*u for u in np.linspace(0,1,6)],.13,12)[0]); show(s.lg[i],on); s.P[i]=(p,ro)
# ---- the brush: 2 rows of bristles, each a bent four-sided rod
class Brush:
    LB,N,SP=.56,345,.078; V0=.24
    def __init__(s):
        n=s.N*2; s.u0=np.tile(np.arange(s.N)*s.SP,2)+np.repeat([0,.5*s.SP],s.N); s.dv=np.repeat([.035,-.035],s.N); s.L=s.N*s.SP; F=[]; rng=np.random.default_rng(4); s.j=rng.uniform(-.03,.03,n); s.l=s.LB*(1+rng.uniform(-.06,.06,n))
        for i in range(n):
            b=i*20
            for k in range(4): F+=[(b+k*4+q,b+k*4+(q+1)%4,b+(k+1)*4+(q+1)%4,b+(k+1)*4+q) for q in range(4)]
            F.append((b+16,b+17,b+18,b+19))
        s.o=mesh("brist",np.zeros((n*20,3)),F,mat("bristm","#1C2138",.55,spec=.3),smooth=True)
    def pose(s,shift,shoes,lift=0.,on=True):
        show(s.o,on)
        if not on: return
        u=((s.u0+shift)%s.L)-s.L/2; v=s.V0+s.dv+lift; X0=XW-.11; dx=s.l*.985; w=np.linspace(0,1,5); e=np.zeros(len(u)); y=u*CA-(v-.06)*SA; z=u*SA+(v-.06)*CA
        for p,ro in shoes:      # does the tip meet the outline of a shoe?
            X=p[0]+OUT*math.cos(ro)-SY*math.sin(ro); Y=p[1]+OUT*math.sin(ro)+SY*math.cos(ro); k=np.argsort(Y); xs=np.interp(y,Y[k],X[k],left=-9,right=-9); hs=np.interp(y-p[1],SY[::-1],SH[::-1],left=0,right=0)+.15; hit=(z<p[2]+hs)&(z>p[2]-.05)&(X0-s.l*.985<xs); d=np.maximum(X0-xs-.012,.05); dx=np.where(hit,np.minimum(dx,d),dx)
        e=np.sqrt(np.maximum(s.l**2-dx**2,0)); k=np.where(dx<s.l*.95,1.,0.); du=e*(-.85*k)+s.j; dv=-.07*(1-k)+e*.45*k; x=X0-dx[:,None]*w; U=u[:,None]+du[:,None]*w**2; Vv=v[:,None]+dv[:,None]*w**2; r=.020*(1-.45*w); P=[]
        for a,b in((1,1),(-1,1),(-1,-1),(1,-1)): uu,vv=U+a*r,Vv+b*r; P.append(np.stack([x+0*uu,uu*CA-vv*SA,uu*SA+vv*CA],2))
        move(s.o,np.stack(P,2).reshape(-1,3))
def build():
    global rid,brush,holder,skirt,joints,bok,glow,lace,stepo,rail
    party.RX=-.42; reset("#7C63E6",.70,expo=.34); sun("sun",(.35,.75,-.75),2.5,8,"#FFF1DC"); area("fill",(-9,-10,9),(0,0,0),9,620,"#CFE0FF"); area("top",(-3,-4,12),(.5,.5,0),5,1000,"#FFFFFF")
    a=stepmesh(); stepo=[a]
    for k in range(-7,7):
        if k: o=bpy.data.objects.new("st%d"%k,a.data); put(o); o.location=(0,-k*G,-k*H); stepo.append(o)
    sk=mat("skirtm","#A9B6CC",.34,metal=.35,spec=.5); ibox("skirt",XW,XW+.14,-3.2,.98,sk); ibox("deck",XW-.03,XW+1.5,.98,1.12,mat("deck","#8895B0",.35,metal=.5,spec=.5),.05); ibox("glas",XW+.34,XW+.42,1.1,3.35,mat("glasm","#BFE3FF",.08,spec=.5,coat=.5,alpha=.16)); ibox("rail",XW+.20,XW+.56,3.30,3.58,mat("railm","#20253A",.45,spec=.4),.13); holder=ibox("hold",XW-.11,XW+.01,Brush.V0-.11,Brush.V0+.11,mat("holdm","#FF5A36",.4,coat=.3),.03)
    joints=[ibox("jo",XW-.012,XW+.01,-3.2,.98,mat("jom","#8E9AB0",.5),0,.05) for _ in range(9)]; brush=Brush(); rid=[Rider("yellow","#F2404F",0,.88),Rider("mint","#FF9A3D",-1,-.95,.82)]
    glow=[box("glow",(XS+GAP/2,-k*G+G/2+.02,-k*H-.07),(GAP-.02,G-.02,.10),mat("glowm","#FF1030",.6,emit=.9)) for k in(-2,-1,0,1,2)]; [box("slit",(XS+GAP/2,-k*G+G/2+.02,-k*H-.33),(GAP-.004,G,.50),mat("slitm","#070912",.9,spec=0.)) for k in range(-7,7)]; lace=mesh("lace",*tube(np.zeros((24,3))+np.arange(24)[:,None]*[.05,0,0],.05,8),mat("shoew")); bok=[ball("bok",(0,0,0),.5,mat("bok%d"%(i%3),("#FFE9A8","#B9A8FF","#FFC0DC")[i%3],.6,emit=1.1),28) for i in range(13)]
def pose(t):
    sh=VE*t; tr=t>=CB; demo=CG<=t<fee-.18; bl=3.2*(sm(t,CG+.02,.36)-sm(t,fee-.46,.28)) if t>=CG else 0.
    for i,o in enumerate(joints): u=((i*5.2+sh)%46.8)-23.4; o.location=inc(XW,u,-1.11)
    for i,o in enumerate(bok): r=.35+.5*((i*.618)%1); z=((i*3.1+sh*.45)%30)-9; o.location=(-11+22*((i*.377)%1),15+2*((i*.7)%1),z); o.scale=(r*1.7,)*3
    holder.location=inc(XW-.05,0,Brush.V0+bl)
    for o in glow: show(o,(CG+.1<t<fee-.25 and (t-CG)%.5<.36) or (whe-.05<t<whe+1.5 and (t-whe)%.5<.36) or t>=whe+1.5 and False)
    # ---- the three riders
    Y,MI=rid; f0=(0,0,0,0,0); rub=lambda a: (.20,.14*math.sin(TAU*1.5*t)*a,.03+.03*math.sin(TAU*1.5*t+1)*a,.42+.16*math.sin(TAU*1.5*t)*a,0.)
    up=hop(t,a_+.06,.42,.40)+hop(t,lac-.20,.3,.15)*.0; mood=1.; look=(.5,-.9); closed=cl(t); dx=0.; ft=rub(1.); lean=.05*math.sin(TAU*1.5*t)
    if t<C2: k=sm(t,wha-.1,.5); ft=rub(1-.35*k); closed=max(closed,1. if .25<t<bru+.9 else 0.); look=(.5,-.9) if t<oa else (-.2,-.5)
    elif t<CB: k=sm(t,a_,.3); ft=(.0,0.,.16*abs(math.sin((t-a_)*6))*k*(1-sm(t,a_+1.,.4)),.25*math.sin((t-a_)*6)*k,0.); look=(.3,-1.); lean=0.
    elif t<CG: ft=(0,0,0,0,0); look=(.2,-.8); lean=0.; mood=.8
    elif t<fee-.18:
        k=sm(t,grb+.25,.30)-sm(t,lac-.16,.16); j=k*math.sin(t*47); q=sm(t,lac+.22,.12); j2=q*math.sin(t*43); ft=(.44*k+.10*q+.02*j2,.02*j+.03*j2,.0,.18*k,-.0+.20*k+.03*j); mood=.6-1.6*max(k,q)-.5*sm(t,CG,.3); look=(.9,-1.); lean=.12*k+.08*q; closed=0.; dx=-.42*sm(t,lac-.16,.22)
    elif t<C4: k=sm(t,fee-.10,.25)*(1-sm(t,awa+.05,.22)); m=sm(t,awa+.05,.45); w=math.sin(TAU*4.2*t)*k; ft=(.17*k,.03*w,.0,.16*k+.07*w,0.); dx=-.62*m; up=hop(t,awa+.05,.40,.35); mood=1.; closed=max(closed,1. if fee+.1<t<awa+.1 else 0.); look=(.6,-.8) if t<awa else (-.3,-.2); lean=.03*w
    else: k=1-sm(t,whe+.10,.20); m=sm(t,whe+.18,.45); ft=rub(1.) if k>.99 else tuple(a*k for a in rub(1.)); dx=-.75*m; up=hop(t,whe+.16,.46,.55)+hop(t,whe+1.3,.4,.3); closed=max(closed,1. if C4+.2<t<whe-.35 else 0.); mood=1. if t<whe or t>whe+1. else -.8; look=(.5,-.9) if t<whe+.7 else (-.1,-.2); lean=.05*math.sin(TAU*1.5*t)*k
    Y.pose(t,look,mood,up,(f0,ft),dx,closed,lean)
    MI.pose(t,(.5,-.9) if t<awa else (.4,-.8),.9 if not(grb+.2<t<fee) else -.6,hop(t,a_+.18,.42,.35)+hop(t,awa+.25,.4,.4),closed=cl(t,.2))
    gone=bl>3.15; show(holder,not gone); brush.pose(sh,[Y.P[1]] if not demo else [],bl,not gone)
    # a loose lace: lies on the step, slips into the gap, is pulled tight
    p,ro=Y.P[1]; on=CG<=t<fee-.05; q=sm(t,lac-.05,.16); ti=sm(t,lac+.16,.12); u=np.linspace(0,1,24); A=p+np.array([.10,.05,.62]); B1=np.array([XS-.10,p[1]-.44,.05]); B2=np.array([XS+GAP/2,p[1]-.56,-.32]); M1=np.array([p[0]+.44,p[1]-.18,.06]); M2=np.array([XS-.42,p[1]-.56,.05]); E1=np.array([XS+.03,p[1]-.50,.065]); K=np.array([A,M1+(A+(E1-A)*.34-M1)*ti,M2+(A+(E1-A)*.70-M2)*ti,B1+np.array([-.14,0,0])+(E1-B1+np.array([.14,0,0]))*q,B1+(B2-B1)*q]); cu=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(K,axis=0),axis=1))]); gq=np.linspace(0,cu[-1],24); L=np.stack([np.interp(gq,cu,K[:,a]) for a in range(3)],1); L[1:-1]=(L[:-2]+2*L[1:-1]+L[2:])/4; L[1:-1]=(L[:-2]+2*L[1:-1]+L[2:])/4; L[:,1]+=.012*math.sin(t*60)*ti*np.sin(u*math.pi); move(lace,tube(L,.05,8)[0]); show(lace,on)
    # anchors
    anchor("toe",tuple(p+np.array([.30,-.62,.35]))); anchor("shoe",tuple(p+np.array([0,-.3,.5]))); anchor("gap",(XS+GAP/2,.10,-.02)); anchor("gap2",(XS+GAP/2,1.2,-.02)); anchor("wall",inc(XW,1.2,.62)); anchor("st0",(-.3,.1,0)); anchor("st1",(-.3,-2.3,-H)); anchor("br",inc(XW-.35,.35,Brush.V0+bl)); anchor("head",tuple(Y.f.at)); anchor("stp",(-1.2,-.05,-.5)); anchor("end",tuple(L[-1])); anchor("lacm",tuple(L[17]))
    # ---- the camera
    wob=.03*math.sin(t*.6)
    if t<C2: k=sm(t,1.42,.9); w=lerp(3.6,6.9,k); c=np.array([lerp(1.22,.40,k),.5,lerp(.95,.62,k)]); el=rad(22); yw=rad(-14)+wob
    elif t<CB: k=sm(t,C2,1.2); w=4.5-.35*k; c=np.array([.95,.5,1.0]); el=rad(24); yw=rad(-16)+wob
    elif t<CG: el=rad(24); yw=rad(-16); w=6.6; k=VE*(t-CB)*1.15-1.25; c=np.array([.45,.5+k*CA,.75+k*SA])
    elif t<fee-.18: k=sm(t,CG,.5); k2=sm(t,lac-.15,.4); el=rad(34); yw=rad(-20)+wob; w=3.9-.5*k-.6*k2; c=np.array([1.55+.08*k2,.45,.62-.10*k2])
    elif t<C4: k=sm(t,awa,.7); el=rad(26); yw=rad(-16)+wob; w=3.9+1.5*k; c=np.array([1.45-.65*k,.5,.72+.35*k])
    else: k=sm(t,whe-.15,.5)-sm(t,whe+1.15,.7); el=rad(24+10*k); yw=rad(-16-4*k)+wob; w=4.8-1.1*k+.9*sm(t,whe+1.15,.7); c=np.array([1.0+.28*k-.25*sm(t,whe+1.15,.7),.5,.95-.25*k])
    camera(tuple(c+28*np.array([math.sin(yw)*math.cos(el),-math.cos(yw)*math.cos(el),math.sin(el)])),tuple(c),w)
if __name__=="__main__": build(); run(pose)
