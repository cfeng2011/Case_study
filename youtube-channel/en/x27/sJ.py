"""Inside a bacterium: one ring of DNA is copied, the two rings are linked, tiny scissors let one of them out. And what happens when the scissors jam."""
from stage import *
from water import rnd
BL,BR=4.35,1.72
def capsule(name,m,NU=72,NV=36): return mesh(name,np.zeros(((NU+1)*NV,3)),[(i*NV+j,(i+1)*NV+j,(i+1)*NV+(j+1)%NV,i*NV+(j+1)%NV) for i in range(NU) for j in range(NV)],m),NU,NV
def skinof(L,R_,pinch,NU=72,NV=36,wob=0.,t=0.):
    """a sausage along x, half length L, radius R_, pinch 0…1 in the middle"""
    u=np.linspace(0,math.pi,NU+1); x=-np.cos(u); q=np.abs(x); X=np.sign(x)*(q*L); d=np.maximum(0,np.abs(X)-(L-R_)); rad=np.sqrt(np.maximum(1e-6,R_*R_-d*d)); rad=rad*(1-pinch*np.exp(-(X/(.55*R_))**2)); rad=rad*(1+wob*np.sin(2.1*X+3*t)); a=np.arange(NV)/NV*TAU; return np.stack([np.repeat(X,NV),(rad[:,None]*np.cos(a)).ravel(),(rad[:,None]*np.sin(a)).ravel()],1)
class Cell:
    """a friendly bacterium: see-through skin, eyes, mouth, little hairs"""
    def __init__(s,name,col="#7BE0B0"):
        s.o,s.nu,s.nv=capsule(name,mat("cell"+col,col,.12,spec=.8,coat=.9,alpha=.27,emit=.10)); s.o.visible_shadow=False; w=mat("eyew","#FFFFFF",.3,coat=.5); k=mat("eyek","#1B2030",.25,coat=.6); s.e=[ball("ew",(0,0,0),.30,w,28) for _ in (0,1)]; s.p=[ball("ep",(0,0,0),.15,k,24) for _ in (0,1)]; s.m=mesh("mouth",*tube([(0,0,0)]*14,.045,8),k); s.h=[mesh("hair",*tube([(0,0,0)]*9,.045,6),mat("cellh"+col,col,.4,emit=.25)) for _ in range(5)]; s.all=[s.o,s.m]+s.e+s.p+s.h
    def pose(s,c,L,R_,t,pinch=0.,mood=1.,look=(0,0),on=True,ex=None,k=1.,hs=-1):
        [show(o,on) for o in s.all]
        if not on: return
        c=np.asarray(c,float); move(s.o,c+k*skinof(L,R_,pinch,s.nu,s.nv,.012,t)); ex=L-1.15 if ex is None else ex
        for i in(0,1):
            e=c+k*np.array([ex+(-.36,.36)[i],-R_*.80,.58]); s.e[i].location=tuple(e); s.p[i].location=tuple(e+k*np.array([.11*look[0],-.20,.11*look[1]])); s.e[i].scale=s.p[i].scale=(k,)*3
        u=np.linspace(-1,1,14); M=np.stack([ex+.30*u,0*u-R_*.985,.02+(-.20*(1-u*u))*mood],1); move(s.m,c+k*tube(M,.045,8)[0]); v=np.linspace(0,1,9)
        for i,h in enumerate(s.h): y=(i-2)*.38; x0=hs*(L-.10-.16*abs(i-2)); w=np.stack([x0+hs*1.55*v,0*v+.1*i-.2,y*(1-.0*v)+.17*np.sin(5*v-4.5*t+i)*v],1); move(h,c+k*tube(w,.045*(1-.5*v),6)[0])
def ringP(c,rx,rz,tl,N=240,ph=0.,wig=.045,t=0.):
    """a wavy ring around c, tipped by tl about the x axis"""
    q=np.arange(N+1)/N*TAU+ph; k=1+wig*np.sin(7*q+1.3*t); x,z=rx*np.cos(q)*k,rz*np.sin(q)*k; return np.stack([c[0]+x,c[1]+z*math.sin(tl),c[2]+z*math.cos(tl)],1)
