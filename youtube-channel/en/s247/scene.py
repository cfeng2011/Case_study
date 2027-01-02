"""Why a pencil has six sides: out of the same board (two glued slats) come about eight round pencils, but nine with six sides, because flat sides lie against each other (corners up and down, as in the drawing of US patent 6,179,502, fig. 1B)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.50
from pencil import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["sixn","rolw","cd","go","a_","save","cutb","onebo","eigh","sixs","nine","free","stil","total"]
sixn,rolw,cd,go,a_,save,cutb,onebo,eigh,sixs,nine,free,stil,total=[Q(k,1e6) for k in E_]
TAU=math.tau; BW=7.6; L=2.75; TB=1.06; ZC=TB/2+.02; YC=(1.50,-1.95); N=(8,9); PI_=(BW/8,BW/9); RR=.45; W6=.80; RH=W6/math.sqrt(3); RG=.15; BIG=1.42
TB0=save+.85; C1=(cutb+.85,max(cutb+2.2,eigh-.05)); C2=(sixs-.55,nine-.06)      # when the two cutters run
circ=lambda r,n=44:[(r*math.cos(TAU*i/n),r*math.sin(TAU*i/n)) for i in range(n)]
hexa=lambda r:[(r*math.cos(math.pi/2+TAU*i/6),r*math.sin(math.pi/2+TAU*i/6)) for i in range(6)]
def skin(name,P,l,m,k=1.025): n=len(P); V=[(x*k,y,z*k) for x,z in P for y in(0,l)]; return crisp(mesh(name,V,[(2*i,2*i+1,2*((i+1)%n)+1,2*((i+1)%n)) for i in range(n)],m),25)
def pencil(name,P,l,w,gr,sm_,half_w,paint,rg=RG,flat=False):
    """the front end is at y=-l/2; returns group and paint (the paint grows from the front)"""
    b=slab(name+"b",P,l-.03,w,0); ld=lathe_y(name+"l",[(0,-l/2-.014),(rg,-l/2-.014),(rg,l/2+.012),(0,l/2+.012)],gr,22); se=box(name+"s",(0,-l/2+.009,0),(2*half_w-.02,.018,.022),sm_,0); sk=skin(name+"k",P,l-.07,paint); sk.location=(0,-l/2+.035,0); return group(name,[b,ld,se,sk]),sk
def xs(k): return [(i-(N[k]-1)/2)*PI_[k] for i in range(N[k])]
def build():
    global big,pens,skins,boards,seams,cutters,fr,chips
    room(wall=9.6,col="#FFFFFF",wtex="wall",frames=False); lights(2600,720,size=5); board(10.4,8.6); w=wood("cedar",sc=(5.,.4,5.)); gr=graphite(); sm_=mat("seam","#8A4F22",.8); st=mat("steel","#DCE2EA",.26,metal=.72,spec=.6); red=mat("pr","#F2404F",.35,spec=.5,coat=.5); yel=mat("py","#FFC21F",.35,spec=.5,coat=.5)
    LB=4.3; big=[pencil("bigr",circ(RR*BIG,64),LB,w,gr,sm_,RR*BIG,red,.22),pencil("bigh",hexa(RH*BIG*1.05),LB,w,gr,sm_,W6*BIG*1.05/2,yel,.22)]
    pens=[[pencil(f"r{i}",circ(RR),L,w,gr,sm_,RR,red) for i in range(8)],[pencil(f"h{i}",hexa(RH),L,w,gr,sm_,W6/2,yel) for i in range(9)]]
    boards=[box("bd%d"%k,(0,YC[k],ZC),(BW,L,TB),w,.012) for k in(0,1)]; seams=[box("bs%d"%k,(0,YC[k]-L/2-.002,ZC),(BW+.01,.012,.022),sm_,0) for k in(0,1)]
    tx=lambda o:setattr(o,"rotation_euler",(0,math.pi/2,0)) or o; RC=1.12; ra=mat("cutr","#3B6FE0",.4,coat=.4); cutters=[]
    for k in(0,1):
        pr=[(0,-BW/2-.06),(RC-.10,-BW/2-.06)]; h=(lambda d:math.sqrt(max(0.,RR*RR-d*d))) if k==0 else (lambda d:RH-abs(d)*math.tan(math.pi/6))
        for x in xs(k): p2=PI_[k]/2; pr+=[(RC-.02,x-p2)]+[(RC-h(d)-.03,x+d) for d in np.linspace(-p2+.03,p2-.03,13)]+[(RC-.02,x+p2)]
        pr+=[(RC-.10,BW/2+.06),(0,BW/2+.06)]; cutters.append(group("cut%d"%k,[tx(lathe("vc",pr,st,48)),tx(lathe("ax",[(0,-4.3),(.15,-4.3),(.15,4.3),(0,4.3)],ra,20))]+[box("kn",(x,(RC-.20)*math.cos(q*TAU/9),(RC-.20)*math.sin(q*TAU/9)),(PI_[k]*.20,.07,.07),mat("dark","#232B40",.5),0) for x in xs(k) for q in range(9)]))
    chips=[box("ch%d"%i,(0,0,0),(.16,.05,.10),w,0) for i in range(70)]
    fr=[Friend("mint",-2.35,5.6,.40,1.25,hat=None,lean=.1),Friend("orange",2.35,5.6,.40,1.25,hat=None,lean=-.2)]
def showg(g,on): [show(o,on) for o in g.children]
def tumble(t,hb,n=2,T=.86):
    """rolls over n of six sides into its place: x, height, angle still to go"""
    p=n*(1-(1-min(1.,max(0.,t/T)))**1.35); k=min(n,int(p)); f=(p-k)*TAU/6; side=2*hb*math.tan(math.pi/6); R=side; x=-side*(n-k)
    return (x+side/2+R*math.sin(f-math.pi/6),R*math.cos(f-math.pi/6)-hb,-(n-k)*TAU/6+f) if k<n else (0.,0.,0.)
def pose(t):
    bl=[1.5,4.4,8.3,11.6,15.1,18.4,21.3]
    # the two big pencils of the question
    gone=sm(t,TB0-.50,.50); r_=RR*BIG; u=max(0.,t-(rolw+.30)); s=.5*5.2*u*u; inn=1.9*(1-min(1.,t/.95))**2*(t<.95); x=1.55+s+inn; fall=max(0.,x-5.35); g,_=big[0]; on=x<8.5 and t<go; g.location=(x,-.35,r_+.012-1.3*fall*fall); g.rotation_euler=(0,(s+inn)/r_+.25*math.sin(2*(t-.95))*(u<=0)*(t>.95),0); showg(g,on)
    g,_=big[1]; wb=t-(rolw+.34); rock=.26*math.exp(-3.4*wb)*abs(math.sin(7.5*wb)) if wb>0 else 0.; cx=-1.45*(1-sm(t,rolw+.9,.7)); hb=W6*BIG*1.05/2; tx_,tz_,tr_=tumble(t,hb) if t<.9 else (0.,0.,0.); spin=sm(t,a_-.02,.55); g.location=(cx+tx_,-.35-.0*gone,hb+.012+tz_+.30*rock+1.5*math.sin(math.pi*spin)+9*gone*gone); g.rotation_euler=(0,math.pi/6+tr_+rock+TAU/6*round(6*1)*spin,0); showg(g,gone<1)
    for j in range(6): a=math.pi/2-TAU*j/6; anchor(f"s{j}",(cx+(hb+.27)*math.cos(a),-.35-2.15,hb+(hb+.27)*math.sin(a)))
    anchor("bigh",(cx,-2.5,hb)); anchor("bigr",(x,-2.5,r_))
    # the two boards, the cutters and the pencils
    n=0; rr=np.random.default_rng(4)
    for k in(0,1):
        t0=(TB0,TB0+.24)[k]; z=drop(t,t0,7.,.34); vis=t>=t0 and z<50; z=z if z<50 else 9.; c0,c1=(C1,C2)[k]; q=max(0.,min(1.,(t-c0)/(c1-c0))); o=boards[k]; show(o,vis and q<1); f=max(1e-3,1-q); o.scale=(1,f,1); o.location=(0,YC[k]+L/2-L*f/2,ZC+z); show(seams[k],vis and q<.01); seams[k].location.z=ZC+z
        ap=sm(t,c1+.02,.42); cnt=(eigh+.02,nine+.04)[k]; stp=(.085,.075)[k]; ro=max(0.,t-(stil+.25)) if k==0 else 0.; S_=.5*6.5*ro*ro; sh_=.10*math.exp(-3*(t-stil-.2))*math.sin(26*(t-stil)) if t>stil+.2 and k==1 else 0.
        for i,((g,sk),x) in enumerate(zip(pens[k],xs(k))):
            tt=cnt+stp*i; hp=hop(t,tt,.42,.32); x_=x*(1+.085*ap)+S_; fl=max(0.,x_-5.3); r0=RR if k==0 else W6/2; zz=ZC+z if ap<=0 else ZC*(1-ap)+(r0+.012)*ap; fw=sm(t,free-.05,.6)*(1-sm(t,stil-.45,.5))*(k==1 and i==8)
            if k==1 and i==8: hp+=1.5*math.sin(math.pi*fw)+.07*math.sin(4*t)*fw
            g.location=(x_*(1-fw)-1.05*fw,YC[k]*(1-fw)-4.75*fw,(zz-1.4*fl*fl)*(1-fw)+.30*fw+hp); g.rotation_euler=(0,(S_/RR if k==0 else math.pi/6*ap+sh_*(1 if i%2 else -1))+fw*(.5*math.sin(1.5*t)),math.radians(-82)*fw); on=vis and x_<9 and (t>=c0-.001 or True); pk=max(0.,min(1.,(t-tt)/.30)); sk.scale=(1,max(1e-3,pk),1); [show(o,on and (q>0 or o.name.endswith("l"))) for o in g.children]; show(sk,on and pk>0)
            anchor(f"n{k}{i}",(g.location.x,g.location.y-.25*(1-fw),g.location.z+r0*(1-fw)))
        G=cutters[k]; v=sm(t,c0-.34,.34)*(1-sm(t,c1+.02,.36)); yy=YC[k]-L/2+L*q-(.6*(1-v) if q<=0 else -.5*(1-v) if q>=1 else 0); G.location=(0,yy,ZC+1.12+5.5*(1-v)); G.rotation_euler=(-(t-c0)*12,0,0); showg(G,v>.01)
        for j in range(35):
            o=chips[35*k+j]; tc=c0+(c1-c0)*(j+.5)/35; d=t-tc; vx,vy,vz,x0=rr.uniform(-1.2,1.2),rr.uniform(-4.2,-1.6),rr.uniform(2.4,4.6),rr.uniform(-BW/2+.2,BW/2-.2); zf=ZC+.5+vz*d-9*d*d; on=0<d<.9 and zf>.03; show(o,on); o.location=(x0+vx*d,YC[k]-L/2+L*(j+.5)/35+vy*d,max(.04,zf)); o.rotation_euler=(d*9,d*7+j,j)
    anchor("rowr",(0,YC[0]-L/2,.9)); anchor("rowh",(0,YC[1]-L/2,.9)); anchor("nin",(1.75,-4.75,.30))
    # the friends
    joy=lambda T:sum(hop(t,T+d_,.34,.42) for d_ in(0.,.42)); wd=sm(t,1.0,.3)*(1-sm(t,a_,.2)); surprise=hop(t,stil+.28,.34,.4)
    for i,f in enumerate(fr): s_=1-2*i; L_=(.35*s_,-.95) if t<stil else ((1. if t<stil+1.3 else .3*s_),-.75); f.pose(t,f.p,L_,1.-.95*wd,joy(a_+.25+.12*i)+joy(nine+.25+.12*i)+surprise,[b+.5*i for b in bl])
    z1=sm(t,TB0-.50,.70); z2=sm(t,sixs-.15,.7)*(1-sm(t,stil-.35,.7)); el=math.radians(27+12*z1+1*z2); w=7.1-.25*sm(t,0,1.3)+(2.25+.0)*z1-.35*z2; A=np.array([0,-.20,1.00])*(1-z1)+np.array([0,.30,.75])*z1+np.array([0,-.95,0])*z2; camera(tuple(A+26.*np.array([.03*math.sin(t*.45),-math.cos(el),math.sin(el)])),tuple(A),w)
if __name__=="__main__": build(); run(pose)
