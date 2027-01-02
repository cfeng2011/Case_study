"""Six shapes of equal weight on a tilting board. The motion comes from tumble.py."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
import party; party.RX=-.44
from b3 import crisp
from tumble import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
YAW,PIT=math.radians(29),math.radians(28); EY=np.array([math.sin(YAW)*math.cos(PIT),-math.cos(YAW)*math.cos(PIT),math.sin(PIT)]); OX,OZ=2.35,.42; TH=.24; LN=.86; TK=.56
COL={0:"#F2404F",12:"#FF8A1E",8:"#FFC21A",6:"#2FC48D",4:"#3D8BFF",3:"#A05BFF"}; YL=[(2.5-i)*LN for i in range(6)]      # the round one in the last lane, the triangle in front
class Shape:
    def __init__(s,n,y):
        s.n=n; R=radius(n); s.R=R; m=mat(f"shape{n}",COL[n],.38,coat=.45); k=n or 72; P=[(R*math.cos(-math.pi/2+math.pi/k+i*math.tau/k),R*math.sin(-math.pi/2+math.pi/k+i*math.tau/k)) for i in range(k)]; o=prism("shape",[(x,-z) for x,z in P][::-1],-TK/2,TK/2,m,None,.16,.045 if n else .03); o.rotation_euler=(-math.pi/2,0,0); crisp(o,30) if n in(0,12) else None
        ew=mat("eyew","#FFFFFF",.25,coat=.5); pu=mat("pupil","#0B1020",.2,coat=.6); dz=-.05 if n==3 else .06; s.E=[(d*.185,dz+.07) for d in(-1,1)]; yf=-TK/2; s.p=[]; P_=[o]
        for ex,ez in s.E: w=ball("eye",(ex,yf-.01,ez),.155,ew,24,(1,.42,1)); q=ball("pup",(ex,yf-.055,ez),.082,pu,18,(1,.5,1)); s.p.append(q); P_+=[w,q]
        s.mz=dz-.17; s.m=mesh("mouth",*tube(s.mouth(1.),.026,8),mat("mouth","#5A1626",.4)); P_.append(s.m); s.g=group(f"g{n}",P_); s.y=y
    def mouth(s,mood): return [(.17*u,-TK/2-.012,s.mz+.075*mood*(u*u-.5)) for u in np.linspace(-1,1,15)]
    def pose(s,t,st,turn,tilt,mood,spin):
        x,h,_=st; s.g.location=(x,s.y,h+.012); s.g.rotation_euler=(0,turn,0); a=-(turn+tilt); dn=np.array([math.sin(a)*-1,-math.cos(a)]); dn=np.array([-math.sin(turn+tilt)*-1,0]) if False else np.array([math.sin(turn+tilt),-math.cos(turn+tilt)]); j=.5*math.sin(t*23+s.n)*min(1,abs(spin)*.10); c,si=math.cos(j),math.sin(j); d=np.array([dn[0]*c-dn[1]*si,dn[0]*si+dn[1]*c])
        for q,(ex,ez) in zip(s.p,s.E): q.location=(ex+.062*d[0],-TK/2-.055,ez+.062*d[1])
        move(s.m,tube(s.mouth(mood),.026,8)[0])
def build():
    global sh,TU,TI,tg,jk,CK
    room(wall=8.6); box("wall",(0,8.8,17.6),(60,.4,14),mat("wall"),0,uvs=.14); lights(2500,950); board(15.5,13.); TI=plan(Q); TU=[Tumble(n,TI) for n in N]; WB=6*LN+.28; wd=mat("wood2",tex="oak",rough=.55); P_=[box("plank",(-L/2,0,-TH/2),(L+.50,WB,TH),wd,.06,4,.2)]
    for i,n in enumerate(N): P_.append(box("lane",(-L/2+.02,YL[i],.006),(L-.02,LN-.07,.012),mat(f"lane{n}",{0:"#FFD0D4",12:"#FFE0C2",8:"#FFF0C2",6:"#C8F2E2",4:"#CFE2FF",3:"#E4D3FF"}[n],.75),0))
    P_.append(box("cush",(.17,0,.34),(.34,WB,.78),mat("cush","#39404F",.8,sheen=.3),.13,5)); sh=[Shape(n,YL[i]) for i,n in enumerate(N)]; P_+=[s.g for s in sh]; tg=group("tilt",P_); tg.location=(OX,0,OZ); [box("hinge",(OX+.02,d*(WB/2-.35),(OZ-TH)/2-.02),(.42,.34,OZ-TH+.05),mat("hin","#39404F",.5),.05,3) for d in(-1,1)]
    st=[mat("jk0","#E5122B",.4,coat=.4),mat("jk1","#DDE3EE",.25,metal=.8),mat("jk2","#F4F6FF",.2,metal=.8)]; jk=[[lathe("jk",[(0,0),(r,0),(r,1),(0,1)],m,28) for r,m in zip((.20,.145,.095),st)] for _ in(-1,1)]; [[crisp(o,40) for o in q] for q in jk]; [lathe("jb",[(0,0),(.42,0),(.42,.09),(.30,.14),(0,.14)],st[0],36).__setattr__("location",(OX-L*.80,d*1.45,0)) for d in(-1,1)]
    CK=clock(Q,TU[5].go); print("starts",[(s.n,round(u.go,2),round(u.end,2)) for s,u in zip(sh,TU)])
def pose(f_):
    t=CK(f_); th=TI(t); tg.rotation_euler=(0,th,0); w=lambda x,y,z: np.array([OX+x*math.cos(th)+z*math.sin(th),y,OZ-x*math.sin(th)+z*math.cos(th)])
    for i,(s,u) in enumerate(zip(sh,TU)):
        a,b=u(t),u(t+1/60); sp=(b[2]-a[2])*60; go=t>=u.go; near=max(0,1-(u.go-t)/1.3) if not go else 0; wob=0. if s.n==0 else .03*near*math.sin(t*26); s.pose(t,(a[0],a[1]+(drop(t,-.20+.14*i,3.4,.30) if t<2. else 0.),a[2]),a[2]+wob,th,1. if go or t<.9 else .1-.9*near,sp); anchor(f"s{i}",tuple(w(a[0],s.y,a[1]))); anchor(f"u{i}",tuple(w(a[0],s.y,a[1]+s.R+.18)))
    for d,q in zip((-1,1),jk):
        A=np.array([OX-L*.80,d*1.45,.10]); B=w(-L*.80,d*1.45,-TH-.0); D_=B-A; l=np.linalg.norm(D_); rot=Vector(D_).to_track_quat("Z","Y").to_euler()
        for i,o in enumerate(q): k=l/3; o.location=A+D_/l*(k*i*(1 if i else 0)); o.rotation_euler=rot; o.scale=(1,1,max(.02,k*(1.02)))
    k=sm(t,2.,9.); z=sm(f_,Q("mid_")-.75,.75)*(1-sm(f_,Q("over")+.5,.8)); a=TU[5](t); tri=w(a[0],YL[5]-TK/2,a[1]); c=np.array([-.72,-.1,1.50+.95*k]); q=np.array([tri[0]+.2,tri[1],tri[2]+.1]); c=c*(1-z)+q*z
    camera(tuple(c+EY*26+np.array([.3*math.sin(f_*.2),0,0])),tuple(c),(9.3+.15*k-.2*sm(f_,0,3))*(1-z)+5.0*z); hb=math.pi/3; n_=round((a[2]+1e-6)/(2*hb)-.5+.4999) if a[2]>0 else 0; p=a[0]-TU[5].R*math.sin(a[2]-2*hb*math.floor((a[2]+1e-9)/(2*hb))-hb); tk=w(p,YL[5]-TK/2,0.); anchor("tc",tuple(tri)); anchor("tk",tuple(tk)); anchor("tv",(tri[0],tri[1],tk[2]-.35)); anchor("tu",(tri[0],tri[1],tri[2]+.0))
if __name__=="__main__": build(); run(pose)