def helix(P,rad,tw,ph=0.): T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; U=np.array([0,-1.,0]); A=U-(T@U)[:,None]*T; A/=np.linalg.norm(A,axis=1)[:,None]; B=np.cross(T,A); q=np.linspace(0,TAU*tw,len(P))+ph; return P+rad*(np.cos(q)[:,None]*A+np.sin(q)[:,None]*B)
class DNA:
    """a ring of two strands that wind around each other"""
    def __init__(s,name,c1,c2,N=240): s.a=mesh(name+"a",*tube([(i*.1,0,0) for i in range(N+1)],.075,8),c1); s.b=mesh(name+"b",*tube([(i*.1,0,0) for i in range(N+1)],.075,8),c2); s.N=N
    def pose(s,P,on=True,rad=.085,tw=17,v=1.):
        show(s.a,on); show(s.b,on)
        if not on: return
        if v<1: n=max(3,int(v*(len(P)-1))); i=np.linspace(0,n,s.N+1); P=np.stack([np.interp(i,np.arange(len(P)),P[:,j]) for j in range(3)],1)
        for o,f in((s.a,0.),(s.b,math.pi)): move(o,tube(helix(P,rad,tw*v,f),.072,8)[0])
def build():
    global A,B,D1,D2,SC,PILL,FL,CUTL
    import party; room(wall=9.6,frames=False,bg="#1E6E74"); [show(o,False) for o in bpy.data.objects if o.type=="MESH"]; lights(2100,900,size=6)
    bg=mat("micro","#0F5560",.9,emit=.55); box("bg",(0,7.5,0),(40,.2,26),bg,.01); FL=[]
    cl=[mat(f"blob{i}",c,.8,emit=.45) for i,c in enumerate(("#15707A","#1A7F83","#0C4954"))]
    for i in range(34): o=ball("blob",((rnd(i,1)-.5)*26,6.2+rnd(i,2),(rnd(i,3)-.5)*15),.35+1.1*rnd(i,4),cl[i%3],24,(1,.25,1)); FL.append((o,np.array(o.location)))
    A=Cell("c0"); B=Cell("c1"); y1,y2=mat("dna1","#FFD93B",.3,coat=.6,emit=.55),mat("dna1b","#FF9A2E",.3,coat=.6,emit=.55); p1,p2=mat("dna2","#FF6FB5",.3,coat=.6,emit=.55),mat("dna2b","#D43D8E",.3,coat=.6,emit=.55); D1=DNA("d1",y1,y2); D2=DNA("d2",p1,p2); mat("sciss","#F3F6FB",.30,metal=.15,spec=.8,coat=.6,emit=.35); SC=Scissors(1.,"#FF3B4E")
    w=mat("pillw","#FFFFFF",.25,coat=.8); rd=mat("pillr","#3B82F6",.25,coat=.8); q=np.linspace(0,math.pi/2,10); prof=[(.34*math.cos(a),.42+.34*math.sin(a)) for a in q]; P_=[]
    for sg,m in((1,w),(-1,rd)): n=28; V=[(.34*math.cos(j/n*TAU),.34*math.sin(j/n*TAU),0) for j in range(n)]+[(x*math.cos(j/n*TAU),x*math.sin(j/n*TAU),sg*z) for x,z in prof for j in range(n)]; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(prof)) for j in range(n)]; P_.append(mesh("pill",V,F,m))
    PILL=group("PILL",P_)
