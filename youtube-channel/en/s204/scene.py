"""Three houses, three utilities, nine lines without a crossing: eight work on flat ground, all nine on a donut, because the last one goes under the edge and comes up through the hole (K3,3 on a torus). Six places on a ring, clockwise from the back: house 0, water 1, house 2, power 3, house 4, internet 5."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R,r=2.35,1.14; RHO=2.05; TH=[math.radians(90-60*i) for i in range(6)]; DI=3.35; RB=2.35; N=72
COL={1:"#2FB4FF",3:"#FFD21F",5:"#FF6FC0"}; ROOF={0:"#F2404F",2:"#3DBE6C",4:"#8C5BFF"}
EDGE=[(0,1),(0,5),(0,3),(2,1),(2,3),(4,3),(4,5),(2,5),(4,1)]      # house, utility
def plat(u,w=.13): return sm_(u/w)*sm_((1-u)/w)
def sm_(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def flat(th,off,h=.035): q=RHO+off; return np.stack([q*np.cos(th),q*np.sin(th),0*th+h],-1)
def onring(th,off):
    v=math.pi/2-off/r; h=.03+.075*sm_((np.sin(v)+.30)/.30); q=R+(r+h)*np.cos(v); return np.stack([q*np.cos(th),q*np.sin(th),(r+h)*np.sin(v)],-1)
def route(e,kind):
    """points of the line e from the house to the utility"""
    a,b=EDGE[e]; u=np.linspace(0,1,N); f=flat if kind=="flat" else onring
    if e==2: return np.stack([0*u,RHO*(1-2*u),0*u+.035],-1) if kind=="flat" else f(TH[0]+math.pi*u,-1.02*plat(u,.30))
    if e==7: return f(TH[2]+math.pi*u,(.86 if kind=="flat" else .92)*plat(u,.27))
    if e==8: s=sm_((u-.08)/.84); return onring(TH[4]+math.pi*s,math.tau*r*u)
    d=(b-a+3)%6-3; return f(TH[a]-math.radians(60)*d*u,0*u)
def grow(P,g):
    """the first part g (0..1) of a path, always the same number of points"""
    x=np.linspace(0,max(g,1e-3)*(N-1),N); i=np.minimum(x.astype(int),N-2); k=(x-i)[:,None]; return P[i]*(1-k)+P[i+1]*k
def prismx(name,prof,y0,y1,m): o=slab(name,prof,y1-y0,m); o.location.y=(y0+y1)/2; return o
def house(i):
    w=mat("hwall","#FFF3D8",.6,emit=.08); ro=mat("roof"+ROOF[i],ROOF[i],.5,coat=.3,emit=.05); d=mat("door","#7A4A2B",.5); ew=mat("eyew","#FFFFFF",.25,coat=.5); pu=mat("pupil","#0B1020",.2,coat=.6)
    o=[box("hb",(0,0,.27),(.66,.56,.54),w,.05,3),crisp(prismx("ro",[(-.43,.50),(.43,.50),(0,.98)],-.36,.36,ro)),box("ch",(.20,.10,.86),(.13,.13,.26),mat("chm","#C8553D",.7),.02,2),box("do",(0,-.285,.12),(.17,.04,.24),d,.02,2)]
    for s in(-1,1): o+=[ball("he",(s*.155,-.285,.36),.105,ew,20,(1,.45,1)),ball("hp",(s*.15,-.335,.345),.055,pu,14,(1,.5,1))]
    return group("house",o)
def util(i):
    c=mat("ut"+COL[i],COL[i],.28,coat=.7,emit=.35); b=lathe("ub",[(0,0),(.36,0),(.36,.06),(.30,.11),(0,.11)],mat("white","#F4EEE2",.5),32); o=[b]
    if i==1: o.append(lathe("dr",[(0,.12)]+[(.30*math.sin(a),.43-.30*math.cos(a)) for a in np.linspace(.25,2.05,12)]+[(.14,.80),(.05,.97),(0,1.03)],c,36)); o.append(ball("hl",(-.11,-.22,.50),.055,mat("hlw","#FFFFFF",.3,emit=1.),14,(1,.5,1.4)))
    if i==3: o.append(crisp(slab("bo",[(-.02,.12),(.24,.60),(.05,.60),(.17,1.04),(-.25,.48),(-.05,.48)],.20,c)))
    if i==5: o.append(ball("wd",(0,0,.24),.085,c,20)); o+=[mesh("wa",*tube([(q*math.sin(a),0,.22+q*math.cos(a)) for a in np.linspace(-.80,.80,15)],.056,10),c) for q in(.27,.49,.71)]
    return group("util",o)
def town():
    g=[]
    for i in range(6): q=house(i) if i%2==0 else util(i); g.append(q)
    return g
def lines(tag): return [mesh(f"{tag}{e}",*tube(np.zeros((N,3))+np.linspace(0,1,N)[:,None],.062,10),mat("ln"+COL[EDGE[e][1]],COL[EDGE[e][1]],.35,emit=.9)) for e in range(9)]
def build():
    global IS,DO,BA,TI,TD,TB,LI,LD,PI,PD,cl
    reset("#4FAEFF",.95,expo=.12); sun("sun",(.35,.55,-.95),3.6,6,"#FFF1D8"); area("fill",(-7,-12,10),(0,0,0),9,700,"#DCE9FF")
    gr=mat("isl","#63C04F",.9,spec=.1); a=np.arange(96)/96*math.tau; rg=np.random.default_rng(3)
    top=lathe("it",[(0,0),(DI-.12,0),(DI-.02,-.05),(DI,-.14),(DI-.05,-.30),(0,-.30)],gr,96); roc=lathe("ro",[(0,-.25),(DI-.10,-.25),(DI-.45,-.75),(DI-1.35,-1.55),(.8,-2.5),(0,-2.9)],mat("rock","#A9784C",.9),40); IS=group("IS",[top,roc]); TI=town(); LI=lines("li"); [setattr(o,"parent",IS) for o in TI+LI]; PI=[route(e,"flat") for e in range(9)]
    for i in range(6): TI[i].location=(RHO*math.cos(TH[i]),RHO*math.sin(TH[i]),0)
    # the donut: dough and a coat of chocolate with a wavy edge
    dough=ring("dough",R,r,mat("dough","#E8A757",.6,spec=.3,coat=.1),160,56); n,k=200,26; A=np.arange(n)/n*math.tau; lo=-.16+.13*np.sin(9*A+1)+.07*np.sin(17*A); hi=math.pi+.10+.10*np.sin(8*A)+.05*np.sin(15*A+2); w=np.linspace(0,1,k); q=r-.02+.095*np.sqrt(np.maximum(0,1-np.abs(2*w-1)**7)); V=[]
    for i in range(n): v=lo[i]+(hi[i]-lo[i])*w; V.append(np.stack([(R+q*np.cos(v))*math.cos(A[i]),(R+q*np.cos(v))*math.sin(A[i]),q*np.sin(v)],-1))
    gl=mesh("glz",np.concatenate(V),[(i*k+j,i*k+j+1,((i+1)%n)*k+j+1,((i+1)%n)*k+j) for i in range(n) for j in range(k-1)],mat("choc","#5A2C17",.28,spec=.5,coat=.6)); bm=bmesh.new(); bm.from_mesh(gl.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bm.to_mesh(gl.data); bm.free()
    DO=group("DO",[dough,gl]); TD=town(); LD=lines("ld"); [setattr(o,"parent",DO) for o in TD+LD]; PD=[route(e,"ring") for e in range(9)]
    for i in range(6): TD[i].location=(R*math.cos(TH[i]),R*math.sin(TH[i]),r+.06)
    BA=group("BA",[ball("bl",(0,0,0),RB,gr,72)]); TB=town()
    for i,g in enumerate(TB):
        g.parent=BA; p=math.radians(50); u=Vector((math.sin(p)*math.cos(TH[i]),math.sin(p)*math.sin(TH[i]),math.cos(p))); g.location=u*(RB-.02); x=Vector((1,0,0)); x=(x-u*x.dot(u)).normalized(); g.rotation_euler=Matrix((x,u.cross(x),u)).transposed().to_euler()
    cl=[]
    for i in range(11): x,y,z=rg.uniform(-9,9),rg.uniform(-3,16),rg.uniform(-15,-10); cl.append(group("cl",[ball("c",(dx,dy,dz),q,mat("cloud","#FFFFFF",1.,emit=.35),22,(1.25,1,.7)) for dx,dy,dz,q in((0,0,0,1.1),(1.1,.2,-.1,.8),(-1.1,-.1,-.1,.75),(.4,.3,.45,.75))])); cl[-1].location=(x,y,z)
def vis(g,on): [show(o,on) for o in g.children_recursive]
def pop_(x): return 0. if x<=0 else 1. if x>=1 else 1-(1-x)**3*math.cos(x*6.)
def pose(t):
    water,power,net,can,flat_,eight,ninth,blocked,donut,last,dives,comes,hole,ball_=[Q(k) for k in("water","power","net","can","flat_","eight","ninth","blocked","donut","last","dives","comes","hole","ball_")]
    T1=donut+.10; T2=ball_-.55
    for i,c in enumerate(cl): c.location.x+=0; c.rotation_euler=(0,0,.04*math.sin(t*.4+i))
    # flat ground
    on=t<T1+.35; vis(IS,on); k=max(.001,1-sm(t,T1,.33)); IS.scale=(k,)*3; IS.location=(0,0,drop(t,-.06,3.2,.40)+.05*math.sin(t*1.6)-3*(1-k)); IS.rotation_euler=(0,0,.05*math.sin(t*.7))
    start=[water-.05,net-.05,power-.05,flat_+.05,flat_+.38,flat_+.71,flat_+1.04,eight-.10]; A1=ninth-.20; A2=max(blocked+.22,A1+1.02); stopx=(.5-.055)
    for e in range(9):
        o=LI[e]
        if e<8: g=sm(t,start[e],.38 if e not in(2,7) else .55); P=PI[e]
        else:
            if t<A2: g=min(1,max(0,(t-A1)/.38))**1.3*(1-sm(t,A2-.24,.20)); p0=PI[6][0]; P=np.stack([p0[0]*(1-2*stopx*np.linspace(0,1,N)),p0[1]*(1-2*stopx*np.linspace(0,1,N)),np.full(N,.035)],-1)
            else: u=np.linspace(0,1,N); g=min(1,max(0,(t-A2)/.55))**1.3; P=flat(TH[4]+math.radians(108)*u,.86*sm_(u/.13))
        ok=on and g>.01; show(o,ok)
        if ok: move(o,tube(grow(P,g),.062,10)[0])
    for i,g in enumerate(TI):
        u={1:water-.12,3:power-.12,5:net-.12}.get(i,-1); q=pop_((t-u)/.40) if i%2 else 1.; h=hop(t,.38+.06*i,.38,.45) if i%2==0 else 0.; sad=1-.16*sm(t,A2+.55,.3) if i==4 else 1.; g.scale=(max(.001,q*(2-sad)),max(.001,q),max(.001,q*sad)); g.location.z=h+hop(t,{1:water,3:power,5:net}.get(i,-9)+.35,.36,.25); g.rotation_euler=(0,0,.10*math.sin(t*16)*(sm(t,A1+.35,.05)*(1-sm(t,A1+.6,.1))+sm(t,A2+.5,.05)*(1-sm(t,A2+.9,.2))) if i==4 else 0.)
    # the donut
    on=T1+.02<t<T2+.35; vis(DO,on); g=sm(t,dives-.15,hole+.45-dives+.15); roll=math.tau*(g-.11*math.sin(math.pi*g)); k=pop_((t-T1-.02)/.45)*max(.001,1-sm(t,T2,.33)); DO.scale=(max(k,.001),)*3; DO.rotation_euler=(-float(roll),0,.06*math.sin(t*.7)*(1-sm(t,dives-.4,.3)+sm(t,hole+.5,.5))); DO.location=(0,0,-.55+.05*math.sin(t*1.6)+.55*math.sin(float(roll)/2)**2)
    for e in range(9):
        o=LD[e]; q=g if e==8 else sm(t,T1+.30+.06*e,.35); ok=on and q>.01; show(o,ok)
        if ok: move(o,tube(grow(PD[e],float(q)),.062,10)[0])
    jy=lambda i:hop(t,hole+.50+.09*i,.42,.55)+hop(t,hole+1.1+.09*i,.42,.35)
    for i,b in enumerate(TD): b.location.z=r+.06+(jy(i) if on else 0)
    # a ball
    on=t>T2+.05; vis(BA,on); k=pop_((t-T2-.08)/.45); BA.scale=(max(k,.001),)*3; BA.location=(0,0,-.25+.05*math.sin(t*1.6)); BA.rotation_euler=(0,0,.10*math.sin((t-T2)*.9))
    el=math.radians(51); D=24.; T=np.array([0,0,.20]); az=.06*math.sin(t*.35); camera(tuple(T+D*np.array([math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])),tuple(T),7.9-.35*sm(t,0,3.))
    M=IS.matrix_basis
    anchor("x1",tuple(M@Vector((-.16,-.10,.25)))); anchor("x2",tuple(M@Vector(tuple(flat(np.array([TH[4]+math.radians(108)]),np.array([.86]),.25)[0])))); [anchor(f"h{i}",tuple(M@Vector((RHO*math.cos(TH[i]),RHO*math.sin(TH[i]),1.25)))) for i in range(6)]; anchor("ball",(0,0,-.25)); anchor("h4d",tuple(DO.matrix_basis@Vector((R*math.cos(TH[4]),R*math.sin(TH[4]),r+1.3))))
if __name__=="__main__": build(); run(pose)
