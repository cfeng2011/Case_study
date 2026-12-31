"""A square of paper in ten sectors around its middle: folded in half, rolled up sector by sector, cut once, unfolded: a five-pointed star."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *; from bedroom import Scissors
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
A=2.62; R=2.42; r_=R*(3-math.sqrt(5))/2; C0=np.array([0.,-.55,.05]); DZ=.021; G=math.pi/5
ray=lambda j:math.pi/2-G*j                                        # rays 0..9 clockwise from the top; even: tip, odd: inner corner
def onsq(a): u=np.array([math.cos(a),math.sin(a)]); return u*A/np.abs(u).max()
def sector(j):
    """outline of the paper between ray j and ray j+1, starting in the middle; the star part and the rest"""
    a0,a1=ray(j),ray(j+1); u0,u1=[np.array([math.cos(a),math.sin(a)]) for a in(a0,a1)]; p0=u0*(R if j%2==0 else r_); p1=u1*(R if j%2 else r_); E_=[onsq(a0)]
    for k in range(-9,9):
        c=math.pi/4+k*math.pi/2
        if a1+1e-6<c<a0-1e-6: E_.append(np.array([math.cos(c),math.sin(c)])*A*math.sqrt(2))
    E_.append(onsq(a1)); return [np.zeros(2),p0,p1],[p0,*E_,p1]
def sheet(name,poly,mf,mb,h=.005):
    n=len(poly); V=[(*p,h) for p in poly]+[(*p,-h) for p in poly]; F=[tuple(range(n))[::-1],tuple(range(n,2*n)),*[(i,i+n,(i+1)%n+n,(i+1)%n)[::-1] for i in range(n)]]; o=mesh(name,V,F,[mf,mb],None,[0,1]+[1]*n,smooth=False); return o,np.array(V)
def place(V,j,F):
    """V: points of sector j in the flat paper; F: progress 0..1 of the five folds. Returns the folded points"""
    V=V.copy(); loc=j; lay=0
    # first the half fold: sectors 5..9 (left half) over to the right, around the vertical line
    if j>=5: V=turn(V,ray(0),F[0],.5); loc=9-j; lay=1
    n=2
    for s in range(1,5):
        if loc<s: V=turn(V,ray(s),F[s],(2+n-1)/2)
        if loc==s-1: loc=s
        n+=2
    return V
def turn(V,a,u,h,s=1):
    """rotate by 180°·u about the ray a, h layers above the mat; always up through the air"""
    if u<=0: return V
    k=np.array([math.cos(a),math.sin(a),0.]); o=np.array([0,0,h*DZ]); th=math.pi*u*s; W=V-o; c,q=math.cos(th),math.sin(th); return W*c+np.cross(k,W)*q+np.outer(W@k,k)*(1-c)+o
def build():
    global IN,OUT,ED,lineg,sc,fr,key,fill,shp,cutl
    room(wall=10.4); key,fill=lights(3500,900,size=5); board(10.4,11.8); mt=mat("matg","#17505C",.75,spec=.25); box("mat",(0,-.35,.012),(7.3,8.6,.04),mt,.02); gl=mat("matl","#2F7B87",.8)
    for i in range(-3,4): box("g",(i*1.0,-.35,.034),(.022,8.0,.004),gl)
    for i in range(-4,5): box("g",(0,-.35+i*.95,.034),(6.8,.022,.004),gl)
    pf=mat("pf","#FFB400",.62,spec=.25,sheen=.10,emit=.10); pb=mat("pb","#FFF6E3",.75,spec=.2,sheen=.1); IN=[];OUT=[];ED=[]; e_=mat("edge","#F0262E",.4,emit=.9)
    for j in range(10):
        a,b=sector(j); IN.append(sheet(f"in{j}",a,pf,pb)); OUT.append(sheet(f"out{j}",b,pf,pb)); V=tube([(*a[1],.012),(*a[2],.012)],.028,8); o=mesh(f"ed{j}",*V,e_); ED.append((o,np.array(V[0])))
    P,Q_=sector(4)[0][1:]; P,Q_=(P,Q_); d=(Q_-P)/np.linalg.norm(Q_-P); global CP,CQ,CD_; CP,CQ,CD_=P,Q_,d; cutl=mesh("cutl",*tube([(*(P-d*.55),.26),(*(Q_+d*.55),.26)],.030,8),mat("cutg","#FF3B30",emit=5.)); cutl.location=tuple(C0); sc=Scissors(1.12)
    # other shapes with straight sides
    SH=dict(house=[(-.5,-.5),(.5,-.5),(.5,.15),(0,.62),(-.5,.15)],tri=[(-.6,-.45),(.6,-.45),(0,.6)],bolt=[(-.05,.68),(.38,.68),(.12,.16),(.42,.16),(-.22,-.70),(-.02,-.10),(-.36,-.10)],fish=[(-.68,0),(-.2,.36),(.30,.10),(.62,.36),(.52,0),(.62,-.36),(.30,-.10),(-.2,-.36)],arrow=[(-.62,-.17),(.08,-.17),(.08,-.46),(.66,0),(.08,.46),(.08,.17),(-.62,.17)],cross=[(-.2,-.6),(.2,-.6),(.2,-.2),(.6,-.2),(.6,.2),(.2,.2),(.2,.6),(-.2,.6),(-.2,.2),(-.6,.2),(-.6,-.2),(-.2,-.2)],crown=[(-.6,-.42),(.6,-.42),(.66,.40),(.30,.02),(0,.52),(-.30,.02),(-.66,.40)],gem=[(-.34,.44),(.34,.44),(.64,.12),(0,-.62),(-.64,.12)],hexa=[(.6*math.cos(k*math.pi/3),.6*math.sin(k*math.pi/3)) for k in range(6)],E=[(-.42,-.6),(.42,-.6),(.42,-.28),(-.08,-.28),(-.08,-.15),(.30,-.15),(.30,.15),(-.08,.15),(-.08,.28),(.42,.28),(.42,.6),(-.42,.6)])
    PL=(("house",-2.75,2.75,"#FF5A6E",.1),("bolt",0.,3.05,"#8C6BFF",-.05),("fish",2.7,2.75,"#35C6F4",.08),("crown",-2.78,-3.45,"#FF9A3D",-.08),("gem",-.95,-3.55,"#5BD86B",.05),("cross",.95,-3.60,"#FF6AD5",.12),("arrow",2.75,-3.45,"#4F8CFF",.10)); shp=[]
    for n,x,y,c,r in PL: o,_=sheet("sh"+n,[np.array(p)*1.12 for p in SH[n]],mat("sp"+c,c,.6,spec=.25,sheen=.1),pb,.014); o.location=(x,y,.07); o.rotation_euler=(0,0,r); shp.append((o,(x,y)))
    fr=[Friend("pink",-3.1,6.5,.3,1.12),Friend("green",0,7.0,.3,1.12),Friend("purple",3.1,6.5,.3,1.12,lean=-.28)]
def pose(t):
    half,o1,o2,o3,o4,now,cutt,unf,perf,folds,ten,line,more,fac,anys,stra=[Q(k) for k in("half","o1","o2","o3","o4","now","cutt","unf","perf","folds","ten","line","more","fac","anys","stra")]; end=Q("total",30.)
    DF=.50; S1=[half-.05,o1-.12,o2-.12,o3-.12,o4-.12]; CT=cutt+.02; DC=.85; OP=unf+.02; RE=ten-.02
    F=[0.]*5
    for i in range(5):
        a=sm(t,S1[i],.72 if i==0 else DF); b=sm(t,OP+.21*(4-i),.42); c=sm(t,RE+.30*i,.50); d_=sm(t,line+1.15+.17*(4-i),.40); F[i]=a-b+c-d_
    fall=max(0.,t-(CT+DC*.92)); gone=t>CT+DC+1.35; v=max(0,min(1,(t-CT)/DC))
    n=np.array([CD_[1],-CD_[0],0.]); n=n if n@np.array([*CP,0.])>0 else -n
    for j in range(10):
        o,V=IN[j]; W=place(V,j,F); move(o,W+C0); o,V=OUT[j]; show(o,not gone)
        if not gone:
            W=place(V,j,F)
            if fall>0: q=sm(fall,0,1.0); W=W+n*(1.6*q+3.2*q*q)+np.array([0,0,.02+.25*math.sin(math.pi*min(1,fall/.9))])
            move(o,W+C0)
        o,V=ED[j]; on=(.6<t<S1[0]+.02) or t>folds+.05*j; show(o,on)
        if on: move(o,place(V,j,F)+C0)
    show(cutl,now-.05<t<CT+DC*.6)
    # scissors: from the lower right along the line, one snip
    ang=math.atan2(CD_[1],CD_[0]); e_=sm(t,now-.15,.75); out=sm(t,CT+DC+.10,.5); L=2.2*1.12; tip=CP+CD_*(-.62+v*(np.linalg.norm(CQ-CP)+1.05)); piv=tip-CD_*L*.86-CD_*3.6*(1-e_)-CD_*5.0*out; idle=t<S1[0]+.2
    if idle: sc.pose((1.15+5*sm(t,half-.55,.6),3.15,.16),math.pi*.97,.20+.10*max(0,math.sin(t*5))*(t<Q("cd")+.2),0.)
    else: sc.pose((piv[0]+C0[0],piv[1]+C0[1],.05+C0[2]+.24+.9*(1-e_)),ang,.34*(1-sm(t,CT+.05,DC*.95))+.015,0.,on=now-.2<t<CT+DC+.65)
    # friends, other shapes
    b_=(1.4,3.8,6.6,9.9,13.2,16.9,20.4,23.9,27.2); T_=(C0[0],C0[1],0) if t<S1[1] or t>OP else (1.2,-2.3,0); jy=lambda i:hop(t,perf+.05+.1*i,.42,.75)+hop(t,line+.25+.08*i,.36,.4)+hop(t,stra+.1+.1*i,.42,.6)
    for i,f in enumerate(fr): f.at=np.array([*f.p]); f.pose(t,None,f.see(T_),1.,jy(i),[b+.4*i for b in b_],turn=(.2,0,-.2)[i])
    for i,(o,(x,y)) in enumerate(shp): t0=fac+.10+.24*i; u=sm(t,t0,.32); show(o,u>.01); o.location=(x,y,.07+1.6*(1-u)); k=u*(1+.18*math.sin(math.pi*min(1,u))); o.scale=(k,k,1)
    z=sm(t,o1,2.2)*(1-sm(t,OP-.1,1.0)); q=sm(t,more,1.3); wz=sm(t,RE+.4,1.2)*(1-sm(t,line+1.1,1.0)); z=max(z,wz)
    camera((.3*math.sin(t*.25)+.72*z,-12.6-1.9*z,21.6),(.72*z,.55-2.15*z-.85*q,0.),8.5-.30*sm(t,0,4)-3.25*z+.85*q)
    P3=np.array([*CP,.3]); Q3=np.array([*CQ,.3]); anchor("cp",tuple(P3+C0)); anchor("cq",tuple(Q3+C0)); anchor("mid",tuple((P3+Q3)/2+C0+n*.75)); anchor("cen",tuple(C0))
if __name__=="__main__": build(); run(pose)
