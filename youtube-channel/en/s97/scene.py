"""The SAT question of 1982: a circle rolls around one that is three times as wide and turns four times. Front view on a chalkboard, x right, z up."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
import party; party.RX=-.10
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R,r=3.,1.; ROLL=4.3; Z0=-5.12
def disc(name,rad,th,m,inner=None,bev=.14):
    P_=[(0,-th/2),(rad-bev,-th/2)]+[(rad-bev+bev*math.sin(a),-th/2+bev-bev*math.cos(a)) for a in np.linspace(0,math.pi/2,7)[1:]]+[(rad-bev+bev*math.cos(a),th/2-bev+bev*math.sin(a)) for a in np.linspace(0,math.pi/2,7)]+[(0,th/2)]; o=lathe(name,P_,m,120); o.rotation_euler=(math.pi/2,0,0); return o
def build():
    global small,arcs,dots,fr,eyes,mth,spark,pin
    reset("#8CA9C8",.75,expo=.18); area("key",(-9,-17,13),(0,0,-.5),7,2700,"#FFF0DA"); area("fill",(11,-15,3),(0,0,-1),9,800,"#CFE0FF"); area("top",(0,-6,14),(0,0,2),8,700,"#FFFFFF")
    mesh("board",[(-9,1.1,-7),(9,1.1,-7),(9,1.1,11),(-9,1.1,11)],[(0,1,2,3)],mat("chalk",rough=.85,tex="chalk",spec=.15),[(0,0),(1,0),(1,1),(0,1)]); wood=mat("oak",rough=.42,tex="oak",rep=(.45,1.),spec=.4,coat=.2)
    wal=mat("wal",rough=.5,tex="walnut",rep=(.5,1.),coat=.2); box("ledge",(0,-1.0,Z0-.14),(22,4.2,.28),wood,.10,4,uvs=.16); box("front",(0,-2.6,Z0-4.4),(22,.6,8.2),wal,.05,uvs=.16); box("rail",(0,.95,Z0+.12),(22,.5,.34),wal,.06,uvs=.16)
    for i,(x,c,a) in enumerate(((-2.7,"#FFFFFF",.3),(-2.25,"#FFD338",-.5),(2.55,"#FF8FB8",.2))): k=lathe("chk",[(0,-.42),(.11,-.42),(.11,.42),(0,.42)],mat("chk%d"%i,c,.8),16); k.rotation_euler=(math.pi/2,0,math.pi/2+a); k.location=(x,-2.0+.1*i,Z0+.12)
    er=box("eraser",(1.9,-.4,Z0+.22),(1.15,.55,.42),mat("felt","#2C3A56",.95),.05); er.rotation_euler=(0,0,.25); wd=box("erw",(1.9,-.4,Z0+.50),(1.15,.55,.16),wood,.04); wd.rotation_euler=(0,0,.25)
    disc("big",R,.55,mat("blue","#1746E0",.35,spec=.5,coat=.4)); rim=[]; arcs=[]
    q=disc("face",R-.42,.62,mat("blue2","#2A62F5",.4,spec=.4,coat=.3),bev=.06); pin=disc("pin",.20,.80,mat("white","#FFFFFF",.35,coat=.4),bev=.06)
    for j,c in enumerate(("#F2404F","#FFC21F","#3FD07A")):      # every arc is as long as the edge of the small disc
        a=np.linspace(j*math.tau/3+.018,(j+1)*math.tau/3-.018,80); V=[]; 
        for rr,y in((R+.012,-.34),(R+.012,.20),(R-.34,-.34)): V+= [(rr*math.sin(b),y,rr*math.cos(b)) for b in a]
        n=80; F=[(i,i+1,n+i+1,n+i) for i in range(n-1)]+[(2*n+i,2*n+i+1,i+1,i) for i in range(n-1)]; arcs.append(mesh("arc%d"%j,V,F,mat("ac%d"%j,c,.35,emit=.35,coat=.3),smooth=False))
    sk=mat("orange","#FF7200",.38,spec=.5,coat=.4,emit=.10); d=disc("sm",r,.62,sk); eyes=[]; P_=[d]
    for x in(-.34,.34):
        w=ball("ew",(x,-.33,.20),.25,mat("eyew","#FFFFFF",.25,coat=.5),32,(1,.45,1)); p_=ball("ep",(x,-.43,.20),.135,mat("pupil","#0B1020",.2,coat=.6),24,(1,.45,1)); eyes.append((w,p_,x)); P_+=[w,p_]
    mth=mesh("mth",*tube([(.40*math.sin(a),-.34,-.16-.26*math.cos(a)) for a in np.linspace(-1.15,1.15,15)],.05,8),mat("mouth","#5A1626",.4)); P_.append(mth); small=group("small",P_)
    dots=[ball("dt",((R+r)*math.sin(a),-.05,(R+r)*math.cos(a)),.075,mat("dot","#FFE14A",emit=3.),12) for a in np.arange(48)*math.tau/48]
    fr=[Friend("yellow",-4.45,-1.3,Z0+.93,1.02,lean=-.22),Friend("pink",4.45,-1.3,Z0+.93,1.02),Friend("mint",0.,-1.9,Z0-2.6,1.02)]
def angle(t):
    """how far around the small disc is, clockwise from the top; second value: does it roll (1) or only go around (0)"""
    turns,go,watch,why,dist,going=[Q(k) for k in("turns","go","watch","why","dist","going")]
    if t<watch+.55: u=sm(t,Q("big")+.25,.8)-sm(t,Q("big")+1.55,.8); return .42*u-1.05*max(0.,1-t/.95)**2,1.      # comes rolling to the top in the first second
    if t<why: v=max(0,min(1,(t-watch-.55)/ROLL)); return math.tau*v,1.
    if t<going: v=max(0,min(1,(t-Q("color")-.15)/3.3)); return math.tau*v*(1 if t>Q("color") else 0),1.
    return math.tau*sm(t,going+.15,2.9),0.
def pose(t):
    turns,watch,four,three,why,color,dist,going=[Q(k) for k in("turns","watch","four","three_","why","color","dist","going")]; end=Q("total",30.); ph,w=angle(t); C_=((R+r)*math.sin(ph),0.,(R+r)*math.cos(ph)); rot=ph*(R/r+1) if w else ph; small.location=C_; small.rotation_euler=(0,rot,0)
    bl=any(abs(t-b)<.07 for b in(1.7,4.6,7.9,watch+5.4,four+2.9,why+1.,going-1.)); ga=math.sin(t*.9)*.5
    for w_,p_,x in eyes: w_.scale=(1,.45,.12 if bl else 1); p_.scale=(1,.45,.12 if bl else 1); p_.location=(x+.07*math.cos(-rot+ga),-.43,.20+.07*math.sin(-rot+ga)*.5)
    g=sm(t,Q("big")+.2,1.6)*(1-sm(t,watch+.3,.4)); [show(o,g>.01 and i/48<g) for i,o in enumerate(dots)]
    for j,o in enumerate(arcs): a=sm(t,color+.05+(0 if t<color else 1.1*j),.25) if t>color-.1 else 0; show(o,a>.02)
    up=sm(t,three-.25,.45); M=(0.,-1.9,Z0-2.6+3.35*up); fr[2].p=np.array(M)
    for i,f in enumerate(fr):
        jy=hop(t,four+.05+.1*i,.42,.7)+hop(t,three+.10+.13*i,.42,.6)+hop(t,three+.62+.13*i,.42,.4); f.pose(t,None,f.see((C_[0],-.5,C_[2])) if t<three-.3 or t>why-.2 else (0,-.1),1. if t>four else .25,jy,[b+.5*i for b in(1.1,3.9,6.8,9.9,13.1,16.5,20.2,24.,28.)],turn=(.14,-.14,0)[i],on=i<2 or up>.01)
    camera((.6*math.sin(t*.17),-30,2.6),(0,0,-.06),11.15-.25*sm(t,0,5))
    for k in range(1,5): a=k*math.pi/2; anchor(f"n{k}",(2.05*math.sin(a),-.35,2.05*math.cos(a)))
    anchor("mid",(0,-.4,0))
    for j in range(3): a=(j+.5)*math.tau/3; anchor(f"c{j}",(2.0*math.sin(a),-.35,2.0*math.cos(a)))
if __name__=="__main__": build(); run(pose)
