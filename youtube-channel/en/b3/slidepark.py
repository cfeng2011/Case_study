"""Three slides side by side with friends who ride them (s114, s115). The ways come from slides.py."""
from party import *
from slides import *
RR=.46; LN=1.08; HW=.50; ZF=.34; ZC=ZF+RR; XL=-2.72      # rider; distance of the lanes, half width; height of the run-out, center height there; where the start is
MAIN={"mint":"#25B79A","yellow":"#FFB81C","pink":"#FF5C93"}; PALE={"mint":"#BFF3E4","yellow":"#FFEFC2","pink":"#FFD3E1"}
class Lane:
    def __init__(s,name,way,y,tower=True):
        s.n,s.w,s.y=name,way,y; w=way; m=mat("sl"+name,MAIN[name],.42,coat=.35); lo=mat("sp"+name,PALE[name],.5); wh=mat("slw","#FFFFFF",.5,emit=.15); bk=mat("slk","#10182E",.6); q=np.linspace(0,w.qe,260); L=[w.at(k) for k in q]; su=[(x-math.sin(a)*RR,z+ZC-math.cos(a)*RR) for x,z,a in L]
        x,z,a=L[0]; ext=[]      # the slide reaches back to the tower wall
        if a<1.2: d=(su[0][0]+RR)/math.cos(a); ext=[(su[0][0]-d*math.cos(a),su[0][1]+d*math.sin(a))]
        P=ext+su; s.su=P; body=[(-RR-.02,0)]+P+[(P[-1][0],0)]; slab("slide",[(p[0]+XL,p[1]) for p in body][::-1],2*HW,m).location.y=y; s.strip(P,-HW+.09,HW-.09,lo,.006); Pn=np.array(P); T=np.gradient(Pn,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.stack([-T[:,1],T[:,0]],1)
        for d in(-1,1): mesh("srail",*tube([(p[0]+XL+n[0]*.045,y+d*(HW-.045),p[1]+n[1]*.045) for p,n in zip(P,N)],.062,10),m)
        sq=(2*HW-.18)/4
        for a_ in range(2):
            for b in range(4): x0=W-.16+.16*a_; zs=lambda x: float(np.interp(x,[p[0] for p in su],[p[1] for p in su])); c=[(x,zs(x)) for x in np.linspace(x0,x0+.16,5)]; s.strip(c,-HW+.09+b*sq,-HW+.09+(b+1)*sq,bk if (a_+b)%2 else wh,.010)
        s.gate=box("gate",(0,0,0),(.07,.74,.60),mat("gate","#E5122B",.45,coat=.4),.03,3)
    def strip(s,P,y0,y1,m,dz):
        Pn=np.array(P,float); T=np.gradient(Pn,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; U=Pn+np.stack([-T[:,1],T[:,0]],1)*dz; V=[(x+XL,s.y+y,z) for x,z in U for y in(y0,y1)]; n=len(U); return mesh("strip",V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)],m,smooth=False)
    def center(s,q,up=0.):
        x,z,a=s.w.at(q); return np.array([x+XL+math.sin(a)*up,s.y,z+ZC+math.cos(a)*up]),a
    def doors(s,o):
        """the red gate in front of the rider; o: 0 closed .. 1 sunk into the slide"""
        (x,z,a)=s.w.at(s.w.q0); t=np.array([math.cos(a),-math.sin(a)]); n=np.array([math.sin(a),math.cos(a)]); p=np.array([x,z+ZC])+t*(RR+.045)-n*(RR-.26+.62*o); s.gate.location=(p[0]+XL,s.y,p[1]); s.gate.rotation_euler=(0,a,0); show(s.gate,o<.98)
def tower(y0,y1,top):
    wd=mat("wood2",tex="oak",rough=.55); box("tower",(XL-RR-.52,(y0+y1)/2,top/2),(1.0,y1-y0,top),wd,.07,4,.2); g=mat("tw","#FFFFFF",.5)
    for i in range(6): box("rung",(XL-RR-1.06,(y0+y1)/2,.45+i*(top-.7)/5),(.08,1.5,.10),g,.03,2)
def cushion(x,y0,y1): box("cush",(x+.26,(y0+y1)/2,.52),(.54,y1-y0,1.0),mat("cush","#7C5CFF",.8,sheen=.3),.20,6)
def flags(names,y,top,x=XL-RR-.22):
    o=[]
    for n,k in zip(names,y): P=lathe("pole",[(0,0),(.028,0),(.028,1.02),(0,1.04)],mat("pole","#F4F6FF",.35,coat=.4),14); P.location=(x,k,top); f=mesh("flag",np.zeros((24,3)),[(2*i,2*i+2,2*i+3,2*i+1) for i in range(11)],mat("fl"+n,MAIN[n],.7)); o.append((f,(x,k,top)))
    return o
def wave(fl,t):
    for i,(f,(x,y,z)) in enumerate(fl): u=np.linspace(0,1,12); move(f,[(x+.03+.66*k,y+.07*k*math.sin(6*k-5*t+i),z+1.0-.42*k*.5-.02*math.sin(5*k-4*t)+(0 if b else -.42*(1-k))) for k in u for b in(1,0)])
def ride(f,t,lane,q,v,vm,look,mood,blinks,turn=0.,up=0.,closed=0.,on=True,tilt=None):
    """puts the friend f on the lane, tilted with the slide, the hat trails behind"""
    c,a=lane.center(q,up); a=a*.86 if tilt is None else tilt; f.pose(t,tuple(c),look,mood,0.,blinks,closed,turn,on); H=Vector(f.h.location); M=Matrix.Translation(H)@Matrix.Rotation(a,4,"Y")@Matrix.Translation(-H)
    for o in [f.h,f.m]+[k for e in f.eyes for k in e[:3]]: o.matrix_basis=M@o.matrix_basis
    for g in f.h.children:
        if g.name.startswith("capg"): g.rotation_euler=(-.34,-.42*v/vm,0)
    return c,a
