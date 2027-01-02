"""Four straight cuts, eleven pieces of pizza, eleven friends."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R=2.6; ANG=np.radians([90.27,352.44,135.04,52.87]); OFF=np.array([.0331,.298,.0218,-.2883])*R; N_=np.stack([np.cos(ANG),np.sin(ANG)],1); TD=np.stack([-np.sin(ANG),np.cos(ANG)],1); TD[0]*=-1; FR=5.55
NAMES=("yellow","red","mint","white","orange","blue","sand","pink","green","grey","purple")
def region():
    g=np.linspace(-1,1,241)*R; X,Y=np.meshgrid(g,g); I=X*X+Y*Y<R*R; x,y=X[I],Y[I]; s=(N_@np.stack([x,y])>OFF[:,None]); k=(s*(1<<np.arange(4))[:,None]).sum(0); o=[]
    for q in range(16):
        m=k==q
        if m.any(): o.append((tuple(1 if q>>i&1 else -1 for i in range(4)),np.array([x[m].mean(),y[m].mean()]),float((x[m]**2+y[m]**2).max()>(R*.95)**2),m.mean()))
    return o
REG=region()
def seats():
    """who gets which piece: near ones, the crustless ones for yellow, pink and orange"""
    A=[-math.pi/2+math.tau*(i+.5)/11 for i in range(11)]; P=[np.array([math.cos(a),math.sin(a)])*FR for a in A]; import itertools
    D=np.array([[np.linalg.norm(p*.70-c) for p in P] for _,c,_,_ in REG]); s=list(range(11)); imp=True
    while imp:
        imp=False
        for i in range(11):
            for j in range(i):
                if D[i,s[i]]+D[j,s[j]]>D[i,s[j]]+D[j,s[i]]+1e-9: s[i],s[j]=s[j],s[i]; imp=True
    return A,P,s
A_,SEAT,GIVE=seats()
def build():
    global whole,PC,fr,wh,ln,star,key,fill
    room(wall=11.6); key,fill=lights(3000,800,key=(-8,-9,19),size=6); n=72; T=[(4.75*math.cos(i*math.tau/n),4.75*math.sin(i*math.tau/n)) for i in range(n)]; prism("table",T,-.34,0,mat("oak",rough=.42,tex="oak",rep=(.45,1.),spec=.4,coat=.2),mat("side","#C79A62",.5),.16,.06); lathe("foot",[(0,-3.4),(1.9,-3.4),(1.7,-3.15),(.5,-2.9),(.42,-.9),(1.2,-.34),(0,-.34)],mat("oakd","#B98A54",.5)); lathe("wood",[(0,0),(3.05,0),(3.12,.05),(3.05,.10),(0,.10)],mat("wal2","#6B4226",.45,coat=.2),80)
    whole=pizza(R); whole.location.z=.10; PC=[]; cap=mat("cut","#F0D9A6",.8,"bread",(1.,1.),spec=.2)
    for s,c,cr,ar in REG: o=halve(whole,[((*(N_[i]*OFF[i]),0),(*(-N_[i]*s[i]),0)) for i in range(4)],"pc",cap); PC.append(o)
    nocr=[GIVE[i] for i in sorted([i for i in range(11) if not REG[i][2]],key=lambda i:(-SEAT[GIVE[i]][1]>1,REG[i][3]))]; rest=[n for n in NAMES if n not in("yellow","pink","orange")]; who={}
    for i,s in enumerate(nocr): who[s]=("yellow","pink","orange")[i]
    for s in range(11):
        if s not in who: who[s]=rest.pop(0)
    fr=[Friend(who[i],*SEAT[i],.0,.90,lean=.28*(1 if SEAT[i][0]<0 else -1)) for i in range(11)]; wh=Wheel(.62); g=mat("glow","#FFE14A",emit=8.); g2=mat("glow2","#FFFFFF",emit=3.); ln=[mesh(f"l{i}",*tube([(0,0,0),(1,0,0)],.035,8),g) for i in range(4)]; star=[mesh(f"st{i}",*tube([(0,0,0),(1,0,0)],.035,8),g2) for i in range(4)]; seg()
def seg():
    global C0,C1
    h=np.sqrt(R*R-OFF**2); C0=N_*OFF[:,None]-TD*h[:,None]*1.02; C1=N_*OFF[:,None]+TD*h[:,None]*1.02
def pose(t):
    four,most,usual,watch,c1,c2,c3,sev,c4,elev,why,run4,split,pieces,three=[Q(k) for k in("four","most","usual","watch","c1","c2","c3","sev","c4","elev","why","run4","split","pieces","three")]; end=Q("total",40.)
    CUT=[(c1-.10,.62),(c2-.10,.62),(c3+.35,.75),(c4+.30,1.0)]; u=[sm(t,a,d) for a,d in CUT]; gone=t>=CUT[0][0]+.05; show(whole,not gone); whole.location.z=.10+drop(t,-.05,2.6,.40); gp=[.055*sm(t,a+d*.75,.3) for a,d in CUT]; ex=sm(t,elev+.0,.5)*.11*(1-sm(t,why-.15,.4)); ex+=.0
    ZP=.10
    for i,(s,c,cr,ar) in enumerate(REG):
        o=PC[i]; show(o,gone); p=sum(N_[k]*s[k]*gp[k] for k in range(4))+c*ex; v=sm(t,pieces+.10+.06*i,.85); seat=GIVE[i]; tg=SEAT[seat]*.685; q=p*(1-v)+(tg-c)*v; a=(.0 if not cr else ((math.atan2(tg[1],tg[0])-math.atan2(c[1],c[0])+math.pi)%math.tau-math.pi))*v
        ca,sa=math.cos(a),math.sin(a); r=np.array([ca*c[0]-sa*c[1],sa*c[0]+ca*c[1]]); q=q+c-r; bump=.10*max(0,1-abs(t-(split+.12+.16*i))*5) if False else 0; o.location=(q[0],q[1],ZP*(1-v)+.02*v+1.2*math.sin(math.pi*v)+bump); o.rotation_euler=(0,0,a)
    for i in range(4):
        on=u[i]>.01 and t<CUT[i][0]+CUT[i][1]+.35 or (i==3 and why+.2<t<pieces); k=u[i]; show(ln[i],on)
        if on: a=C0[i]; b=C0[i]+(C1[i]-C0[i])*max(k,.02); move(ln[i],tube([(*a,ZP+.44),(*b,ZP+.44)],.045,8)[0])
        w=sm(t,usual+.05+.10*i,.3)*(1-sm(t,watch+.05,.25)); show(star[i],w>.02)
        if w>.02: q=math.pi/8+i*math.pi/4; d=np.array([math.cos(q),math.sin(q)])*R*1.0*w; move(star[i],tube([(*-d,ZP+.42),(*d,ZP+.42)],.035,8)[0])
    # the wheel goes from cut to cut
    W=[]; [W.extend([(a,C0[i],math.atan2(TD[i][1],TD[i][0])),(a+d,C1[i],math.atan2(TD[i][1],TD[i][0]))]) for i,(a,d) in enumerate(CUT)]; away=np.array([5.,-5.])
    if W[0][0]-.45<t<W[-1][0]+.45:
        if t<W[0][0]: k=sm(t,W[0][0]-.45,.45); p=away*(1-k)+W[0][1]*k; z=3*(1-k); an=W[0][2]
        elif t>W[-1][0]: k=sm(t,W[-1][0],.45); p=W[-1][1]*(1-k)+W[-1][1]*2.4*k; z=3*k; an=W[-1][2]
        else:
            j=max(q for q in range(len(W)) if W[q][0]<=t); j=min(j,len(W)-2); k=sm(t,W[j][0],W[j+1][0]-W[j][0]); p=W[j][1]*(1-k)+W[j+1][1]*k; z=1.3*math.sin(math.pi*k) if j%2 else 0; an=W[j][2]+((W[j+1][2]-W[j][2]+math.pi)%math.tau-math.pi)*k
        wh.pose((p[0],p[1],ZP+.03+z),an,float(p@np.array([math.cos(an),math.sin(an)])),0,True)
    else: wh.pose((0,0,-60),0,0,0,False)
    b_=(1.4,3.8,6.3,9.6,12.9,16.2,19.7,23.4,27.0,30.8,33.6); mv=sm(t,pieces-.30,1.0); hun=t>pieces+.6
    for i,f in enumerate(fr):
        mine=GIVE.index(i); cr=REG[mine][2]; got=pieces+.10+.06*mine+.85; tg=(*(SEAT[i]*.685),.2) if hun else (0,0,.2); md=1. if cr else 1-1.9*sm(t,three-.05+.1*(i%3),.3); f.at=np.array([*SEAT[i],0.]); f.pose(t,None,f.see(tg),md,hop(t,.36+.03*i,.40,.42)+hop(t,got,.36,.45)+(hop(t,three+1.1+.05*i,.38,.45) if cr else 0)+hop(t,elev+.1+.03*i,.38,.4),[b+.37*i%2.1 for b in b_],turn=-.45*SEAT[i][0]/FR)
    zi=1-mv; wd=lerp(13.2,6.5-.35*sm(t,0,3.),zi); yi=[f.n for f in fr].index('yellow'); y_=SEAT[yi]*.86; g=sm(t,three+.15,1.25); wd=lerp(wd,5.1,g); tx,ty,tz=lerp(0,y_[0],g),lerp(lerp(.10,.12,zi),y_[1]+.15,g),lerp(lerp(-.3,.1,zi),.2,g); camera((tx+.35*math.sin(t*.23),ty-12.6+3.*g,21.-3.5*g),(tx,ty,tz),wd)
    for i,(s,c,cr,ar) in enumerate(REG): p=sum(N_[k]*s[k]*gp[k] for k in range(4))+c*ex; anchor(f"p{i}",(*(c+p),ZP+.42)); anchor(f"s{i}",(*(SEAT[GIVE[i]]*.685),.5))
    X=[]      # the four pieces cut number four runs through: middles between its crossings
    cr_=sorted([0.,1.]+[float(np.linalg.solve(np.stack([N_[3],N_[j]]),np.array([OFF[3],OFF[j]]))@TD[3]-C0[3]@TD[3])/float(np.linalg.norm(C1[3]-C0[3])) for j in range(3)]); [anchor(f"m{k}",(*(C0[3]+(C1[3]-C0[3])*(cr_[k]+cr_[k+1])/2),ZP+.42)) for k in range(4)]; [anchor(f"x{k}",(*(C0[3]+(C1[3]-C0[3])*cr_[k+1]),ZP+.42)) for k in range(3)]
if __name__=="__main__": build(); run(pose)
