"""Rain through a square hole in the roof; a cross-shaped board becomes the square lid with two cuts through its middle (four equal pieces, each turned half around)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
K=1.38; TH=.26; CC=np.array([0.,-2.0]); HC=np.array([0.,3.0]); SIDE=math.sqrt(5)*K; HH=SIDE/2+.03; TILT=math.atan2(1,2)
P=dict(A=[(.5,.5),(.5,1.5),(-.5,1.5),(-.5,1.0),(0.,0.),(1.0,.5)],B=[(0.,0.),(.5,-1.),(.5,-.5),(1.5,-.5),(1.5,.5),(1.0,.5)],C=[(-.5,1.0),(-.5,.5),(-1.5,.5),(-1.5,-.5),(-1.0,-.5),(0.,0.)],D=[(-1.0,-.5),(-.5,-.5),(-.5,-1.5),(.5,-1.5),(.5,-1.0),(0.,0.)])
OFF=dict(A=(.5,1.5),B=(1.5,-.5),C=(-1.5,.5),D=(-.5,-1.5))      # where the middle corner of a piece ends: the corners of the square
def cen(p):
    x=y=z=0
    for i in range(len(p)): (a,b),(c,d)=p[i],p[(i+1)%len(p)]; q=a*d-c*b; x+=(a+c)*q; y+=(b+d)*q; z+=3*q
    return np.array([x/z,y/z])
def inside(p,x,y):
    r=False; n=len(p)
    for i in range(n):
        (x0,y0),(x1,y1)=p[i],p[(i+1)%n]
        if (y0>y)!=(y1>y) and x<x0+(y-y0)*(x1-x0)/(y1-y0): r=not r
    return r
CP={k:cen(v) for k,v in P.items()}; E1=np.array([2.,1.])/math.sqrt(5); E2=np.array([-1.,2.])/math.sqrt(5)
def prism0(name,poly,c,z0,z1,m,side,uvs=.16):
    o=prism(name,poly,z0,z1,m,side,uvs,.03); d=o.data; q=np.zeros(len(d.vertices)*3,np.float32); d.vertices.foreach_get("co",q); q=q.reshape(-1,3); q[:,:2]-=c; move(o,q); return o
def build():
    global key,fill,warm,whole,PC,ln,saw,fr,rain,RX_,ringo,wat,lid
    S=reset("#4A5E86",.85,expo=.40); sh=mat("shingle","#FFFFFF",.38,"shingle",(1,1),spec=.55,coat=.35,bump=.8); w=4.6; hx,hy=HH,HH; X=[-9,-hx,hx,9]; Y=[-9.5,HC[1]-hy,HC[1]+hy,7.6]; V=[];F=[];UV=[]
    for i in range(3):
        for j in range(3):
            if i==j==1: continue
            q=[(X[i],Y[j]),(X[i+1],Y[j]),(X[i+1],Y[j+1]),(X[i],Y[j+1])]; o=len(V); V+=[(x,y,0) for x,y in q]; F.append((o,o+1,o+2,o+3)); UV+=[(x/w,y/w) for x,y in q]
    mesh("roof",V,F,sh,UV,smooth=False); wd=mat("oakd","#8F6234",.6); q=[(-hx,Y[1]),(hx,Y[1]),(hx,Y[2]),(-hx,Y[2])]; V=[(x,y,0.) for x,y in q]+[(x,y,-.42) for x,y in q]; mesh("rim",V,[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)],wd,smooth=False)
    # far side of the roof: a ridge and evening sky, a chimney
    box("ridge",(0,7.6,.05),(20,.55,.45),mat("ridge","#8E3B2A",.5,spec=.4),.16); mesh("sky",[(-30,16,-14),(30,16,-14),(30,16,16),(-30,16,16)],[(0,1,2,3)],mat("sky","#33456E",1.,emit=.55),smooth=False)
    br=mat("brick","#B4614B",.7); box("chim",(-3.35,6.0,.75),(1.5,1.3,1.7),br,.05); box("chim2",(-3.35,6.0,1.66),(1.8,1.6,.24),mat("cap_","#D8CDBB",.7),.05)
    # the room below: wooden walls, a lamp, water rising
    wl=mat("room","#C98F55",.7); wat=box("water",(0,4.4,-3.4),(7.4,7.4,.05),mat("water","#4FA3E8",.08,spec=.8,coat=.6,emit=.12),0); mesh("walls",[(-3.7,.7,-.43),(3.7,.7,-.43),(3.7,8.1,-.43),(-3.7,8.1,-.43),(-3.7,.7,-5),(3.7,.7,-5),(3.7,8.1,-5),(-3.7,8.1,-5)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],wl,smooth=False); warm=area("warm",(1.6,2.2,-.7),(0,4.6,-3.),1.6,170,"#FFD9A0")
    key,fill=area("key",(-7,-8,17),(0,0,-.5),7,2100,"#D7E4FF"),area("fill",(9,-7,13),(0,1,0),9,620,"#A9C4FF")
    oak=mat("oakw","#FFDAA0",rough=.38,tex="oak",rep=(.45,1.),spec=.45,coat=.35); sd=mat("side","#DDA763",.5); gv=mat("groove","#8A5A2B",.8); cr=[(.5,.5),(.5,1.5),(-.5,1.5),(-.5,.5),(-1.5,.5),(-1.5,-.5),(-.5,-.5),(-.5,-1.5),(.5,-1.5),(.5,-.5),(1.5,-.5),(1.5,.5)]
    whole=group("W",[prism("cross",[(x*K,y*K) for x,y in cr],0,TH,oak,sd,.16,.03)]+[box("gv",(x*K,y*K,TH+.001),(a,b,.012),gv,0) for x,y,a,b in((0,.5,K,.035),(0,-.5,K,.035),(.5,0,.035,K),(-.5,0,.035,K))]); PC={}
    for k,p in P.items():
        c=CP[k]*K; L=[prism0("pc"+k,[(x*K,y*K) for x,y in p],c,0,TH,oak,sd)]
        for (a,b),(e_,f) in(((-.5,.5),(.5,.5)),((-.5,-.5),(.5,-.5)),((.5,-.5),(.5,.5)),((-.5,-.5),(-.5,.5))):      # grooves between the five squares, piece by piece
            u=np.linspace(.002,.998,250); nx,ny=(0,.003) if b==f else (.003,0); on=[inside(p,a+(e_-a)*v+nx,b+(f-b)*v+ny) and inside(p,a+(e_-a)*v-nx,b+(f-b)*v-ny) for v in u]
            if any(on): i=[j for j,z in enumerate(on) if z]; u0,u1=u[i[0]],u[i[-1]]; m=((a+(e_-a)*(u0+u1)/2)*K-c[0],(b+(f-b)*(u0+u1)/2)*K-c[1],TH+.001); s_=(u1-u0)*K; L.append(box("gv",m,((s_,.035,.012) if b==f else (.035,s_,.012)),gv,0))
        PC[k]=group("P"+k,L)
    g=mat("glow","#FFE14A",emit=8.); ln=[mesh(f"l{i}",*tube([(0,0,0),(1,0,0)],.055,8),g) for i in range(2)]; saw=Saw(3.6)
    fr=[Friend("yellow",0,4.45,-2.35,1.08),Friend("pink",3.25,2.5,.45,.86,lean=-.28)]
    rg=np.random.default_rng(8); n=170; RX_=np.stack([rg.random(n)*12-6,rg.random(n)*17-9,rg.random(n),.52+.16*rg.random(n)],1); b=.013; V=np.zeros((n*8,3)); F=[]
    for i in range(n): o=i*8; F+=[(o,o+1,o+5,o+4),(o+1,o+2,o+6,o+5),(o+2,o+3,o+7,o+6),(o+3,o,o+4,o+7)]
    rain=mesh("rain",V,F,mat("rainm","#CFE2FF",.3,alpha=.42,emit=.9),smooth=False); F=[]; V=np.zeros((n*16,3))
    for i in range(n): o=i*16; F+=[(o+j,o+(j+1)%8,o+8+(j+1)%8,o+8+j) for j in range(8)]
    ringo=mesh("rings",V,F,mat("ringm","#E4F0FF",.4,alpha=.6,emit=.8),smooth=False)
def ground(x,y,lid_on):
    """height where a drop ends"""
    if abs(x-HC[0])<HH and abs(y-HC[1])<HH: return .10 if lid_on else -2.1
    return .02
def pose(t):
    raining,hole,only,board_,fix,cut1,cut2,four,push,perfect,both,exact,little,big,dry=[Q(k) for k in("raining","hole","only","board","fix","cut1","cut2","four","push","perfect","both","exact","little","big","dry")]; end=Q("total",32.)
    C1,D1=cut1-.05,1.15; C2,D2=cut2+.10,1.10; SP=four+.05; PU=push-.10; PD=1.75; cutd=t>=SP-.02
    # the four pieces: small gap, then out, half a turn, and together
    gap=.10*sm(t,SP,.30)*(1-sm(t,PU,.2)); u=sm(t,PU,PD); ex=1.0*math.sin(math.pi*u); mv=sm(t,big-.35,1.0); dp=sm(t,dry-.05,.22); a_=-TILT*sm(t,big-.35,.9); ce=np.array([*CC,.0])*(1-mv)+np.array([*HC,.0])*mv; ce=np.array([ce[0],ce[1],.02+1.25*sm(t,big-.6,.5)*(1-dp)-.13*dp]); sh=.03*math.sin((t-dry-.17)*38)*math.exp(-9*(t-dry-.17)) if t>dry+.17 else 0; ce[2]+=sh
    [show(o,not cutd) for o in whole.children]; whole.location=(*CC,.02)
    for k,o in PC.items():
        c=CP[k]; c1=np.array(OFF[k])-c; d=c/np.linalg.norm(c); m=(c*(1-u)+c1*u+d*(ex+gap))*K; R=np.array([[math.cos(a_),-math.sin(a_)],[math.sin(a_),math.cos(a_)]]); m=R@m; lf=.35*math.sin(math.pi*u); o.location=(ce[0]+m[0],ce[1]+m[1],ce[2]+lf); o.rotation_euler=(0,0,math.pi*u+a_); [show(q,cutd) for q in o.children]
    # cut lines: while sawing, and later as a ruler for the side of the square
    L=SIDE/2; z=TH+.05
    for i,(e_,ti,du) in enumerate(((E1,C1,D1),(E2,C2,D2))):
        w=sm(t,ti,du); on=.01<w and t<PU+.05; j=sm(t,both-.05+.25*i,.35); sl=sm(t,exact+.05,.7); q=(E2,E1)[i]*(1 if i==0 else 1)*L*sl; on2=j>0 and t<big-.6; show(ln[i],on or on2)
        if on: p0=np.array([*(CC-e_*L*(1 if i==0 else -1)),z]); p1=np.array([*(CC+e_*L*(1 if i==0 else -1)),z]); move(ln[i],tube([p0,p0+(p1-p0)*max(w,.02)],.05,8)[0])
        elif on2: p0,p1=np.array([*(CC+q-e_*L*j),z+.03]),np.array([*(CC+q+e_*L*j),z+.03]); move(ln[i],tube([p0,p1],.075,8)[0])
    t0,t1=C1-.55,C2+D2+.45
    if t0<t<t1:
        a1=math.atan2(E1[1],E1[0]); a2=math.atan2(-E2[1],-E2[0]); far=np.array([7.,-8.,3.]); S1,F1=np.array([*(CC-E1*L),TH]),np.array([*(CC+E1*L),TH]); S2,F2=np.array([*(CC+E2*L),TH]),np.array([*(CC-E2*L),TH])
        if t<C1: v=sm(t,t0,.55); p=far*(1-v)+S1*v; an=a1
        elif t<C1+D1: v=sm(t,C1,D1); p=S1+(F1-S1)*v; an=a1
        elif t<C2: v=sm(t,C1+D1,C2-C1-D1); p=F1*(1-v)+S2*v+np.array([0,0,1.1*math.sin(math.pi*v)]); d=(a2-a1+math.pi)%math.tau-math.pi; an=a1+d*v
        elif t<C2+D2: v=sm(t,C2,D2); p=S2+(F2-S2)*v; an=a2
        else: v=sm(t,C2+D2,.45); p=F2*(1-v)+far*v; an=a2
        st=.36*math.sin(t*26); dr=np.array([math.cos(an),math.sin(an),0]); saw.pose(tuple(p-dr*(1.5+st)+np.array([0,0,.06])),(0,-.16,an),True)
    else: saw.pose((0,0,-50),(0,0,0),False)
    # rain: streaks falling, rings where they land
    lid_on=t>dry+.12; n=len(RX_); V=np.zeros((n,8,3)); W=np.zeros((n,16,3)); an8=np.arange(8)/8*math.tau; b=.010; T0=14.
    for i,(x,y,ph,per) in enumerate(RX_):
        f=(t/per+ph)%1.; k=int(t/per+ph); x=(x+6+2.7*k*(1+.13*(i%7)))%12-6; y=(y+9+3.9*k*(1+.11*(i%5)))%17-9; g=ground(x,y,lid_on); zz=T0*(1-f)*1.0+g; h=.95; V[i,:4]=[(x-b,y-b,max(g,zz)),(x+b,y-b,max(g,zz)),(x+b,y+b,max(g,zz)),(x-b,y+b,max(g,zz))]; V[i,4:]=[(x-b,y-b,zz+h),(x+b,y-b,zz+h),(x+b,y+b,zz+h),(x-b,y+b,zz+h)]
        f2=(t/per+ph)%1.; x2=(RX_[i,0]+6+2.7*(k-1)*(1+.13*(i%7)))%12-6; y2=(RX_[i,1]+9+3.9*(k-1)*(1+.11*(i%5)))%17-9; g2=ground(x2,y2,lid_on); v=f2/.45
        if v<1 and g2>-1 and k>0:
            dc=np.array([x2,y2])-ce[:2]; 
            r=.03+.17*v; q=.035*(1-v); W[i,:8]=np.stack([x2+r*np.cos(an8),y2+r*np.sin(an8),0*an8+g2+.02],1); W[i,8:]=np.stack([x2+(r+q)*np.cos(an8),y2+(r+q)*np.sin(an8),0*an8+g2+.02],1)
    move(rain,V.reshape(-1,3)); move(ringo,W.reshape(-1,3))
    fl=math.exp(-9*t)*(1 if t<.09 or t>.16 else .25); key.data.energy=2100*(1+3.2*fl); warm.data.energy=170*(1+.06*math.sin(t*23)*math.sin(t*7))
    wat.location.z=-3.75+.75*sm(t,0,8.)+.03*math.sin(t*3)
    b_=(1.7,3.9,6.8,10.1,13.7,17.4,20.8,24.6,28.1,31.7); y0,p0=fr; tg=(0,2.9,3.) if t<cut1 else (*CC,.3); y0.at=np.array([0,4.45,-2.35+.10*math.sin(t*2.2)]); y0.pose(t,tuple(y0.at),y0.see((0,-6,8) if t<big-.4 else (*ce[:2],2)),(-.8 if t<perfect else 1.),hop(t,perfect+.2,.42,.5)+hop(t,big+.35,.42,.5),b_,on=t<dry+.4)
    sad=sm(t,dry+.75,.25); p0.at=np.array([*p0.p]); p0.pose(t,None,p0.see(tuple(np.array([*CC,.3])*(1-mv)+np.array([*HC,.3])*mv) if sad<.5 else (3.0,-9,9)),1.-1.9*sad,hop(t,cut2+D2+.25,.42,.45)+hop(t,perfect+.1,.42,.5)+hop(t,dry+.25,.42,.4),[b+.5 for b in b_],turn=-.22)
    camera((.3*math.sin(t*.25),-13.2,21.2),(0,.62,-.1),9.5-.35*sm(t,0,4)-.45*sm(t,both-.2,1.)*(1-sm(t,big-.5,.8))); anchor("hole",(HC[0],HC[1]-HH-.10,.1)); anchor("cross",(*CC,.4)); anchor("pink",tuple(p0.at+np.array([0,0,1.2]))); anchor("s1",(*(CC+E2*L*1.20),.4)); anchor("s2",(*(CC+E1*L*1.22),.4)); anchor("lid",tuple(ce+np.array([0,0,.3])))
    for i in range(5): x,y=((0,0),(0,1),(1,0),(0,-1),(-1,0))[i]; anchor(f"q{i}",(CC[0]+x*K,CC[1]+y*K,TH))
if __name__=="__main__": build(); run(pose)
