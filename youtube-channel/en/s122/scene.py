"""Yellow on a scale, and more and more helium balloons. Size of the bunch: balloons of 28 cm packed side by side, Yellow is about 1.4 m tall without the hat."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
import party; party.RX=-.15
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R,HS,DB,NB=.62,.70,.24,6000; STEPS=(0,10,100,1000,4000,6000); KEYS=("b10","b100","b1k","b4k","b6k"); GAP=.80; PIT=math.radians(4); COL=("#FF4657","#FFC21F","#35C46A","#3C86FF","#A85CFF","#FF78BE")
def bunch():
    """densest stacking, slightly shaken, sorted from the middle outward"""
    g=np.arange(-16,17); X,Y,Z=(v.ravel() for v in np.meshgrid(g,g,g,indexing="ij")); ok=(X+Y+Z)%2==0; P=np.stack([X,Y,Z],1)[ok]*DB*1.03/math.sqrt(2); a=.5; c,s=math.cos(a),math.sin(a); P=P@np.array([[c,-s,0],[s,c,0],[0,0,1]])@np.array([[1,0,0],[0,c,-s],[0,s,c]]); rg=np.random.default_rng(4); P=P+rg.normal(0,DB*.07,P.shape); P=P[np.argsort(np.linalg.norm(P,axis=1))][:NB]; return P,np.linalg.norm(P,axis=1)
def count(t):
    """balloons at second t: after every beat the bunch grows to the next size"""
    n=0.
    for a,b,k in zip(STEPS,STEPS[1:],KEYS): u=sm(t,Q(k)-.05,.35+.18*math.log10(b)); n=n if u==0 else (lerp(a**(1/3),b**(1/3),u))**3
    return int(round(n))
def lift(t): u=max(0,t-Q("b6k")-1.05); return .55*u*u if u<1. else .55+1.1*(u-1)
def build():
    global hero,fr,P,RD,inst,st,sc,rgs
    garden(lambda x,y:0.,15.,90,sky="#86C8FF"); P,RD=bunch(); inst=[]
    prof=[(0,-.150),(.018,-.150),(.010,-.136),(.032,-.118),(.076,-.084),(.108,-.036),(.12,.014),(.113,.058),(.088,.096),(.048,.118),(0,.125)]
    for i,c in enumerate(COL):
        q=P[i::6]; o=mesh("pts%d"%i,q,[],mat("bl%d"%i,c,.16,spec=.5,coat=.8,emit=.07)); o.instance_type="VERTS"; o.show_instancer_for_render=False; b=lathe("balloon",[(x*DB/.24,z*DB/.24) for x,z in prof],mat("bl%d"%i),18); b.parent=o; inst.append((o,np.arange(i,NB,6)))
    hero=Friend("yellow",0,0,HS+R,R,lean=0.); fr=[Friend("mint",-2.75,1.3,.5,.5,lean=.2),Friend("pink",2.75,1.3,.5,.5,lean=-.2)]
    box("scale",(0,0,HS/2),(2.5,1.7,HS),mat("sc","#F2F5FB",.35,coat=.5),.10,5); box("disp",(0,-.84,HS/2),(2.15,.06,HS*.74),mat("dispm","#0A1020",.15,coat=.9),.05,4); box("top",(0,0,HS+.01),(2.2,1.45,.05),mat("sct","#39435E",.6),.02,3)
    rgs=np.random.default_rng(9); rgs=[(math.sqrt(rgs.uniform(.02,1)),rgs.uniform(0,math.tau)) for _ in range(96)]; st=mesh("strings",*strings(np.array([0,.39,2.59]),np.array([0,.39,5.]),.3,96),mat("str","#FFFFFF",.6,emit=.15))
def strings(a,c,r,n):
    """straight threads from the hat to the lower side of the bunch"""
    D=np.linalg.norm(c-a); m=math.asin(min(.98,r/D))*.93; V=[]; F=[]; ax=(c-a)/D; e1=np.cross(ax,(0,1.,0)); e1/=np.linalg.norm(e1); e2=np.cross(ax,e1)
    for j,(f,th) in enumerate(rgs):
        ph=f*m; d=ax*math.cos(ph)+(e1*math.cos(th)+e2*math.sin(th))*math.sin(ph); b=D*math.cos(ph); L=b-math.sqrt(max(0,r*r-D*D+b*b))+.05 if j<n else .001; e=a+d*L; s=.0075; w1=np.cross(d,(0,1.,0)); w1/=np.linalg.norm(w1); w2=np.cross(d,w1)
        for q in(a,e): V+=[tuple(q+s*(w1*math.cos(u)+w2*math.sin(u))) for u in(0,2.094,4.189)]
        k=6*j; F+=[(k+i,k+(i+1)%3,k+3+(i+1)%3,k+3+i) for i in range(3)]
    return V,F
def pose(t):
    first=t<Q("b10")-.28; n=NB if first else count(t); z=9.+.9*t if first else lift(t); sw=.10*math.sin(1.4*t)*min(1,(n/1000)**.5); dx=.35*sm(z,0,6)*1.5; up=z>0; f=n/NB
    wob=.03*math.sin(t*6)*sm(f,.5,.5) if not up else 0; zc=HS+R+z+max(0,wob); hero.pose(0.,(dx,0,zc),(0,1.) if not up else (.5*math.sin(t*1.7),-.6) if t>Q("down") and not first else (.4*math.sin(t*1.9),.3),(.5 if not up else 1.) if t<Q("down")-.1 else -.7,0.,(),1. if any(abs(t-b)<.07 for b in(1.4,4.1,7.2,10.3,13.,16.5,19.)) else 0.)
    for g in hero.h.children:
        if g.name.startswith("capg"): g.rotation_euler=(-.20,0,0); g.location=(0,0,.20*hero.k)
    pom=np.array([dx,.75*hero.k,zc+2.42*hero.k]); rn=(RD[n-1]+DB*.5 if n else .05); c=pom+np.array([sw*1.5,0,GAP+rn]); W=P+c
    for o,ix in inst: V=W[ix].copy(); V[ix>=n]=(0,0,-60); move(o,V)
    V,_=strings(pom,c,max(rn*.97,.06),min(n,96)); move(st,V); show(st,n>0)
    for i,q in enumerate(fr): q.pose(t,None,q.see((0,0,min(9,3+z+3*f**.33))),1. if up else .4,sum(hop(t,Q("b6k")+1.3+k*.5+.1*i,.42,.45) for k in range(4)),[b+.6*i for b in(2.1,5.2,8.7,12.4,15.1,18.)])
    w=lerp(6.9,8.9,(n/NB)**(1/2.2)); zc_=lerp(2.55,3.75,(n/NB)**(1/2.2))+z*.97; ey=np.array([.5*math.sin(t*.25)/26,-math.cos(PIT),math.sin(PIT)]); cc=np.array([0,0,zc_]); camera(tuple(cc+ey*26),tuple(cc),w); anchor("disp",(0,-.88,HS/2)); anchor("dw",(1.07,-.88,HS/2)); anchor("top",tuple(c+np.array([0,0,rn]))); anchor("mid",tuple(c))
if __name__=="__main__": build(); run(pose)
