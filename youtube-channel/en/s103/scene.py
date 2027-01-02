"""A hanging slinky is let go in slow motion: the turns close from the top, the bottom stays where it is until the top arrives (closed turns, momentum M g t; checked with sim.cpp)."""
import sys,os,colorsys; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
N,M,W,HB,R=18,44,.27,.066,1.10; S_=2.95; L0=N*HB; Z0=2.86; G=9.81      # turns, points per turn, band, radius; stretch in units (stands for 1 m), closed length, height of the bottom
TR=math.sqrt(2/3/G); FALL=Z0/S_                                          # seconds until all turns are closed; the way down in m
def hang(x): return L0*(1-x)+S_*(1-x)**2
_x=np.linspace(0,1,2001); _t=np.sqrt(4/G*(_x**2/2-_x**3/3))
def state(r):
    """height of the turns above the table r seconds (real time) after the release; r<=0 hanging"""
    x=np.linspace(0,1,N*M+1)
    if r<=0: return Z0+hang(x),0.
    if r<TR: f=np.interp(r,_t,_x); return Z0+np.where(x<f,hang(f)+(f-x)*L0,hang(x)),f
    d=r-TR; y=max(0.,Z0-S_*(G*TR*d+G*d*d/2)); return y+L0*(1-x),1.
TL=TR+(-G*TR+math.sqrt((G*TR)**2+2*G*FALL))/G      # touches the table
def clock(t):
    """(real seconds since the release, how far the claw is open)"""
    go,arr,thats,quarter=[Q(k) for k in("go","arr","thats","quarter")]; end=Q("total",30.); A0=go+.15; A1=arr+.30; K=TR/(A1-A0)
    if t<A0: return -1.,0.
    if t<A1: return (t-A0)*K,sm(t,A0-.05,.25)
    if t<thats-.15: return min(TL+3,TR+(t-A1)*.30),1.
    FZ=_t[int(.46*2000)]                                    # back to the moment when the top is half way
    if t<thats+.75: u=sm(t,thats-.15,.9); return TL+(FZ-TL)*u,1.
    if t<quarter-.1: return FZ,1.
    if t<quarter+.55: u=sm(t,quarter-.1,.6); return FZ*(1-u)-1e-3*u,1.-u
    B0=quarter+.75; B1=Q("total",30.)-1.55
    if t<B0: return -1.,0.
    if t<B1: return (t-B0)*TR/(B1-B0),sm(t,B0-.05,.22)
    return TR+(t-B1)*.30,1.
def build():
    global slk,cl,fr,sec
    room(wall=8.4); box("wall",(0,8.6,17.6),(48,.4,14),mat("wall"),0,uvs=.14); lights(2100,760); board(13.,9.); cl=Claw(R); x=np.linspace(0,1,N*M+1); a=x*N*math.tau; prof=[(-.5,-.25),(-.5,.25),(-.34,.5),(.34,.5),(.5,.25),(.5,-.25),(.34,-.5),(-.34,-.5)]; n=len(prof)
    global CX,CY,DZ; rr_=np.array([R+p*W for p,_ in prof]); CX=np.cos(a-math.pi/2)[:,None]*rr_; CY=np.sin(a-math.pi/2)[:,None]*rr_; DZ=np.array([q*HB*.94 for _,q in prof]); F=[];mi=[]; H=24; ms=[mat(f"rb{i}","#%02X%02X%02X"%tuple(int(255*c) for c in colorsys.hsv_to_rgb(i/H,.74,1.)),.34,coat=.5,spec=.45,emit=.10) for i in range(H)]
    for i in range(N*M):
        for j in range(n): F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)); mi.append(int(i/M*3.2)%H)
    F+=[list(range(n))[::-1],[N*M*n+j for j in range(n)]]; mi+=[0,mi[-1]]; slk=mesh("slinky",np.zeros(((N*M+1)*n,3)),F,ms,mi=mi)
    fr=[Friend("yellow",0,0,.86,.86,lean=.0),Friend("mint",-2.95,3.1,1.0,1.02),Friend("pink",2.95,3.1,1.0,1.02,lean=-.26)]
def pose(t):
    r,op=clock(t); z,f=state(r); end=Q("total",30.); what,go,thats,quarter=Q("what"),Q("go"),Q("thats"),Q("quarter"); land=r>=TL; w=(r-TL)/.30 if land else 0.
    if r<0: z=z+.035*math.sin(t*2.6)*np.linspace(0,1,len(z))          # breathes a little while it hangs
    if t<1.5: z=z[0]+(z-z[0])*(1-.72*math.exp(-4.6*t)*math.cos(8.2*t))
    if land: x=np.linspace(0,1,len(z)); z=z+(1-x)*.55*abs(math.sin(7.5*w))*math.exp(-3.2*w)
    V=np.stack([CX,CY,z[:,None]+DZ[None]],-1); move(slk,V.reshape(-1,3)); zt=Z0+hang(0.); cl.pose((0,0,zt-.02),op)
    b_=(1.4,4.9,8.1,11.4,14.9,18.2,21.9); sq=.0
    for i,q in enumerate(fr):
        tg=(0,-.4,float(z[0]) if t<go else float(z[-1])+.2) if i else (0,-3.,Z0+2.2)
        jy=hop(t,Q("arr")+1.3+.1*i,.42,.5)+hop(t,end-.75+.08*i,.40,.5) if i else 0.
        mood=(1. if land else .1 if t>go-2.2 else 1.) if i else (-.5 if land and w<1.2 else 1. if land else .0 if t>what else 1.); q.pose(t,None,q.see(tg) if i or not land else (.9*math.sin(5*w)*(w<1.6),.1),mood,jy,[b+.5*i for b in b_]+([t-.05] if not i and land and w<.35 else []),turn=(0,.12,-.12)[i])
    camera((.35*math.sin(t*.2),-19.,5.4),(0,0,3.62),7.5-.3*sm(t,0,4)); anchor("bot",(0,-R-.1,float(z[-1]))); anchor("top",(0,-R-.1,float(z[0]))); anchor("botl",(-R-.1,0,float(z[-1]))); anchor("topl",(-R-.1,0,float(z[0]))); anchor("botr",(R+.1,0,Z0)); anchor("sec",(max(0.,min(TR,r)),0,0)); anchor("clk",(2.35,0,5.3))
if __name__=="__main__": build(); run(pose)
