"""Everyone in one box: every round the camera steps back by a factor of ten and 1,000 boxes make the next one. Cell for one person: half a meter each way."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
import party; party.RX=-.16
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
E=4.0; YAW,PIT=math.radians(-24),math.radians(11.5); PV=np.array([-3.35,-1.2,0.]); EA=-1.75; KEYS=("k0","k1","k2","k3","k4"); NAMES=("yellow","pink","green","orange","purple","red","mint","blue"); ZT=.95
def zoom(t): return sum(sm(t,Q(k)-.10,ZT) for k in KEYS[1:4])+math.log10(2)*sm(t,Q("all_")+.1,1.1)
def cube(name,m):
    V=[(x,y,z) for z in(-.5,.5) for x,y in((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))]; F=[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)]; uv=[(0,0),(1,0),(1,1),(0,1)]*6; return mesh(name,V,F,m,uv,smooth=False)
def frame_v(s,r):
    """twelve bars of a box with side s, corner at 0"""
    V=[]; F=[]
    for a,b in(((0,0,0),(1,0,0)),((1,0,0),(1,1,0)),((1,1,0),(0,1,0)),((0,1,0),(0,0,0)),((0,0,1),(1,0,1)),((1,0,1),(1,1,1)),((1,1,1),(0,1,1)),((0,1,1),(0,0,1)),((0,0,0),(0,0,1)),((1,0,0),(1,0,1)),((1,1,0),(1,1,1)),((0,1,0),(0,1,1))):
        v,f=tube([tuple(np.array(a)*s),tuple(np.array(b)*s)],r,8); k=len(V); V+=[tuple(q) for q in v]; F+=[tuple(i+k for i in g) for g in f]
    return V,F
def build():
    global one,I1,I23,I4,fra,refs,earth,grid,empty
    reset("#9ED4FF",.85,expo=.12); sun("sun",(.35,.75,-.95),3.6,5,"#FFF1D8"); g=mat("ground","#8CCB6B",.95,spec=.1); mesh("ground",[(-190,-40,0),(190,-40,0),(190,300,0),(-190,300,0)],[(0,1,2,3)],g)
    rg=np.random.default_rng(3); cl=mat("cloud","#FFFFFF",1.,emit=.45)
    for i in range(13):
        x,y,z=-62+i*13.+rg.uniform(-3,3),118,rg.uniform(8,17); [ball("cl",(x+dx,y,z+dz),r_,cl,24,(1.25,.6,.8)) for dx,dz,r_ in((0,0,3.2),(3.3,-.3,2.4),(-3.3,-.5,2.2),(1.3,1.4,2.2))]
    lm=mat("gl","#E4F6D6",.9); grid=[]
    for j in range(5):
        V=[]; F=[]; n=22; w=.0045
        for i in range(-n,n+1):
            for a in(0,1): q=[(i-w,-n,0),(i+w,-n,0),(i+w,n,0),(i-w,n,0)]; q=[(y,x,z+.0006) for x,y,z in q] if a else q; k=len(V); V+=q; F.append((k,k+1,k+2,k+3))
        grid.append(mesh("grid",V,F,lm,smooth=False))
    one=Friend("yellow",*(PV+E/2),E/2*.97,hat=None); I1=[]
    for i,n in enumerate(NAMES):
        o=mesh("i1%d"%i,[(0,0,0)]*125,[],mat("x")); o.instance_type="VERTS"; o.show_instancer_for_render=False; sk=mat("skin"+n,SKIN[n],.42,spec=.35,coat=.2,emit=.06); k=.5/1.18; L=[ball("h",(0,0,0),.497,sk,28)]
        R_=Matrix.Rotation(math.radians(-24),3,"Z")@Matrix.Rotation(-.16,3,"X"); V=[]; F=[]
        for d in(-.42,.42): f=(R_@Vector((d,-1.02,.18))).normalized()*1.10*k; L+=[ball("e",tuple(f),.27*k,mat("eyew","#FFFFFF",.25,coat=.5),14),ball("p",tuple(f*1.16),.16*k,mat("pupil","#0B1020",.2,coat=.6),12)]
        mv=[tuple(R_@Vector((1.02*.5*math.sin(a)*math.cos(e_),-1.02*.5*math.cos(a)*math.cos(e_),1.02*.5*math.sin(e_)))) for a,e_ in((u*.34,-.36-.15*(1-u*u)+.05) for u in np.linspace(-1,1,9))]; L.append(mesh("m",*tube(mv,.05*k,6),mat("mouth","#5A1626",.4))); h=group("crew",L); h.parent=o; I1.append((o,h,MIX[i]))
    I23=[]
    for m,tx in((2,"crowd1"),(3,"crowd2")):
        L=[]
        for i in range(8): o=mesh(f"i{m}{i}",[(0,0,0)]*125,[],mat("x")); o.instance_type="VERTS"; o.show_instancer_for_render=False; c=cube("cb",mat(tx+str(i),rough=.6,tex=tx+str(i),spec=.25)); c.parent=o; L.append((o,c,MIX[i]))
        I23.append(L)
    I4=[cube("c4",mat(f"crowd3{(3*i+2)%8}",rough=.6,tex=f"crowd3{(3*i+2)%8}",spec=.25)) for i in range(8)]; fra=[mesh("frame",*frame_v(1.,.01),mat("edge","#FFFFFF",.3,spec=.5,coat=.5,emit=.25)) for _ in range(5)]
    n=64; V=[(1.45*math.cos(la)*math.cos(lo),1.45*math.cos(la)*math.sin(lo),1.45*math.sin(la)) for la in np.linspace(-math.pi/2,math.pi/2,n//2+1) for lo in np.linspace(-math.pi,math.pi,n+1)]; F=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n//2) for i in range(n)]; earth=mesh("earth",V,F,mat("earthm",rough=.55,tex="earth",spec=.4,coat=.1),[((i+a)/n,(j+b)/(n//2)) for j in range(n//2) for i in range(n) for a,b in((0,0),(1,0),(1,1),(0,1))]); refs=[None,lamp(),tower(),empire(),burj()]
def lamp():
    m=mat("lamp","#3A4460",.4,metal=.5); h=E; q=ball("bulb",(.52,0,h*.93),.14,mat("bulb","#FFF2C0",.4,emit=2.),20); return group("r1",[mesh("lp",*tube([(0,0,0),(0,0,h*.90),(.06,0,h*.96),(.20,0,h*.985),(.52,0,h*.985)],.055,12),m),lathe("lb",[(0,0),(.20,0),(.17,.12),(.07,.22),(0,.22)],m,24),box("lh",(.52,0,h*.965),(.44,.20,.07),m,.02),q])
def tower():
    w=mat("tw","#E9DFD0",.7); g=mat("tg","#3F6EA8",.2,coat=.6); h=E*.94; L=[box("b",(0,0,h/2),(1.15,1.15,h),w,.03)]
    for i in range(15):
        z=h*(i+.55)/15
        for j in range(4): L+=[box("w",(-.42+.28*j,-.58,z),(.17,.03,.14),g),box("w",(-.58,-.42+.28*j,z),(.03,.17,.14),g)]
    return group("r2",L)
def empire():
    m=mat("esb","#CFC4B2",.6); k=E/500; L=[]; wl=mat("esw","#7D8CA6",.3,coat=.4)
    for a,b,w,d in((0,25,129,57),(25,105,96,50),(105,250,72,46),(250,320,58,42),(320,381,42,34)): L.append(box("e",(0,0,(a+b)/2*k),(w*k*1.15,d*k*1.5,(b-a)*k),m,.01)); L+=[box("s",(x*w*k*1.15,-d*k*.75,(a+b)/2*k),(.022,.012,(b-a)*k*.94),wl) for x in np.linspace(-.42,.42,max(3,int(w/12)))]+[box("s",(-w*k*.575,y*d*k*1.5,(a+b)/2*k),(.012,.022,(b-a)*k*.94),wl) for y in np.linspace(-.38,.38,5)]
    return group("r3",L+[lathe("t",[(0,381*k),(10*k,381*k),(9*k,400*k),(3*k,410*k),(1.6*k,443*k),(0,443*k)],m,16)])
def burj():
    m=mat("brj","#AFC3DA",.25,metal=.5,coat=.4); k=E/1000; L=[]
    for j in range(3):
        a=math.radians(90+120*j)
        for i,(h,r) in enumerate(((210-30*j,62),(340-35*j,46),(470-35*j,31),(585-30*j,17))): L.append(lathe("w",[(0,0),(15*k*1.25,0),(15*k*1.25,h*k),(0,h*k)],m,16)); L[-1].location=(r*k*1.25*math.cos(a),r*k*1.25*math.sin(a),0)
    return group("r4",L+[lathe("c",[(0,0),(22*k,0),(20*k,500*k),(14*k,610*k),(9*k,690*k),(4*k,740*k),(1.5*k,828*k),(0,828*k)],m,20)])
MIX=np.random.default_rng(12).permutation(1000).reshape(8,125)
_r=np.random.default_rng(5); NR_=168; _q=_r.permutation(49*4)%49; _d=_r.normal(size=(NR_,3))*(.6,.6,.6)+(-1.1,-.35,-.25); PR0=np.array([1.5,-.6,4.9])+1.40*_d/np.linalg.norm(_d,axis=1)[:,None]
PR2=np.concatenate([np.array([(x,y,z) for x,y in _r.permutation(np.array([(a,b) for a in range(7) for b in range(7)]))]) for z in range(4)])[:NR_]*.56+PV+(.32,.32,.28)+_r.uniform(-.04,.04,(NR_,3))*(1,1,0); PR1=(PR0+PR2)/2+(0,0,1.7); TLR=-.30+np.arange(NR_)*.0105      # the people who rain out of the Earth at the start
def fill(t,k):
    """how far each of the ten layers has come down (1 = in place), for the round that starts at k"""
    return [max(0.,min(1.,(t-Q(k)-.12-.082*j)/.14)) for j in range(10)]
G3=np.array([(x,y,z) for z in range(10) for y in range(10) for x in range(10)],float)
def place(o,ix,c,u,corner):
    """cells of size c, layers dropping in"""
    lay=G3[ix][:,2].astype(int); uu=np.array(u)[lay]; V=(G3[ix]+.5)*c+PV; V[:,2]+=(1-uu)**2*.9; hid=uu<=0
    if not corner: hid|=(ix==0)
    V[hid]=(0,0,-90); move(o,V)
def pose(t):
    Z=zoom(t); z0=t<Q("k0")-.12; f=10**(-Z); one.pose(0.,tuple(PV+E/2),(.35*math.sin(t*1.6),.1),1.,0.,(),1. if any(abs(t-b)<.07 for b in(Q("k0")+.9,Q("k0")+2.1)) else 0.,math.radians(-20)); dr=max(0,1-(t-Q("k0")+.12)/.38)**2*7; on1=not z0 and Z<1-1e-6
    M=Matrix.Translation(PV)@Matrix.Scale(f,4)@Matrix.Translation(-Vector(PV))@Matrix.Translation((0,0,dr))
    for o in [one.h,one.m]+[q for e in one.eyes for q in e[:3]]: o.matrix_basis=M@o.matrix_basis
    for o in [one.h,one.m]+[q for e in one.eyes for q in e[:3]]:
        if not on1: show(o,False)
    u=fill(t,"k1"); c=E/10*10**(1-Z)
    for j,(o,h,ix) in enumerate(I1 if z0 else []):
        g=1-sm(t,Q("k0")-.42,.2); [show(q,g>0) for q in h.children]; h.scale=(.54*max(g,.01),)*3; V=np.full((125,3),(0.,0.,-90.)); tt=np.clip((t-TLR[j::8])/.55,0,1)[:,None]; X=(1-tt)**2*PR0[j::8]+2*tt*(1-tt)*PR1[j::8]+tt*tt*PR2[j::8]; X[tt[:,0]<=0]=(0,0,-90); V[:len(X)]=X; move(o,V)
    for o,h,ix in ([] if z0 else I1):
        vis=t>Q("k1") and Z<2-1e-6; [show(q,vis) for q in h.children]; h.scale=(c,c,c)
        if vis: place(o,ix,c,u,Z>=1-1e-6)
    for m,(k,L) in enumerate(zip(("k2","k3"),I23),2):
        u=fill(t,k); c=E/10*10**(m-Z); vis=t>Q(k) and Z<m+1+1e-6 and not(m==3 and False)
        if m==3: vis=t>Q(k)
        for o,cb,ix in L:
            show(cb,vis and (m==2 or t<Q("all_")+.1)); cb.scale=(c*.985,)*3
            if vis: place(o,ix,c,u,Z>=m-1e-6)
    c=E*10**(3-Z)
    for i,q in enumerate(I4): x,y,z=i%2,i//2%2,i//4; a=max(0,min(1,(t-Q("all_")-.10-.13*i)/.18)) if i else 1.; show(q,t>=Q("all_")+.1 and a>0); q.scale=(c*.99,)*3; q.location=(PV[0]+(x+.5)*c,PV[1]+(y+.5)*c,PV[2]+(z+.5)*c+(1-a)**2*1.4)
    for j,o in enumerate(fra):
        s=E*10**(j-Z) if j<4 else 2*E*10**(3-Z); on=.10*E<s<2.3*E and (t>Q("all_") or j<4); show(o,on); on and (move(o,frame_v(s,.022)[0]),setattr(o,"location",tuple(PV)))
    for j,o in enumerate(grid): s=E*10**(j-Z); show(o,.09*E<s<6*E); o.location=(PV[0],PV[1],.004+.0015*j); o.scale=(s,s,1)
    for j,o in enumerate(refs):
        if o is None: continue
        a=Q(("k1","k2","k3","all_")[j-1])+(.75 if j<4 else 1.15); g=sm(t,a,.35)*(1.12-.12*sm(t,a+.25,.2)); s=10**(min(0,j-Z)) if j<4 else 1.; p0=np.array([2.75,-.2,0]); p=PV+(p0-PV)*s; o.location=tuple(p); o.scale=(s*max(g,.001),)*3; [show(q,g>0 and s>.03) for q in o.children]; anchor(f"r{j}",(2.75,-.2,(E,E*.94,443*E/500,828*E/1000)[j-1]))
    gone=sm(t,Q("k0")-.30,.25); earth.location=(1.5-.3*gone,-.6,4.9+9*gone); earth.rotation_euler=(.35,0,t*.55+EA); show(earth,gone<1); anchor("ea",tuple(earth.location)); anchor("bm",tuple(PV+E/2))
    yaw=YAW; e=np.array([math.sin(yaw)*math.cos(PIT),-math.cos(yaw)*math.cos(PIT),math.sin(PIT)]); cc=np.array([0.05,0,2.35]); camera(tuple(cc+e*23),tuple(cc),8.3); anchor("bx",tuple(PV+np.array([E/2,0,E+.3]))); anchor("bf",tuple(PV+np.array([E/2,0,E/2])))
if __name__=="__main__": build(); run(pose)
