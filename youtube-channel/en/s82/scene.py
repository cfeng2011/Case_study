"""Cone glasses filled to half their height: eight of them fill one glass. Pouring is computed: the liquid surface stays level, what no longer fits below the lip flows out."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R,H,Z0=1.62,2.45,1.80; XA,XB=-1.86,1.86; N=64; RY=lambda a:Matrix.Rotation(a,3,"Y")
def cone_bm(k=1.):
    bm=bmesh.new(); a=bm.verts.new((0,0,0)); c=[bm.verts.new((R*k*math.cos(i*math.tau/N),R*k*math.sin(i*math.tau/N),H*k)) for i in range(N)]; [bm.faces.new((a,c[(i+1)%N],c[i])) for i in range(N)]; bm.faces.new(c); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); return bm
def below(phi,off):
    """liquid in a glass tilted by phi, below the level plane at height off over the tip"""
    bm=cone_bm(.985); n=RY(-phi)@Vector((0,0,1)); r=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],dist=1e-7,plane_co=n*off,plane_no=n,clear_outer=True,clear_inner=False); e=[g for g in r["geom_cut"] if isinstance(g,bmesh.types.BMEdge)]
    if e: bmesh.ops.triangle_fill(bm,use_beauty=True,use_dissolve=False,edges=e); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    return bm
def vol(bm): v=abs(bm.calc_volume()) if bm.faces else 0.; bm.free(); return v
lipz=lambda phi:(H*math.cos(phi)-R*math.sin(phi))*.985
V1=vol(cone_bm(.985)); TB=[]      # tilt -> largest volume, level for 1/8
for i in range(0,66):
    p=math.radians(i); m=vol(below(p,lipz(p))) if lipz(p)>1e-3 else 0.
    if m>=V1/8:
        a,b=0.,max(lipz(p),.01)
        for _ in range(16): c=(a+b)/2; a,b=(c,b) if vol(below(p,c))<V1/8 else (a,c)
        TB.append((m/V1,(a+b)/2,1/8))
    else: TB.append((m/V1,lipz(p),m/V1))
def look(p):
    x=max(0,min(64.99,math.degrees(p))); i=int(x); u=x-i; return tuple(TB[i][k]*(1-u)+TB[i+1][k]*u for k in range(3))
def goblet(name):
    g=mat("glass","#EAF4FF",.04,alpha=.13,spec=.9,coat=1.); g2=mat("glass2","#EAF4FF",.05,alpha=.26,spec=.9,coat=1.); bw=lathe("bowl",[(.05,Z0+.02),(R*.5,Z0+H*.5),(R,Z0+H)],g,72); rm=ring("rimg",R,.030,mat("rimg","#FFFFFF",.05,alpha=.75,spec=1.,coat=1.),72,10); rm.location.z=Z0+H; st=lathe("stem",[(.0,.05),(.95,.05),(1.05,.09),(1.05,.13),(.30,.20),(.10,.34),(.075,.9),(.085,1.5),(.15,Z0-.02),(.12,Z0+.10),(0,Z0+.12)],g2,48); return group(name,[bw,rm,st])
def build():
    global key,fill,B,A,LQ,LB,half,st_,fr,TBL
    room(wall=9.6); key,fill=lights(2500,900,key=(-6,-9,15),size=5); area("rimL",(6,6,9),(0,0,3),4,900,"#BFD9FF"); board(10.4,9.2); d=mat("drink","#FF1240",.12,alpha=.92,spec=.6,coat=.6,emit=.16); d2=mat("drink2","#FFD33D",.12,alpha=.95,spec=.6,coat=.6,emit=.55); B=goblet("B"); B.location=(XB,0,0); A=[goblet("A0"),goblet("A1")]; LQ=[]
    for i in range(2): q=bpy.data.meshes.new("lq"); q.materials.append(d); LQ.append(put(bpy.data.objects.new("lq",q)))
    q=bpy.data.meshes.new("lb"); bm=cone_bm(.985); bm.to_mesh(q); bm.free(); q.materials.append(d); LB=put(bpy.data.objects.new("LB",q)); half=put(bpy.data.objects.new("half",q.copy())); half.data.materials[0]=d2
    st_=mesh("stream",*tube(np.zeros((24,3))+np.linspace(0,1,24)[:,None],.05,10),d); fr=[Friend("yellow",-3.0,6.3,.55,1.25),Friend("pink",3.0,6.3,.55,1.25,lean=-.28)]
def liquid(o,p,off,M,on):
    show(o,on)
    if on: bm=below(p,off); o.data.clear_geometry(); bm.to_mesh(o.data); bm.free(); o.matrix_world=M
def pose(t):
    this,many,two,one,mc,w1,high,wide,deep,eighth,so,eighty,missing=[Q(k) for k in("this","many","two","one","mc","w1","bhigh","bwide","bdeep","eighth","so","eighty","missing")]; end=Q("total",32.); cd=Q("cd"); C=[Q(f"c{i}",99) for i in range(1,9)]; PH=math.radians(60)
    FULL=1.; vt=0.; flow=0.; lipw=None; LIP=np.array([XB-.32,0,Z0+H+.62])
    for a in(0,1): [show(o,False) for o in A[a].children]; show(LQ[a],False)
    for k,c in enumerate(C):
        a=k%2; tin=c-.80; t0=c-.32; tout=c+.26; prev=C[k-1] if k else -9
        tilt=PH*sm(t,t0-.10,.62) if t<tout else PH*(1-sm(t,tout,.35)); left=look(PH*sm(t,t0-.10,.62))[2]; poured=1/8-left if t>t0-.10 else 0.; poured=1/8 if t>tout else poured; vt+=poured
        if k==0: start=np.array([XA,0,0.]); show_=t<tout+.5
        else: start=np.array([-6.8,0,.6]); show_=tin-.05<t<tout+.5
        if not show_: continue
        lp=Vector((R,0,Z0+H)); u=sm(t,tin,.40); loc=np.array(LIP)-np.array(RY(tilt)@lp); p0=np.array(LIP)-np.array(lp); p=start*(1-u)+p0*u if t<t0-.10 else loc
        if t>tout: v=sm(t,tout,.42); p=loc*(1-v)+np.array([-4.2,0,9.5])*v
        if t<tin: p=start+np.array([0,0,0])
        A[a].location=tuple(p); A[a].rotation_euler=(0,tilt,0); [show(o,True) for o in A[a].children]
        if t<tout:
            m,off,v_=look(tilt); M=Matrix.Translation(Vector(p)+RY(tilt)@Vector((0,0,Z0)))@RY(tilt).to_4x4()
            if v_>1e-4: liquid(LQ[a],tilt,off,M,True)
        if t0-.10<t<tout: dv=(look(PH*sm(t,t0-.10,.62))[2]-look(PH*sm(t+.03,t0-.10,.62))[2])/.03; flow=max(flow,dv); lipw=LIP
    # target glass
    dr=sm(t,eighty-.25,.8); lv=vt*(1-dr)+.512*dr if t>w1 else vt; h=max(1e-3,lv)**(1/3); LB.location=(XB,0,Z0+.02); LB.scale=(h,)*3; show(LB,lv>1e-3)
    if lipw is not None and flow>.02:
        z1=Z0+H*h*.985; s=np.linspace(0,1,24); P_=np.stack([lipw[0]+.02+.30*s,0*s,lipw[2]*(1-s**1.7)+z1*s**1.7],1); r=min(.15,.05+.10*math.sqrt(min(1,flow/.6))); move(st_,tube(P_,r*(1-.35*s),10)[0]); show(st_,True)
    else: show(st_,False)
    # the half cone inside the full one
    hf=sm(t,w1+.05,.4)*(1-sm(t,eighty-.5,.3)); show(half,hf>.02); half.location=(XB,0,Z0+.015); half.scale=(.5*1.02*max(hf,.02),)*3; half.location.z=Z0+.02-.012
    mv=sm(t,w1-.25,.8); X=XB*mv
    b_=(1.5,3.9,6.8,10.1,13.7,17.4,20.8,24.6,28.1,31.7); tg=(XB,0,3.) if t>cd else (XA,0,3.); jy=lambda i:hop(t,C[7]+.45+.1*i,.42,.6)+hop(t,eighth+.2+.1*i,.42,.4); n=sum(t>c+.1 for c in C)
    for i,f in enumerate(fr): f.at=np.array([*f.p]); f.pose(t,None,f.see(tg),(1.-.9*sm(t,missing,.3)) if t>missing else 1.-.5*(sm(t,C[1],.3)*(1-sm(t,C[7],.3))),jy(i),[b+.4*i for b in b_],turn=(.22,-.22)[i])
    el=math.radians(15); T=np.array([X*.80,0,3.05+.35*(1-mv)*sm(t,two,.8)]); camera(tuple(T+22*np.array([.02*math.sin(t*.3),-math.cos(el),math.sin(el)])),tuple(T),7.85-.25*sm(t,0,4.)-1.6*mv)
    anchor("A",(XA,0,Z0+H*.5)); anchor("Ah",(XA-R*.62,0,Z0+H*.5)); anchor("B",(XB,0,Z0+H+.4)); anchor("lv",(XB+R*h*.985,0,Z0+H*h*.985)); anchor("half",(XB,0,Z0+H*.36))
    for n_,p in dict(h0=(XB-R*.5-.0,0,Z0),h1=(XB-R*.5,0,Z0+H*.5),t0=(XB-R-.3,0,Z0),t1=(XB-R-.3,0,Z0+H),wl=(XB-R*.5,0,Z0+H*.5),wr=(XB+R*.5,0,Z0+H*.5),bl=(XB-R,0,Z0+H),br=(XB+R,0,Z0+H),mis=(XB,0,Z0+H*.92),top=(XB+R,0,Z0+H)).items(): anchor(n_,p)
if __name__=="__main__": build(); run(pose)
