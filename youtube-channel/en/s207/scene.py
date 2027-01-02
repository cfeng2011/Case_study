"""A donut cut straight down shows two circles side by side; cut by a knife that touches the dough on both sides of the hole (angle asin(r/R)) it shows two perfect circles that cross (Yvon Villarceau, 1848). Donut around the z axis, middle in the origin; the tilted plane holds the y axis and the direction D."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R,r=2.05,1.23; BE=math.asin(r/R); D=np.array([math.cos(BE),0,math.sin(BE)]); NR=np.array([-math.sin(BE),0,math.cos(BE)]); Y_=np.array([0,1.,0]); SC=.90; Z0=r*SC+.06; TP=math.sqrt(R*R-r*r)
GZ=np.load(D_+"/../b3/tex/donut_glaze.npy")
def lift(th,v): return .045*GZ[(np.asarray(v)/math.tau%1*GZ.shape[0]).astype(int)%GZ.shape[0],(np.asarray(th)/math.tau%1*GZ.shape[1]).astype(int)%GZ.shape[1]]
def onto(th,v,h=0.): q=r+h; return np.stack([(R+q*np.cos(v))*np.cos(th),(R+q*np.cos(v))*np.sin(th),q*np.sin(v)],-1)
def half(o,n,name):
    """the side of the donut that lies against the direction n"""
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,0),plane_no=tuple(n),clear_outer=True); d=bpy.data.meshes.new(name); bm.to_mesh(d); bm.free(); [d.materials.append(m) for m in o.data.materials]; d.polygons.foreach_set("use_smooth",np.full(len(d.polygons),True)); return put(bpy.data.objects.new(name,d))
def capt(m):
    """cut face of the tilted cut: one chord of the dough in every direction"""
    n,k=360,7; th=np.arange(n)/n*math.tau; a=np.arctan(np.cos(th)*math.tan(BE)); E=[]
    for s in(-1,1):
        re=np.full(n,r)
        for _ in range(3): h=np.sqrt(np.maximum(0,re**2-(R*np.sin(a))**2)); q=R*np.cos(a)+s*h; v=np.arctan2(q*np.sin(a),q*np.cos(a)-R); re=r+lift(th,v)
        E.append(q)
    w=np.linspace(0,1,k); V=[]
    for i in range(n): q=E[0][i]+(E[1][i]-E[0][i])*w; V.append(np.stack([q*np.cos(a[i])*math.cos(th[i]),q*np.cos(a[i])*math.sin(th[i]),q*np.sin(a[i])],-1))
    V=np.concatenate(V); F=[(i*k+j,i*k+j+1,((i+1)%n)*k+j+1,((i+1)%n)*k+j) for i in range(n) for j in range(k-1)]; uv=[(V[q]@D*.35,V[q][1]*.35) for f in F for q in f]; return mesh("capt",V,F,m,uv)
def capv(m):
    V,F,uv=[],[],[]; n=96; v=np.arange(n)/n*math.tau
    for th in(0.,math.pi): o=len(V); p=onto(np.full(n,th),v,lift(np.full(n,th),v)); V+=p.tolist(); F.append(tuple(o+i for i in range(n))); uv+=[(q[0]*.35,q[2]*.35) for q in p]
    return mesh("capv",V,F,m,uv,smooth=False)
def circ(s,ph): return s*r*Y_+R*(np.cos(ph)[:,None]*D+np.sin(ph)[:,None]*Y_)
def build():
    global G,W,Af,Ab,Bu,Bl,gt,gv,hand,dot,kn,kp,fr,pc,bead,plane
    room(wall=10.4); lights(3000,820,size=5); board(10.4,12.6); box("paper",(0,-.55,.012),(8.9,10.2,.024),mat("pap","#F3EBDC",.85),.01)
    o,sp=donut(R,r); cap=mat("crumb",rough=.9,tex="sponge",spec=.2); sm_=[mat("s%d"%i,c,.35,coat=.4) for i,c in enumerate(("#FFFFFF","#FFD23F","#4FA8FF","#4FD1B5","#8C5BE8"))]
    def spr(L):
        V,F,mi=[],[],[]; [(F.extend([tuple(a+len(V) for a in f) for f in F_]),mi.extend([c]*len(F_)),V.extend(map(tuple,W_))) for W_,F_,c,_ in L]; return mesh("sp",np.array(V),F,sm_,mi=mi)
    far=lambda n,s:spr([q for q in sp if s*(np.array(n)@q[3])>.12])
    W=group("W",[o,spr(sp)]); Ab=group("Ab",[half(o,(0,-1,0),"ab"),far((0,1,0),1),capv(cap)]); Af=group("Af",[half(o,(0,1,0),"af"),far((0,1,0),-1),capv(cap)]); Bu=group("Bu",[half(o,-NR,"bu"),far(NR,1),capt(cap)]); Bl=group("Bl",[half(o,NR,"bl"),far(NR,-1),capt(cap)])
    ca,cb=mat("gla","#1FA8FF",.35,emit=1.6),mat("glb","#FF3B6B",.35,emit=1.6); n=120; z=np.zeros((n,3))+np.linspace(0,1,n)[:,None]; gt=[mesh("gt%d"%i,*tube(z,.052,10),m) for i,m in enumerate((ca,cb))]; gv=[mesh("gv%d"%i,*tube(z,.052,10),m) for i,m in enumerate((ca,cb))]; hand=[mesh("hd%d"%i,*tube([(0,0,0),(0,0,.5),(0,0,1)],.045,8),m) for i,m in enumerate((ca,cb))]
    dot=[ball("dt%d"%i,(0,0,-40),.15,mat("dty","#FFD21F",.3,emit=1.2),24) for i in range(2)]; pc=[mesh("pc%d"%i,*tube(z,.050,10),mat("pcm%d"%i,c,.35,emit=1.5)) for i,c in enumerate(("#FFD21F","#3BE08A","#1FA8FF","#FF3B6B"))]; bead=ball("bead",(0,0,-40),.17,mat("beadw","#FFFFFF",.2,emit=.8,coat=.8),28)
    plane=box("plane",(0,0,0),(8.6,.10,.11),mat("bladeg","#FFFFFF",.30,emit=.9),.02,2)
    G=group("G",[W,Ab,Af,Bu,Bl]+gt+gv+hand+dot+pc+[bead,plane]); G.scale=(SC,)*3; kn=Knife(8.6,.9); kn.g.parent=G
    fr=[Friend("mint",-3.1,6.0,.2,1.1,lean=-.28),Friend("yellow",0,6.5,.2,1.1),Friend("pink",3.1,6.0,.2,1.1)]
def vis(g,on): [show(o,on) for o in g.children_recursive]
def draw_(o,P,g,wd=.052):
    """the part g of a closed line"""
    on=g>.004; show(o,on)
    if on: n=120; x=np.linspace(0,min(g,1.)*(len(P)-1),n); i=np.minimum(x.astype(int),len(P)-2); k=(x-i)[:,None]; move(o,tube(P[i]*(1-k)+P[i+1]*k,wd,10)[0])
def pose(t):
    straight,twoc,but,tilt,like,go,again,cross,perfect,trick,touch,both,so,four,every=[Q(k) for k in("straight","twoc","but","tilt","like","go","again","cross","perfect","trick","touch","both","so","four","every")]
    ph=np.linspace(0,math.tau,241); fall=drop(t,-.06,2.6,.36)
    c0=straight+.02; s1=sm(t,c0+.22,.5)*(1-sm(t,but-.15,.45)); tc=go-.18; cutd=t>=tc+.28; D0,D1=trick-.10,so-.20      # phases: straight cut, tilted cut, side view, four circles
    A=c0+.15<t<but+.30; B=cutd and t<D0+.19; C=D0+.19<=t<D1+.19; E=t>=D1+.19
    vis(W,not(A or cutd) or E); vis(Ab,A or C); vis(Af,A); Af.location=(0,-7.5*s1*s1,-4.2*s1*s1); Af.rotation_euler=(1.1*s1*s1,0,0)
    up=sm(t,tc+.34,.75); vis(Bu,B and up<.98); Bu.location=tuple(NR*(.05+5.6*up**1.5)+np.array([-3.2*up*up,0,2.6*up*up])); Bu.rotation_euler=(0,-.9*up,0); vis(Bl,B)
    ps=sm(t,tc+.52,.75)*(1-sm(t,D0-.25,.5)); k=(1-.999*sm(t,D0,.20)) if B else pop_((t-D0-.15)/.40) if C and t<D1 else max(.001,1-sm(t,D1,.20)) if C else pop_((t-D1-.15)/.42) if E else 1.
    tu=ps*(1-sm(t,D0-.25,.4)); yaw=math.pi/2*ps+(.10*math.sin((t-again)*.8)*ps if B else 0)+(.30*math.sin((t-so-.3)*1.1)*sm(t,so,.6) if E else 0); M=Matrix.Rotation(-math.radians(17)*tu,3,"X")@Matrix.Rotation(yaw,3,"Z"); G.rotation_euler=M.to_euler(); G.location=(0,0,(r*SC*max(k,.001)+.06 if C or E else Z0+fall)+.95*tu); G.scale=(SC*max(k,.001),)*3
    # two circles of the straight cut
    g=sm(t,twoc-.10,.45)*(1-sm(t,but-.20,.25))+(sm(t,D0+.35,.3) if C else 0)
    for i,o in enumerate(gv): x=(-R,R)[i]; draw_(o,np.stack([x+(r+.02)*np.cos(ph),0*ph-.05,(r+.02)*np.sin(ph)],-1),g if A or C else 0)
    # two circles of the tilted cut
    for i,(o,s) in enumerate(zip(gt,(-1,1))): draw_(o,circ(s,ph)+NR*.05,sm(t,again+.10+.45*i,.60) if B else 0)
    for i,(o,s) in enumerate(zip(hand,(-1,1))):
        a=sm(t,perfect-.25,.2)*(1-sm(t,trick-.55,.2)); on=B and a>.02; show(o,on)
        if on: q=(t-perfect)*4.4+i*1.2; p0=s*r*Y_+NR*.06; p1=p0+R*a*(math.cos(q)*D+math.sin(q)*Y_); move(o,tube([p0,(p0+p1)/2,p1],.045,8)[0])
    # crossing points, later the places where the knife touches
    for i,(o,s) in enumerate(zip(dot,(-1,1))):
        a=pop_((t-cross-.10-.12*i)/.3)*(1-sm(t,perfect-.3,.2)) if B else pop_((t-(touch,both)[i]-.05)/.3) if C else 0; show(o,a>.02); o.scale=(max(a,.01),)*3; o.location=tuple(s*TP*D+(NR*.06 if B else np.array([0,-.16,0])))
    a=sm(t,trick+.35,.45) if C else 0; show(plane,a>.02); plane.scale=(max(a,.01),1,1); plane.rotation_euler=(0,-BE,0); plane.location=(0,-.12,0)
    # knife
    if c0-.55<t<c0+.55: u=(t-c0)/.22; h=.10+max(0,-u)*3.4 if u<1 else .10+(u-1)*4.6; kn.pose((-4.3,0,-r-.02+h-.10 if abs(u)<1e-9 else -r+h),(0,0,0),True)
    elif tilt-.35<t<tc+.62:
        M_=Matrix((Vector(Y_),Vector(NR),Vector(D))).transposed(); s=2.95+3.6*(1-sm(t,tilt-.35,.5))-.45*sm(t,like,.3)+.07*math.sin(t*5.)*(t<tc); s=lerp(s,-3.55,sm(t,tc,.36)); s=s-4.5*sm(t,tc+.34,.28); kn.pose(tuple(D*s-4.3*Y_),M_.to_euler(),True)
    else: kn.pose((0,0,-60),on=False)
    # four circles through one point
    th0,v0=math.radians(-90),math.radians(58); H=.075
    show(bead,E)
    if E: bead.location=tuple(onto(np.array(th0),np.array(v0),.09)); k_=pop_((t-so-.1)/.3); bead.scale=(max(k_,.01),)*3
    for i,o in enumerate(pc):
        if not E: show(o,False); continue
        if i==0: P=onto(ph+th0,0*ph+v0,H)
        elif i==1: P=onto(0*ph+th0,ph+v0,H)
        else:      # slanted circle: through the tube angle v0, then turned around the axis to the point
            s=(-1,1)[i-2]; f0=math.pi/2-v0; C_=circ(s,np.array([f0,-f0])); tv=lambda p:math.atan2(p[2],math.hypot(p[0],p[1])-R); q=min((0,1),key=lambda j:abs(tv(C_[j])-v0)); f0=(f0,-f0)[q]; P=circ(s,f0+ph); da=th0-math.atan2(P[0][1],P[0][0]); e_=P.copy(); rh=np.hypot(P[:,0],P[:,1]); tb=np.stack([(rh-R)*P[:,0]/rh,(rh-R)*P[:,1]/rh,P[:,2]],-1)/r; P=P+tb*H; c_,s_=math.cos(da),math.sin(da); P=np.stack([c_*P[:,0]-s_*P[:,1],s_*P[:,0]+c_*P[:,1],P[:,2]],-1)
        draw_(o,P,sm(t,four-.15+.26*i,.55),.050)
    b_=(1.5,4.2,7.6,11.0,14.3,17.7,21.0,24.2); at=(0,0,1.6); jy=lambda i:hop(t,cross+.3+.12*i,.42,.55)+hop(t,every+.3+.12*i,.42,.5)
    for i,f in enumerate(fr): f.pose(t,None,f.see(at),1. if t<like or t>again else .15,jy(i),[x+.4*i for x in b_],turn=(.16,0,-.16)[i])
    el=math.radians(36+(-10*sm(t,D0,.5)+12*sm(t,D1,.5))); T=np.array([0,0,1.5]); Rr=22.; camera(tuple(T+Rr*np.array([.02*math.sin(t*.4),-math.cos(el),math.sin(el)])),tuple(T),7.35-.3*sm(t,0,3.))
    mx=Matrix.Translation(G.location)@G.rotation_euler.to_matrix().to_4x4()@Matrix.Scale(SC,4); [anchor(n_,tuple(mx@Vector(tuple(p)))) for n_,p in(("t0",-TP*D),("t1",TP*D),("v0",(-R,0,0)),("v1",(R,0,0)),("bead",onto(np.array(th0),np.array(v0),.09)))]
def pop_(x): return 0. if x<=0 else 1. if x>=1 else 1-(1-x)**3*math.cos(x*6.)
if __name__=="__main__": build(); run(pose)
