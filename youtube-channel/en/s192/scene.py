"""A rope is tied to the lower pedal of a bike and pulled backward: the bike rolls backward, faster than the rope. Then the path of the pedal over the ground: it never goes back."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from bike import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
GO=Q("go",8.6); RIDE=Q("ride",11.8)-.22; PATH=Q("path_",14.6); BOT=Q("bottom",17.6); ROPE=Q("rope_",19.6); UP=Q("upper",26.)-.20; TRY=Q("tryit",24.); END=Q("total",29.); PB=Q("pull2",1e9)      # film: the upper pedal is pulled, too
P0=math.radians(24); WB=Bike.R*Bike.G; YR=-.74; GX=2.95
XB=.9      # where the bike is when the near pedal is at the bottom, in the riding part
X1,X2,X3=XB-4.5,XB+2.45,XB-1.7
def kf(t,K):
    """smooth curve through (time, value) points, flat at both ends"""
    if t<=K[0][0]: return K[0][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<b: return lerp(x,y,(t-a)/(b-a))
    return K[-1][1]
def ease(u): u=max(0.,min(1.,u)); return u*u*(3-2*u)
def bx(t):
    """where the bike is"""
    if t<RIDE: u=t-GO-.10; return -2.6*ease(u/1.75) if u>0 else .05*math.sin(9*(t-Q("pull",1.4)))*math.exp(-3*(t-Q("pull",1.4))) if t>Q("pull",1.4) else 0.
    if t<UP:
        a=PATH+.15; v=(X2-X1)/(BOT+1.55-a)      # rides in with the camera, then slowly through the picture
        if t<a: return X1-3.3*(a-t)
        if t<ROPE+.35: return X1+(X2-X1)*ease(.5*(t-a)/(BOT+1.55-a)+.25*(1-math.cos(math.pi*min(1,(t-a)/(BOT+1.55-a))))) if t<BOT+1.55 else X2
        return X2+(X3-X2)*ease((t-ROPE-.35)/(TRY-.25-ROPE-.35))
    return -2.3*ease((t-PB)/1.7) if t>PB else 0.
def p0(t): return P0 if t<RIDE else -XB/WB if t<UP else math.radians(180-26)
TR=[]      # the dots on the path of the pedal
def build():
    global bike,rope,knot,gl,dots,rider
    garden(lambda x,y:-.32,18.,60,trees=True,y1=3.6); path(-27,27); bike=Bike(); gl=Fist("#2F7BFF")
    rm=mat("rope","#FF8A1F",.8); rope=mesh("rope",*tube([(i*.2,0,0) for i in range(18)],.068,10),rm); knot=[hoop("kn",.10,.065,rm,20,8) for _ in range(3)]
    for x in(Bike.A[0],Bike.B[0]): box("mark",(x,.02,.004),(.34,1.5,.012),mat("mark","#2F7BFF",.6),.0)      # where the wheels stood
    rider=Friend("yellow",0,0,3.,.66,lean=.12)
    gd=mat("dot","#FFE45C",emit=5.); n=0
    for i in range(64): x=X1-1.2+i*.155; TR.append(x); 
    dots=[ball("dt",(0,0,-50),.085,gd,12) for _ in TR]
def trail(t):
    for x,d in zip(TR,dots):
        px,_,pz=bike.ped(x,-XB/WB); on=PATH+.05<t<UP and x<=(bx(t) if t<ROPE+.35 else min(bx(t),X2)) and x>=bx(PATH+.05)-.01
        show(d,on)
        if on: d.location=(px,-.62,pz)
def pose(t):
    x=bx(t); q=p0(t); bike.pose(x,q); P=np.array(bike.ped(x,q)); a=t<RIDE; c=t>=UP; b=not a and not c
    # rope and hand: from the pedal to the left
    on=a or c or t>ROPE-.30; e=sm(t,ROPE-.30,.5) if b else 1.; en=sm(t,-.35,.75) if a else 1.; tight=sm(t,Q("pull",1.4)-.1,.35) if a else 1. if c else e; px,py,pz=P[0],YR-.06,P[2]
    hx=(P[0] if t>GO-.2 or not a else bike.ped(0,P0)[0]+.10*(1-tight))-GX-(1-e)*3.-(1-en)*2.6; hz=.62+(.55 if c else 0.)+.04*math.sin(2*t); h=np.array([hx,py-.75,hz]); p=np.array([px,py,pz]); u=np.linspace(0,1,18)[:,None]; sag=(.05+.30*(1-tight)); R_=p+(h-p)*u; R_[:,2]-=sag*4*u[:,0]*(1-u[:,0]); R_[:,2]=np.maximum(R_[:,2],.09); move(rope,tube(R_,.068,10)[0]); show(rope,on)
    for i,k in enumerate(knot): k.location=(px,py+.07*(i-1),pz); z_=1+(.8*(1-sm(t,-.10,.40)) if a else 0.); k.scale=(1.18*z_,1,1.05*z_); show(k,on)
    gl.pose((hx-.05,py-.80,hz),0.,on)
    trail(t)
    # the rider looks at the pedal, and where it goes
    bk=(a and t>GO+.15) or (b and t>ROPE+.30); mv=(a and GO+.15<t<GO+1.9) or (b and t<TRY-.3); rider.pose(t,(x-.84+.025*math.sin(23*t)*mv,0,3.90),(-.75,-.5) if (a and not bk) or c else (-.8,-.1) if bk else (.6,-.35),(-.2 if t<GO+1.3 else 1.) if a and bk else -.1 if bk and t<TRY else 1.,hop(t,GO+1.45,.4,.45)+hop(t,TRY,.4,.5)+hop(t,TRY+.42,.34,.3),[1.1,3.6,6.6,10.9,12.9,15.9,18.8,21.6,24.9,27.3],turn=.10*math.sin(1.3*t))
    # camera
    if a: k=.50*(-2.6)*ease((t-GO-.10)/1.75) if t>GO else 0.; camera((k+.25*math.sin(.4*t),-17.,4.6),(k+.12,0,1.92),7.5)
    elif b:
        cx=XB-.70; f=sm(t,PATH-.5,1.3); k=lerp(x+.35,cx,f) if t<PATH+.8 else cx; camera((k,-17.,4.4),(k,0,2.15),lerp(7.9,10.1,sm(t,PATH-.2,1.)))
    else: k=.5*x; camera((k+.2*math.sin(t-UP),-17.,4.6),(k+.05,0,2.0),7.5)
    anchor("ped",tuple(P+np.array([0,-.3,0]))); anchor("bike",(x+.35,0,.1)); anchor("top",(x+.3,0,3.5)); anchor("gr",(x+.35,-1.8,0)); anchor("hand",tuple(h)); anchor("bot",(bike.ped(XB,-XB/WB)[0],-.6,bike.ped(XB,-XB/WB)[2]))
if __name__=="__main__": build(); run(pose)
