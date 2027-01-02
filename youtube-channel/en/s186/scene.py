"""Two paper rings glued crosswise, each with half a twist (one to the left, one to the right), both cut along the middle: two paper hearts, linked. Shapes: ../s178/rings.py and ../s178/hearts.py"""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_+"/../s178")
from party import *
import rings as G, hearts as E
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); N,H,S,D=G.N,G.H,G.S,G.D; K=H+1; KK=1.22
GO=Q("go",10.2); CUT=(GO-.02,GO+.82); OP=GO+.84; TR=(Q("give",2.4)+.02,Q("left",4.1)+.02); TB=(Q("rgt",4.9)-.52,Q("rgt",4.9)+.72); WO=Q("without",14.)-.30; SQ=Q("square",15.4)-.08; HA=Q("half",16.4)-.35; BE=Q("bends",17.)-.05; TIP=Q("tips",20.5)-.35; DIP=Q("dips",22.)-.45; WHO=Q("who",25.)
spr=lambda t,a,w=7.,d=3.4: 0. if t<=a else 1-math.exp(-d*(t-a))*(math.cos(w*(t-a))+d/w*math.sin(w*(t-a)))
CA,CB,_=G._curve(G.K0); CA,CB=CA*KK,CB*KK; TG=np.stack([np.gradient(CA),np.gradient(CB)],1); TG/=np.linalg.norm(TG,axis=1)[:,None]; F0=np.pi*np.clip((G.ss-G.W/2)/(2*S-G.W),0,1); F0=F0-.16*np.sin(2*F0); HT=2*D*KK
def rings(t,a1,a2,cut=-1.,dz=0.):
    """[upper+, upper-, lower+, lower-]; a1, a2: how much of half a twist the ring has (its end is lifted off while it turns); cut: how far both are cut (0..1)"""
    g=-.55+.16*math.sin(.9*t)+.05*t; c,s=math.cos(g),math.sin(g); e1,e2,e3=(np.array([(c,-s,0),(s,c,0),(0,0,1)])@np.stack([(0,-1,0),(0,0,1),(1,0,0)],1).astype(float)).T; z0=np.array([0,0,.10]); top=z0+HT*e2; o=[]; r=np.arange(N+1)
    for up in(1,0):
        a=a1 if up else a2; lift=math.sin(math.pi*a)**.8 if 0<a<1 else 0.; wl=np.clip((G.ss/(2*S)-.45)/.55,0,1)**2
        for sg in(1,-1):
            x,y,C,w,ph=(-e3,-e2,top,-e1,F0*a) if up else (e1,e2,z0,e3,-F0*a); P=C+CA[:,None]*x+CB[:,None]*y+(np.array([0,0,1.])*(dz if up else 0)); n=-TG[:,1:]*x+TG[:,:1]*y; q=np.cos(ph)[:,None]*w+np.sin(ph)[:,None]*n
            if lift: P=P+wl[:,None]*lift*((y*-.55+x*.75)*1.0)      # the loose end, away from the other one
            m=np.cross(q,TG[:,:1]*x+TG[:,1:]*y); m*=np.sign((m[0]@e2))*(1 if up else -1); X=P[:,None]+sg*.86*G.uu[None,:,None]*q[:,None]+(.02*m[:,None]*np.cos(ph)[:,None,None]+(.02*e2*(1 if up else -1) if a<.01 else 0))
            if cut>=0: w_=np.clip((cut*(N+4)-r)/3.,0,1)*.34; X[:,0]+=(X[:,1]-X[:,0])*w_[:,None]
            o.append(X)
    return o
HX=E.final(-1,.35,.20,1.5,.60,-1)
def hearts(t,away=0.):
    a=.20*math.sin(1.0*(t-OP)+.3); c,s=math.cos(a),math.sin(a); o=[]
    for y in HX: p=np.stack([y[...,0],-y[...,2],y[...,1]],-1); o.append(np.stack([c*p[...,0]-s*p[...,1]+9.5*away,s*p[...,0]+c*p[...,1]-.5,p[...,2]+.95],-1))
    return o
def shape(t):
    if t<OP: return rings(t,sm(t,TR[0],TR[1]-TR[0]),sm(t,TB[0],TB[1]-TB[0]),(t-CUT[0])/(CUT[1]-CUT[0]) if t>CUT[0] else -1.,2.4*(1-sm(t,-.25,.62))**1.6)
    u=spr(t,OP,6.2,3.6); away=sm(t,WO,.45)*(1-sm(t,HA,.50)); Y=hearts(t,away)
    if u>.999 and t>OP+2.2: return Y
    X=rings(OP,1.,1.,1.); return [x*(1-u)+y*u for x,y in zip(X,Y)]
