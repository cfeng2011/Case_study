"""A cake with a crooked rectangular piece missing: the straight cut through both middles halves the rest."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
W,L=6.0,4.7; C0=np.array([0.,-.35]); TOP=1.42; IN=.12; HC=np.array([1.25,.72]); HW,HL,HA=1.95,1.25,math.radians(27); GAP=.40
R_=lambda a:np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])
OUT=np.array([(-W/2,-L/2),(W/2,-L/2),(W/2,L/2),(-W/2,L/2)]); HOLE=np.array([(-HW/2,-HL/2),(HW/2,-HL/2),(HW/2,HL/2),(-HW/2,HL/2)])@R_(HA).T+HC
U=HC/np.linalg.norm(HC); NN=np.array([-U[1],U[0]])
def clip(P_,p,n):
    """convex polygon, the part with n·(x-p) >= 0"""
    o=[]
    for a,b in zip(P_,np.roll(P_,-1,0)):
        da,db=n@(a-p),n@(b-p)
        if da>=0: o.append(a)
        if da*db<0: o.append(a+(b-a)*da/(da-db))
    return np.array(o)
def notch(rect,sg):
    """half of a rectangle on the side sg of the line, minus the half of the hole; the line goes through the origin"""
    n=NN*sg; o=clip(rect,np.zeros(2),n); h=clip(HOLE,np.zeros(2),n); on=[i for i in range(len(o)) if abs(n@o[i])<1e-9]; k=next(i for i in on if abs(n@o[(i+1)%len(o)])<1e-9); o=np.roll(o,-(k+1),0)      # starts after the straight side
    hi=next(i for i in range(len(h)) if abs(n@h[i])<1e-9 and abs(n@h[(i+1)%len(h)])<1e-9); h=np.roll(h,-(hi+1),0)[::-1]; return np.concatenate([o,h])
def shoelace(P_): x,y=np.asarray(P_).T; return abs((x*np.roll(y,-1)-y*np.roll(x,-1)).sum())/2
def inside(P_,q):
    c=False
    for a,b in zip(P_,np.roll(P_,-1,0)):
        if (a[1]>q[1])!=(b[1]>q[1]) and q[0]<(b[0]-a[0])*(q[1]-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
def build():
    global HALF,kn,fr,ln,dots,edge_,key,fill,bit
    room(wall=10.4); key,fill=lights(3100,840,size=5); board(10.4,11.8); prism("plate",[(C0[0]+x*(W/2+.42),C0[1]+y*(L/2+.42)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],0,.10,mat("china","#FFFFFF",.18,spec=.6,coat=.5),None,.18,.04)
    sp=mat("sponge",rough=.9,tex="sponge",rep=(1.,1.),spec=.15); cr=mat("cream","#FFF7EC",.55,spec=.3); fo=mat("frost","#F2618E",.34,spec=.45,coat=.35); cs=("#FFFFFF","#FFD23F","#4FC3F7","#7ED957","#8C5BFF"); sm_=[mat("spr"+c,c,.4,emit=.12) for c in cs]; rg=np.random.default_rng(8); SP=[]
    while len(SP)<230:
        p=(rg.random(2)*2-1)*(np.array([W,L])/2-.14)
        if all(np.hypot(*(p-q[:2]))>.18 for q in SP): SP.append((*p,rg.random()*math.pi,int(rg.random()*5)))
    def sprk(name,sel):
        V=[];F=[];MI=[]
        for x,y,a,c in sel: v,f=tube([(x-.09*math.cos(a),y-.09*math.sin(a),TOP+.018),(x+.09*math.cos(a),y+.09*math.sin(a),TOP+.018)],.034,7); o=len(V); V+=[tuple(q) for q in v]; F+=[tuple(o+j for j in g) for g in f]; MI+=[c]*len(f)
        return mesh(name,V,F,sm_,None,MI)
    def cake(name,out,inn,strip,sel): return group(name,[prism(name,p,z0,z1,m,None,.5,0) for p,z0,z1,m in((inn,.10,.54,sp),(inn,.54,.64,cr),(inn,.64,1.04,sp),(inn,1.04,1.12,cr),(strip,.10,1.14,fo),(out,1.12,TOP,fo))]+[sprk(name+"s",sel)])
    HALF=[]; SM=OUT*np.array([1-2*IN/W,1-2*IN/L]); ar=[]; near=lambda x,y:abs(NN@np.array([x,y]))<.12
    for sg in(1,-1):
        a=notch(OUT,sg); b=notch(SM,sg); n=NN*sg; o=clip(OUT,np.zeros(2),n); i_=clip(SM,np.zeros(2),n); 
        def rot(P_): on=[i for i in range(len(P_)) if abs(n@P_[i])<1e-9 and abs(n@P_[(i+1)%len(P_)])<1e-9][0]; return np.roll(P_,-(on+1),0)
        o,i_=rot(o),rot(i_); strip=np.concatenate([o,i_[::-1]]); sel=[s for s in SP if inside(a,np.array(s[:2])) and not near(*s[:2]) and min(np.abs((np.array(s[:2])-HC)@R_(HA))-np.array([HW,HL])/2)>-9 and not inside(HOLE+(HOLE-HC)*.16,np.array(s[:2]))]; HALF.append(cake(f"half{sg}",a,b,strip,sel)); ar.append(shoelace(a))
    print("the two sides",np.round(ar,6),"whole minus hole",W*L-HW*HL)
    hw=np.array([(-HW/2,-HL/2),(HW/2,-HL/2),(HW/2,HL/2),(-HW/2,HL/2)]); bit=group("bit",[prism("b",hw,z0,z1,m,None,.5,0) for z0,z1,m in((.10,.54,sp),(.54,.64,cr),(.64,1.04,sp),(1.04,1.12,cr),(1.12,TOP,fo))]+[sprk("bs",[(x,y,a,int(5*rg.random())) for x,y,a in zip((-.7,-.35,.0,.35,.72,-.55,.15,.55),(.3,-.25,.32,-.1,.25,-.02,-.38,-.40),rg.random(8)*3)]),lathe("bp",[(0,.02),(1.05,.02),(1.35,.12),(1.38,.10),(1.1,-.0),(0,0)],mat("china"),48)])
    g=mat("glow","#FFE14A",emit=8.); r=mat("glowr","#53E3FF",emit=6.); w=mat("gloww","#FFFFFF",emit=8.); ln=[mesh(f"l{i}",*tube(np.zeros((40,3))+np.linspace(0,1,40)[:,None],.042,8),m) for i,m in enumerate((g,g,r,r,w))]; dots=[ball("dot",(0,0,0),.17,m,24) for m in(g,r)]
    def loop(P_,k=12): return np.concatenate([P_[i]+(P_[(i+1)%len(P_)]-P_[i])*np.linspace(0,1,k,endpoint=False)[:,None] for i in range(len(P_))])
    edge_=[]
    for j,sg in enumerate((1,-1)): a=loop(clip(OUT*.985,np.zeros(2),NN*sg)); b=loop(clip(HOLE,np.zeros(2),NN*sg)); edge_.append([mesh(f"eo{j}",*tube(np.c_[a,np.full(len(a),TOP+.05)],.055,8,True),g),mesh(f"eh{j}",*tube(np.c_[b,np.full(len(b),TOP+.05)],.05,8,True),r)])
    kn=Knife(3.6,.55); fr=[Friend("mint",-3.05,5.55,.25,1.1),Friend("purple",0,6.1,.25,1.1),Friend("orange",3.05,5.55,.25,1.1,lean=-.28)]
def pose(t):
    some,took,can,cut1,mid,mid2,cutt,both,every,lost,keep=[Q(k) for k in("some","took","can","cut1","mid","mid2","cutt","both","every","lost","keep")]; end=Q("total",30.); K0,KD=both-.10,.75; sep=sm(t,K0+KD+.02,.55); Z=TOP+.05
    for g,s in zip(HALF,(1,-1)): d=NN*s*GAP*sep; g.location=(C0[0]+d[0],C0[1]+d[1],hop(t,lost+.2+.0*s,.4,.0)+hop(t,keep+.15+(0 if s>0 else .14),.42,.5))
    j=0
    for P_,t0 in((OUT,mid),(HOLE,mid2)):
        for a,b in((0,2),(1,3)): u=sm(t,t0+.10+.28*(a%2),.42); o=ln[j]; on=.01<u and t<K0+KD*.5; show(o,on); on and move(o,tube(np.c_[P_[a]+(P_[b]-P_[a])*np.linspace(0,1,40)[:,None]*u,np.full(40,Z)],.042,8)[0]); o.location=(*C0,0); j+=1
    for o,c,t0 in((dots[0],np.zeros(2),mid),(dots[1],HC,mid2)): v=pop_(t,t0+.70); o.location=(C0[0]+c[0],C0[1]+c[1],Z+.02); o.scale=(max(.01,v),)*3; show(o,v>.02 and t<K0+KD*.55)
    # white line through both middles, then the knife
    ends=[p for p in clip(OUT*1.07,np.zeros(2),NN) if abs(NN@p)<1e-9]; ends.sort(key=lambda p:p@U); a,b=ends; u=sm(t,cutt+.05,.5); o=ln[4]; on=u>.01 and t<K0+KD*.9; show(o,on); o.location=(*C0,.01)
    if on: move(o,tube(np.c_[HC*.5+(a-HC*.5)*u+((b-a)*u)*np.linspace(0,1,40)[:,None],np.full(40,Z)],.05,8)[0])
    x=(t-K0)/KD
    if -.55<x<1.5:
        y=max(0,min(1,x)); p=lerp(b,a,y*y*(3-2*y)); up=1.9*(1-sm(t,K0-.40,.38))+3.*sm(t,K0+KD,.35); kn.pose((C0[0]+p[0],C0[1]+p[1],.14+up),(0,-.10*math.sin(9*y),math.atan2(U[1],U[0])),True)
    else: kn.pose((0,0,-60),on=False)
    for (eo,eh),s in zip(edge_,(1,-1)): d=NN*s*GAP*sep; [setattr(o,"location",(C0[0]+d[0],C0[1]+d[1],.02)) for o in(eo,eh)]; show(eo,every+.05<t<keep+.1); show(eh,lost+.05<t<keep+.1)
    # the piece that is gone, in front of the one who took it
    v=sm(t,took-.35,.75); p0=np.array([*(C0+HC),.10]); p1=np.array([3.35,3.35,.02]); p=p0*(1-v)+p1*v; p[2]+=1.9*math.sin(math.pi*v); bit.location=p; bit.rotation_euler=(0,0,HA+(math.radians(-14)-HA)*v); show(bit.children[-1],v>.98)
    b_=(1.6,4.0,6.9,10.2,13.3,16.9,20.4,24.2); tg=(*C0,1.)
    for i,f in enumerate(fr): jy=hop(t,can+.1+.1*i,.4,.4)+hop(t,K0+KD+.35+.1*i,.42,.7)+hop(t,keep+.2+.1*i,.42,.6); lk=(.55,.35) if i==2 and took<t<can else f.see(tg); f.pose(t,None,lk,1.-1.5*(i<2)*sm(t,took,.3)*(1-sm(t,mid,.4)),jy,[b+.45*i for b in b_],turn=(.15,0,-.15)[i])
    camera((.3*math.sin(t*.25),-12.9,20.8),(0,.85,0.),9.75-.35*sm(t,0,4)); anchor("c0",(*C0,TOP+.6)); anchor("c1",(*(C0+HC),TOP+.6)); [anchor(f"h{j}",(*(C0+NN*s*(GAP*sep+1.25)-U*.55),TOP+.2)) for j,s in enumerate((1,-1))]
def pop_(t,t0): u=max(0,min(1,(t-t0)/.3)); return u*(1+.35*math.sin(math.pi*u))
if __name__=="__main__": build(); run(pose)
