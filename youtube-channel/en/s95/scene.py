"""A brownie in the shape of an L, cut into four small L's, stacked, put back, and cut the same way again and again."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
S0=2.62; HT=.95; C0=np.array([-.28,-.55]); LV=5; COL=("#FF5D8F","#FFC933","#36C9A5","#4C9BFF")      # side of a square of the big L (three of them), thickness, place of its centroid
R_=lambda a:np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])
def poly(c,k,s,f=1.): P=np.array([(0,0),(2*s,0),(2*s,s),(s,s),(s,2*s),(0,2*s)],float); g=np.array([5*s/6]*2); return ((P-g)*f+g)@R_(k*math.pi/2).T+c
def cent(c,k,s): return np.array([5*s/6]*2)@R_(k*math.pi/2).T+c
def kids(c,k,s): h=s/2; return [(np.array(p)@R_(k*math.pi/2).T+c,k+q,h) for p,q in(((h,h),0),((0,0),0),((2*s,0),1),((0,2*s),-1))]      # the middle one first
ROOT=(C0-np.array([5*S0/6]*2),0,S0)
def build():
    global big,pc,lev,kn,fr,key,fill,lines
    room(wall=10.4); key,fill=lights(3000,820,size=5); board(10.4,12.6); pl=prism("board",[(-3.55,-3.75),(3.35,-3.75),(3.35,3.05),(-3.55,3.05)],.0,.14,mat("bd","#EFE3CC",.75),uvs=.2,bev=.06)
    top=mat("btop",rough=.28,tex="brownie",spec=.6,bump=.25,coat=.25); inn=mat("binn",rough=.9,tex="brownin",spec=.2,bump=.4); gl=[mat("g%d"%i,c,.25,spec=.6,coat=.6) for i,c in enumerate(COL)]
    big=prism("big",poly(*ROOT),.14,.14+HT,top,inn,uvs=.155,bev=.07); pc=[]
    for i,t in enumerate(kids(*ROOT)):
        c=cent(*t); loc=(poly((0,0),0,t[2],.975)-np.array([5*t[2]/6]*2)); o=prism("pc%d"%i,loc,0,HT,top,inn,uvs=.155,bev=.06); g=prism("gl%d"%i,loc*.93,HT-.01,HT+.10,gl[i],bev=.045); q=group("p%d"%i,[o,g]); pc.append((q,o,g,c,t[1]*math.pi/2))
    lev=[]; T=[(ROOT,0)]
    for L in range(1,LV+1):
        T=[(k,i) for t,_ in T for i,k in enumerate(kids(*t))]; obs=[]
        if L>1:
            for i in range(4):
                for part in("b","g"):
                    V,F=[],[]
                    for (c,k,s),j in T:
                        if j!=i: continue
                        f=(.965,.965,.955,.94,.92)[L-1]; P=poly(c,k,s,f if part=="b" else f*.93); z0,z1=(.14,.14+HT) if part=="b" else (.14+HT-.01,.14+HT+.10*(.9 if L<4 else .7)); n=len(V); V+=[(x,y,z0) for x,y in P]+[(x,y,z1) for x,y in P]; F+=[(n+a,n+(a+1)%6,n+6+(a+1)%6,n+6+a) for a in range(6)]+[(n+6,n+7,n+8,n+9),(n+6,n+9,n+10,n+11)]
                    o=mesh("L%d%s%d"%(L,part,i),np.array(V),F,inn if part=="b" else gl[i],smooth=False); obs.append(o)
        lev.append(obs)
    kn=Knife(4.2,.6); fr=[Friend("mint",-3.1,5.8,.2,1.1,lean=-.28),Friend("purple",0,6.3,.2,1.1),Friend("yellow",3.1,5.8,.2,1.1)]
def chops():
    """where the knife comes down: (middle, direction) along the edges of the middle piece"""
    h=S0/2; o=ROOT[0]; return [((o[0]+h,o[1]+2.2*h),math.pi/2),((o[0]+2.2*h,o[1]+h),math.pi),((o[0]+.6*h,o[1]+2*h),math.pi),((o[0]+2*h,o[1]+.6*h),math.pi/2),((o[0]+3*h,o[1]+1.2*h),math.pi)]
def pose(t):
    small,little,mid_,three,size,form,each,a1,a2=[Q(k) for k in("small","little","mid_","three","size","form","each","again1","again2")]; T2,T3,T4,T5=each+1.45,a1+.10,a2+.10,a2+.78; L=0 if t<little-.05 else 1 if t<T2 else 2 if t<T3 else 3 if t<T4 else 4 if t<T5 else 5
    show(big,L==0); big.location.z=drop(t,-.05,2.6,.40); [show(o,L==1) for p in pc for o in p[1:3]]
    for l,obs in enumerate(lev,1): [show(o,l==L) for o in obs]
    st=[sm(t,size-.25+.20*i,.62)*(1-sm(t,each-.35+.10*(3-i),.60)) for i in range(4)]; sp=.15*sm(t,little-.05,.35)*(1-sm(t,each+.3,.4))
    for i,(q,o,g,c,a) in enumerate(pc):
        u=st[i]; d=(c-C0); d=d/max(1e-6,np.linalg.norm(d)) if i else np.zeros(2); p=c+d*sp; S_=np.array([.1,-.6]); z=.14+(HT+.10)*(i)*u+1.9*math.sin(math.pi*u)*(u<1); q.location=(*(p*(1-u)+S_*u),z); q.rotation_euler=(0,0,a*(1-u)+0*u); gp=pop_(t,(mid_ if i==0 else three+.17*(i-1))); g.scale=(max(.001,gp),max(.001,gp),1 if gp>0 else .001); show(g,L==1 and gp>.01)
    # a little bounce of everything on every new cut
    j=sum(.16*math.sin(math.pi*max(0,min(1,(t-x)/.26))) for x in(T2,T3,T4,T5))
    for obs in lev:
        for o in obs: o.location=(0,0,j)
    k0,dk=little-.95,.19; on=False
    for i,((x,y),a) in enumerate(chops()):
        q=(t-k0-i*dk)/dk
        if 0<=q<1 or (i==0 and -1.6<q<0) or (i==4 and 1<=q<2.5):
            h=1.6+1.9*(-q)**1.3 if q<0 else 1.5*abs(math.cos(math.pi*min(1,q))) if q<1 else 1.5+2.2*(q-1); d=np.array([math.cos(a),math.sin(a)]); kn.pose((x-d[0]*2.1,y-d[1]*2.1,.20+h),(0,0,a),True); on=True
    if not on: kn.pose((0,0,-60),on=False)
    b_=(1.3,3.9,7.0,10.2,13.2,16.9,20.9)
    for i,f in enumerate(fr): jy=hop(t,.36+.03*i,.40,.42)+hop(t,three+.2+.1*i,.42,.6)+sum(hop(t,x+.06*i,.36,.45) for x in(T2,T3,T4,T5)); f.pose(t,None,f.see((0,-.5,.9+2.6*min(st))),1.,jy,[b+.4*i for b in b_],turn=(.15,0,-.15)[i])
    camera((.3*math.sin(t*.25),-12.6,20.8),(0,.55+.5*min(st),0.),7.9-.3*sm(t,0,4)+.9*min(st)); anchor("mid",(C0[0],C0[1],1.3))
def pop_(t,t0,d=.32): x=(t-t0)/d; return 0. if x<=0 else 1. if x>=1 else 1-(1-x)**3*math.cos(x*6.)
if __name__=="__main__": build(); run(pose)
