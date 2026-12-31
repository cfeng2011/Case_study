"""A pizza cut into 8 slices through a point far off the centre, equal angles: every other slice adds up to half of it (pizza theorem). The balance shows the real shares."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R=1.86; P0=np.array([.27,.90]); A0=math.radians(11); PC=np.array([0.,2.55]); RIM=.868; n=8; TH=.95
def rho(f,r=R):
    """distance from the crossing point to the rim in direction f"""
    b=P0[0]*np.cos(f)+P0[1]*np.sin(f); return -b+np.sqrt(b*b+r*r-P0@P0)
def area(i,r=R): f=np.linspace(A0+i*math.pi/4,A0+(i+1)*math.pi/4,4001); y=rho(f,r)**2/2; return float(((y[1:]+y[:-1])/2*np.diff(f)).sum())
def arc(i):
    p=[P0+rho(f)*np.array([math.cos(f),math.sin(f)]) for f in(A0+i*math.pi/4,A0+(i+1)*math.pi/4)]; a=[math.atan2(q[1],q[0]) for q in p]; return a[0],(a[1]-a[0])%math.tau
SH=[area(i)/(math.pi*R*R) for i in range(n)]; CH=[area(i,R*RIM)/(math.pi*(R*RIM)**2) for i in range(n)]; AR=[arc(i)[1]/math.tau for i in range(n)]
def build():
    global whole,SL,wh,sc,fr,glow,key,fill
    room(wall=10.6); key,fill=lights(3100,860,size=5); board(10.4,12.4,mat("waltop",rough=.45,tex="walnut",rep=(.40,1.),spec=.35,coat=.2)); cap=mat("cut","#F0D9A6",.8,"bread",(1.,1.),spec=.2)
    whole=pizza(R); SL=[]
    for i in range(n):
        a,b=A0+i*math.pi/4,A0+(i+1)*math.pi/4; o=halve(whole,[((*P0,0),(math.sin(a),-math.cos(a),0)),((*P0,0),(-math.sin(b),math.cos(b),0))],f"sl{i}",cap); o.data.transform(Matrix.Translation((-P0[0],-P0[1],0))); SL.append(o)      # origin of a slice: its tip
    whole.location=(*PC,0); wh=Wheel(.55); sc=Scales((0,-2.55),2.42,1.72,.95); glow=[]
    for i in range(n): a,w=arc(i); q=np.linspace(a+.03,a+w-.03,24); glow.append(mesh(f"g{i}",*tube(np.stack([R*.955*np.cos(q)-P0[0],R*.955*np.sin(q)-P0[1],np.full(24,.42)],1),.075,8),mat("gl"+str(i%2),("#FF4FA0","#FFD21E")[i%2],.3,emit=2.2)))
    fr=[Friend("pink",-2.55,6.6,.35,1.25),Friend("yellow",2.55,6.6,.35,1.25,lean=-.28)]
    print("shares",[round(x,4) for x in SH],"pink",round(sum(SH[::2]),6),"cheese",round(sum(CH[::2]),6),"crust length",round(sum(AR[::2]),6))
def times(turns,you): return [you-.10+.33*i for i in range(n)]
def pose(t):
    cut,eight,two,yes,turns,you,around,same,cheese,crust,works,equal=[Q(k) for k in("cut","eight","two","yes","turns","you","around","same","cheese","crust","works","equal")]; end=Q("total",25.)
    T=[.12+.42*i for i in range(4)]; D=.36; cutd=t>=T[3]+D*.9; show(whole,not cutd); gp=.045*sm(t,T[3]+D,.3); IN=sm(t,turns-.45,.8); FL=.62; W=times(turns,you)
    whole.location=(*PC,0); th=0
    for i in range(n): th+=(1 if i%2 else -1)*SH[i]*step(t,W[i]+FL)      # pink on the left, yellow on the right
    th=max(-.17,min(.17,th*TH)); pn=sc.pose(th,0,IN>.01,-7.5*(1-IN))
    for i,o in enumerate(SL):
        m=A0+(i+.5)*math.pi/4; d=np.array([math.cos(m),math.sin(m)]); u=sm(t,W[i],FL); a=np.array([*(PC+P0+d*gp),hop(t,eight+.05+.085*i,.36,.35)]); b=np.array(pn[i%2])+np.array([.30*(i%2<1),.55,.0]); p=a*(1-u)+b*u; p[2]+=1.9*math.sin(math.pi*u); o.location=p; show(o,cutd); g=glow[i]; g.location=p; show(g,crust-.05+.05*i<t<works-.05)
    on=False
    for j in range(4):
        if T[j]-.12<t<T[j]+D+(.18 if j==3 else .03):
            on=True; f=A0+j*math.pi/4+math.pi; x=max(0,min(1,(t-T[j])/D)); r0,r1=rho(f)+.25,rho(f+math.pi)+.25; y=lerp(-r0,r1,x); d=np.array([math.cos(f+math.pi),math.sin(f+math.pi)]); up=1.0*(1-sm(t,T[j]-.12,.12))+2.2*sm(t,T[j]+D,.18); q=PC+P0+d*y; wh.pose((q[0],q[1],.08+up),f+math.pi,y+r0)
    if not on: wh.pose((0,0,-50),0,on=False)
    b_=(2.6,5.1,8.2,11.6,14.9,18.3,21.7,25.3); tg=(*PC,0) if t<you else (0,-2.4,1.)
    for i,f in enumerate(fr): jy=hop(t,two+.1+.14*i,.42,.5)+hop(t,same+.25+.12*i,.42,.7)+hop(t,crust+.6+.12*i,.42,.6); f.pose(t,None,f.see(tg),1.-1.4*sm(t,cut+.9,.3)*(1-sm(t,yes,.3)),jy,[b+.5*i for b in b_],turn=(.2,-.2)[i])
    z=sm(t,turns-.55,.9); camera((.3*math.sin(t*.25),-12.9+.6*(1-z),20.8),(0,lerp(3.05,.95,z),0.),lerp(7.1-.3*sm(t,0,4),10.05,z)); anchor("pz",(*PC,.4)); [anchor(f"p{j}",(pn[j][0],pn[j][1]+2.1,pn[j][2]+.2)) for j in(0,1)]; [anchor(f"s{i}",(*(PC+P0+np.array([math.cos(A0+(i+.5)*math.pi/4),math.sin(A0+(i+.5)*math.pi/4)])*rho(A0+(i+.5)*math.pi/4)*.62),.5)) for i in range(n)]
if __name__=="__main__": build(); run(pose)
