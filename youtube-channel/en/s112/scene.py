"""A shape sorter with a round, a square and a triangular hole, and one block for all three: a cylinder with two slanted cuts."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
import party; party.RX=-.42
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R=.70; HX=(-2.08,0.,2.08); ZL=1.62; TL=.16; GAP=1.03; ORD=("round","square","tri")      # half a block; places of the holes; top of the lid, its thickness; the holes are 3% bigger than the block
def solid(m,cut):
    """cylinder with radius and half height R around the origin; planes |x| = (R-z)/2 cut it to an edge at the top"""
    bm=bmesh.new(); n=96; a=np.arange(n)/n*math.tau; lo=[bm.verts.new((R*math.cos(q),R*math.sin(q),-R)) for q in a]; hi=[bm.verts.new((R*math.cos(q),R*math.sin(q),R)) for q in a]; bm.faces.new(lo[::-1]); bm.faces.new(hi); [bm.faces.new((lo[i],lo[(i+1)%n],hi[(i+1)%n],hi[i])) for i in range(n)]
    if cut:
        for d in(-1,1):
            no=Vector((d*2,0,1)).normalized(); g=bm.verts[:]+bm.edges[:]+bm.faces[:]; r=bmesh.ops.bisect_plane(bm,geom=g,plane_co=(0,0,R),plane_no=no,clear_outer=True,clear_inner=False); E=[e for e in r["geom_cut"] if isinstance(e,bmesh.types.BMEdge)]; bmesh.ops.holes_fill(bm,edges=E,sides=0)
        bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=1e-5); bmesh.ops.dissolve_degenerate(bm,edges=bm.edges[:],dist=1e-5)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); V=np.array([v.co[:] for v in bm.verts]); big=[f for f in bm.faces if len(f.verts)>6]; [setattr(f,"material_index",1 if abs(f.normal.z)<.9 else 0) for f in big]
    d_=bpy.data.meshes.new("solid"); bm.to_mesh(d_); bm.free(); [d_.materials.append(q) for q in(m if isinstance(m,list) else [m])]; o=put(bpy.data.objects.new("solid",d_)); d_.polygons.foreach_set("use_smooth",np.full(len(d_.polygons),True)); d_.shade_auto_smooth(use_auto_smooth=True,angle=math.radians(28)) if hasattr(d_,"shade_auto_smooth") else None
    b=o.modifiers.new("b","BEVEL"); b.width=.028; b.segments=3; b.limit_method="ANGLE"; b.angle_limit=math.radians(30); b.harden_normals=False; return o,V
def lid(m):
    """board with the three holes, cut out by Blender"""
    o=box("lid",(0,0,ZL-TL/2),(6.55,2.15,TL),m,.05,3,.16); K=[]
    for i,sh in enumerate(ORD):
        g=R*GAP; P_=[(g*math.cos(a),g*math.sin(a)) for a in np.arange(96)/96*math.tau] if sh=="round" else [(-g,-g),(g,-g),(g,g),(-g,g)] if sh=="square" else [(-g*1.01,-g),(g*1.01,-g),(0,g*1.03)]; n=len(P_); V=[(x+HX[i],y,z) for z in(ZL-.6,ZL+.4) for x,y in P_]; F=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(q,(q+1)%n,n+(q+1)%n,n+q) for q in range(n)]; k=mesh("cut",V,F,mat("holeside","#8E5B34",.7),smooth=False); k.hide_render=True; b=o.modifiers.new("b%d"%i,"BOOLEAN"); b.operation="DIFFERENCE"; b.object=k; b.solver="EXACT"; K.append(k)
    return o
def build():
    global bl,VB,fr,BOXES,PB
    room(wall=7.6); lights(2150,800); board(13.5,12.5); wd=mat("oakl",tex="oak",rough=.55); lid(wd); bs=mat("sorter","#3D8BFF",.5,coat=.3); dk=mat("inside","#173A78",.9)
    [box("side",p,q,bs,.05,3) for p,q in(((0,1.0,ZL/2-.06),(6.45,.10,ZL-.12)),((-3.2,0,ZL/2-.06),(.10,2.0,ZL-.12)),((3.2,0,ZL/2-.06),(.10,2.0,ZL-.12)))]; gl=mat("front","#CFE6FF",.05,alpha=.13,spec=.5); mesh("fg",[(-3.15,-1.0,0),(3.15,-1.0,0),(3.15,-1.0,ZL-TL),(-3.15,-1.0,ZL-TL)],[(0,1,2,3)],gl); [box("fr",p,q,bs,.04,3) for p,q in(((0,-1.02,.10),(6.5,.10,.20)),((-3.185,-1.035,ZL/2-.05),(.15,.10,ZL-.11)),((3.185,-1.035,ZL/2-.05),(.15,.10,ZL-.11)))]; box("bot",(0,0,.03),(6.3,2.0,.05),mat("felt","#FFE9C4",.95),.01)
    g_=R*.96; PB=[ball("pl0",(0,0,0),g_,mat("plr","#E8483F",.35,coat=.6,spec=.5),40),box("pl1",(0,0,0),(2*g_,2*g_,2*g_),mat("plg","#35B97A",.35,coat=.6,spec=.5),.06,3),prism("pl2",[(-g_,-g_),(g_,-g_),(0,g_)],-g_,g_,mat("ply","#FFD23F",.35,coat=.6,spec=.5),None,.16,.05)]
    pa=mat("paint","#FF8A1E",.35,coat=.6,spec=.5); cu=mat("cutf","#FFD27A",.45,coat=.4); bl,VB=solid([pa,cu],True); fr=[Friend("mint",-2.3,2.85,.62,.72),Friend("yellow",0,3.05,.62,.72),Friend("pink",2.3,2.85,.62,.72,lean=-.26)]
    for name,ax in(("circle from the top",(0,1)),("square from the front",(1,2)),("triangle from the side",(0,2))):      # what the three outlines are
        P=VB[:,ax]; w=P.max(0)-P.min(0); H=np.array(sorted({tuple(p) for p in np.round(P,6)})); ar=hull_area(H); print(name,"width %.3f height %.3f area %.3f"%(*w,ar),"| exact",round({"circle from the top":math.pi*R*R,"square from the front":4*R*R,"triangle from the side":2*R*R}[name],3))
def hull_area(P):
    P=[tuple(p) for p in P]; cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]); L=[]; U=[]
    for p in P:
        while len(L)>1 and cr(L[-2],L[-1],p)<=0: L.pop()
        L.append(p)
    for p in P[::-1]:
        while len(U)>1 and cr(U[-2],U[-1],p)<=0: U.pop()
        U.append(p)
    H=L[:-1]+U[:-1]; return abs(sum(H[i][0]*H[(i+1)%len(H)][1]-H[(i+1)%len(H)][0]*H[i][1] for i in range(len(H))))/2
E_=lambda x,y,z: Matrix.Rotation(z,4,"Z")@Matrix.Rotation(y,4,"Y")@Matrix.Rotation(x,4,"X")
ROT=dict(round=E_(0,0,0),square=Matrix(((0,1,0,0),(0,0,1,0),(1,0,0,0),(0,0,0,1))),tri=Matrix(((1,0,0,0),(0,0,1,0),(0,-1,0,0),(0,0,0,1))))      # block axes to world axes: which side looks down
def pose(t):
    go,yes,T=Q("yes"),Q("yes"),[Q("top_"),Q("frnt"),Q("side_")]; cyl,x_,end=Q("cyl"),Q("carve"),Q("total",26.); hov=ZL+1.55
    for i,o in enumerate(PB):
        w=t-(Q("one")-.30+.07*i); z=.06+R+(drop(t,(-.16,Q("sq0")-.22,Q("tr0")-.22)[i],4.9,.40) if t<6 else 0.)+(34*w*w if w>0 else 0.); o.location=(HX[i],0,z); o.rotation_euler=(0,0,0); show(o,z<11)
    sh=[Q("cir"),Q("squ"),Q("tria")]; q0=ROT["round"].to_quaternion(); up=np.array([0,-.1,hov+.75]); pos=up.copy(); rot=(Matrix.Rotation(.9*(t-yes)+.5,4,"Z")@Matrix.Rotation(.45,4,"X")).to_quaternion(); g=sm(t,yes-.15,.25)
    for i,k in enumerate(ORD):
        a=T[i]-.25; d=sh[i]+.10; r=ROT[k].to_quaternion()      # fly above the hole and turn, drop at the word, hop out again
        if t>=a:
            u=sm(t,a,.62); pos=pos*(1-u)+np.array([HX[i],0,hov])*u; rot=rot.slerp(r,u)
            if t>d: w=t-d; zf=.06+R; z=max(zf,hov-.5*26*w*w); wf=math.sqrt((hov-zf)*2/26); b=w-wf; z=zf+.16*abs(math.sin(11*b))*math.exp(-7*b) if b>0 else z; pos=np.array([HX[i],0,z]); 
            o_=(T[i+1]-.62 if i<2 else Q("just")-.55)
            if t>o_: u=sm(t,o_,.42); pos=np.array([HX[i],0,lerp(pos[2],hov,u)])
    if t>Q("just")-.15: u=sm(t,Q("just")-.15,.7); w=t-Q("just"); pos=pos*(1-u)+np.array([0,-.5,hov+.62])*u; rot=rot.slerp((Matrix.Rotation(1.15*w+.6,4,"Z")@Matrix.Rotation(.10*math.sin(w*1.7),4,"X")).to_quaternion(),u)
    bl.location=pos; bl.rotation_mode="QUATERNION"; bl.rotation_quaternion=rot; s=1+.35*sm(t,Q("just"),.7); bl.scale=(max(.01,g)*s,)*3; show(bl,g>.02); bt=(1.3,4.9,8.1,12.,15.7,19.4,23.); foc=tuple(pos) if t>yes else (HX[0] if t<Q("sq0") else HX[1] if t<Q("tr0") else HX[2],0,ZL)
    for i,q in enumerate(fr): q.pose(t,None,q.see(foc),1. if t>yes or t<Q("one") else .2,sum(hop(t,d+.45+.07*i,.40,.42) for d in sh)+hop(t,end-1.0+.1*i,.42,.42),[c+.5*i for c in bt],turn=(.12,0,-.12)[i])
    z=sm(t,Q("just")-.2,.8); camera((.3*math.sin(t*.2),-10.6,10.2+.2*z),(0,.35,1.55+.55*z),7.25-.3*sm(t,0,4)); [anchor(k,(HX[i],0,ZL)) for i,k in enumerate(ORD)]; anchor("bl",tuple(pos)); anchor("bt",(pos[0],pos[1],pos[2]+R*s+.25))
if __name__=="__main__": build(); run(pose)
