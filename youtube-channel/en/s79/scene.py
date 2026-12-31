"""A cube of cheese stands on a corner; a level cut through the middle crosses all six sides and is a regular hexagon."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
from mathutils import Quaternion
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
A=3.3; H=A/2; N=Vector((1,1,1)).normalized(); EL=math.radians(35)
def section(n,d,k=1.012):
    """corners of the flat cut n·x=d through the cube, in order"""
    n=np.asarray(n,float); n/=np.linalg.norm(n); C=[np.array(c,float)*H for c in((a,b,c) for a in(-1,1) for b in(-1,1) for c in(-1,1))]; P_=[]
    for i in range(8):
        for j in range(i):
            if abs(np.abs(C[i]-C[j]).sum()-A)<1e-6:
                a,b=n@C[i]-d,n@C[j]-d
                if a*b<0: P_.append(C[i]+(C[j]-C[i])*a/(a-b))
    P_=np.array(P_); m=P_.mean(0); u=P_[0]-m; u/=np.linalg.norm(u); w=np.cross(n,u); o=np.argsort([math.atan2((p-m)@w,(p-m)@u) for p in P_]); return m+(P_[o]-m)*k
def loop(P_,n=16): P_=np.asarray(P_); return np.concatenate([P_[i]+(P_[(i+1)%len(P_)]-P_[i])*np.linspace(0,1,n,endpoint=False)[:,None] for i in range(len(P_))])
def build():
    global whole,HT,HB,out,pane,trial,cup,kn,fr,key,fill,q0,q1,HX,edges,ln
    room(wall=9.6); key,fill=lights(2700,700,size=5); board(9.8,8.6); prism("bd",[(x*3.3,y*2.3) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],0,.14,mat("walb",rough=.45,tex="walnut",rep=(.5,1.),coat=.2),None,.18,.06)
    ch=mat("cheese",rough=.5,tex="cheese",rep=(1.,1.),spec=.35,coat=.08,emit=.05); hol=mat("hole","#E8930F",.6,spec=.2,emit=.05); ci=mat("cheese2",rough=.6,tex="cheese2",rep=(1.,1.),spec=.25,emit=.10); g=mat("glow","#FFF6C8",emit=7.); red=mat("glowr","#FF6A5A",emit=5.)
    c=box("cube",(0,0,0),(A,A,A),ch,.10,4,.22); hs=[((-.25,.05,H+.22),.52),((-1.15,-1.15,H+.12),.30),((.95,.95,H+.12),.34),((-H-.18,-.95,-.85),.46),((-H-.10,1.20,1.20),.28),((-.80,-H-.20,.95),.44),((.98,-H-.12,-.98),.40),((1.1,-.15,H+.10),.20),((H+.16,.95,.92),.42),((H+.12,-1.17,-1.17),.30),((.9,H+.15,.95),.40),((-1.17,H+.12,-1.17),.30),((-.2,-H-.09,-1.15),.2)]; whole=dimple(c,hs,"whole",hol)
    HT=halve(whole,[((0,0,0),-N)],"top",ci,.30); HB=halve(whole,[((0,0,0),N)],"bot",ci,.30)
    HX=section(N,0.); ln=[mesh(f"ln{i}",*tube(np.zeros((60,3))+np.linspace(0,1,60)[:,None],.045,8),g) for i in range(2)]; col=("#FF4B5C","#FFB01F","#7ED957","#33C7FF","#6F7BFF","#FF6AD5"); out=[mesh(f"hx{i}",*tube(np.array([HX[i],HX[(i+1)%6]])*1.0,.060,10),g) for i in range(6)]; edges=[mesh(f"ed{i}",*tube(np.array([HX[i],HX[(i+1)%6]])*1.0,.085,10),mat("e"+col[i],col[i],.4,emit=.55)) for i in range(6)]+[ball(f"en{i}",HX[i],.085,mat("e"+col[i]),16) for i in range(6)]
    for o in out+edges: o.parent=HB
    T=[((0,0,1),.45),((-1,-1,1.02),2.05),((1,-1,.0),.0),((-.55,-1.,1.25),.55)]; trial=[]; gp=mat("pane","#FFF3A8",.3,alpha=.34,emit=.5)
    for i,(n,d) in enumerate(T): S_=section(n,d); a=mesh(f"tr{i}",*tube(loop(S_),.050,8,True),g); b=mesh(f"tp{i}",S_*1.10-S_.mean(0)*.10,[tuple(range(len(S_)))],gp,smooth=False); trial.append((a,b,S_)); print("trial",i,len(S_),"corners")
    L=[np.linalg.norm(HX[i]-HX[(i+1)%6])/1.012 for i in range(6)]; print("hexagon sides",np.round(L,4),"side/cube",round(L[0]/A,4)); [setattr(o,"rotation_mode","QUATERNION") for o in(whole,HT,HB)]; [[setattr(o,"rotation_mode","QUATERNION") for o in x[:2]] for x in trial]
    cup=lathe("cup",[(0,.02),(.62,.02),(.66,.10),(.30,.22),(.24,.42),(.42,.74),(.56,1.02),(.50,1.04),(.32,.78),(0,.62)],mat("wal",rough=.4,tex="walnut",rep=(.5,1.),coat=.4),48)
    q0=Quaternion((0,0,1),math.radians(-28)); a=N.rotation_difference(Vector((0,0,1))); q1=Quaternion((0,0,1),math.radians(85))@a; build.q1=q1
    kn=Knife(5.6,.60); fr=[Friend("yellow",-2.9,5.9,.35,1.2),Friend("pink",2.9,5.9,.35,1.2,lean=-.28)]
def put_(o,p,q,on=True): o.location=p; o.rotation_quaternion=q; show(o,on)
def pose(t):
    cutq,hexq,stand,aim,through,hexa,why,knife,all6,leaves,equal,full,but,hiding=[Q(k) for k in("cutq","hexq","stand","aim","through","hexa","why","knife","all6","leaves","equal","full","but","hiding")]; end=Q("total",32.); cd,go=Q("cd"),Q("go")
    up=sm(t,stand+.05,.75); K0=through+.0; K1=hexa-.18; yk=-3.6+7.4*max(0,min(1,(t-K0)/(K1-K0))); cutd=t>K1-.12; z0=.14+H; z1=.56+H*math.sqrt(3); back=sm(t,full+.10,.9); dn=sm(t,hiding+.10,.8)
    q=q0.slerp(q1,up); rock=.06*math.sin((t-stand)*9)*math.exp(-3*(t-stand)) if t>stand else 0; q=Quaternion((0,1,0),rock)@q; z=z0+(z1-z0)*up+.55*math.sin(math.pi*up); drop=max(0,1-t/.42); z+=3.2*drop*drop; sq=0.
    face=sm(t,K1+.10,.85)*(1-back); fl=Quaternion((1,0,0),math.radians(90)-EL); q=Quaternion((0,0,1),.10*math.sin(t*.9)*0)@q
    qb=q.slerp(fl@q1,face); pb=Vector((0,0,z)).lerp(Vector((0,-.6,3.05+.05*math.sin(t*1.8))),face); ql=Quaternion((0,0,1),.16*math.sin((t-hexa)*.8)*face)
    if dn>0: qb=q1.slerp(q0@Quaternion((0,0,1),0.),dn); pb=Vector((0,0,z1+(z0-z1)*dn+.5*math.sin(math.pi*dn))); q=qb; z=pb.z
    if face>0: axis=(fl@Vector((0,0,1))); qb=Quaternion(axis,.22*math.sin(max(0,t-hexa)*.75)*face)@qb
    joined=back>=1 or not cutd; put_(whole,(0,0,z) if dn==0 else pb,q,joined); put_(HB,pb,qb,not joined)
    lf=sm(t,K1+.02,.55)*(1-back); pt_=Vector((0,0,z1)).lerp(Vector((3.2,2.5,13.)),lf); pt_=Vector((0,0,z1+1.0*sm(t,K1-.05,.25)*(1-back))).lerp(Vector((4.6,3.,11.)),sm(t,K1+.25,.55)*(1-back)); put_(HT,pt_,Quaternion((.3,1,0),.9*sm(t,K1+.25,.55)*(1-back))@q1,not joined)
    # cuts that do not work, drawn as glowing outlines
    TT=[(cutq+.25,hexq+.15),(hexq+.30,cd+.15),(cd+.30,cd+1.10),(cd+1.22,go-.02)]
    for (a,b,S_),(u,v) in zip(trial,TT): on=u<t<v; [put_(o,(0,0,z),q,on) for o in(a,b)]
    # glowing line where the blade has passed
    W=[whole.matrix_world] if False else None; M=Matrix.Translation((0,0,z1))@q1.to_matrix().to_4x4(); X=np.array([M@Vector(p) for p in loop(HX,40)]); on=K0<t<K1+.12 and yk>X[:,1].min()
    for i,o in enumerate(ln):
        show(o,on)
        if on:
            f_=X[:,1].argmin(); k=np.arange(len(X)//2+1); s_=X[(f_+k*(1 if i==0 else -1))%len(X)]; s_=s_[s_[:,1]<=yk+.02]; s_=s_ if len(s_)>1 else s_[[0,0]]+np.array([[0,0,0],[0,.02,0]]); v=np.linspace(0,len(s_)-1,60); s_=np.stack([np.interp(v,np.arange(len(s_)),s_[:,j]) for j in range(3)],1); move(o,tube(s_,.045,8)[0])
    six=[knife+.55+.24*i for i in range(6)]; ep=1+.55*math.exp(-6*(t-equal-.35))*(t>equal+.35)
    for i,o in enumerate(out): show(o,not joined and t<six[i])
    for i,o in enumerate(edges): j=i%6; show(o,not joined and t>=six[j])
    cin=sm(t,stand-.05,.5)*(1-dn); cup.location=(0,0,.12-1.6*(1-cin)*0); cup.scale=(max(.01,cin),)*3; show(cup,cin>.02)
    # knife: flat, edge away from us, comes from the right
    ki=sm(t,aim+.05,.65); ko=sm(t,K1+.02,.45); on=ki>0 and ko<1; kn.pose((-2.65+6.5*(1-ki)+7*ko,(yk if t>K0 else -3.6),z1),(math.pi/2,0,0),on)
    b_=(1.5,3.9,6.8,10.1,13.7,17.4,20.8,24.6,28.1,31.7); tg=(0,-.2,3.); jy=lambda i:hop(t,hexa+.35+.12*i,.42,.55)+hop(t,equal+.4+.12*i,.42,.5)+hop(t,hiding+.9+.1*i,.42,.5)
    for i,f in enumerate(fr): f.at=np.array([*f.p]); f.pose(t,None,f.see(tg),1.,jy(i),[b+.4*i for b in b_],turn=(.22,-.22)[i])
    v=up*(1-dn); T=np.array([0,.2,1.75+.95*v]); Rr=21.; camera(tuple(T+Rr*np.array([.02*math.sin(t*.3),-math.cos(EL),math.sin(EL)])),tuple(T),7.7-.35*sm(t,0,4.)+.35*v)
    MB=Matrix.Translation(HB.location)@HB.rotation_quaternion.to_matrix().to_4x4()
    for i in range(6): m=(HX[i]+HX[(i+1)%6])/2; anchor(f"e{i}",tuple(MB@Vector(m*1.0))); anchor(f"f{i}",tuple(MB@Vector(m*1.30)))
    for i,(a,b,S_) in enumerate(trial): anchor(f"t{i}",tuple(Vector((0,0,z+H*1.45))))
    anchor("cen",tuple(MB@Vector((0,0,0))))
if __name__=="__main__": build(); run(pose)
