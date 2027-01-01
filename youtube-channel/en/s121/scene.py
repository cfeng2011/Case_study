"""Five friends bounce in the garden, 0 to 110 percent. The last one leaves for the Moon."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
import party; party.RX=-.12
import bounce as K
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R=.52; T0=.55; X=(-2.84,-1.42,0.,1.42,2.84); NAMES=("green","orange","pink","blue","yellow"); ZM=61.; RM=3.3; STEP=.28; PIT=math.radians(5)
def zfilm(n): return 8+(n-10)*STEP      # height in the film for bounce n: every bounce the same step, a log scale
def count(z): return 10+(z-8)/STEP
def launch(): return K.landings(1.1,T0)[K.FF][0]
def build():
    global fr,moon,sat,W_,cr
    garden(lambda x,y:0.,15.,90,sky="#86C8FF"); W_=bpy.context.scene.world.node_tree.nodes["Background"]; fl=area("follow",(-3.5,-9,0),(0,0,0),4,1,"#FFF3E0"); globals().update(FL=fl); fr=[Friend(n,x,0,R,R,lean=(.25 if x<0 else -.25)) for n,x in zip(NAMES,X)]
    for x,n in zip(X,NAMES): lathe("pad",[(0,.05),(.56,.05),(.62,.02),(.62,0),(0,0)],mat("pad"+n,SKIN[n],.5),48).location=(x,0,0)
    w=mat("dash","#FFFFFF",.5,emit=.8)
    for i in range(17): box("dash",(-4.0+i*.5,.75,K.H0+R),(.28,.03,.045),w)
    cl=mat("cloud2","#FFFFFF",1.,emit=.30); rg=np.random.default_rng(5)
    for i in range(16):
        z=zfilm(50+i*3.1); x=rg.uniform(-5.2,5.2); y=(4.,9.,-3.2)[i%3]; x=x if y>0 else math.copysign(3.4+abs(x)*.3,x); [ball("cl2",(x+dx,y,z+dz),r,cl,24,(1.25,.7,.8)) for dx,dz,r in((0,0,.95),(1.0,-.1,.70),(-1.0,-.15,.66),(.4,.45,.66))]
    st=mat("star","#FFFFFF",.5,emit=3.); zs=zfilm(116)
    for i in range(420): z=zs+rg.uniform(0,1)**.8*(ZM+16-zs); ball("star",(rg.uniform(-14,14),30,z),rg.choice([.035,.05,.08]),st,8)
    b=mat("satb","#E9E2D0",.3,metal=.6); p=mat("satp","#2347A8",.25,coat=.6); sat=group("sat",[box("sb",(0,0,0),(.55,.55,.7),b,.05,3)]+[box("sp",(d*1.15,0,0),(1.5,.05,.62),p,.01) for d in(-1,1)]+[box("sr",(d*.34,0,0),(.3,.07,.07),b) for d in(-1,1)]); sat.location=(-1.9,1.5,zfilm(130)); sat.rotation_euler=(.3,.35,.3)
    SKIN["moon"]="#EFE6CC"; party.CAPS["moon"]="#3B57C9"; moon=Friend("moon",0,0,ZM+R*2+RM,RM,lean=.42); cr=[]; cm=mat("crater","#CFC3A2",.9)
    for a,e,s in((-62,34,.62),(-50,-30,.50),(38,-38,.60),(64,8,.46),(-30,56,.40),(20,-62,.44),(-74,2,.34),(52,40,.34)):
        a,e=math.radians(a),math.radians(e); d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e))); o=ball("crater",tuple(Vector((0,0,ZM+R*2+RM))+d*(RM-.02)),s,cm,28,(1,1,.10)); o.rotation_euler=d.to_track_quat("Z","Y").to_euler(); cr.append(o)
def put_(f,t,x,z,sx,sz,look,mood,cl,turn=0.,y=0.):
    """friend with its lowest point at z, squashed about that point"""
    f.h.scale=f.m.scale=(1,1,1); f.pose(0.,(x,y,z+f.r-.025*math.sin(f.p[0]*2+f.p[1])),look,mood,0.,(),cl,turn); M=Matrix.Translation((x,y,z))@Matrix.Diagonal((sx,sx,sz,1))@Matrix.Translation((-x,-y,-z))
    for o in [f.h,f.m]+[q for e in f.eyes for q in e[:3]]: o.matrix_basis=M@o.matrix_basis
def hero(t):
    """height of Yellow's lowest point: real until the last launch, then the climb"""
    t1,tb=launch(),Q("moon")+.02
    if t<t1: return K.at(1.1,t,T0)[0]
    u=(t-t1)/(tb-t1)
    if u<1: return ZM*(u*1.15-.15*u**4)
    u=t-tb; return ZM-1.0*(1-math.exp(-u*1.6))
