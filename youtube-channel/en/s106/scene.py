"""A dollar bill folded like an S, two paper clips, pull: the clips link. The bill keeps its length all the time."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
K=.042; KC=.054; L,HT=156*K,66*K; RO=.19; M0=1.72; NS,NZ=260,6; Z0=2.35; ZT=Z0+HT      # units per mm; length and height; radius of a fold; length of the middle layer
s_=np.linspace(0,L,NS+1)
def bill(m,th=math.pi):
    """middle line seen from above: both folds m apart, each turns by the angle th (pi: folded, 0: flat)"""
    w=math.pi*RO; c=L/2; a,b=c-m/2-w/2,c+m/2+w/2; f=lambda s,q: np.clip((s-q+w/2)/w,0,1); h=th*(f(s_,a)-f(s_,b)); dx,dy=np.cos(h),np.sin(h); x=np.concatenate([[0],np.cumsum((dx[1:]+dx[:-1])/2*np.diff(s_))]); y=np.concatenate([[0],np.cumsum((dy[1:]+dy[:-1])/2*np.diff(s_))]); return np.stack([x-np.interp(c,s_,x),y-np.interp(c,s_,y)],1)
def stage(t,a,b):
    """a: the ends start to move, b: the bill is straight. returns (m, th, folds)"""
    u=max(0,min(1,(t-a)/(b-a))); u1=min(1,u/.86); m=M0*(1-u1**1.6)+.02; v=max(0,(u-.86)/.14); return m,math.pi*(1-v*v*(3-2*v)),u
def clips(m):
    """the folds push the clips to the middle"""
    xl=-m/2-RO; xa=max(-.60,xl+.08+1.5*KC); return xa,-xa
def build():
    global bl_,A_,B2,th_,bd,fr,PA
    room(wall=8.4); box("wall",(0,8.6,17.6),(48,.4,14),mat("wall"),0,uvs=.14); lights(2200,820); board(13.,10.)
    F=[];UV=[]; M=NZ+1
    for i in range(NS):
        for j in range(NZ): F.append((i*M+j,(i+1)*M+j,(i+1)*M+j+1,i*M+j+1)); UV+=[(a/NS,b/NZ) for a,b in((i,j),(i+1,j),(i+1,j+1),(i,j+1))]
    bl_=mesh("bill",np.zeros(((NS+1)*M,3)),F,twoside("billm","bill","billb"),UV); A_,PA=wireclip(KC,"#FF3B4E",RO+.08,.052); B2,_=wireclip(KC,"#FFC21F",RO+.08,.052); t_=mat("thread","#FFFFFF",.6); th_=[mesh("thr",*tube([(0,0,0),(0,0,1)],.026,8),t_) for _ in range(2)]; bd=[ball("bead",(0,0,0),.10,mat(f"bead{i}",("#FFD23F","#4FD1B5")[i],.35,coat=.5),18) for i in range(2)]
    floor(); print('chain rests at',round(ZF[0],3)); fr=[Friend("mint",-2.75,3.4,.9,.92),Friend("yellow",0,3.7,.9,.92),Friend("pink",2.75,3.4,.9,.92,lean=-.26)]
YL=-.75; ZF=[None]
def chain(t,b):
    """the two linked clips b seconds after the bill is straight: up, tumbling, down to the table, lying there. returns matrices of both"""
    u=t-b; g=17.; v0=6.2; z0=ZT+.10; zf=ZF[0] if ZF[0] is not None else 1.; T1=(v0+math.sqrt(v0*v0+2*g*(z0-zf)))/g; q=min(u,T1); z=z0+v0*q-g*q*q/2; w=max(0,u-T1); z+=.26*abs(math.sin(9*w))*math.exp(-5.5*w) if u>T1 else 0; f=min(1,u/T1); f=f*f*(3-2*f); y=YL*min(1,u/T1); R=Matrix.Rotation(-math.pi*4.25*f,4,"X")@Matrix.Rotation(.0,4,"Z"); G=Matrix.Translation((0,y,z))@Matrix.Rotation(math.pi*2*f+.18*min(1,u/T1),4,"Z")@R; o=.11
    A=G@Matrix.Rotation(math.pi/2,4,"Y")@Matrix.Translation((0,0,o)); B=G@Matrix.Rotation(math.pi/2,4,"X")@Matrix.Rotation(-math.pi/2,4,"Y")@Matrix.Translation((0,0,o)); return A,B
def floor():
    """height of the middle of the chain when its lowest wire touches the table"""
    ZF[0]=None; lo=min((M@Vector(tuple(p)))[2] for M in chain(99.,0.) for p in PA)-.052; ZF[0]=1.-lo
def pose(t):
    pull,why,look,strt,end=[Q(k) for k in("pull","why","look","strt","total")]; P0=pull+.10; P1=pull+.62; S0=strt-.15; S1=Q("intoo")+.30; tension=.10*sm(t,Q("three"),.3)+.10*sm(t,Q("two_"),.3)+.10*sm(t,Q("one_"),.3)
    if t<why+.15: a,b=P0,P1
    elif t<why+.95: u=sm(t,why+.15,.8); a,b=None,None; m,th=M0*u+.02*(1-u),math.pi*min(1,u*2.2); pu=1-u
    else: a,b=S0,S1
    if a is not None: m,th,pu=stage(t,a,b); m-=tension*(t<why and pu<=0)*(1); m=m-(.30*(1-pu) if t<why and t>=P0 else 0)*(pu<1); m=max(.02,m)
    if t<1.3: m=max(.02,m-.55*math.sin(math.pi*min(1,t/1.3))*abs(math.sin(math.pi*t/.43))**.8)
    C=bill(m,th); M=NZ+1; z=np.linspace(Z0,ZT,M); V=np.stack([np.repeat(C[:,0][:,None],M,1),np.repeat(C[:,1][:,None],M,1),np.repeat(z[None],NS+1,0)],-1); move(bl_,V.reshape(-1,3))
    linked=(a is not None and t>=b) ; back=why+.15<=t<why+.95 and pu>.55
    if linked: Ma,Mb=chain(t,b)
    elif back: Ma,Mb=chain(b_back(t,why,P1),0.)
    else:
        xa,xb=clips(m); wob=.0; Ma=Matrix.Translation((xa,-RO,ZT+.10)); Mb=Matrix.Translation((xb,RO,ZT+.10-.05*pu))@Matrix.Rotation(math.pi,4,"Z")
    A_.matrix_world=Ma; B2.matrix_world=Mb
    for i,(k,s) in enumerate(((0,-1),(NS,1))): e_=np.array([C[k,0],C[k,1],(Z0+ZT)/2]); bd[i].location=e_; move(th_[i],tube([e_,e_+np.array([s*9.,0,.35])],.026,8)[0])
    b_=(1.5,4.6,7.7,11.9,15.3,18.8,22.5); c_=np.array(Ma.translation); up=linked or back
    for i,q in enumerate(fr): s2=(hop(t,.05+.10*i,.34,.34)+hop(t,.50+.10*i,.34,.30)+hop(t,P1+.15+.1*i,.45,.5)+hop(t,end-1.1+.1*i,.42,.5)); q.pose(t,None,q.see(tuple(c_) if up else (0,0,ZT)),1. if t<Q("what") or t>P1+.1 else .1,s2,[c+.5*i for c in b_],turn=(.13,0,-.13)[i])
    KEY=[(0,(0,-15.2,11.2),(0,0,3.50),5.3),(P0-.05,(0,-15.2,11.2),(0,0,3.50),5.05),(P1-.02,(0,-18.4,8.6),(0,0,3.05),7.3),(P1+.95,(0,-18.4,8.6),(0,0,3.05),7.25),(P1+1.55,(0,-14.,8.6),(0,-.55,1.75),5.0),(why+.1,(0,-14.,8.6),(0,-.55,1.75),4.8),(look+.35,(0,-6.6,17.8),(0,-.25,4.7),4.0),(S1-.30,(0,-6.6,17.8),(0,-.25,4.7),3.8),(S1+.30,(0,-18.4,8.6),(0,0,3.05),7.3),(S1+.95,(0,-18.4,8.6),(0,0,3.05),7.3),(S1+1.6,(0,-14.,8.6),(0,-.55,1.75),5.0),(99,(0,-14.,8.6),(0,-.55,1.75),4.9)]
    for (t0,c0,g0,w0),(t1,c1,g1,w1) in zip(KEY,KEY[1:]):
        if t0<=t<t1: u=sm(t,t0,t1-t0) if t1-t0<3 else (t-t0)/(t1-t0); camera(tuple(lerp(np.array(c0),np.array(c1),u)+np.array([.3*math.sin(t*.25),0,0])),tuple(lerp(np.array(g0),np.array(g1),u)),lerp(w0,w1,u)); break
    xa,xb=clips(m); anchor("a",(xa,-RO,ZT+.1)); anchor("b",(xb,RO,ZT+.1)); anchor("la",(xa,RO*.55,ZT)); anchor("lb",(xb,-RO*.55,ZT)); anchor("fl",(-m/2-RO,RO,ZT)); anchor("fr",(m/2+RO,-RO,ZT)); anchor("c",tuple(c_))
def b_back(t,why,P1): u=(t-why-.15)/.8; return max(0.,(1-min(1,u/.45)))*1.3
if __name__=="__main__": build(); run(pose)