def pose(t):
    inside,ringd,copy,linkd,split,sci,cutr,pullo,glue,anti,jam,stuck=[Q(k) for k in("inside","ringd","copy","linkd","split","sci","cutr","pullo","glue","anti","jam","stuck")]; t0,t1=SHOT["sJ"]; tug=lambda T,d=.6: math.sin(math.pi*min(1,max(0,(t-T)/d)))
    for i,(o,p) in enumerate(FL): o.location=tuple(p+np.array([.25*math.sin(t*.35+i),0,.25*math.cos(t*.3+2*i)]))
    c0=np.array([0,0,.05*math.sin(t*1.6)]); again=t>=anti-.30; u=t
    # times of the first story, and of the second one (the scissors jam)
    pull=(tug(split+.05,.7)+tug(split+.85,.7)) if not again else tug(stuck-.95,.7)+tug(stuck-.10,.8)+tug(stuck+.85,.8); free=sm(t,pullo+.10,1.1) if not again else 0.; apart=sm(t,glue+.55,1.0) if not again else 0.
    L=BL-.75*(1-sm(t,copy,1.6)) if not again else BL; zoom=pop_((t-t0-.05)/.45) if not again else pop_((t-anti+.30)/.4); gx=2.55*apart; k=max(.01,zoom)
    sad=(sm(t,split+.3,.3)*(1-sm(t,sci-.1,.3))) if not again else sm(t,jam,.3); md=1-1.9*sad
    if apart<=.30:
        pc=.30*sm(t,linkd,.8)+.22*pull+.60*max(0,min(1,(t-glue-.35)/.5)) if not again else .34+.22*pull; pc=min(.965,pc); A.pose(c0,L+.35*pull+.9*apart,BR,t,pc,md,(.3*math.sin(t*.9),.3),True,k=k); B.pose(c0,1,1,t,on=False)
    else:
        q=(apart-.30)/.70; x=(L/2+.35)+1.05*q; A.pose(c0+np.array([x,0,0]),L/2+.10,BR*.94,t,0.,1.1,(-.5,.2),True,k=k); B.pose(c0+np.array([-x,0,0]),L/2+.10,BR*.94,t,0.,1.1,(.5,.2),True,k=k)
    # the rings: first one, then its copy peels off, linked; then the yellow one is opened, the pink one slips through
    sep=sm(t,copy+.25,1.9) if not again else 1.; off=.62*sep+.10*pull; x1,x2=off,-off; y0=-.15
    out=free*(1.05 if not again else 0.); x1+=out*.85+apart*1.25; x2-=out*.85+apart*2.15
    gap=0.
    if not again: gap=sm(t,cutr+.42,.22)*(1-sm(t,glue+.05,.30))
    rx=1.22+.10*sep-.34*apart; P2=ringP(c0+np.array([x2,y0,0]),rx,1.06-.14*apart,.30+.25*sep,t=t); P1=ringP(c0+np.array([x1,y0,0]),rx,1.06-.14*apart,-.30*sep,ph=math.pi,t=t+2)      # starts on its left side
    if gap>0:      # the ends swing up and down around the gap at the left
        v=np.linspace(0,1,len(P1)); w=np.exp(-v/.075)-np.exp(-(1-v)/.075); ee=np.exp(-v/.075)+np.exp(-(1-v)/.075); P1=P1+gap*(np.stack([.30*ee,-.35*ee,-.62*w],1))
    D1.pose(c0+(P1-c0)*k); D2.pose(c0+(P2-c0)*k,t>copy+.05 or again,v=1. if t>copy+1.0 or again else max(.03,min(1,(t-copy)/1.)))
    # the scissors come, cut, wait, go
    if not again: on=sci+.05<t<glue+.95; cm=sm(t,sci+.05,.55); op=.75-.75*(1-sm(t,cutr+.48,.25) if t>cutr+.40 else 0. if t<cutr+.18 else (t-cutr-.18)/.22); op=.75 if t<cutr+.18 else max(.02,.75*(1-(t-cutr-.18)/.20)) if t<cutr+.55 else .02+.73*sm(t,cutr+.55,.3); gone=sm(t,pullo-.15,.45)
    else: on=t>anti+.1; cm=sm(t,anti+.15,.5); op=.75-.30*sm(t,jam-.1,.25)+.05*math.sin(t*30)*(jam+.3<t<jam+1.3); gone=0.
    cutp=c0+np.array([x1-rx-.02,y0-.55,0.]) if not again else c0+np.array([off-rx-.02,y0-.55,.0]); at=cutp+np.array([-.10,-.25,2.05])+np.array([-1.4,-.5,3.6])*(1-cm)+np.array([-1.2,-.4,4.2])*gone; SC.g.scale=(1.55,)*3; SC.pose(tuple(at),(math.pi/2,math.radians(82),0),op,on and gone<1)
    pl=sm(t,jam-.45,.45); [show(o,again and t>jam-.5) for o in PILL.children]; PILL.location=tuple(at+np.array([.02,-.28,-.95])+np.array([3.2,-.6,2.6])*(1-pl)); PILL.rotation_euler=(0,math.radians(90)+2.2*(1-pl),.0); PILL.scale=(.80,)*3
    c=np.array([0,0,.10]); camera(tuple(c+21.*np.array([.03*math.sin(t*.3),-math.cos(.10),math.sin(.10)])),tuple(c),12.9+1.2*apart)
if __name__=="__main__": build(); run(pose)
