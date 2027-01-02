"""A sharp pencil stands on its tip, on a friend's head: two forks stuck into the cork around it hang down so low that the balance point of everything lies below the tip. It swings like a pendulum."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.08
from pencil import *; from places import rslab
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["tip_","alls","cd","go","a_","forks","heav","bala","lean","back_","hang","push","danc","total"]
tip_,alls,cd,go,a_,forks,heav,bala,lean,back_,hang,push,danc,total=[Q(k,1e6) for k in E_]
TAU=math.tau; AH=.29; TN=.27; PL=4.15; FR=1.35; ZC=1.12; FA=math.radians(42); F1=forks-.06; F2=forks+.10; T2=1.72; T3=cd-.42; PU=danc-.12
def fork(name,m):
    """along +z from the tips of the tines (0) to the end of the handle (4.6)"""
    tw_,g,L,W=.095,.082,1.15,.626; R=[]
    for k in range(4): x=-W/2+k*(tw_+g); R+=[(x+.018,0),(x+tw_-.018,0),(x+tw_,.12),(x+tw_,L-.04)]+([(x+tw_+g/2,L+.02),(x+tw_+g,L-.04),(x+tw_+g,.12)] if k<3 else [])
    R=[(-W/2,.12)]+R; side=[(.325,1.35),(.31,1.55),(.20,1.85),(.095,2.15),(.085,2.5),(.12,3.1),(.18,3.8),(.20,4.25),(.16,4.48),(.07,4.59)]; P=R+side+[(-x,z) for x,z in side[::-1]]
    o=rslab(name,P,.085,m,.025,2); return o
def build():
    global A,B,C,rig,fk,fr,green,cork,confs,stars
    room(wall=8.,z=-4.6,col="#B79CFF"); box("wallx",(0,8.2,13.4),(48,.4,8),mat("wall"),0,uvs=.14); lights(2900,860,size=6); w=wood("cedar",sc=(5.,.4,5.)); stl=mat("steel","#F2E9DA",.22,metal=.72,spec=.8,coat=.3); pnt=lambda n,c:mat(n,c,.32,spec=.5,coat=.5); er=mat("rub","#FF8FA8",.7); fer=mat("ferr","#C9D2E0",.25,metal=.85)
    def pen(n,c):
        s=Sharp(n,6,AH,.09,PL,pnt("pc"+c,c),w,TN,N=72,K=6,K2=3); s.cut(0.); show(s.g,False); s.cap=[lathe_y(n+"f",[(0,PL-.02),(.315,PL-.02),(.315,PL+.42),(0,PL+.42)],fer,28),lathe_y(n+"e",[(0,PL+.4),(.285,PL+.4),(.285,PL+.70),(.21,PL+.80),(0,PL+.82)],er,28)]; [setattr(o,"parent",s.o) for o in s.cap]; return s
    A,B,C=pen("pa","#FFC21F"),pen("pb","#2F7BEA"),pen("pc","#F2404F"); ck=mat("cork","#D9A066",.9,spec=.15); cork=lathe("cork",[(0,ZC-.42),(.44,ZC-.42),(.47,ZC-.38),(.53,ZC+.36),(.50,ZC+.42),(0,ZC+.42)],ck,40); rig=group("rig",[cork]); C.o.parent=rig
    fk=[group("fk%d"%i,[fork("fo%d"%i,stl)]) for i in range(2)]; [setattr(f,"parent",rig) for f in fk]
    st=mat("stool","#F2404F",.5,coat=.3); sw=mat("stw","#E2A35F",.6); lathe("seat",[(0,-3.06),(1.30,-3.06),(1.42,-2.98),(1.42,-2.80),(1.30,-2.72),(0,-2.70)],st,64); [mesh("leg",*tube([(.95*math.cos(a),.95*math.sin(a),-3.0),(1.35*math.cos(a),1.35*math.sin(a),-4.6)],.11,12),sw) for a in(math.pi/4+k*math.pi/2 for k in range(4))]
    fr=Friend("yellow",0,0,-1.35,FR,hat=None); green=Friend("green",3.15,-.45,-6.4,.80,lean=-.2)
def up(M,o): o.matrix_basis=M@Matrix.Rotation(math.pi/2,4,"X")      # the pencil's own axis is y: now it points up
def fallm(u,s,H):
    """a pencil that tips over to the side s (-1 left, 1 right) after it has stood; u seconds"""
    th=min(.035*math.exp(5.4*u),1.15) if u>0 else .0; x=z=0.
    if th>=1.15: v=u-math.log(1.15/.035)/5.4; x=3.2*v+.2*v*v; z=-.3*v-8.5*v*v; th=1.15+2.3*v
    return Matrix.Translation((s*x,-.25*min(1,abs(x)),H+z))@Matrix.Rotation(s*th,4,"Y"),z>-9
def swing(t):
    """lean to the right (rad), nod to the viewer, turn around the upright axis"""
    if t<go: a=.028*math.sin(2.6*(t-T3))*sm(t,T3+.3,.5); return a,.012*math.sin(3.3*t),0.
    if t<F1: u=t-go; return .028*math.sin(2.6*(go-T3))*(1-sm(u,0,.2))+.26*(math.exp(2.2*max(0,u-.25))-1)/(math.exp(2.2*max(.1,F1-go-.25))-1),0,0.
    a0=.26; u=t-F1; om=4.4; a=a0*math.exp(-.62*u)*(math.cos(om*u)+.35*math.sin(om*u)); n=.035*math.exp(-.5*u)*math.sin(3.7*u)
    for T,k in((lean,.27),(hang-.05,-.12),(PU,.16)): 
        if t>T: v=t-T; a+=k*math.exp(-.55*v)*math.sin(om*v)*min(1,v*4)
    if t>PU: n+=.10*math.exp(-.35*(t-PU))*math.sin(4.0*(t-PU))
    return a,n,(.10*math.sin(t*.9)*sm(t,F2+.5,.8) if t<PU else .10*math.sin(PU*.9)+math.tau*1.5*(1-math.exp(-.62*(t-PU))))
def pose(t):
    bl=[1.0,5.2,8.1,11.3,14.6,17.9,21.2,23.9]; J=sum(hop(t,T_,.36,.30) for T_ in(a_+1.0,a_+1.42))+sum(hop(t,T_,.40,.34) for T_ in np.arange(danc+.30,total-.3,.46))
    fl1=.42; M1,v1=fallm(t-fl1,-1,0); up(M1,A.o); [show(o,v1 and t<2.0) for o in A.o.children]; show(A.g,False); d=drop(t,T2,5.5,.22); M2,v2=fallm(t-T2-.45,1,0 if d>50 else d); up(M2,B.o); [show(o,v2 and d<50 and t<T3+.4) for o in B.o.children]; show(B.g,False)
    d=drop(t,T3,5.5,.24); vis=d<50; a,n,tw_=swing(t); M=Matrix.Translation((0,0,(d if vis else 0)+J+.025*math.sin(t*1.9)))@Matrix.Rotation(a,4,"Y")@Matrix.Rotation(n,4,"X")@Matrix.Rotation(tw_,4,"Z"); rig.matrix_basis=M; up(Matrix.Identity(4),C.o); [show(o,vis) for o in C.o.children]; show(C.g,False); show(cork,vis)
    for i,(f,T) in enumerate(zip(fk,(F1,F2))):
        s=1-2*i; u=(t-T+.34)/.34; far=7.*(1-min(1,max(0,u)))**1.3; pu=1+.16*math.sin(math.pi*min(1,max(0,(t-heav-.1*i)/.5))); wob=.10*math.exp(-9*max(0,t-T))*math.sin(60*max(0,t-T)) if t>T else 0
        ang=math.pi-s*(FA+wob); f.matrix_basis=Matrix.Translation((s*.30,-.02,ZC))@Matrix.Rotation(ang,4,"Y")@Matrix.Translation((0,0,far))@Matrix.Diagonal((pu,1,pu,1)); [show(o,u>0) for o in f.children]
    lx=-.9 if .8<t<1.6 else .9 if T2+.9<t<T3+.2 else 0; worry=(1-sm(t,a_+.5,.3)); fr.pose(t,(0,0,-1.35+J),(lx,1.1),1.-1.7*worry*(.55+.45*sm(t,1.9,.3)),0,bl,closed=1. if abs(t-(T2+.24))<.12 or abs(t-(T3+.25))<.12 else 0.)
    g=sm(t,PU-.55,.5); fl=sm(t,PU+.15,.5); green.pose(t,(3.15+.1*fl,-.45,-6.4+3.05*g-.55*fl+hop(t,PU+.9,.4,.3)),(-.9,.5),1.,0,bl); [show(o,g>0) for o in green.h.children_recursive]; g==0 and [show(o,False) for o in(green.h,green.m,*[q for e_ in green.eyes for q in e_[:3]])]
    z1=sm(t,heav-.25,.9)*(1-sm(t,lean-.35,.8)); z0=sm(t,PU-.5,.8); w=8.4-.30*z1+.35*z0; C_=np.array([0,0,.90])+z1*np.array([0,0,.05])+z0*np.array([0,0,-.15]); az=math.radians(5*math.sin(t*.5)+9*math.sin(math.pi*sm(t,heav-.2,lean-heav))); el=math.radians(3.5); camera(tuple(C_+27*np.array([math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])),tuple(C_),w)
    q=sm(t,bala-.05,.8); h=2.35-2.97*q; p=M@Vector((0,0,h)); anchor("com",(p.x,p.y-1.45*q,p.z)); p=M@Vector((0,0,0)); anchor("tip",(p.x,p.y-.3,p.z)); p=M@Vector((2.3,0,ZC-2.3)); anchor("fk",tuple(p)); p=M@Vector((0,0,4.6)); anchor("top",tuple(p))
if __name__=="__main__": build(); run(pose)
