"""The ladder of bagel cuts: one cut, the knife turns m times on its way around. Whole turns give two linked rings, half turns one knotted piece; with 2½ it is a star with five points, with 3½ one with seven. Every result is the real piece, pulled into the shape that its winding has."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import importlib.util as iu
q_=iu.spec_from_file_location("s203scene",D_+"/../s203/scene.py"); m_=iu.module_from_spec(q_); q_.loader.exec_module(m_); pt,strand,seeds,bagel,scr,pop_=m_.pt,m_.strand,m_.seeds,m_.bagel,m_.scr,m_.pop_
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R,r=2.0,.95; A0=-math.pi/2; TAU=math.tau; CE=.424*r; er=lambda b:np.stack([np.cos(b),np.sin(b),0*b],-1); et=lambda b:np.stack([-np.sin(b),np.cos(b),0*b],-1); EZ=np.array([0,0,1.])
EL,T0,UP,CAM=m_.EL,m_.T0,m_.UP,m_.CAM
#      turns: ring radius, swing, height of the crossings, thickness, turned by
SH={1.:(2.05,1.22,.66,.84,math.pi/2),1.5:(2.05,1.30,.62,.84,math.pi),2.:(2.35,1.00,.66,.80,math.pi/4),2.5:(3.05,1.42,.62,.76,math.pi),3.5:(3.75,1.22,.62,.70,math.pi)}
class Cut:
    """what one cut with m turns leaves: one piece (half turns) or two, every vertex kept as place along the ring + place in the slice"""
    def __init__(s,m,mats,S,sd,glow):
        s.m=m; s.P=[]; s.R1,s.ro,s.H,s.th,s.rot=SH[m]; n=1 if (2*m)%2 else 2; L=TAU*(3-n); s.n=n; s.ob=[]
        for i in range(n):
            f=lambda q,i=i: m*(q-A0)+A0+i*math.pi; b=np.linspace(A0,A0+L,int(150*(3-n)*(1+.15*m))+1); o,V,_=strand(f"c{m}{i}",b,f(b),mats,22,6); A=np.r_[np.repeat(b,23),np.repeat(b,7)]
            E=[((a-A0)%TAU+A0+TAU*l,p,w) for a,p,w in S for l in range(3-n) if .09<(p-f((a-A0)%TAU+A0+TAU*l))%TAU<math.pi-.09]; z=seeds(f"z{m}{i}",E,sd); X=np.array([v.co[:] for v in z.data.vertices]); Z=np.repeat([e_[0] for e_ in E],len(X)//len(E)); ln=mesh(f"g{m}{i}",*tube(pt(np.linspace(0,1,260),np.zeros(260)),.05,8),glow[i])
            s.P.append((f,o,s.loc(V,A),A,z,s.loc(X,Z),Z,ln,A0+L)); s.ob+=[o,z,ln]
        s.g=group(f"G{m}",s.ob); s.g.rotation_mode="ZYX"
    def loc(s,V,A): return np.stack([(V*er(A)).sum(1)-R,V[:,2],(V*et(A)).sum(1)],-1)
    def lay(s,o,f,loc,A):
        """places for the opening o: 0 = still in the bagel, 1 = pulled into shape"""
        m=s.m; x=f(A)+math.pi/2; c,z=np.cos(x),np.sin(x); k=lambda a,b:a+(b-a)*o; R1,ro,H,th,ka=k(R,s.R1),k(CE,s.ro),k(CE,s.H),k(1.,s.th),min(1,max(0,o)); e1,e2=er(A),et(A)
        C=(R1+ro*c)[:,None]*e1-(ka*ro*z)[:,None]*e2+(H*z)[:,None]*EZ; T=(-ro*m*z+ka*ro*z)[:,None]*e1+(R1+ro*c-ka*ro*m*c)[:,None]*e2+(H*m*c)[:,None]*EZ; T/=np.linalg.norm(T,axis=1)[:,None]
        n1=e1-(e1*T).sum(1)[:,None]*T; n1/=np.linalg.norm(n1,axis=1)[:,None]; n1=e1*(1-ka)+n1*ka; n1/=np.linalg.norm(n1,axis=1)[:,None]; t=e2*(1-ka)+T*ka; n2=np.cross(n1,t); return C+th*((loc[:,0]-CE*c)[:,None]*n1+(loc[:,1]-CE*z)[:,None]*n2)+loc[:,2][:,None]*t*th
    def line(s,i,o,v,h=.03,N=260):
        f,end=s.P[i][0],s.P[i][8]; q=np.linspace(A0,A0+(end-A0)*max(v,.004),N); x=f(q)+math.pi/2; return s.lay(o,f,np.stack([(r+h)*np.cos(x),(r+h)*np.sin(x),0*q],-1),q)
    def pose(s,on,o=0.,at=(0,0,0),k=1.,rot=(0,0,0),v=1.,lw=.05):
        [show(q,on) for q in s.ob]
        if not on: return
        for i,(f,a,l,A,z,zl,Z,ln,_) in enumerate(s.P):
            if s.last!=o: move(a,s.lay(o,f,l,A)); move(z,s.lay(o,f,zl,Z))
            show(ln,v>0 and lw>.002)
            if v>0 and lw>.002: move(ln,tube(s.line(i,o,v),lw,8)[0])
        s.last=o; s.g.location=tuple(at); s.g.scale=(k,)*3; s.g.rotation_euler=(rot[0],rot[1],rot[2]+s.rot*min(1,max(0,o)))
    last=None
    def tips(s,o=1.):
        """the points of the star"""
        return s.lay(o,s.P[0][0],np.stack([0*np.arange(2*s.m)+.5,0*np.arange(2*s.m),0*np.arange(2*s.m)],-1),A0+TAU*np.arange(2*s.m)/s.m)
TU=(1.,1.5,2.,2.5,3.5)
def build():
    global whole,sW,G,C,kn,ln,fr,key,fill,bead
    room(wall=9.6); key,fill=lights(2700,700,size=5); board(9.8,8.6); prism("bd",[(x*3.3,y*2.3) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],0,.14,mat("walb",rough=.45,tex="walnut",rep=(.5,1.),coat=.2),None,.18,.06)
    cr=mat("bagel",rough=.38,tex="bagel",spec=.45,coat=.12); cb=mat("crumb","#FFF0C8",rough=.9,tex="bread",rep=(1.,1.),spec=.15,emit=.10); sd=mat("seed","#F6E6BE",.6); g=[mat("glow","#FFE14A",emit=8.),mat("glow2","#FF4FA3",emit=2.6)]
    rg=np.random.default_rng(4); S=[(x,y,z) for x,y,z in zip(rg.random(190)*TAU,math.pi/2+(rg.random(190)-.5)*2.3,rg.random(190)*3.2)]
    whole=bagel("whole",cr); sW=seeds("sw",S,sd); C=[Cut(m,[cr,cb],S,sd,g) for m in TU]
    ln=[mesh(f"l{i}",*tube(pt(np.linspace(0,1,200),np.zeros(200)),.045,8),g[0]) for i in range(2)]; G=group("G",[whole,sW]+ln); G.rotation_mode="ZYX"; kn=Knife(2.95,.42); kn.g.scale=(.8,)*3; kn.g.parent=G; bead=ball("bead",(0,0,0),.30,mat("bead","#F2545B",.2,coat=.8,emit=.4),32)
    fr=[Friend("yellow",-2.9,5.9,.35,1.2),Friend("pink",2.9,5.9,.35,1.2,lean=-.28)]
mix=lambda a,b,u:np.asarray(a,float)*(1-u)+np.asarray(b,float)*u
def pose(t):
    turn,get,half,knot,two,again,so,cd,go,star,whole_,addh,three,seven=[Q(k) for k in("turn","get","half","knot","two","again","so","cd","go","star","whole_","addh","three","seven")]
    TB=(-9.,half-.05,two-.05,so-.02,three-.12); TS=(turn-.05,half+.18,two+.14,so+.55,three+.12); TD=(get-.12,knot-.10,again-.10,cd-.10,seven-.14); TO=(get-.04,knot-.03,again-.02,go+.02,seven-.06); TF=(half-.30,two-.32,so-.28,whole_-.30,1e9); DU=(1.0,.55,.55,1.25,1.05)
    k=max(i for i in range(5) if t>=TB[i]-1e-6); u=max(0.,min(1.,(t-TS[k])/(TD[k]-TS[k]))); u=u*u*(3-2*u)*.35+u*.65; m=TU[k]; ak=A0+TAU*u; cutd=t>=TO[k]; b=pop_((t-TB[k])/.34)
    wob=(.06*math.sin(t*1.3),.06*math.sin(t*.9),.10*math.sin(t*.7)); stage=np.array(scr(0,.22,2.)); li=1. if k else sm(t,turn-.80,.75); G.location=tuple(mix((0,-.2,1.09+drop(t,-.05,2.6,.40)),stage+np.array([0,0,.05*math.sin(t*1.7)]),li)); G.scale=(max(.001,(.98*(1-li)+.78*li)*b),)*3; G.rotation_euler=((.62+wob[0])*li,wob[1]*li,wob[2]*li+.25*(1-li)); [show(o,not cutd) for o in(whole,sW)]
    f=lambda q,i: m*(q-A0)+A0+i*math.pi
    for i,o in enumerate(ln):
        on=u>.002 and not cutd; show(o,on)
        if on: q=np.linspace(A0,max(ak,A0+.02),200); move(o,tube(pt(q,f(q,i),r+.014),.045,8)[0])
    # the knife: handle side at the tube angle f+180 degrees, edge leading
    ink=sm(t,TS[k]-.30,.28) if k else .56+.44*sm(t,turn-.45,.35); out=sm(t,TD[k]-.02,.30)
    if ink>0 and out<1 and not(k and t<TS[k]-.30):
        e_=Vector(er(np.array(ak))); e2=Vector(et(np.array(ak))); p=f(ak,1); d=e_*math.cos(p)+Vector((0,0,math.sin(p))); X=-d; Z_=-e2; Y=Z_.cross(X); M=Matrix((X,Y,Z_)).transposed(); w=e_*R+d*(r+.10+3.6*(1-ink)+4.5*out); kn.pose(tuple(w),M.to_euler(),True)
    else: kn.pose((0,0,-60),on=False)
    # the results: on the stage, then in the row, then in the table
    row=[np.array(scr(x,-2.27,2.7)) for x in(-2.24,0,2.24)]; T4=[np.array(scr(x,y,2.4)) for x,y in((-1.80,1.92),(-1.80,-1.30),(1.80,1.92),(1.80,-1.30))]; gone=sm(t,three-.35,.5)
    for i,c in enumerate(C):
        o=pop2((t-TO[i])/DU[i]); w=c.R1+c.ro+.42*c.th; big=(2.55,2.5,2.5,3.1,2.78)[i]/w; h=(stage if i<3 else np.array(scr(0,(-.02,.50)[i-3],2.)))
        fl=sm(t,TF[i],.45); ta=sm(t,whole_-.30+.06*i,.55) if i<3 else fl; at=h; z=big
        if i<3: dn=sm(t,go-.05,.35)*(1-ta); at=mix(h,row[i],fl); z=big*(1-fl)+1.0/w*fl; at=mix(at,T4[i],ta)-7.*dn*UP; z=z*(1-ta)+1.38/w*ta
        elif i==3: at=mix(h,T4[3],ta); z=big*(1-ta)+1.38/w*ta
        if i<4: at=at+np.array(7.*gone*gone*UP)
        up=.06*pop_((t-(whole_ if i in(0,2) else addh)-.1)/.4) if i<4 else 0.; v=1. if i!=3 else max(0.,min(1.,(t-go-.35)/max(1.,star+.55-go)))
        on=t>=TO[i] and gone<1 if i<4 else t>=TO[i]; z*=.78/big*(1-min(1,max(0,o)))+1.*min(1,max(0,o)); c.pose(on,o,at,z*(1+up),(.62+.30*o+wob[0],wob[1],wob[2]*(1-.3*fl)+(0 if i<3 else .05*math.sin(t*.8))),v,.05*(1+.6*fl))
        if i==3: show(bead,on and 0<v<1); mx=c.g.matrix_basis.copy(); bead.location=tuple(mx@Vector(tuple(c.line(0,o,v,.16,3)[-1]))); bead.scale=(.8,)*3
    for i,o in((3,pop2((t-TO[3])/DU[3])),(4,pop2((t-TO[4])/DU[4]))):
        mx=C[i].g.matrix_basis
        for j,p in enumerate(C[i].tips(min(1,max(0,o)))): anchor(f"t{i}{j}",tuple(mx@Vector(tuple(p))))
    for i in range(4): at=(row[i] if i<3 else None); i<3 and anchor(f"r{i}",tuple(at+np.array(.98*UP))); anchor(f"q{i}",tuple(T4[i]-np.array(1.56*UP)))
    anchor("cen",tuple(stage)); anchor("rl",scr(-1.,0,2.)); anchor("rr",scr(1.,0,2.))
    b_=(1.5,3.9,6.8,10.1,13.7,17.4,20.8,24.6,28.1,31.7,34.9); tg=tuple(stage)
    if TS[k]<t<TD[k]: tg=tuple(G.matrix_world@Vector((R*1.4*math.cos(ak),R*1.4*math.sin(ak),0)))
    jy=lambda i:sum(hop(t,T+.10*i,.38,h) for T,h in((.30,.40),(get+.15,.35),(knot+.1,.45),(again+.1,.35),(star+.15,.60),(star+.75,.4),(seven+.2,.60),(seven+.8,.4)))
    for i,q in enumerate(fr): q.at=np.array([*q.p]); q.pose(t,None,q.see(tg),1.-.7*sm(t,so+.3,.25)*(1-sm(t,go+.1,.3)),jy(i),[x+.4*i for x in b_],turn=(.22,-.22)[i])
    camera(tuple(T0+21.*np.array([.02*math.sin(t*.3),-math.cos(EL),math.sin(EL)])),tuple(T0),7.9-.35*sm(t,0,3.)+.35*sm(t,half-.3,.6))
def pop2(x): return 0. if x<=0 else 1. if x>=1 else 1-(1-x)**3*math.cos(x*4.6)
if __name__=="__main__": build(); run(pose)
