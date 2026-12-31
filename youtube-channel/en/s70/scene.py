"""Two square blankets (3x3 and 4x4), two straight cuts, one square of 5x5: the oldest puzzle proof of Pythagoras. Cloth plane: big one at u 0..4, small one at u 4..7, v upward."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from bedroom import *
B=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B.get(k,d)
K=1.55; EPS=.0006; M=(3,0); C1=(0,4); C2=(7,3); ANG=math.atan2(3,4)
def build():
    global T1,P1,T2,P2,R,PR,key,fill,lamp,shade,big,small,sc,ln1,ln2,bar,pin
    room(); bed(8.05,10.95); lathe("foot",[(0,-.9),(.7,-.9),(.72,-.75),(.16,-.6),(.13,.5),(0,.5)],mat("brass","#D9A441",.3,metal=.9)).location=(6.6,6.6,0); box("night",(6.7,6.6,-2.6),(3.0,2.8,3.4),mat("wal",rough=.5,tex="walnut",rep=(.5,1.),coat=.1),.1); shade=lathe("shade",[(1.15,.35),(.72,1.75)],mat("shade","#FFE2A8",.8,emit=1.6)); shade.location=(6.6,6.6,0); box("cap",(6.6,6.6,1.72),(1.3,1.3,.04),mat("shade"),.01)
    lamp=area("lamp",(5.6,5.2,3.4),(0,0,0),1.2,130,"#FFC66E"); key=area("key",(-7,-9,16),(0,0,-.5),7,1500,"#FFF1DC"); fill=area("fill",(9,-10,12),(0,1,0),9,420,"#BFD2FF")
    big=Sleeper(-1.95,5.25,1.28,"#FF7FA8","#6A3FA8",pil=(3.7,2.3,.95)); small=Sleeper(1.95,5.35,1.0,"#FFD338","#2B6FD0",pil=(3.7,2.3,.95),lean=.34)
    V,F,UV=quilt([(i,j,3+(i+j)%3) for i in range(4) for j in range(4)]+[(4+i+EPS*2,j,(i+j)%3) for i in range(3) for j in range(3)],1.,12,1.25); m=mat("quilt",rough=.95,tex="quilt",sheen=.25,spec=.15)
    T1,P1=cut("T1",V,F,UV,[(M,C1)],m); T2,P2=cut("T2",V,F,UV,[(C2,M)],m); R,PR=cut("R",V,F,UV,[(C1,M),(M,C2)],m)
    sc=Scissors(1.15); g=mat("glow","#FFE14A",emit=9.); L=lambda n,r=.075:mesh(n,*tube([(0,0,0),(1,0,0)],r,8),g); ln1,ln2,bar=L("l1"),L("l2"),L("bar",.11); pin=ball("pin",(0,0,0),.24,mat("pin","#FF4B3E",.3,coat=.5,emit=.6))
def rot(X,Y,a,px,py): c,s=math.cos(a),math.sin(a); x,y=X-px,Y-py; return px+c*x-s*y,py+s*x+c*y
def pose(t):
    side,width,mark,c1,cor1,c2,cor2,sw1,sw2,one,b33,b55,anyt,pyth,share=[Q(k) for k in("side","width","mark","c1","cor1","c2","cor2","sw1","sw2","one","b33","b55","any","pyth","share")]; end=Q("total",36.)
    fl=sm(t,side-.10,.85); a1=sm(t,sw1-.08,.85); a2=sm(t,sw2-.12,.85); al=sm(t,one-.62,.62); dn=sm(t,one-.05,.50); grab=sm(t,share+.75,.28); grab+=.0
    tilt=.10*fl*(1-dn); z=.03+1.35*fl*(1-dn); yo=lerp(-5.0,-7.2,sm(t,sw1-.1,1.1)); wv=.04*fl*(1-dn)
    def W(X,Y,H,mem=None):
        """cloth plane -> room"""
        x,y=rot(X,Y,-ANG*al,3.5,3.5); cy=lerp(yo+3.5*K,.03,al); fx=(x-3.5)*K; fy=(y-3.5)*K+cy; fz=H*K*.72
        fx=fx-2.35*grab; 
        if fl<1 and mem is not None:      # on the bed: the big one at the left, the small one over it at the right
            ix=np.where(mem,(X-5.5)*K+2.35,(X-2)*K-1.45); iy=np.where(mem,(Y-3)*K+3.55,(Y-4)*K+3.75); iz=H*K*.72+np.where(mem,.24,0.); bx,bz=bend(ix,iy,iz,-4.03,4.03); u=fl; fx,fy,fz=lerp(bx,fx,u),lerp(iy,fy,u),lerp(iz+bz,fz,u)
        elif grab>0: bx,bz=bend(np.asarray(fx,float),None,np.asarray(fz,float),-4.03,99); fx,fz=bx,fz+bz
        fz=fz+wv*(np.sin(1.1*fx+.7*fy+3.1*t)*.6+np.sin(.6*fx-1.2*fy+2.3*t)*.4); ry=fy*math.cos(tilt)-fz*math.sin(tilt); rz=fy*math.sin(tilt)+fz*math.cos(tilt)+z; return fx,ry,rz
    for o,P,a,(px,py),lf in((T1,P1,math.pi/2*a1,C1,a1),(T2,P2,-math.pi/2*a2,C2,a2),(R,PR,0,(0,0),0)):
        X,Y=rot(P[:,0],P[:,1],a,px,py); H=P[:,2]+.75*math.sin(math.pi*lf)+(.10*sm(t,sw1-.45,.3)*(1-sm(t,one-.7,.2)) if o is not R and not lf else 0); x,y,q=W(X,Y,H,P[:,0]>4+EPS); move(o,np.stack([x,y,q],1))
    p3=lambda u,v,h=.32:tuple(float(np.squeeze(k)) for k in W(np.array([u]),np.array([v]),np.array([h])))
    def line(o,a,b,u,on,r=.075):
        show(o,on and u>.01)
        if on and u>.01: A_=np.array(p3(*a)); B_=np.array(p3(*b)); move(o,tube([A_,A_+(B_-A_)*max(u,.02)],r,8)[0])
    g1,g2=sm(t,cor1-.35,.55),sm(t,cor2-.35,.55); line(ln1,M,C1,g1,t<sw1-.15); line(ln2,M,C2,g2,t<sw1-.15)
    s_=sm(t,mark-.62,.62); line(bar,(lerp(4,0,s_),-.26),(lerp(7,3,s_),-.26),sm(t,width+.12,.35),width+.1<t<cor1+.1,.12)
    pk=sm(t,mark+.02,.2); show(pin,pk>.01 and t<sw1-.15); pin.location=p3(3,0,.30); pin.scale=(pk,)*3
    # scissors: wait in the air, run along both lines, leave
    u1,u2=sm(t,cor1-.30,.85),sm(t,cor2-.30,.85); q1=lambda u:Vector(p3(lerp(M[0],C1[0],u)+.9*math.cos(ANG+math.pi/2+.0)*0,lerp(M[1],C1[1],u),.36)); q2=lambda u:Vector(p3(lerp(M[0],C2[0],u),lerp(M[1],C2[1],u),.36))
    d1=math.atan2(4,-3); d2=math.atan2(3,4); inn=sm(t,c1-.45,.55); mv=sm(t,cor2-.75,.42); out=sm(t,sw1-.42,.4); a_=Vector((math.cos(d1),math.sin(d1),0)); b_=Vector((math.cos(d2),math.sin(d2),0)); w1=q1(min(1,u1))-a_*2.2; w2=q2(min(1,u2))-b_*2.2
    show_=False; 
    if inn>0 and out<1: p=Vector((2.5,-11,4)).lerp(w1,inn).lerp(w2,mv); p=p.lerp(Vector((9,-11,4)),out); show_=True; ang=lerp(d1,d2,mv); o_=.09+(.32*abs(math.sin(math.pi*3*(u1 if mv<.5 else u2))) if 0<(u1 if mv<.5 else u2)<1 else 0); sc.pose(p,ang,o_,tilt,True)
    if not show_: sc.pose((0,0,-50),0,.1,0,False)
    # sleepers
    look=(0,-.9)
    for a,v in((0,(.5,-.5)),(1.3,(-.5,-.6)),(Q("cover")-.1,(0,-1.)),(Q("cd",99),(.7,-.3)),(Q("cd",99)+1.,(-.7,-.3)),(side,(0,-.9)),(width,(.7,-.9)),(mark,(-.1,-1.)),(cor1,(-.6,-.8)),(cor2,(.6,-.8)),(sw1,(-.3,-.7)),(sw2,(.4,-.7)),(one,(0,-.8)),(b33,(0,-.4)),(anyt,(0,-.3))):
        if t>=a: look=v
    joy=math.exp(-max(0,t-one-.4)*2.2)*abs(math.sin((t-one-.4)*9))*.4 if t>=one+.4 else 0; sl=sm(t,share-.35,.3); bl=(1.4,3.6,6.1,9.4,13.3,17.9,21.8,25.2); woke=t>share+.95
    big.pose(t,look,sl,joy,bl); small.pose(t,(-.95,-.75) if woke else look,0. if woke else sl,joy*.8+(.30*abs(math.sin((t-share-.95)*7))*math.exp(-(t-share-.95)*3) if woke else 0),[b+.35 for b in bl]+([share+1.45] if woke else []))
    dim(key,fill,lamp,shade,(big,small),.50*sl,1500,420,130,.72)
    u=t/max(1.,end); f=sm(t,side-.1,1.)*(1-sm(t,one-.2,.8)); camera((.35*math.sin(t*.25),-12.0-1.6*f,19.2+1.4*f),(0,.42-1.35*f,-.35),10.5-.35*u+2.25*f)
    anchor("s3",p3(5.5,1.5)); anchor("b4",p3(2,2)); anchor("mark",p3(3,-.1)); anchor("c1",p3(0,4)); anchor("c2",p3(7,3)); anchor("bar",p3(lerp(5.5,1.5,s_),-.5)); anchor("cen",(0,.03,.3)); anchor("small",tuple(small.h.location)); anchor("big",tuple(big.h.location)); anchor("low",(0,-3.9,.2)); anchor("right",(3.9,0,.2)); anchor("bedl",(-3.2,-2.6,.1)); anchor("bedr",(2.6,-2.2,.1))
if __name__=="__main__": build(); run(pose)