def pose(t):
    t1,tb=launch(),Q("moon")+.02; zh=hero(t); bl=(2.3,4.6,6.9,8.8,11.3)
    for i,(f,x,e) in enumerate(zip(fr,X,K.EE)):
        if i==4 and t>=t1: continue
        z,v,a,b,n=K.at(e,t,T0); k=(math.exp(-a/.06) if n else 0)+math.exp(-b/.03); k*=min(1,(.35+abs(v)/15)); sz=1-.30*k+.10*min(1,abs(v)/14)*(1-k); sx=1/math.sqrt(sz)
        if i==0 and n: w=math.exp(-a*5)*math.cos(a*26); sz=.52+.20*w; sx=1.32-.18*w
        if i==1 and z==0. and n: w=math.exp(-a*6)*math.cos(a*20)*.04; sz=.97+w; sx=1.01-w
        look=(0,-.3) if t<T0 else fr[i].see((X[4],0,min(zh,12))) if t>6.6 or n and i==0 and a>.8 else (0,.8 if v>0 else -.8); put_(f,t,x,z,sx,sz,look,(-.8 if i==0 else -.2 if i==1 else .6) if n else .6,1. if any(abs(t-q-.17*i)<.07 for q in bl) or (i==0 and n and a<.5) else 0.)
    u=t-tb
    if t>=t1:
        sp=1 if u<0 else 0; k=math.exp(-abs(u)/.07); put_(fr[4],t,X[4]*(1-sm(t,t1,1.2))+(0 if u<0 else -1.5*(1-math.exp(-u*1.3))),zh,1-.06*sp+.22*k,1+.12*sp-.34*k,(0,1.) if u<.3 else (.2,.9),1.,1. if 0<=u<.22 or abs(u-1.9)<.07 else 0.)
    w=0 if u<0 else 1; sh=.07*math.exp(-u*5)*math.sin(u*40) if u>=0 else 0.; moon.pose(0.,(sh,0,ZM+2*R+RM+.10*(1-math.exp(-max(0,u)*9))*math.exp(-max(0,u)*2)),(-.25,-1.),-.9 if u<1.3 else .5,0.,(),0. if u>=.42 and abs(u-2.4)>.07 else 1.)
    n=count(zh) if t>=t1 else 0; d=sm(n,72,36); col=[lerp(a,b,d) for a,b in zip(lin("#86C8FF")[:3],lin("#060A1C")[:3])]; W_.inputs[0].default_value=(*col,1); W_.inputs[1].default_value=lerp(.80,.55,d)
    aim(FL,(-3.0,-9.5,zh-2.0),(0,0,zh+.8)); FL.data.energy=1+720*d
    zc=2.15; z_=max(zc,zh+.2); s=sm(t,t1-.05,.55); e=ZM+2.35; z_=min(z_+sm(t,tb-1.3,1.2)*2.15,e) if u<0 else e; cz=lerp(zc,z_,s) if t>=t1 else zc; cx=X[4]*.35*sm(t,t1,.5)*(1-sm(t,t1+.5,1.)); wide=7.75+1.0*sm(t,tb-.9,.9)
    ey=np.array([0,-math.cos(PIT),math.sin(PIT)]); c=np.array([cx,0,cz]); camera(tuple(c+ey*26),tuple(c),wide)
    anchor("line",(-3.9,.75,K.H0+R)); [anchor(f"p{i}",(x,-.6,-.05)) for i,x in enumerate(X)]; anchor("hero",(0,0,zh)); anchor("cnt",(float(n),0,0)); 
if __name__=="__main__": build(); run(pose)
