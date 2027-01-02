"""Two machines made of gears with faces: A, two rows of four (ten contacts), runs; B, a ring of five, cannot turn: neighbours turn in opposite directions, and five is odd."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
go,hopeless,runs,easy,nothing,touch,left_,right_,ina,inb,tworeds,odd=[Q(k) for k in("go","hopeless","runs","easy","nothing","touch","left_","right_","ina","inb","tworeds","odd")]
Z=14; R=.63; PI=math.pi; PT=math.tau/Z                     # teeth, pitch radius, one tooth
ZA,ZB=4.62,1.42                                             # middle of machine A and of machine B
x_=1.25; h_=math.sqrt(4*R*R-(x_-R)**2); k_=math.sqrt(4*R*R-x_**2); mid=(h_-k_)/2
A=[((i-1.5)*2*R+.17,0,ZA+R*(1 if j==0 else -1)) for j in(0,1) for i in range(4)]
B=[(0,0,ZB-k_-mid),(-x_,0,ZB-mid),(-R,0,ZB+h_-mid),(R,0,ZB+h_-mid),(x_,0,ZB-mid)]      # the ring: bottom, left, top left, top right, right
SG=[(-1)**(i+j) for j in(0,1) for i in range(4)]            # which way the gears of A turn
NAMES_A="yellow green pink orange mint purple white blue".split(); NAMES_B="orange mint yellow pink green".split(); CRE,RED,BLU="#FFF3DC","#F5323F","#1F6BFF"
def nxt(p,q,f): th=math.atan2(q[2]-p[2],q[0]-p[0]); return 2*th+PI-f-PT/2             # the angle at which a gear (same size) fits into its neighbour
def phases(P,E,f0):
    F={0:f0}
    for a,b in E: F[b]=nxt(P[a],P[b],F[a])
    return F
FA=phases(A,[(0,1),(1,2),(2,3),(0,4),(4,5),(5,6),(6,7)],0.)
def miss(f): F=phases(B,[(0,1),(1,2),(2,3),(3,4)],f); return (nxt(B[4],B[0],F[4])-F[0]+PT/2)%PT-PT/2
f0=min(np.linspace(0,PT,2001),key=lambda f:abs(miss(f))); FB=phases(B,[(0,1),(1,2),(2,3),(3,4)],f0)      # an odd ring fits together at one single angle only: that is why it cannot turn
def gear(i,at):
    o=[]; 
    for k in range(Z):
        for a,r in((-.50,R-.085),(-.30,R-.085),(-.17,R+.075),(.17,R+.075),(.30,R-.085)): o.append((r*math.cos((k+a)*PT),r*math.sin((k+a)*PT)))
    g=prism("gear",o,-.16,.16,mat(f"gear{i}",CRE,.35,spec=.4,coat=.4),None,.3,.022); g.data.transform(Matrix.Rotation(PI/2,4,"X")); rg=ring("rg",R*.74,.035,mat(f"gear{i}"),60,8); rg.data.transform(Matrix.Rotation(PI/2,4,"X")); rg.parent=g; rg.location=(0,-.16,0); g.location=at; return g
def col(i,h,u,base=CRE): a,b=np.array(lin(base)),np.array(lin(h)); mat(f"gear{i}").node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=tuple(a*(1-u)+b*u)
def build():
    global G,fr
    reset("#FFE9B8",.85,expo=.36); box("wall",(0,1.25,3),(40,.3,34),mat("wl","#16A89A",.85,spec=.12),0); wd=mat("panel",rough=.45,tex="walnut",rep=(.35,1.),spec=.35,coat=.25); area("key",(-7,-13,13),(0,0,3),6.5,2900,"#FFF1DC"); area("fill",(9,-14,5),(0,0,3),10,1200,"#D6E6FF"); br=mat("brass","#E3AE45",.25,metal=.85)
    for z in(ZA,ZB): box("pan",(0,.72,z),(6.0,.30,3.02),wd,.12,uvs=.22); [ball("scr",(a*2.80,.56,z+b*1.31),.075,br,20) for a in(-1,1) for b in(-1,1)]
    G=[gear(i,p) for i,p in enumerate(A+B)]; fr=[Friend(n,p[0],-.30,p[2],.36,hat=None) for n,p in zip(NAMES_A+NAMES_B,A+B)]
    for p in A+B: c=lathe("ax",[(0,0),(.09,0),(.09,.9),(0,.9)],br,20); c.rotation_euler=(-PI/2,0,0); c.location=(p[0],-.25,p[2])
def spin(t):
    """how far machine A has turned"""
    return 1.15*max(0.,t-runs+.10-.25*(1-math.exp(-max(0.,t-runs+.10)/.25)))
TRY=[(easy+.15,.9),(nothing-.05,1.5),(tworeds+.5,1.2),(odd+1.2,1.2)]      # when B strains, and how long
def strain(t): return sum(sm(t,a,.15)*(1-sm(t,a+d-.2,.2)) for a,d in TRY)
def pose(t):
    w=spin(t); st=strain(t); j=.030*math.sin(34*t)*st; cA=[sm(t,left_-.25+.0*i,.35) if SG[i]>0 else sm(t,right_-.25,.35) for i in range(8)]; o5=[inb+.25,inb+.47,inb+.69,inb+.47,inb+.69]
    for i in range(8): G[i].rotation_euler=(0,-(FA[i]+SG[i]*w),0); col(i,RED if SG[i]>0 else BLU,cA[i])
    for i in range(5): s=(1,-1,1,1,-1)[i]; G[8+i].rotation_euler=(0,-(FB[i]+s*j),0); col(8+i,RED if s>0 else BLU,sm(t,o5[i],.25))
    bl=[.9,3.1,5.6,8.4,11.2,14.1,17.3,20.2,23.1,26.]
    for i,f in enumerate(fr):
        inA=i<8; up=0.; b=[x+.23*(i%5) for x in bl]
        if inA: a=w*SG[i]; m=1. if t>runs else .6 if t<go else .2; lk=(.8*math.cos(-a*2),.8*math.sin(-a*2)) if runs<t<touch else (.5*math.sin(t*1.1+i),-.3+.3*math.sin(t*.8+2*i)); f.pose(t,None,lk,m,0.,b,turn=0.)
        else:
            s=st>.3; m=-.9 if s else (.9 if t<nothing else -.2 if t<odd else -.5); lk=((.9 if f.at[0]<0 else -.9),.5) if s else (.5*math.sin(t*1.2+i),.6*(t>runs-.2 and t<easy)+.2*math.sin(t+i)); f.pose(t,(float((A+B)[i][0]+.018*math.sin(41*t+i)*st),-.30,float((A+B)[i][2]+.014*math.sin(37*t+2*i)*st)),lk,m,0.,b,closed=1. if s and math.sin(5*t+i)>.2 else 0.)
    for i,p in enumerate(A+B): anchor(f"g{i}",(p[0],-.3,p[2])); anchor(f"o{i}",(p[0]+R*.86,-.3,p[2]))
    anchor("hit",(0,-.4,B[2][2])); anchor("la",(-2.60,0,ZA+1.06)); anchor("lb",(-2.56,0,ZB+1.02)); anchor("l",(-1,0,3)); anchor("r",(1,0,3))
    z=sm(t,inb-.1,.9)*(1-sm(t,odd-.6,.7)); y=sm(t,runs-.45,.6)*(1-sm(t,easy-.45,.6)); q=sm(t,easy-.4,.6)*(1-sm(t,touch-.5,.7)); en=sm(t,odd+1.95,.8); wd=6.85-.30*y-.35*q-.45*z+.60*en-.14*sm(t,0,go); top=425-85*q-85*sm(t,inb-.1,.7)*(1-sm(t,odd-.5,.6)); zc=ZA+1.51-(960-top)/1080*wd; camera((.12*math.sin(t*.45),-30,zc+2.6),(0,0,zc),wd)
if __name__=="__main__": build(); run(pose)
