"""race 5: 32 kilometers. A map of New York: space station, Apollo 10, Voyager 1, and the Earth brings the couch"""
from track import *
from s3 import disc
import geo
DD=32000.
def land(name,P,z,m,z0=-.05,beach=.045):
    Q_=[(x,y,z-.022) for x,y in P]; mesh("beach",*tube(Q_+Q_[:2],beach,6),mat("beach","#F6E3A8",.95)) if beach else None; return prism(name,P,z0,z,m,bev=0.)
def houses(P,n,xr,yr,seed=1,size=(.05,.11),hi=(.04,.12),z=.05,skip=None,at=None):
    """little houses, anywhere inside an outline or around points at=[(x, y, spread)]"""
    rg=np.random.default_rng(seed); V=[];F=[];M=[]; c=0
    while c<n:
        if at: a=at[c%len(at)]; x,y=a[0]+rg.normal(0,a[2]),a[1]+rg.normal(0,a[2])
        else: x,y=rg.uniform(*xr),rg.uniform(*yr)
        c+=1
        if not inside((x,y),P) or (skip and skip(x,y)): continue
        w,d,h=rg.uniform(*size),rg.uniform(*size),rg.uniform(*hi); k=len(V); V+=[(x+i*w/2,y+j*d/2,q) for q in(z-.01,z+h) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]; F+=[(k+4,k+5,k+6,k+7)]+[(k+i,k+(i+1)%4,k+4+(i+1)%4,k+4+i) for i in range(4)]; M+=[int(rg.integers(4))]*5
    mesh("hs",V,F,[mat("hs%d"%i,c_,.7) for i,c_ in enumerate(("#FFF7EA","#FFE9CC","#F0B79A","#DCE6F2"))],mi=M,smooth=False)
def bushes(P,n,xr,yr,seed=3,r=(.04,.10),z=.05,skip=None):
    rg=np.random.default_rng(seed); leaf=[mat("lf%d"%i,c,.85) for i,c in enumerate(("#3F9B4F","#55AE55","#2F8750"))]; c=0
    while c<n:
        x,y=rg.uniform(*xr),rg.uniform(*yr); c+=1
        if inside((x,y),P) and not (skip and skip(x,y)): ball("bush",(x,y,z+.01),rg.uniform(*r),leaf[int(rg.integers(3))],8,(1,1,.85))
def boat(x,y,s=.2,turn=0.): h=prism("hull",[(-1,-.3),(.6,-.3),(1.1,0),(.6,.3),(-1,.3)],0,.35,mat("hull","#FFFFFF",.5),bev=.05); a=mesh("sail",[(-.1,0,.45),(.85,0,.5),(-.1,0,2.2),(-.25,0,.5),(-.9,0,.5),(-.25,0,1.8)],[(0,1,2),(3,4,5)],mat("sail","#FFF6E4",.8,emit=.2),smooth=False); g=group("boat",[h,a]); g.location=(x,y,-.03); g.scale=(s,s,s); g.rotation_euler=(0,0,turn)
def strip(y0,y1,x0=-.0,x1=10.6,z=.16,a=.17):
    """a see-through track above a map"""
    V=[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]; mesh("strip",V,[(0,1,2,3)],mat("strip","#FFFFFF",.8,alpha=.11),smooth=False); L=[];F=[]; A=[];a_=[];B=[];b_=[]
    def q(V,F,a,b,c,d,z): k=len(V); V+=[(a,c,z),(b,c,z),(b,d,z),(a,d,z)]; F.append((k,k+1,k+2,k+3))
    for i in range(1,11): q(L,F,i-.02,i+.02,y0,y1,z+.006)
    for y in(y0,y1): q(L,F,x0,x1,y-.025,y+.025,z+.006)
    mesh("strl",L,F,mat("strw","#FFFFFF",.6,emit=.25),smooth=False); n=int(round((y1-y0)/.2)); s_=(y1-y0)/n
    for i in range(2):
        for j in range(n): (q(A,a_,-.36+.18*i,-.18+.18*i,y0+s_*j,y0+s_*(j+1),z+.008) if (i+j)%2 else q(B,b_,-.36+.18*i,-.18+.18*i,y0+s_*j,y0+s_*(j+1),z+.008))
    mesh("st1",A,a_,mat("chk1","#FFFFFF",.6,emit=.15),smooth=False); mesh("st2",B,b_,mat("chk2","#141B2C",.6),smooth=False)
