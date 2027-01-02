"""A wire drawn with a pencil: a battery stands on two pencil lines, a lamp at their other end. When the gap in the line is closed, the lamp lights up; a longer line makes it dimmer, and a gap made by the eraser switches it off."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.62
from pencil import *; from places import rslab
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["drw","cd","go","a_","lead_","grap","cond","thic","wire","long_","dimm","eras","dead","total"]
draw_,cd,go,a_,lead_,grap,cond,thic,wire,long_,dimm,eras,out,total=[Q(k,1e6) for k in E_]
TAU=math.tau; AH=.27; TN=.28; PL=4.7; ON=a_+.10; OFF=out-.14; N=260; BX,BY=-2.45,1.05; LX,LY=2.35,1.05; G=.40
def smooth(P,n,k=3):
    P=np.array(P,float)
    for _ in range(k): P=np.concatenate([[P[0]],np.stack([.75*P[:-1]+.25*P[1:],.25*P[:-1]+.75*P[1:]],1).reshape(-1,2),[P[-1]]])
    return even(P,n)
def even(P,n): d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,d[-1],n); return np.stack([np.interp(q,d,P[:,i]) for i in range(2)],1)
loop=[(.62*math.cos(a)+0.,-1.15+.62*math.sin(a)) for a in np.linspace(-math.pi/2,1.5*math.pi,30)]
PA=even(np.concatenate([smooth([(BX,BY-G),(BX,-.9),(BX+.15,-1.72),(-1.2,-1.80),(-.25,-1.77)],80),np.array(loop),smooth([(.25,-1.77),(1.2,-1.80),(LX-.15,-1.72),(LX,-.9),(LX,LY-G)],80)]),N)
ZZ=[(BX,BY-G),(BX,-.05),(1.55,-.05),(1.55,-.60),(BX,-.60),(BX,-1.15),(1.55,-1.15),(1.55,-1.70),(BX,-1.70),(BX,-2.30),(LX,-2.30),(LX,LY-G)]
PB=smooth(ZZ,N,2); PU=smooth([(BX,BY+G),(BX,BY+G+.55),(-1.2,BY+G+.60),(1.2,BY+G+.60),(LX,BY+G+.55),(LX,LY+G)],120)
LA,LB=[float(np.linalg.norm(np.diff(p,axis=0),axis=1).sum()) for p in(PA,PB)]; U0=.5
def ribbon(P,w,prog=1.,gap=0.,u0=.5,z=.085):
    n=len(P); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; M=np.stack([-T[:,1],T[:,0]],1); u=np.linspace(0,1,n); k=min(n-1,max(1,int(prog*(n-1)))); Q_=P.copy(); Q_[k:]=P[k]; W=w*(1+.10*np.sin(np.arange(n)*1.7)+.07*np.sin(np.arange(n)*.63))*(u<=prog+1e-9)*(np.abs(u-u0)>gap); return np.concatenate([np.c_[Q_+M*W[:,None]/2,np.full(n,z)],np.c_[Q_-M*W[:,None]/2,np.full(n,z)]])
def rfaces(n): return [(i,i+1,n+i+1,n+i) for i in range(n-1)]
def prog(t): return .03+.80*max(0.,min(1.,(t-.15)/(cd-.35)))**.9 if t<go else .83+.17*sm(t,a_-.28,.36)
def morph(t): return sm(t,long_-.05,max(.5,dimm-long_+.35))
def bright(t): return 0. if t<ON or t>OFF else (1+.5*math.exp(-9*(t-ON)))*(1-.74*morph(t))
def build():
    global pc,line,upper,led,ledm,glowl,key,fill,el1,fr,crumbs,lampm
    room(wall=9.6,amb=.62); key,fill=lights(2500,640,size=5); board(10.4,8.6); pw=mat("paper","#FFFDF6",.85,spec=.15); box("sheet",(0,-.25,.045),(7.5,5.9,.06),pw,0); grm=mat("pline","#3C404C",.42,spec=.55,metal=.30); stl=mat("ferr","#C9D2E0",.25,metal=.85); er=mat("rub","#FF8FA8",.7); w=wood("cedar",sc=(5.,.4,5.))
    line=mesh("line",ribbon(PA,.19),rfaces(N),grm,smooth=False); upper=mesh("upper",ribbon(PU,.19),rfaces(120),grm,smooth=False); [lathe("pad%d"%i,[(0,.080),(.36,.080),(.36,.088),(0,.090)],grm,28) for i in range(4)]; [setattr(bpy.data.objects["pad%d"%i],"location",p) for i,p in enumerate([(BX,BY+G,0),(BX,BY-G,0),(LX,LY+G,0),(LX,LY-G,0)])]
    # a 9-volt battery that stands on its two contacts
    bk=mat("bblack","#20242F",.35,coat=.5); go_=mat("bgold","#F5A623",.35,coat=.6); wt=mat("bw","#FFFFFF",.5); box("bat1",(BX,BY,1.02),(.98,1.62,1.42),bk,.09); box("bat2",(BX,BY,2.15),(1.0,1.64,.90),go_,.09); box("bat3",(BX,BY,2.66),(.94,1.58,.16),stl,.05); [lathe("con%d"%i,[(0,.09),(.24,.09),(.24,.32),(0,.32)],stl,24) for i in range(2)]; [setattr(bpy.data.objects["con%d"%i],"location",(BX,BY+s*G,0)) for i,s in enumerate((1,-1))]
    nine=lambda x:[box("n",(x,BY-.17+dx,1.02+dz),(.03,a,b),wt,.01) for dx,dz,a,b in((-.13,.34,.44,.10),(-.13,.0,.44,.10),(-.13,-.34,.44,.10),(-.30,.17,.10,.42),(.04,.17,.10,.42),(.04,-.17,.10,.42))]; nine(BX+.50)
    f9=[box("m",(BX-.16+dx,BY-.825,1.02+dz),(a,.03,b),wt,.01) for dx,dz,a,b in((0,.34,.40,.10),(0,.0,.40,.10),(0,-.34,.40,.10),(-.15,.17,.10,.42),(.15,.17,.10,.42),(.15,-.17,.10,.42))]; v_=rslab("vv",[(-.20,.39),(-.09,.39),(0,-.15),(.09,.39),(.20,.39),(.06,-.39),(-.06,-.39)],.03,wt,.006,1); v_.location=(BX+.25,BY-.825,1.02)
    # the lamp (a big LED) on two legs
    lampm=mat("ledm","#FFB21C",.18,spec=.7,coat=.7,alpha=.90,emit=.05); led=lathe("led",[(.0,2.95),(.22,2.91),(.42,2.78),(.54,2.58),(.58,2.35),(.58,1.45),(.72,1.45),(.72,1.25),(0,1.25)],lampm,48); led.location=(LX,LY,0); [mesh("leg",*tube([(LX,LY+s*.20,1.3),(LX,LY+s*.20,.95),(LX,LY+s*G,.62),(LX,LY+s*G,.10)],.045,10),stl) for s in(1,-1)]; ledm=box("chip",(LX,LY,1.95),(.30,.34,.5),mat("chipm","#FFE9A0",.4,emit=.1),.06); glowl=area("ledl",(LX-.3,LY-2.2,3.4),(LX-1.2,LY-.6,0),1.2,0.,"#FFD27A")
    el1=[ball("el",(0,0,0),.085,mat("elm","#FFD21F",.4,emit=2.6),14) for _ in range(34)]
    pc=Sharp("p",6,AH,.095,PL,mat("pc","#FFC21F",.32,spec=.5,coat=.5),w,TN,N=72,K=6,K2=3); pc.cut(0.); show(pc.g,False); pc.cap=[lathe_y("f",[(0,PL-.02),(.295,PL-.02),(.295,PL+.34),(0,PL+.34)],stl,28),lathe_y("e",[(0,PL+.32),(.268,PL+.32),(.268,PL+.62),(.20,PL+.72),(0,PL+.74)],er,28)]; [setattr(o,"parent",pc.o) for o in pc.cap]
    crumbs=[ball("cr",(0,0,0),.05,er,8,(1.6,.8,.7)) for _ in range(18)]; fr=[Friend("mint",-2.1,4.9,.45,1.1,hat=None,lean=.25),Friend("pink",2.0,4.9,.45,1.1,hat=None,lean=-.25)]
def quatm(v,roll):
    y=Vector(v).normalized(); x=y.cross(Vector((0,0,1))).normalized(); z=x.cross(y); return Matrix((x,y,z)).transposed()@Matrix.Rotation(roll,3,"Y")
def pose(t):
    bl=[1.7,4.5,8.1,11.2,14.4,17.7,20.9,24.1]; B=bright(t); m=morph(t); P=even(PA*(1-m)+PB*m,N) if 0<m<1 else (PB if m>=1 else PA); pr=prog(t); gap=.030*sm(t,eras+.15,max(.2,OFF-eras-.15)) if t>eras else 0.
    if gap>0: gap=max(gap,.004)
    move(line,ribbon(P,.19,pr,gap,U0)); dark=sm(t,OFF,.12); k=.62+.38*(0) ; key.data.energy=2500*(.62+.10*min(1,B))*(1-.78*dark); fill.data.energy=640*(.66)*(1-.70*dark); ambient(.50*(1-.62*dark))
    N_=lampm.node_tree.nodes["Principled BSDF"].inputs; N_["Emission Strength"].default_value=.03+.80*B; C_=mat("chipm").node_tree.nodes["Principled BSDF"].inputs; C_["Emission Strength"].default_value=.06+3.2*B; glowl.data.energy=430*B
    # current: little dots along both lines
    f=sm(t,cond-.2,.35)*(1-sm(t,eras-.1,.3)) if t<OFF else 0.; L=[*[(P[int(u*(N-1))],1) for u in ((i/24+t*.11/(1+1.0*m))%1 for i in range(24))],*[(PU[::-1][int(u*119)],1) for u in((i/10+t*.27/(1+1.0*m))%1 for i in range(10))]]
    for o,(p,_) in zip(el1,L): o.location=(p[0],p[1],.15); o.scale=(max(.001,f),)*3; show(o,f>.01)
    # the pencil: draws, closes the gap, shows its lead, leaves, comes back with the eraser
    tip=np.append(P[int(min(1,pr)*(N-1))],.09); w0=np.array([.42,.52,1.]); w0/=np.linalg.norm(w0); jig=.03*math.sin(t*33)*(0 if cd<t<a_-.3 or t>a_+.1 else 1); lift=sm(t,a_+.25,.6); show_=sm(t,lead_-.45,.6)*(1-sm(t,thic-.35,.6)); gone=sm(t,thic-.35,.7)*(1-sm(t,eras-.55,.5)); back=sm(t,eras-.55,.5)
    p=tip+np.array([jig,jig*.5,0]); d=w0.copy(); p=p*(1-lift)+np.array([4.9,-.2,2.2])*lift; s1=np.array([-1.62,-2.05,2.1+.05*math.sin(t*2)]); d1=np.array([1.,.10,.30]); d1/=np.linalg.norm(d1); p=p*(1-show_)+s1*show_; d=d*(1-show_)+d1*show_; d/=np.linalg.norm(d); p=p+np.array([7.,0,0])*gone; R=quatm(d,.5+t*.35*(show_>.5)); M=Matrix.Translation(tuple(p))@R.to_4x4()
    if t>eras-.55:      # upside down: the eraser touches the line
        c=P[int(U0*(N-1))]; rub=.16*math.sin((t-eras)*19)*(eras<t<OFF+.1); aw=sm(t,OFF+.25,.5); q=np.array([c[0]+rub,c[1],.10+.02]); up_=np.array([.42,.45,1.]); up_/=np.linalg.norm(up_); far=np.array([5.5,-2.,3.5]); q=q*back+(q+far)*(1-back); q=q+far*.55*aw; R=quatm(-up_,0.); M=Matrix.Translation(tuple(q))@R.to_4x4()@Matrix.Translation((0,-(PL+.74),0))
    pc.o.matrix_basis=M; vis=gone<.98 or back>.02; [show(o,vis) for o in pc.o.children]; show(pc.g,False)
    c=P[int(U0*(N-1))]; rg=np.random.default_rng(2)
    for i,o in enumerate(crumbs): a,r_,tt=rg.uniform(0,TAU),rg.uniform(.15,.75),eras+.1+.05*i; u=min(1,max(0,(t-tt)/.3)); show(o,u>0); o.location=(c[0]+r_*math.cos(a)*u,c[1]+.7*r_*math.sin(a)*u,.11+.5*u*(1-u)); o.rotation_euler=(0,0,a)
    joy=sum(hop(t,ON+d_,.34,.42) for d_ in(.12,.52)); wonder=sm(t,draw_,.3)*(1-sm(t,ON,.15)); gasp=sm(t,OFF+.05,.15)
    for i,f_ in enumerate(fr): s_=1-2*i; f_.pose(t,f_.p,((.75,.4) if i==0 else (.3,.5)) if t<eras else (.45*s_,-.5),1.-.9*wonder-1.7*gasp-.5*m,joy,[b+.5*i for b in bl]+([OFF+.45,OFF+.9] if t>OFF else []))
    z1=sm(t,lead_-.35,.7)*(1-sm(t,thic-.45,.7)); w=8.35-.25*sm(t,0,1.2)-1.2*z1; A=np.array([0,.35,.55])+z1*np.array([-.2,-1.0,.55]); el=math.radians(45); az=.03*math.sin(t*.4); camera(tuple(A+26.*np.array([az,-math.cos(el),math.sin(el)])),tuple(A),w)
    anchor("lamp",(LX,LY,2.15)); anchor("gapp",(float(PA[int(.92*(N-1))][0]),float(PA[int(.92*(N-1))][1]),.1)); tp=M@Vector((0,.1,0)); anchor("tip",tuple(tp)); anchor("bat",(BX,BY-.8,2.2)); anchor("mid",(float(c[0]),float(c[1]),.1)); anchor("line",(-1.1,-1.8,.1))
if __name__=="__main__": build(); run(pose)
