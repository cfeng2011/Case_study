"""Six glasses, three full, three empty: pour number 2 into number 5. The liquid keeps its volume and stays level; what no longer fits below the lip flows out."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
import party; party.RX=-.34
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R,H,N=.50,1.78,40; BT=.09; SP=1.30; XS=[(i-2.5)*SP for i in range(6)]; RI=R-.045; RY=lambda a:Matrix.Rotation(a,3,"Y"); LV=.80
def cyl():
    bm=bmesh.new(); a=[bm.verts.new((RI*math.cos(i*math.tau/N),RI*math.sin(i*math.tau/N),BT)) for i in range(N)]; b=[bm.verts.new((RI*math.cos(i*math.tau/N),RI*math.sin(i*math.tau/N),H)) for i in range(N)]; bm.faces.new(a[::-1]); bm.faces.new(b); [bm.faces.new((a[i],a[(i+1)%N],b[(i+1)%N],b[i])) for i in range(N)]; return bm
def below(phi,off):
    """liquid in a glass tilted by phi, below the level plane at height off over the middle of the foot"""
    bm=cyl(); n=RY(-phi)@Vector((0,0,1)); r=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],dist=1e-7,plane_co=n*off,plane_no=n,clear_outer=True,clear_inner=False); e=[g for g in r["geom_cut"] if isinstance(g,bmesh.types.BMEdge)]
    if e: bmesh.ops.triangle_fill(bm,use_beauty=True,use_dissolve=False,edges=e); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    return bm
def vol(bm): v=abs(bm.calc_volume()) if len(bm.faces)>3 else 0.; bm.free(); return v
lipz=lambda p: H*math.cos(p)-RI*math.sin(p); V0=vol(below(0.,BT+(H-BT)*LV))
MX=[vol(below(math.radians(i),lipz(math.radians(i))-1e-4)) if lipz(math.radians(i))>-RI else 0. for i in range(0,126)]; assert MX[0]>V0*1.2,(MX[0],V0)
def most(p): x=max(0,min(124.99,math.degrees(p))); i=int(x); return MX[i]*(1-x+i)+MX[i+1]*(x-i)
def level(phi,v):
    a,b=-RI-.05,H+.1
    for _ in range(18): c=(a+b)/2; a,b=(c,b) if vol(below(phi,c))<v else (a,c)
    return (a+b)/2
def build():
    global G,LQ,st_,fr,glow
    room(); lights(2100,760); area("rimL",(6,6,9),(0,0,1),4,800,"#BFD9FF"); board(13.5,12.5); g=mat("glass","#EAF4FF",.04,alpha=.15,spec=.9,coat=1.); g2=mat("glass2","#EAF4FF",.05,alpha=.34,spec=.9,coat=1.); d=mat("drink","#FF8A00",.12,alpha=.96,spec=.6,coat=.6,emit=.22); G=[];LQ=[]
    for i in range(6):
        bw=lathe("bowl",[(0,.0),(R-.03,.0),(R,.04),(R,H),(RI,H),(RI,BT),(0,BT)],g,56); rm=ring("rimg",R-.02,.026,mat("rimg","#FFFFFF",.05,alpha=.8,spec=1.,coat=1.),56,8); rm.location.z=H; ft=ring("foot",R-.06,.035,g2,56,8); ft.location.z=.04; G.append(group("gl%d"%i,[bw,rm,ft])); G[-1].location=(XS[i],0,0); q=bpy.data.meshes.new("lq"); q.materials.append(d); LQ.append(put(bpy.data.objects.new("lq",q)))
    st_=mesh("stream",*tube(np.zeros((24,3))+np.linspace(0,1,24)[:,None],.05,10),d); fr=[Friend("pink",-2.75,3.5,1.0,1.10),Friend("mint",0.,4.0,1.05,1.10),Friend("green",2.75,3.5,1.0,1.10)]
    c=[mat("cst%d"%k,("#3D8BFF","#F2404F")[k],.8) for k in(0,1)]; [lathe("cst",[(0,.0),(.60,.0),(.62,.02),(.60,.035),(0,.035)],c[0 if i in(0,2,4) else 1],40).__setattr__("location",(XS[i],0,.0)) for i in range(6)]
SH={}
def fill(i,phi,v,M):
    o=LQ[i]; key=(round(phi,4),round(v,5)); show(o,v>1e-3)
    if v<=1e-3: return
    if SH.get(i)!=key: bm=below(phi,level(phi,v)); o.data.clear_geometry(); bm.to_mesh(o.data); bm.free(); SH[i]=key
    o.matrix_world=M
def flight(t):
    """glass 2: where its foot is and how far it tilts; the lip stays over the middle of glass 5 while it pours"""
    take,into,back=[Q(k) for k in("take","into","back")]; up=sm(t,take+.25,.5); go=sm(t,take+.55,.95); a=.35+go*0; phi=math.radians(118)*(.5*sm(t,into-.15,.55)+.5*sm(t,into+.35,1.15)); ret=sm(t,back-.25,.85); phi*=1-sm(t,back-.45,.6)
    lip=Vector((XS[4]-.16,0,H+.50)); loc=lip-RY(phi)@Vector((RI,0,H)); base=Vector((XS[1],0,1.25*up)); w=go*(1-ret); hi=Vector((lerp(XS[1],loc.x,w),0,lerp(1.9*up,loc.z,w))); 
    if t>back-.25: hi=Vector((lerp(XS[1],loc.x,1-ret),0,lerp(1.9*(1-sm(t,back+.30,.45)),loc.z,1-ret)))
    return hi,phi
VT=[];DT=1/120
def left(t):
    """volume still in glass 2"""
    if not VT:
        v=V0; k=0
        while k*DT<Q("total",25.)+1: v=min(v,max(most(flight(k*DT)[1]),0.)); VT.append(v); k+=1
    return VT[max(0,min(len(VT)-1,int(t/DT)))]
def pose(t):
    three,alt,touch,take,into,back,done,f1=[Q(k) for k in("three_","alter","only","take","into","back","done","count")]; end=Q("total",25.); p,phi=flight(t); p=p if t>take else Vector((XS[1],0,0)); M=RY(phi).to_4x4(); M.translation=p
    for i in range(6):
        b=hop(t,f1+.05+.46*i,.34,.28) if t>f1-.1 else hop(t,alt+.95+.42*i,.34,.14) if False else drop(t,-.20+.13*i,3.6,.30) if t<2. else 0; T=Matrix.Translation((XS[i],0,.035+b)); 
        if i==1: T=Matrix.Translation(Vector((0,0,.035+b)))@M
        G[i].matrix_world=T; v={0:V0,1:left(t),2:V0,4:V0-left(t-.16)}.get(i,0.); fill(i,phi if i==1 else 0.,v,T)
    q=(left(t-.02)-left(t+.02))/.04; on=q>1e-3; show(st_,on)
    if on: L=M@Vector((RI+.02,0,H)); z1=.035+BT+(H-BT)*LV*(V0-left(t-.16))/V0; r=max(.018,min(.085,.055*math.sqrt(q/.8))); move(st_,tube([(L.x+.10*math.sqrt(u),0,L.z+.035-(L.z+.035-z1)*u) for u in np.linspace(0,1,24)],r,10)[0])
    b_=(1.2,4.4,8.1,11.3,14.7,18.1,21.3)
    for i,f in enumerate(fr):
        jy=hop(t,back+.95+.1*i,.42,.6)+hop(t,f1+2.9+.1*i,.42,.5); tg=(p.x,0,1.) if t>take else (XS[min(5,int(max(0,t)*2.0)%6)],0,1.); f.pose(t,None,f.see(tg),1. if t>take else .3,jy,[b+.5*i for b in b_],turn=(.10,0,-.10)[i])
    camera((.25*math.sin(t*.2),-14.8,8.2),(0,.30,1.45),8.35-.3*sm(t,0,4)); [anchor(f"g{i}",(XS[i],-.62,.0)) for i in range(6)]; [anchor(f"t{i}",(XS[i],0,H+.45)) for i in range(6)]
if __name__=="__main__": build(); run(pose)