def inside(p,P):
    c=False; x,y=p
    for (a,b),(d,e) in zip(P,P[1:]+P[:1]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
class Ride:
    """the Earth (or the Sun and the Earth) with the couch on top; they fall on each other one after the other (tin: seconds of landing)"""
    def __init__(s,key,D,tin,y,RE=.80,k=.60,RS=0.,z0=.2): s.E=Planet("earth"); s.S=Star("sun","#FFE27A","#FFAE1F") if RS else None; s.c=Couch(); s.go=GO[key]; s.x1=DIST[key]/D*10; s.tin=tin; s.y=y; s.R=RE; s.RS=RS; s.k=k; s.H=2*RS+2*RE; s.front=max(RE,RS); s.z0=z0; s.bar=stripe("couch",y,z0-.01,.30)
    def pose(s,t,mood=None):
        u=max(0.,min(1.,t-s.go)); x=-s.front+u*s.x1; v=t-s.go-1; rot=.12*math.exp(-5*v)*math.sin(14*v) if 0<v<1.5 else 0.; run=0<u<1; L=[land_(t,a) for a in s.tin]; kick=lambda a: 1-.13*math.exp(-7*(t-a-.45))*math.cos(17*(t-a-.45)) if t>a+.45 else 1.; z=s.z0+.05*math.sin(t*2.2); grow(s.bar,x+s.front if u>0 else 0.)
        if s.S: dz,sq,on=L[0]; sq*=kick(s.tin[1])*kick(s.tin[2]); s.S.pose(t,(x,s.y,z+dz+s.RS*sq),s.RS,(1,0),1.,on=on,sq=sq); s.S.set("#FFE27A","#FFAE1F",1.35,t*.3); z+=2*s.RS*sq
        dz,sq,on=L[-2]; sq*=kick(s.tin[-1]); s.E.pose(t+.6,(x+math.sin(rot)*s.R,s.y-.02,z+dz+s.R*.985*sq),s.R,-.4-x*.35,.18,(1,0),1.,on=on,sq=sq); z+=2*s.R*sq-.05*s.k; dz,sq,on=L[-1]; m=mood if mood is not None else (1. if t>s.go else .6)
        s.c.pose(t,x+math.sin(rot)*s.R*2,s.y-.05,z+dz,s.k,look=(.9,.1) if not run else (1,.3),mood=m,on=on,sq=sq,fly=s.go+.1 if t>s.go else None,eat=t<s.go); anchor("couch",(x,s.y,s.z0+s.H+2.1*s.k)); anchor("m_couch",(x+s.front,s.y,s.z0)); anchor("n_couch",(x-s.front,s.y,s.z0+s.H)); anchor("ride",(x+s.front+.1,s.y,s.z0+s.H*.5)); s.x=x; return x
def land_(t,t0,top=9.,d=.45):
    u=(t-t0)/d; v=t-t0-d
    if u<0: return 0.,1.,False
    if u<1: return top*(1-u*u),1.,True
    return 0.,1-.16*math.exp(-6*v)*math.cos(17*v),True
def city(name,P,park,n,hi,size,seed=2,grid=.115):
    """small houses inside an outline (units), higher around two centers"""
    rg=np.random.default_rng(seed); V=[];F=[];M=[]; xs=[p[0] for p in P]; ys=[p[1] for p in P]
    for x in np.arange(min(xs),max(xs),grid):
        for y in np.arange(min(ys),max(ys),grid):
            a,b=x+rg.uniform(-.02,.02),y+rg.uniform(-.02,.02)
            if not inside((a,b),P) or (park and inside((a,b),park)): continue
            h=hi*(.10+.9*math.exp(-((a-.25)/.38)**2)+1.0*math.exp(-((a-2.05)/.50)**2)+.22*rg.uniform(0,1))*rg.uniform(.55,1.25); w,d=rg.uniform(.55,.95)*size,rg.uniform(.55,.95)*size; k=len(V); V+=[(a+i*w/2,b+j*d/2,z) for z in(.06,.06+h) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]; F+=[(k+4,k+5,k+6,k+7)]+[(k+i,k+(i+1)%4,k+4+(i+1)%4,k+4+i) for i in range(4)]; M+=[int(rg.integers(4))]*5
    mesh(name,V,F,[mat("ct%d"%i,c,.7) for i,c in enumerate(("#F2E6CF","#E8C9A4","#BFD0E6","#DDA88C"))],mi=M,smooth=False)
def build():
    global R_,CO,C
    sky("#9CD2FF","#2E93DC",hills=False,clouds=False); m=geo.newyork(); g=mat("land","#7CC653",.95); g2=mat("land2","#8BCF5E",.95); land("nj",m["jersey"],.05,g); land("bx",m["bronx"],.05,g); land("li",m["island"],.05,g2); land("si",m["staten"],.05,g2); land("gi",m["governors"],.05,g2); land("ri",m["roosevelt"],.05,g2); land("mh",m["manhattan"],.06,mat("mh","#F7EFD9",.9)); land("cp",m["park"],.075,mat("cp","#4FAF57",.95)); city("man",m["manhattan"],m["park"],0,.42,.105)
    q=m["bronx"]; rg=np.random.default_rng(4); trees([(x,y,.10) for x,y in zip(rg.uniform(2.4,3.9,90),rg.uniform(-.2,1.4,90)) if inside((x,y),m["park"])]); strip(-2.55,2.45); nr=((-5,15),(-7,8)); [(houses(m[k],n,*nr,seed=i),bushes(m[k],n2,*nr,seed=i+9)) for i,(k,n,n2) in enumerate((("jersey",1500,800),("bronx",900,500),("island",1500,650)))]; [boat(x,y,.16,a) for x,y,a in((-1.1,-.7,.4),(-1.9,.9,2.6),(-2.6,-.4,.2),(-.9,1.5,1.2),(1.9,1.45,.5),(6.3,1.55,.45))]
    R_=[Run("iss",1.10,DD,AT["f2"]-.15,floor=.25),Run("apollo",.30,DD,AT["f4"]-.1,floor=.25),Run("voyager",-.48,DD,AT["f6"]-.1,floor=.25)]; CO=Ride("couch2",DD,(AT["f9"]+.25,Q("f_c",AT["f9"]+3.9)-.35),-1.75); W=((4.10,-.35,1.15),15.6,31,4,.004); by={r.key:r for r in R_}
    C=[(0,(3.6,.3,.1),13.5,46,0,.030),(AT["f2"]-.3,*W)]+[c for r,a,b in((by["iss"],"f2","f3"),(by["apollo"],"f4","f5"),(by["voyager"],"f6","f7")) for c in ((AT[a]-.2,(-.2,r.y,1.10),6.2,15,10,.012),(r.go-.32,*W),(r.go+1.25,(r.x1-.4,r.y,.70),7.0,24,-6,.012))]+[(AT["f8"]-.2,*W),(AT["f9"]-.15,(-.3,-1.7,1.60),8.0,12,10,.008),(CO.go-.5,*W),(CO.go+1.3,(CO.x1-CO.front,-1.75,1.10),8.0,12,-8,.012)]
def pose(t):
    [r.pose(t) for r in R_]
    CO.pose(t); marks(DD)
    for k,p in dict(battery=(0,0,.1),park=(2.95,.35,.1),parkb=(2.46,.35,.1),gwb=(5.44,1.03,.1),man=(5.0,.62,.1),yonkers=(9.0,.8,.1)).items(): anchor(k,p)
    cam(t,C)
if __name__=="__main__": build(); run(pose)
