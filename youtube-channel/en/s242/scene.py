"""A pencil pushed through a bag full of water: nothing leaks. In the magnifying glass: the long chains of the plastic move aside and close around the pencil. Then seven pencils, and then somebody pulls them out."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.10
from pencil import *; from water import Jet,Swarm,drop_m,rnd
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["strt","spil","cd","a_","chai","side","hug","past","one","nopr","seve","dry","dont","total"]
strt,spil,cd,a_,chai,side,hug,past,one,nopr,seve,dry,dont,total=[Q(k,1e6) for k in E_]
TAU=math.tau; TN=.27; AH=.275; PL=6.3; ZB,ZT,ZW=-1.15,3.60,2.45; PI0=dont+.62
def bx(z): u=np.clip((np.asarray(z,float)-ZB)/(ZT-ZB),0,1); return 1.30+.52*np.sin(np.pi*np.clip(u*1.25,0,1))**.8+.34*np.clip((u-.62)/.38,0,1)**1.4      # half width
def by(z): u=np.clip((np.asarray(z,float)-ZB)/(ZT-ZB),0,1); return .035+1.10*np.clip(np.sin(np.pi*np.clip(u/.86,0,1)),0,1)**.55*(1-.30*u)      # half depth
NA,NZ=96,46
def grid(k=1.,z1=ZT,z0=ZB):
    Z=z0+(z1-z0)*(1-np.cos(np.linspace(0,1,NZ)*np.pi))/2; a=np.arange(NA)/NA*TAU; c,s=np.cos(a),np.sin(a); e=.72; X=np.sign(c)*np.abs(c)**e; Y=np.sign(s)*np.abs(s)**1.0; return np.stack([(bx(Z)*k)[:,None]*X[None],(by(Z)*k)[:,None]*Y[None],np.repeat(Z[:,None],NA,1)],2)
FAC=[(i*NA+j,i*NA+(j+1)%NA,(i+1)*NA+(j+1)%NA,(i+1)*NA+j) for i in range(NZ-1) for j in range(NA)]
# the pencils: where they go in (right side) and out (left side), colour, when
def ends(zr,yr,zl,yl): 
    f=lambda z,y: bx(z)*(max(0.,1-min(1,abs(y)/by(z))**2)**.5)**.72
    return np.array([float(f(zr,yr)),yr,zr]),np.array([-float(f(zl,yl)),yl,zl])
PC=[(ends(.85,-.30,.55,-.30),"#FFC21F"),(ends(1.75,-.10,-.15,.10),"#F2404F"),(ends(-.20,.05,1.60,.15),"#2F7BEA"),(ends(2.02,.25,1.95,.25),"#35C48A"),(ends(-.62,-.15,-.55,-.20),"#FF7BC0"),(ends(1.22,.45,1.10,.50),"#8B5CF6"),(ends(.28,.55,.10,.55),"#FF8A3D")]
def gotime(i): return a_ if i==0 else one+.05 if i==1 else one+.55+(i-2)*(seve+.35-one-.55)/4 if i<6 else seve+.42
def skinm(): m=mat("film","#E9F6FF",.07,spec=.9,coat=.8,alpha=.13,emit=.05); return m
def build():
    global bag,wat,top,P_,hugs,fr,jets,lens,strand,macro,splashes,GB,GW,clips,big,puddle,hole
    room(wall=8.,z=-4.35,col="#8FB2F0"); lights(2300,720,size=6); area("rim",(-7,2,8),(0,0,1),5,700,"#FFFFFF"); area("front",(3,-12,3),(0,0,1),4,260,"#FFFFFF"); w=wood("cedar",sc=(5.,.4,5.)); wd=mat("bar","#E2A35F",.6); stl=mat("steel","#DCE2EA",.25,metal=.8)
    box("bar",(0,.1,4.42),(8.6,.42,.42),wd,.10); [box("post",(x,.1,.2),(.42,.42,9.1),wd,.10) for x in(-4.25,4.25)]; clips=[]
    for x in(-1.25,1.25): clips.append(group("clip",[box("c1",(x,-.16,3.72),(.34,.16,1.25),mat("clipm","#F2404F",.4,coat=.5),.05),box("c2",(x,.20,3.72),(.34,.16,1.25),mat("clipm"),.05),ring("cr",.16,.045,stl,24,8)])); clips[-1].children[2].location=(x,0,3.9); clips[-1].children[2].rotation_euler=(0,math.pi/2,0)
    GB=grid(); bag=mesh("bag",GB.reshape(-1,3),FAC,skinm()); GW=grid(.975,ZW,ZB+.03); wat=mesh("wat",GW.reshape(-1,3),FAC,mat("water","#4DB6FF",.10,spec=.5,alpha=.40,emit=.18)); a=np.arange(NA); top=mesh("wtop",GW[-1],[tuple(a)],mat("wtopm","#BDE9FF",.08,spec=.8,alpha=.62,emit=.28),smooth=False); zp=[mesh("zip",*tube([(-2.13,-.06,z),(2.13,-.06,z)],.045,8),mat("zipm",c,.35,coat=.4)) for z,c in((3.22,"#2F7BEA"),(3.08,"#6CC3FF"))]
    P_=[]; er=mat("rub","#FF8FA8",.7)
    for i,((A,B),c) in enumerate(PC):
        s=Sharp(f"p{i}",6 if i%3 else 6,AH*.93,.085,PL,mat("pc"+c,c,.32,spec=.5,coat=.5),w,TN,N=60,K=5,K2=3); s.cut(0.); show(s.g,False); s.cap=[lathe_y(f"fe{i}",[(0,PL-.02),(.30,PL-.02),(.30,PL+.42),(0,PL+.42)],stl,28),lathe_y(f"er{i}",[(0,PL+.4),(.27,PL+.4),(.27,PL+.72),(.20,PL+.82),(0,PL+.84)],er,28)]; [setattr(o,"parent",s.o) for o in s.cap]; P_.append(s)
    hm=mat("hug","#F4FBFF",.15,coat=.8,alpha=.75,emit=.25); hugs=[[mesh("hug",*tube([(.285*math.cos(a),0,.285*math.sin(a)) for a in np.linspace(0,TAU,28)[:-1]],.05,8,True),hm) for _ in range(2)] for _ in PC]
    fr=[Friend("mint",-2.72,-.15,-3.25,1.02,lean=.25),Friend("yellow",2.72,-.15,-3.25,1.02,lean=-.25)]; jets=[Jet("j%d"%i,.060) for i in range(8)]; splashes=Swarm("spl",120,drop_m()); puddle=[lathe("pud%d"%i,[(0,-4.325),(1.,-4.325),(1.,-4.318),(0,-4.312)],mat("pudm","#6CCBFF",.05,spec=.9,coat=.8,emit=.22,alpha=.85),64) for i in range(2)]
    # the magnifying glass: water behind, chains, a big pencil that comes through towards us
    macro=[]; fm=mat("rimm","#FFC93C",.3,coat=.6,metal=.2); r=ring("lens",LR,.17,fm,90,14); r.rotation_euler=(math.pi/2,0,0); h=mesh("hand",*tube([(LR*.70,0,-LR*.72),(LR*1.40,-.05,-LR*1.45)],.26,16),mat("handm","#F2404F",.4,coat=.5)); dsk=mesh("dsk",[(0,0,0)]+[(LR*math.cos(a),0,LR*math.sin(a)) for a in np.linspace(0,TAU,73)[:-1]],[(0,1+(i+1)%72,1+i) for i in range(72)],mat("wbk","#2E8FE8",.5,emit=.42),smooth=False); dsk.location=(0,.62,0); macro=[r,h,dsk]
    strand=[]; rg=np.random.default_rng(5); cols=["#EAF6FF","#BFE4FF","#FFFFFF","#9FD3FF"]
    for k in range(26): strand.append((mesh("str",*tube([(i*.1,0,0) for i in range(64)],.085,8),mat("sm%d"%(k%4),cols[k%4],.4,coat=.4,emit=.22)),k%2,(k//2-6)*.43+rg.uniform(-.07,.07),rg.uniform(.10,.26),rg.uniform(1.2,2.4),rg.uniform(0,6.28),rg.uniform(-.10,.10)))
    big=Sharp("big",6,.86,.27,7.,mat("pc#FFC21F"),w,.36,N=96,K=6,K2=3); big.cut(0.); show(big.g,False)
LR=2.75; MC=np.array([0,-3.6,1.15])
def place(s,A,B,d):
    """the pencil on the way from A to B; d = how far the tip is beyond A"""
    u=(B-A)/np.linalg.norm(B-A); y=-Vector(u); x=Vector((0,0,1)).cross(y).normalized(); z=x.cross(y)*-1; z=y.cross(x)*-1; M=Matrix((x,y,x.cross(y))).transposed().to_4x4(); M.translation=Vector(A+u*d); s.o.matrix_basis=M; return u
def pose(t):
    bl=[1.2,3.8,7.9,10.9,13.6,16.9,19.9,22.7,25.1,28.2]; mac=chai-.18<t<past+1.12
    D=np.zeros_like(GB); wet=sm(t,PI0+.1,2.6); level=ZW-1.5*wet
    for i,(s,((A,B),c)) in enumerate(zip(P_,PC)):
        g=gotime(i); L=np.linalg.norm(B-A); full=L+1.35+.10*(i%3)
        if i==0: d=-(1.05+.55*math.sin(math.pi*min(1,t/.62)))*(1-sm(t,strt-.15,.72)) if t<g-.02 else full*min(1,1.06*(1-math.exp(-7.5*(t-g+.02)))); d=d+.16*sm(t,strt+.45,.35) if t<g-.02 else max(d,.16)
        else: u=(t-g+.20)/.26; d=-5+5*min(1,max(0,u)) if t<g+.06 else full*min(1,1.06*(1-math.exp(-9*(t-g-.06))))
        out=t-PI0-.05*i; 
        if out>0: d=full-26.*out*out-3*out
        on=(i==0 or t>g-.20) and d>-7.5 and not mac; u=place(s,A,B,d); [show(o,on) for o in s.o.children]; show(s.g,False)
        inA=d>.16 and on; inB=d>L+.0 and on
        # the film gives way before the tip gets through
        for P,q,sg in((A,d if d<.2 else 0.,1),(B,(d-L+.25) if L-.25<d<L+.12 else 0.,1)):
            if q and q>0: r2=((GB-P)**2).sum(2); D+=np.exp(-r2/.16)[...,None]*u*q
        for o,P,k,sg in((hugs[i][0],A,inA,1),(hugs[i][1],B,inB,-1)):
            show(o,k and out<0); 
            if k: o.matrix_basis=Matrix.Translation(Vector(P))@s.o.matrix_basis.to_3x3().to_4x4(); p=1+.55*math.exp(-9*max(0,t-g-(0 if sg>0 else .10))); o.scale=(p,1,p)
    wob=.018*math.sin(t*3.1)+sum(.05*math.exp(-5*(t-gotime(i)))*math.sin(26*(t-gotime(i))) for i in range(7) if t>gotime(i)); K=np.array([wob*.6,0,0]); sway=(GB[...,2:]-ZT)/(ZB-ZT); off=np.concatenate([sway*wob,0*sway,0*sway],2); thin=1-.45*wet*np.clip((GB[...,2:]-level)/1.0,0,1)
    V=GB+D; V=np.concatenate([V[...,:1],V[...,1:2]*thin,V[...,2:]],2)+off; move(bag,V.reshape(-1,3)); W=grid(.975,level,ZB+.03); i0=np.clip(((W[...,2]-ZB)/(ZT-ZB)),0,1); W=W+np.concatenate([((W[...,2:]-ZT)/(ZB-ZT))*wob,0*W[...,2:],0*W[...,2:]],2); W[-1,:,2]+=.02*np.sin(6*W[-1,:,0]+t*5); move(wat,W.reshape(-1,3)); move(top,W[-1]); [show(o,True) for o in(bag,wat,top)]
    # the magnifying glass with the chains
    k=sm(t,chai-.15,.28)*(1-sm(t,past+.90,.25)); [show(o,k>.01) for o in macro]; c=MC+np.array([5.5*(1-k),0,-5.5*(1-k)]); [setattr(o,"location",tuple(c+np.array([0,.62 if o is macro[2] else 0,0]))) for o in macro]
    yt=-2.2*sm(t,side-.10,1.5)-1.5*sm(t,hug-.1,.6); R=float(np.interp(-yt-.30,[0,.90*.86/.36,9],[0,.90,.90])) if yt<0 else 0.; sq=.05*math.sin(t*9)*(t>hug)*math.exp(-1.5*max(0,t-hug))
    for o,ax,q,am,fq,ph,dy in strand:
        show(o,k>.01); h=math.sqrt(max(0.,(LR-.02)**2-q*q)); u=np.linspace(-h,h,64); v=q+am*np.sin(fq*u+ph+.5*math.sin(t*.8+ph))*(1-(u/h)**6); X,Z=(u,v) if ax else (v,u); rr=np.hypot(X,Z)+1e-6; r_=np.sqrt(rr**2+((R*1.05+.07*(R>0)+sq*R))**2)-0.; f=np.where(rr<LR-.05,(rr+(r_-rr)*np.clip(1-(rr/(LR))**3,0,1))/rr,1.); o.location=tuple(c); move(o,tube(np.stack([X*f,dy+.10*(ax*2-1)+.34*np.clip(rr/LR,0,1)**10-.38*np.exp(-(rr/ .9)**2)*(1 if 0<R<.9 else .25*(R>0)),Z*f],1),.085,8)[0])
    vis=k>.01 and R>=0 and t>side-.25; big.o.matrix_basis=Matrix.Translation(Vector(c+np.array([0,yt+.30,0])))@Matrix.Rotation(1.1*(t-side),4,'Y'); [show(o,vis and (o is not big.g)) for o in big.o.children]
    # pulled out: water from every hole, right onto the two below
    ZH=-1.75
    for i in range(8):
        (A,B),_=PC[(0,1,2,3)[i//2]]; P=A if i%2==0 else B; t0=PI0+.05*(i//2)+.10; o=jets[i]; s_=1 if i%2==0 else -1; h=P[2]; on=t>t0 and level>h+.04; vv=1.16*math.sqrt(max(.01,level-h))
        o.pose(t,(0,0,h),vv,7.5,t0 if on else 1e8,1e9,ZH)
        for q in(o.o,o.sp.o,o.bd.o): q.matrix_basis=Matrix.Translation((P[0],P[1]*.5-.10,0))@Matrix.Diagonal((s_,1,1,1))
    hit=PI0+.95; run_=t>hit; L=[];RR=[]
    if run_:
        for i in range(120): p=.45+.2*rnd(i,1); u=((t/p+rnd(i,2))%1)*p; a=rnd(i,3)*TAU; v=.5+1.5*rnd(i,4); L.append(((-2.72 if i%2 else 2.72)+(.25+.75*rnd(i,6))*math.cos(a)+v*math.cos(a)*u,-.45+.6*math.sin(a)-.5*u,-2.15+2.3*u-5.5*u*u)); RR.append(.035+.040*rnd(i,5))
    splashes.set(L,RR if L else .05,on=run_); q=sm(t,hit+.1,1.6)
    for i,o in enumerate(puddle): o.location=((-2.6,2.6)[i],-.2,.004*i); o.scale=(.2+2.0*q,.2+1.5*q,1); show(o,q>.01)
    fear=sm(t,strt+.2,.4)*(1-sm(t,a_+.55,.25)); wetf=sm(t,hit-.05,.15); ooh=sm(t,PI0+.02,.15)
    for i,f in enumerate(fr):
        s_=1-2*i; joy=sum(hop(t,a_+d+.12*i,.34,.34) for d in(.95,1.35))+sum(hop(t,gotime(k_)+.15+.05*i,.22,.14) for k_ in range(1,7)); shiver=.05*math.sin(t*46)*wetf*math.exp(-.8*max(0,t-hit)); f.pose(t,(f.p[0]+shiver,f.p[1],f.p[2]-.14*wetf),(.55*s_,.95),1.-1.9*fear-1.9*max(wetf,ooh),joy,[b_+.6*i for b_ in bl],closed=1. if (a_-.05<t<a_+.45 or hit-.02<t<hit+.9) else 0.)
    # camera
    z1=sm(t,strt-.3,1.2)*(1-sm(t,a_+.1,.6)); z2=sm(t,chai-.3,.5)*(1-sm(t,past+.82,.55)); z3=sm(t,PI0-.1,.9); w=9.2-.7*z1-2.5*z2-.2*sm(t,one,1.)+.9*z3; A=np.array([0,0,-.08])+z1*np.array([.45,0,.0])+z2*np.array([0,0,1.38])+z3*np.array([0,0,-.84]); az=math.radians((-14*(1-z2)+4*math.sin(t*.45)*(1-z2)+10*sm(t,one,2.)*(1-sm(t,dont-.4,.8))+12*z3)); el=math.radians(6); camera(tuple(A+27*np.array([math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])),tuple(A),w)
    anchor("tip",tuple(PC[0][0][0])); anchor("out",tuple(PC[0][0][1])); anchor("fr",tuple(fr[0].at)); anchor("lens",tuple(MC)); anchor("bag",(0,-1.,1.0))
if __name__=="__main__": build(); run(pose)