def square(t):
    """the same without the twists: four strips, a square (from the Short before)"""
    far=np.array([0,-.35-D,3.3]); X=G.where(0.,0.,(0,-.35,3.3),np.stack([(1,0,0),(0,1,0),(0,0,-1)],1).astype(float),far); off=-9.5*(1-sm(t,WO+.02,.45))-9.5*sm(t,HA-.02,.45); r=.10*math.sin(1.2*(t-WO)); d=-math.radians(8); c,s=math.cos(d),math.sin(d); M=np.array([(1,0,0),(0,c,-s),(0,s,c)]); c,s=math.cos(r),math.sin(r); M=np.array([(c,-s,0),(s,c,0),(0,0,1)])@M; return [(x-far)@M.T*.94+far+np.array([off,0,0]) for x in X]
def normals(X):
    o=[]
    for x in X: a=np.gradient(x,axis=0); b=np.gradient(x,axis=1); n=np.cross(a,b); o.append(n/(np.linalg.norm(n,axis=-1)[...,None]+1e-12))
    return o
def strips(tag):
    Fc=[(i*K+j,(i+1)*K+j,(i+1)*K+j+1,i*K+j+1) for i in range(N) for j in range(H)]; uv=np.array([(a/N*13,b/H*.985+.005) for i in range(N) for j in range(H) for a,b in((i,j),(i+1,j),(i+1,j+1),(i,j+1))]); o=[]
    for k in range(4): m=mat("pap%d"%(k//2),"#FFFFFF",.68,tex=("pst_red","pst_pink")[k//2],spec=.25,sheen=.12,emit=.06); q=mesh(tag+str(k),np.zeros(((N+1)*K,3))+np.random.rand((N+1)*K,3),Fc,m,uv); z=q.modifiers.new("s","SOLIDIFY"); z.thickness=.026; z.offset=0; o.append(q)
    return o
def corner(X,k,end): return X[k][:H+1].mean((0,1)) if end==0 else X[k][-H-1:].mean((0,1))
def build():
    global st,sq,sc,fr,ln,dots
    room(wall=10.4,bg="#8FB4F0",wtex="wall",frames=False); box("walld",(0,10.1,8),(70,.1,40),mat("walld","#7C86C4",.95,"wall",spec=.05),0,uvs=.14); box("skirt",(0,9.95,-2.85),(60,.3,1.1),mat("white"),.05); lights(3000,900,size=5); board(11.6,9.6); st=strips("strip"); sq=strips("sq")
    sc=[Scissors(.80),Scissors(.80,"#5FD0FF")]; fr=[Friend("yellow",-2.5,2.9,1.05,1.05,lean=-.12),Friend("mint",2.5,2.9,1.05,1.05,lean=.12)]; g=mat("glowy","#FFF1A0",emit=6.); ln=[mesh("ln%d"%k,*tube(np.linspace(0,1,60)[:,None]*np.ones(3),.05,8),g) for k in range(4)]; y=mat("doty","#FFD92E",.3,emit=1.6); dots=[ball("dot%d"%k,(0,0,-90),.17,y) for k in range(4)]
def along(L,f): r=np.arange(N+1); return np.array([np.interp(min(max(f,0),N),r,L[:,i]) for i in range(3)])
def pose(t):
    X=shape(t); [move(o,x.reshape(-1,3)) for o,x in zip(st,X)]; vis=not(WO+.45<t<HA); [show(o,vis) for o in st]; ons=WO<t<HA+.45; [show(o,ons) for o in sq]
    if ons: Y=square(t); [move(o,(y+n_*(.0165 if k<2 else -.0165)).reshape(-1,3)) for k,(o,y,n_) in enumerate(zip(sq,Y,normals(Y)))]
    # two pairs of scissors, one for each ring
    for k,s_ in enumerate(sc):
        a,b=CUT; t0=Q("nowcut",5.7)-.25+.25*k
        if t0<t<b+.34:
            Z=rings(min(t,OP-1e-3),1.,1.); L_=(Z[2*k][:,0]+Z[2*k+1][:,0])/2; p=max(0,min(1,(t-a)/(b-a))); hov=.35+.12*math.sin(2.6*t+k); f=p*N; P0=along(L_,f if t>a else 1.5); T=along(L_,max(1.5,f)+1.5)-along(L_,max(1.5,f)-1.5); T/=np.linalg.norm(T)+1e-9; out=1-sm(t,t0,.5)+sm(t,b,.34); wt=hov*(1-sm(t,a-.25,.22)); view=np.array([0,-1.,.25]); Yv=np.cross(view,T); Yv/=np.linalg.norm(Yv)+1e-9; Zv=np.cross(T,Yv); sd=(1,-1)[k]; s_.pose(tuple(P0-T*(.35+wt)+np.array([sd*3.6,-3.,(2.6,-.6)[k]])*out-np.array([0,.25,0])*(wt>0)),Matrix((tuple(T),tuple(Yv),tuple(Zv))).transposed().to_euler(),.62*abs(math.sin(t*(15. if t>a else 5.)))+.06,True)
        else: s_.pose((0,0,-60),on=False)
    # glowing lines along the four sides; yellow dots at the corners
    gl=sm(t,BE,.15)*(1-sm(t,Q("so",18.9)-.10,.25)); p=sm(t,BE,1.15)
    for k in range(4):
        on=gl>.02 and p>.02; show(ln[k],on)
        if on: m=H//2; C=X[k][:,m]; f=np.linspace(.07,.07+.86*p,60)*N; r=np.arange(N+1); move(ln[k],tube(np.stack([np.interp(f,r,C[:,i]) for i in range(3)],1),.055*gl,8)[0])
    cs=[]
    for k,(i,e_) in enumerate(((0,0),(1,0),(0,1),(1,1))):      # tips of heart 1 and 2, dips of heart 1 and 2
        q=corner(X,i,e_); cs.append(q); g=(sm(t,TIP+.08*(k%2),.18) if k<2 else sm(t,DIP+.08*(k%2),.18))*(1-sm(t,WHO-.3,.25)); u=t-(TIP if k<2 else DIP)-.08*(k%2); z=g*(1+.5*math.exp(-5*max(u,0))*math.cos(14*max(u,0))); dots[k].location=tuple(q); dots[k].scale=(max(z,.01),)*3; show(dots[k],g>.02)
    if ons:
        Cq=[corner(Y,0,0)*0+p_ for p_ in(Y[2][:H+1].mean((0,1)),Y[2][-H-1:].mean((0,1)),Y[3][:H+1].mean((0,1)),Y[3][-H-1:].mean((0,1)))]
        for k in range(4): g=sm(t,SQ+.25+.07*k,.18); show(dots[k],g>.02); dots[k].location=tuple(Cq[k]+np.array([0,-.05,0])); dots[k].scale=(max(g,.01),)*3
    on=vis and t>=WHO-.2; ctr=np.mean([x.mean((0,1)) for x in X],0); bl=(1.3,4.1,7.4,10.6,13.5,17.1,20.3,23.6,26.1)
    for i,f in enumerate(fr):
        lk=sm(t,WHO+.25,.35); jy=hop(t,.42+.08*i,.34,.3)+hop(t,OP+.35+.12*i,.42,.6)+hop(t,OP+.95+.12*i,.42,.45)+hop(t,WHO+.5+.2*i,.42,.5)+hop(t,WHO+1.1+.2*i,.42,.4); tg=tuple(ctr) if not ons else (0,-.4,3.3); q=f.see(tg); q=(q[0]*(1-lk)+(.95,-.95)[i]*lk,q[1]*(1-lk)+.1*lk); f.pose(t,((-2.5,2.5)[i],2.9,1.05),q,1. if t>OP+.1 or t<Q("nowcut",5.7) else .15,jy,[b+.5*i for b in bl],turn=(.12,-.12)[i]*(1+2.2*lk))
    z4=sm(t,OP-.05,.7); w=lerp(6.6-.3*sm(t,0,5),9.1,z4); tz=lerp(2.05,3.0,z4); camera((.5*math.sin(t*.25),-17.,lerp(6.3,6.4,z4)),(0,0,tz),w)
    for k in range(4): anchor("c%d"%k,tuple(cs[k])); anchor("s%d"%k,tuple(X[k][N//2].mean(0)))
    anchor("up",tuple((X[0][N//2]+X[1][N//2]).mean(0)/2)); anchor("lo",tuple((X[2][N//2]+X[3][N//2]).mean(0)/2)); anchor("mid",tuple(ctr))
if __name__=="__main__": build(); run(pose)
