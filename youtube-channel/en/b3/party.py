"""The dining room of the 3D puzzles: floor, wall, table, friends with eyes and mouths, plates, knife, saw, cake sectors, cut solids. Table top at z=0, the camera looks from the south."""
from b3 import *
RX=-.62      # how far faces are turned up to the camera
SKIN=dict(yellow="#FFD338",pink="#FF7FA8",green="#7ED957",orange="#FF9A3D",purple="#9B6BFF",red="#F2545B",mint="#4FD1B5",white="#F4EEE2",blue="#6FA8FF",sand="#D9B27C",grey="#B9C2D0"); CAPS=dict(yellow="#2B6FD0",pink="#6A3FA8",green="#E8483F",orange="#1E8E7E",purple="#F6A733",red="#F4EEE2",mint="#D9437E",white="#E8483F",blue="#F6A733",sand="#1E8E7E",grey="#6A3FA8")
def room(bg="#5A6E9C",amb=.80,expo=.42,z=-3.4,wall=9.,col="#FFFFFF",wtex="wall2",frames=True):
    S=reset(bg,amb,expo=expo); f=mesh("floor",[(-24,-20,z),(24,-20,z),(24,wall,z),(-24,wall,z)],[(0,1,2,3)],mat("floor",col,.45,"tiles",(1,1),spec=.35),[(-24/7,-20/7),(24/7,-20/7),(24/7,wall/7),(-24/7,wall/7)]); box("wall",(0,wall+.2,z+7),(48,.4,14),mat("wall","#FFFFFF",.9,wtex,(1.1,1.1),spec=.1),0,uvs=.14); box("skirt",(0,wall-.05,z+.55),(48,.3,1.1),mat("white","#F4EEE2",.5),.05)
    if frames:
        for i,(x,k,c) in enumerate(((-4.6,3,"#FFD338"),(0.,48,"#4FD1B5"),(4.6,4,"#FF7FA8"))):
            box("pf",(x,wall-.10,z+4.3),(2.7,.16,2.7),mat("wal",rough=.4,tex="walnut",rep=(.5,1.),coat=.4),.07); box("pp",(x,wall-.17,z+4.3),(2.25,.08,2.25),mat("paper","#FBF4E4",.8),.01); q=[(x+.78*math.cos(math.pi/2+math.pi/k*(k==4)+j*math.tau/k),wall-.23,z+4.3-.12*(k==3)+.78*math.sin(math.pi/2+math.pi/k*(k==4)+j*math.tau/k)) for j in range(k)]; mesh("ps",q,[tuple(range(k))],mat("pic"+c,c,.6),smooth=False)
    return S
def lights(k=1900,f=520,key=(-8,-9,17),kc="#FFF0DA",fc="#BFD6FF",size=6): return area("key",key,(0,0,-.5),size,k,kc),area("fill",(10,-9,13),(0,1,0),9,f,fc)
def board(w,l,m=None,h=.36,legs=True,z=-3.4,r=.16):
    m=m or mat("oak",rough=.42,tex="oak",rep=(.45,1.),spec=.4,coat=.2); box("top",(0,0,-h/2),(w,l,h),m,r,5,uvs=.16); legs and [box("leg",(a*(w/2-.5),b*(l/2-.5),(z-h)/2),(.5,.5,-z-h),mat("oakd","#B98A54",.5),.08) for a in(-1,1) for b in(-1,1)]
class Friend:
    """a ball with eyes and a mouth; look: where the pupils go (-1..1, right and up on the screen); mood 1 happy .. -1 sad"""
    def __init__(s,name,x=0,y=0,z=.1,r=1.,hat="cap",lean=.30):
        s.n=name; s.r=r; s.p=np.array([x,y,z],float); s.at=s.p.copy(); k=r/1.18; s.k=k; s.skin=mat("skin"+name,SKIN[name],.42,spec=.35,coat=.2,emit=.06); s.h=ball("head",(x,y,z),r,s.skin); s.eyes=[]
        for d in(-.42,.42):
            V,F=tube([(d*k+.27*k*math.cos(a),0,-.17*k*math.sin(a)) for a in np.linspace(0,math.pi,12)],.045*k,8); s.eyes.append((ball("eye",(0,0,0),.29*k,mat("eyew","#FFFFFF",.25,coat=.5)),ball("pup",(0,0,0),.165*k,mat("pupil","#0B1020",.2,coat=.6)),mesh("lid",V,F,mat("pupil")),d))
        s.m=mesh("mouth",*tube(s._mouth(1.),.05*k,8),mat("mouth","#5A1626",.4))
        [show(o,False) for e in s.eyes for o in e[:3]]; show(s.m,False)      # the face lies at the origin until the first pose()
        if hat:
            br=ring("brim",1.1,.17,mat("wool","#FFFFFF",1.,sheen=.4)); br.location.z=.46; c=mat("cap"+CAPS[name],CAPS[name],.9,sheen=.3); g=group("capg",[lathe("cone",[(1.12,.42),(1.05,.66),(.86,1.0),(.62,1.35),(.38,1.72),(.16,2.1),(.02,2.28)],c),br,ball("pom",(0,0,2.36),.27,mat("wool"))]); g.parent=s.h; g.rotation_euler=(-.50,lean,0); g.scale=(k,k,k)
    def _mouth(s,mood):
        o=[]
        for u in np.linspace(-1,1,15): a,e=u*.34,-.36-.15*mood*(1-u*u)+.05*mood; o.append((1.02*s.r*math.sin(a)*math.cos(e),-1.02*s.r*math.cos(a)*math.cos(e),1.02*s.r*math.sin(e)))
        return o
    def pose(s,t,at=None,look=(0,-.6),mood=1.,up=0.,blinks=(),closed=0.,turn=0.,on=True):
        x,y,z=s.p if at is None else (*at,s.p[2]) if len(at)==2 else at; cl=max(closed,1. if any(abs(t-b)<.07 for b in blinks) else 0.); k=s.k; sq=1-.10*max(0,min(1,-up*4)) if up<0 else 1; s.h.location=(x,y,z+max(up,0)+.025*math.sin(t*1.9+s.p[0]*2+s.p[1])); s.h.rotation_euler=(-.10,0,turn); H=Vector(s.h.location); T=Matrix.Rotation(turn,3,"Z"); R=T@Matrix.Rotation(RX,3,"X"); show(s.h,on); [show(c,on) for g in s.h.children for c in g.children]
        for ew,pu,ld,d in s.eyes:
            v=(R@Vector((d,-1.02,.18))).normalized(); f=H+v*1.10*k; ew.location=f; pu.location=f+(v*.17+Vector((look[0]*.09,0,look[1]*.05+.02)))*k; [setattr(o,"scale",(1,1,max(.02,1-cl))) for o in(ew,pu)]; show(ew,on and cl<.6); show(pu,on and cl<.6); show(ld,on and cl>=.6); ld.location=H+R@Vector((d*.12,-1.12,.22))*k; ld.rotation_euler=(RX,0,turn)
        move(s.m,tube(s._mouth(mood),.05*k,8)[0]); s.m.location=H; s.m.rotation_euler=(RX+.10,0,turn); show(s.m,on); s.at=np.array(H); return H
    def see(s,p,far=6.):
        """look direction for a point on the table"""
        d=np.asarray(p,float)-s.at; q=np.array([d[0],d[1]*.8+d[2]*.6]); n=np.linalg.norm(q)+1e-6; q=q/n*min(1,n/far*2.2); return (float(q[0]),float(q[1]))
def drop(t,t0,h=3.,T=.30):
    """how high something is that falls in from the height h, lands at t0+T and bounces twice; 99 = not there yet"""
    u=(t-t0)/T
    if u<0: return 99.
    if u<1: return h*(1-u*u)
    for b,d in((.10,.632),(.018,.268)):
        v=(u-1)/d
        if v<1: return h*b*4*v*(1-v)
        u-=d
    return 0.
def hop(t,t0,d=.42,h=.7):
    u=(t-t0)/d; return 4*h*u*(1-u) if 0<u<1 else 0.
def plate(r=1.15,rim="#E8483F",name="plate"):
    g=group(name,[lathe("pl",[(0,.03),(.62*r,.03),(.74*r,.07),(1.*r,.17),(1.02*r,.15),(.72*r,.0),(0,0)],mat("china","#FFFFFF",.18,spec=.6,coat=.5)),]); q=ring("rim",.93*r,.022,mat("rim"+rim,rim,.3)); q.location.z=.152; q.parent=g; return g
def slab(name,prof,th,m,bev=.02,axis="y"):
    """flat outline (x,z) given a thickness along y"""
    n=len(prof); V=[(x,-th/2,z) for x,z in prof]+[(x,th/2,z) for x,z in prof]; F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]; return mesh(name,V,F,m,smooth=False)
class Knife:
    """blade along +x (length L), edge at z=0 looking down"""
    def __init__(s,L=4.6,h=.62):
        st=mat("blade","#E6ECF4",.30,metal=.75,spec=.6); b=slab("blade",[(0,0),(L*.80,0),(L*.93,h*.22),(L,h*.62),(L*.99,h*.70),(0,h)],.035,st); hd=box("grip",(-1.0,0,h*.55),(2.0,.26,h*.72),mat("wal",rough=.4,tex="walnut",rep=(.5,1.),coat=.4),.12,5); rv=[ball("rivet",(-.45-.55*i,-.13,h*.55),.06,mat("brass","#D9A441",.3,metal=.9),16) for i in range(3)]; bo=box("bolster",(-.02,0,h*.5),(.16,.20,h*.95),st,.04); s.g=group("knife",[b,hd,bo]+rv); s.L=L
    def pose(s,at,rot=(0,0,0),on=True): s.g.location=at; s.g.rotation_euler=rot; [show(o,on) for o in s.g.children]
class Saw:
    """hand saw, teeth down at z=0, tip at +x"""
    def __init__(s,L=4.4):
        n=44; T=[(L*i/n,(.0 if i%2 else .09)) for i in range(n+1)]; st=mat("blade","#E6ECF4",.30,metal=.75,spec=.6); b=slab("sblade",T+[(L,.45),(0,1.25)],.035,st); w=mat("wal",rough=.4,tex="walnut",rep=(.5,1.),coat=.4); V,F=tube([(-.05,0,.15),(-.25,0,.06),(-.62,0,.12),(-1.0,0,.30),(-1.08,0,.62),(-.90,0,1.05),(-.62,0,1.28),(-.30,0,1.24),(-.05,0,1.10)],.15,12); h=mesh("shandle",V,F,w); V,F=tube([(-.05,0,.12),(-.12,0,.6),(-.05,0,1.14)],.14,10); h2=mesh("sh2",V,F,w); s.g=group("saw",[b,h,h2]); s.L=L
    def pose(s,at,rot=(0,0,0),on=True): s.g.location=at; s.g.rotation_euler=rot; [show(o,on) for o in s.g.children]
def prism(name,poly,z0,z1,m,side=None,uvs=.16,bev=.035):
    """flat polygon with thickness, edges slightly rounded, wood grain from the polygon's own coordinates"""
    n=len(poly); bm=bmesh.new(); lo=[bm.verts.new((x,y,z0)) for x,y in poly]; hi=[bm.verts.new((x,y,z1)) for x,y in poly]; bm.faces.new(hi); bm.faces.new(lo[::-1]); [bm.faces.new((lo[i],lo[(i+1)%n],hi[(i+1)%n],hi[i])) for i in range(n)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    if bev: bmesh.ops.bevel(bm,geom=[e for e in bm.edges if abs(e.verts[0].co.z-e.verts[1].co.z)<1e-6],offset=bev,segments=2,profile=.5,affect="EDGES")
    d=bpy.data.meshes.new(name); bm.to_mesh(d); bm.free(); d.materials.append(m); side and d.materials.append(side); cuv(d,uvs)
    if side: d.polygons.foreach_set("material_index",np.array([0 if p.normal.z>.5 else 1 for p in d.polygons],np.int32))
    return put(bpy.data.objects.new(name,d))
def sectors(name,parts,a0,a1,uvs=.5,step=math.radians(3.75)):
    """solid pieces of a round body: parts = [(closed outline [(r,z)…], material)…] turned from angle a0 to a1, with flat ends"""
    n=max(1,round((a1-a0)/step)); A=np.linspace(a0,a1,n+1); V=[];F=[];UV=[];MI=[];M=[]
    for prof,m in parts:
        if m not in M: M.append(m)
        k=len(prof); o=len(V); V+=[(r*math.cos(a),r*math.sin(a),z) for a in A for r,z in prof]; mi=M.index(m)
        for i in range(n):
            for j in range(k):
                q=(j+1)%k
                if prof[j][0]<1e-6 and prof[q][0]<1e-6: continue
                f=[o+i*k+j,o+(i+1)*k+j,o+(i+1)*k+q,o+i*k+q]; co=[(A[i],prof[j]),(A[i+1],prof[j]),(A[i+1],prof[q]),(A[i],prof[q])]
                if prof[j][0]<1e-6: f.pop(1); co.pop(1)
                elif prof[q][0]<1e-6: f.pop(2); co.pop(2)
                F.append(f); flat=abs(prof[j][1]-prof[q][1])<1e-6; UV+=[((r*math.cos(a)*uvs,r*math.sin(a)*uvs) if flat else (a*2*uvs,z*uvs)) for a,(r,z) in co]; MI.append(mi)
        F+=[[o+j for j in range(k)],[o+n*k+j for j in range(k)][::-1]]; UV+=[(r*uvs,z*uvs) for r,z in prof]+[(-r*uvs,z*uvs) for r,z in prof[::-1]]; MI+=[mi,mi]
    ob=mesh(name,V,F,M,UV,MI,smooth=False); return ob
def halve(o,planes,name="part",cap=None,uvs=.5):
    """the part of a closed solid on the inner side of planes [(point,outer normal)…], cut faces filled with material index cap (added when missing)"""
    bm=bmesh.new(); bm.from_mesh(o.data); L=bm.loops.layers.uv.verify(); d=bpy.data.meshes.new(name); [d.materials.append(m) for m in o.data.materials]; mi=0
    if cap is not None:
        if cap.name not in [m.name for m in d.materials]: d.materials.append(cap)
        mi=[m.name for m in d.materials].index(cap.name)
    for p,n in planes:
        n=Vector(n).normalized(); r=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],dist=1e-6,plane_co=p,plane_no=n,clear_outer=True,clear_inner=False); e=[g for g in r["geom_cut"] if isinstance(g,bmesh.types.BMEdge)]
        if not e: continue
        f=bmesh.ops.triangle_fill(bm,use_beauty=True,use_dissolve=False,edges=e)["geom"]; u=n.orthogonal().normalized(); w=n.cross(u); 
        if abs(n.z)<.9: w=Vector((0,0,1)); u=w.cross(n).normalized()
        for g in f:
            if isinstance(g,bmesh.types.BMFace):
                g.material_index=mi; g.smooth=False
                if g.normal.dot(n)<0: g.normal_flip()
                for l in g.loops: l[L].uv=(l.vert.co.dot(u)*uvs,l.vert.co.dot(w)*uvs)
    bm.to_mesh(d); bm.free(); return put(bpy.data.objects.new(name,d))
def dimple(o,holes,name="holed",m=None):
    """round holes [(centre, radius)…] taken out of a closed solid"""
    bm=bmesh.new(); [bmesh.ops.create_uvsphere(bm,u_segments=28,v_segments=16,radius=r,matrix=Matrix.Translation(c)) for c,r in holes]; d=bpy.data.meshes.new("tool"); bm.to_mesh(d); bm.free(); d.materials.append(m or o.data.materials[0]); d.polygons.foreach_set("use_smooth",np.full(len(d.polygons),True)); T=put(bpy.data.objects.new("tool",d)); k=o.modifiers.new("b","BOOLEAN"); k.operation="DIFFERENCE"; k.object=T; k.solver="EXACT"; g=bpy.context.evaluated_depsgraph_get(); e=bpy.data.meshes.new_from_object(o.evaluated_get(g)); bpy.data.objects.remove(T); bpy.data.objects.remove(o); e.polygons.foreach_set("use_smooth",np.array([not(max(abs(q) for q in p.normal)>.9999) for p in e.polygons])); return put(bpy.data.objects.new(name,e))
class Match:
    """a wooden match of length L; pose(tail,head) puts it between two points"""
    def __init__(s,L=3.0,w=.17,stick="#F1D6A6",head="#D8342B",name="m"):
        s.L=L; a=box("stick",(-.05,0,0),(L-.34,w,w),mat("mst"+stick,stick,.75,spec=.2),.025,2,.5); b=ball("mh",(L/2-.20,0,0),.155,mat("mhd"+head,head,.55,spec=.3),24,(1.35,1,1)); s.g=group(name,[a,b])
    def pose(s,p0,p1,on=True):
        p0,p1=Vector(p0),Vector(p1); d=p1-p0; s.g.location=(p0+p1)/2; s.g.rotation_mode="QUATERNION"; s.g.rotation_quaternion=d.to_track_quat("X","Z") if d.length>1e-6 else (1,0,0,0); [show(o,on) for o in s.g.children]
def glass(name,V,col,a=.42):
    """a coloured translucent pane"""
    return mesh(name,V,[tuple(range(len(V)))],mat("glass"+col,col,.25,alpha=a,emit=.35,spec=.5),smooth=False)
def mix3(p,q,u): return tuple(np.asarray(p,float)*(1-u)+np.asarray(q,float)*u)
class Wheel:
    """pizza cutter: the disc touches z=0 at the location, rolling along +x; the handle points up and back"""
    def __init__(s,r=.62):
        st=mat("blade","#E6ECF4",.30,metal=.75,spec=.6); d=lathe("disc",[(0,-.02),(r*.86,-.02),(r,0),(r*.86,.02),(0,.02)],st,56); d.rotation_euler=(math.pi/2,0,0); d.location=(0,0,r); s.d=d; hb=lathe("hub",[(0,-.07),(.12,-.07),(.12,.07),(0,.07)],mat("brass","#D9A441",.3,metal=.9),24); hb.rotation_euler=(math.pi/2,0,0); hb.location=(0,0,r); u=np.array([-.80,0,.62]); u/=np.linalg.norm(u); q=np.array([0,0,r]); V,F=tube([q+u*.05,q+u*1.0],[.055,.075],12); a=mesh("arm",V,F,st); V,F=tube([q+u*w for w in(.95,1.05,1.5,2.0,2.45,2.55)],[.10,.17,.20,.17,.19,.08],16); h=mesh("grip",V,F,mat("handle","#E8483F",.35,coat=.4)); s.g=group("wheel",[d,hb,a,h]); s.r=r
    def pose(s,at,ang,roll=0.,tilt=0.,on=True): s.g.location=at; s.g.rotation_euler=(tilt,0,ang); s.d.rotation_euler=(math.pi/2,-roll/s.r,0); [show(o,on) for o in s.g.children]
def pizza(R=2.6,n=96):
    """whole pizza as one closed solid: crust and a cheese top with the painted texture"""
    P_=[(0,.02),(R*.90,.02),(R*.985,.08),(R,.20),(R*.985,.33),(R*.94,.40),(R*.90,.37),(R*.865,.27)]; V=[(0,0,.02)]; a=np.arange(n)/n*math.tau
    for k,(r,z) in enumerate(P_[1:]): V+=[(r*(1+.006*math.sin(7*q)+.004*math.sin(13*q+1))*math.cos(q),r*(1+.006*math.sin(7*q)+.004*math.sin(13*q+1))*math.sin(q),z+(.018*math.sin(9*q+2)+.012*math.sin(17*q) if k in(3,4) else 0)) for q in a]
    m=len(P_)-1; V.append((0,0,.27)); F=[(0,1+(i+1)%n,1+i) for i in range(n)]; MI=[0]*n
    for k in range(m-1): F+=[(1+k*n+i,1+k*n+(i+1)%n,1+(k+1)*n+(i+1)%n,1+(k+1)*n+i) for i in range(n)]; MI+=[0]*n
    t=1+(m-1)*n; F+=[(t+i,t+(i+1)%n,len(V)-1) for i in range(n)]; MI+=[1]*n; UV=[]
    for f,mi in zip(F,MI): UV+=[(.5+V[i][0]/R/2/.868*.91,.5+V[i][1]/R/2/.868*.91) if mi else (math.atan2(V[i][1],V[i][0])*1.2,V[i][2]*2) for i in f]
    return mesh("pizza",V,F,[mat("crust","#D9954A",.6,"bread",(1.,1.),spec=.3),mat("pizza",rough=.38,tex="pizza",spec=.5,coat=.15)],UV,MI)

class Scales:
    """kitchen balance: two dishes on a beam along x; pose(th) tilts it (right side down for th above 0) and returns where the dishes are"""
    def __init__(s,at=(0,-2.4),L=2.4,rp=1.85,z=.95,dish="#FFFFFF",dial=True):
        br=mat("brass","#D9A441",.28,metal=.9,spec=.6); wd=mat("wal",rough=.4,tex="walnut",rep=(.5,1.),coat=.4); s.L,s.z,s.at=L,z,np.array(at,float); x,y=at
        ft=lathe("foot",[(0,0),(1.02,0),(1.05,.05),(1.0,.14),(.40,.20),(.20,.30),(.15,.45),(.13,z)],wd,56); ft.location=(x,y,0); b=box("beam",(0,0,0),(2*L,.20,.17),br,.06,4); k=ball("knob",(0,0,0),.21,br,32); j=[ball("kn",(d*L,0,.02),.15,br,24) for d in(-1,1)]; s.beam=group("beamg",[b,k,*j]); s.pan=[]
        for d in(-1,1):
            c=lathe("dish",[(0,.34),(rp*.80,.34),(rp*.93,.40),(rp,.52),(rp*1.025,.52),(rp*.95,.36),(rp*.82,.29),(.30,.29),(.09,.22),(.08,0),(0,0)],mat("dish"+dish,dish,.22,spec=.6,coat=.5),72); r=ring("drim",rp*1.01,.03,br,72); r.location.z=.525; s.pan.append(group("pang",[c,r]))
        s.dial=None
        if dial:
            f=lathe("face",[(0,0),(.60,0),(.60,.07),(0,.07)],mat("dface","#FFFDF5",.5,emit=.12),48); r=ring("dr",.61,.055,br,48); r.location.z=.05; tk=[]
            for i in range(-3,4): a=math.pi/2-i*.32; tk.append(mesh("tk",*tube([(.40*math.cos(a),.40*math.sin(a),.085),(.53*math.cos(a),.53*math.sin(a),.085)],.022 if i else .034,6),mat("tkm" if i else "tk0","#20304F" if i else "#2FBF5B",.5,emit=0 if i else .5)))
            n=mesh("nd",*tube([(0,-.14,.11),(0,.44,.11)],[.045,.018],8),mat("needle","#E5302F",.35,emit=.3)); h=ball("nh",(0,0,.11),.07,br,18); s.needle=group("ndg",[n]); s.dial=group("dialg",[f,r,h,*tk,s.needle]); s.dial.rotation_euler=(math.pi/2+RX,0,0); s.dial.location=(x,y-.02,z+.72); st=mesh("dst",*tube([(x,y,z),(x,y,z+.45)],.07,10),br)
        s.root=group("scaleg",[ft,s.beam,*s.pan]+([s.dial,st] if dial else [])); s.all=[o for o in s.root.children_recursive if o.type=="MESH"]
    def pose(s,th,p=0.,on=True,dy=0.):
        """th: tilt in radians, p: the whole thing higher by p, dy: moved back by dy"""
        x,y=s.at; s.root.location=(0,dy,p); s.beam.location=(x,y,s.z); s.beam.rotation_euler=(0,th,0); o=[]; [show(q,on) for q in s.all]
        for d,g in zip((-1,1),s.pan): q=(x+d*s.L*math.cos(th),y,s.z-d*s.L*math.sin(th)+.05); g.location=q; o.append((q[0],q[1]+dy,q[2]+.345+p))
        if s.dial: s.needle.rotation_euler=(0,0,-th*3.2)
        return o
def step(t,t0,w=7.5,d=3.2):
    """how a scale answers to a weight put on at t0: 0 before, swings, settles at 1"""
    u=t-t0; return 0. if u<=0 else 1-math.exp(-d*u)*(math.cos(w*u)+d/w*math.sin(w*u))
class Scissors:
    """tip towards +x, blades in the x-y plane, the pivot in the origin"""
    def __init__(s,k=1.,col="#FFC21F"):
        m=mat("sciss","#C9D2DE",.22,metal=.9,spec=.6); h=mat("scissh",col,.35,coat=.5); s.h=[]; s.k=k
        for q in(1,-1):
            bl=np.array([(-.16,-.10),(.15,-.15),(1.55,-.03),(1.62,.0),(.2,.07),(-.16,.10)])*[1,q]; ar=np.array([(.1,-.11),(.1,.09),(-.85,.44),(-.92,.26)])*[1,q]; o=[]
            for nm,P_,mm,z in(("blade",bl,m,.0),("arm",ar,h,.0)): P_=P_ if q>0 else P_[::-1]; o.append(prism(nm,P_,z+.035*q-.03,z+.035*q+.03,mm,bev=.012))
            r=ring("grip",.30,.085,h,36,12); r.location=(-1.12,.44*q,.035*q); r.scale=(1.15,.92,1); o.append(r); s.h.append(group("half",o))
        b=ball("pin",(0,0,.07),.075,mat("pin","#8792A3",.3,metal=.8),20); s.g=group("sciss",s.h+[b]); s.all=[c for g in s.h for c in g.children]+[b]; s.g.scale=(k,k,k)
    def pose(s,at,rot=(0,0,0),open_=.3,on=True):
        s.g.location=at; s.g.rotation_euler=rot; s.h[0].rotation_euler=(0,0,open_/2); s.h[1].rotation_euler=(0,0,-open_/2); [show(o,on) for o in s.all]
def donut(R=2.05,r=1.23,nu=224,nv=72,seed=3,sprinkles=110):
    """closed torus mesh with glaze (middle in the origin) and loose sprinkles [(mesh vertices, colour index, place)]"""
    G=np.load(os.path.dirname(os.path.abspath(__file__))+"/tex/donut_glaze.npy"); rg=np.random.default_rng(seed); a=np.arange(nu)/nu*math.tau; b=np.arange(nv)/nv*math.tau
    lift=lambda u,v:.045*G[(np.asarray(v)%1*G.shape[0]).astype(int)%G.shape[0],(np.asarray(u)%1*G.shape[1]).astype(int)%G.shape[1]]
    U,Vv=np.meshgrid(a/math.tau,b/math.tau,indexing="ij"); q=r+lift(U,Vv); V=np.stack([(R+q*np.cos(Vv*math.tau))*np.cos(U*math.tau),(R+q*np.cos(Vv*math.tau))*np.sin(U*math.tau),q*np.sin(Vv*math.tau)],-1).reshape(-1,3)
    F=[(i*nv+j,((i+1)%nu)*nv+j,((i+1)%nu)*nv+(j+1)%nv,i*nv+(j+1)%nv) for i in range(nu) for j in range(nv)]; uv=np.array([(x/nu,y/nv) for i in range(nu) for j in range(nv) for x,y in((i,j),(i+1,j),(i+1,j+1),(i,j+1))])
    m=mat("donut",rough=.38,tex="donut",spec=.5,coat=.3); o=mesh("donut",V,F,m,uv); sp=[]
    for _ in range(sprinkles):
        u,v=rg.uniform(),rg.uniform(.075,.45); A_,B_=u*math.tau,v*math.tau; n=np.array([math.cos(B_)*math.cos(A_),math.cos(B_)*math.sin(A_),math.sin(B_)]); p=np.array([(R+(r+.05)*math.cos(B_))*math.cos(A_),(R+(r+.05)*math.cos(B_))*math.sin(A_),(r+.05)*math.sin(B_)]); t=np.cross(n,rg.normal(size=3)); t/=np.linalg.norm(t); k=np.linspace(-1,1,7)[:,None]; P=p+t*k*.13+n*.012; W_,F_=tube(P,.042*np.sqrt(np.maximum(.12,1-.92*k[:,0]**4)),8); sp.append((W_,F_,int(rg.integers(5)),p))
    return o,sp
def parts(o):
    """split a mesh into its loose parts → [object], biggest first, with .vol"""
    bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); seen=set(); out=[]
    for v in bm.verts:
        if v.index in seen: continue
        st=[v]; seen.add(v.index); c=[]
        while st:
            x=st.pop(); c.append(x.index)
            for e in x.link_edges:
                y=e.other_vert(x)
                if y.index not in seen: seen.add(y.index); st.append(y)
        out.append(set(c))
    bm.free(); R_=[]
    for c in out:
        b2=bmesh.new(); b2.from_mesh(o.data); b2.verts.ensure_lookup_table(); bmesh.ops.delete(b2,geom=[v for v in b2.verts if v.index not in c],context="VERTS"); d=bpy.data.meshes.new(o.name); [d.materials.append(m) for m in o.data.materials]; vol=abs(b2.calc_volume()); b2.to_mesh(d); b2.free(); R_.append((vol,put(bpy.data.objects.new(o.name,d))))
    bpy.data.objects.remove(o,do_unlink=True); return sorted(R_,key=lambda q:-q[0])
def garden(hgt,size=9.,n=150,sky="#9CD2FF",seed=3,trees=True,y1=5.5):
    """outdoors: a lawn with the height hgt(x,y) near the middle, hills, trees, clouds"""
    reset(sky,.80,expo=.10); sun("sun",(.45,.80,-.95),4.0,5,"#FFF1D8"); g=mat("grass",rough=.95,tex="grass",spec=.1); a=np.linspace(-size,size,n); X,Y=np.meshgrid(a,a,indexing="ij"); Zh=np.vectorize(hgt)(X,Y); V=np.stack([X,Y,Zh],-1).reshape(-1,3); F=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(n-1) for j in range(n-1)]; k=2*size/(n-1)
    uv=np.array([((i+p)*k/5.2,(j+q)*k/5.2) for i in range(n-1) for j in range(n-1) for p,q in((0,0),(1,0),(1,1),(0,1))]); mesh("lawn",V,F,g,uv); z0=float(Zh.min())-.25; mesh("far",[(-80,-40,z0),(80,-40,z0),(80,90,z0),(-80,90,z0)],[(0,1,2,3)],mat("grass2","#6DB556",.95)); rg=np.random.default_rng(seed)
    for i in range(15): r=rg.uniform(7,13); ball("hill",(-38+i*5.6+rg.uniform(-1,1),rg.uniform(34,52),-r*.50),r,mat("hill"+str(i%3),("#7CC25E","#69B352","#8CCB6B")[i%3],.95),40,(1.5,1,.90))
    if trees:
        leaf=[mat("lf%d"%i,c,.85) for i,c in enumerate(("#3F9B4F","#55AE55","#2F8750"))]; trunk=mat("trunk","#7A5236",.85)
        for i in range(17): x=-20+i*2.5+rg.uniform(-.7,.7); y=rg.uniform(y1+5,y1+12); s=rg.uniform(1.,1.6); P_=[lathe("tr",[(0,0),(.20,0),(.15,1.5),(0,1.5)],trunk,10)]+[ball("lv",(dx,dy,dz),r,leaf[(i+j)%3],22) for j,(dx,dy,dz,r) in enumerate(((0,0,2.2,1.05),(.6,.1,1.8,.75),(-.6,-.1,1.85,.78)))]; t=group("tree",P_); t.location=(x,y,z0); t.scale=(s,s,s)
    for i in range(9):
        x,y,z=-34+i*8.5+rg.uniform(-2,2),66,rg.uniform(16,28); [ball("cl",(x+dx,y,z+dz),r,mat("cloud","#FFFFFF",1.,emit=.45),24,(1.25,.6,.8)) for dx,dz,r in((0,0,2.),(2.1,-.2,1.5),(-2.1,-.3,1.4),(.8,.9,1.4))]
    pc=[mat("pt%d"%i,c,.7) for i,c in enumerate(("#FFFFFF","#FFD84A","#FF8FB8"))]; ye=mat("ptm","#FFC21F",.7); D=bpy.data
    for i in range(70):
        x,y=rg.uniform(-size*.8,size*.8),rg.uniform(-6,size*.9)
        if math.hypot(x,y)<3.0: continue
        z=hgt(x,y); c=pc[i%3]; r=rg.uniform(.07,.11); [ball("pl",(x+r*1.1*math.cos(b),y+r*1.1*math.sin(b),z+.12),r*.75,c,8,(1,1,.35)) for b in np.arange(5)*math.tau/5]; ball("pm",(x,y,z+.14),r*.55,ye,8)
    return z0
class Glove:
    """a white cartoon hand that points down; origin at the tip of the finger"""
    def __init__(s,sleeve="#F2404F",r=.185,long=0.):
        """long: how much longer the finger is"""
        w=mat("glove","#FFFFFF",.75,sheen=.3,spec=.25); c=mat("slv"+sleeve,sleeve,.85,sheen=.3); P_=[]
        def rod(a,b,r_): P_.append(mesh("rod",*tube([a,b],r_,18),w)); P_.extend([ball("rk",a,r_,w,22),ball("rk",b,r_,w,22)])
        rod((0,0,r-long),(0,0,1.45),r); P_.append(ball("palm",(.40,.03,1.74),.70,w,36,(1.,.62,.84)))
        for p,q in(((.34,-.16,1.50),(.34,-.34,1.20)),((.64,-.14,1.52),(.64,-.32,1.24)),((.92,-.10,1.60),(.90,-.26,1.34))): rod(p,q,.20)
        rod((.02,-.30,1.86),(.40,-.50,1.60),.165); P_+=[lathe("wr",[(0,2.05),(.40,2.05),(.42,2.6),(0,2.6)],w,30)]; P_[-1].location=(.40,0,0); k=ring("cuff",.46,.13,w,40,12); k.location=(.40,0,2.38); P_.append(k); l=lathe("slv",[(0,2.5),(.62,2.5),(.66,2.58),(.72,10),(0,10)],c,40); l.location=(.40,0,0); P_.append(l); s.g=group("glove",P_); s.long=long
    def pose(s,at,rot=(0,0,0),on=True): s.g.location=Vector(at)+Vector((0,0,s.long)); s.g.rotation_euler=rot; [show(o,on) for o in s.g.children]
class Claw:
    """the grabber of a claw machine; origin: middle of the ring it holds (radius R), three prongs from the hub above"""
    def __init__(s,R=1.1,col="#F2404F",h=1.35):
        m=mat("chrome","#DDE4EE",.20,metal=.95,spec=.7); c=mat("clw"+col,col,.35,coat=.5); s.e=[]; s.h=h; o=[lathe("hub",[(0,h-.16),(.34,h-.16),(.44,h-.02),(.44,h+.34),(.30,h+.52),(0,h+.52)],c,36),lathe("cab",[(0,h+.5),(.07,h+.5),(.07,h+12),(0,h+12)],m,14)]; s.g=group("claw",o)
        P=np.array([(.30,0,0),(R*.62,0,.02),(R+.22,0,-.42),(R+.26,0,-h+.35),(R+.10,0,-h-.10),(R-.22,0,-h-.10)]); E=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); C=np.array([.5*(2*E[i]+(E[i+1]-E[i-1])*u+(2*E[i-1]-5*E[i]+4*E[i+1]-E[i+2])*u*u+(3*E[i]-E[i-1]-3*E[i+1]+E[i+2])*u**3) for i in range(1,len(P)) for u in np.linspace(0,1,9)[:8+(i==len(P)-1)]])      # smooth curve through the points
        for i in range(3): a=math.pi/2+i*math.tau/3; b=mesh("prong",*tube(C,.085,14),m); j=ball("joint",(.34,0,0),.16,c,24); t=ball("tipb",tuple(C[-1]),.10,c,20); e=group("arm",[b,j,t]); e.parent=s.g; s.e.append((e,a))
    def pose(s,at,open_=0.,on=True):
        """open_ 0 (holds) .. 1 (wide open)"""
        s.g.location=at; [show(o,on) for o in s.g.children_recursive]
        for e,a in s.e: e.matrix_basis=Matrix.Translation((0,0,s.h))@Matrix.Rotation(a,4,"Z")@Matrix.Translation((.34,0,0))@Matrix.Rotation(-.62*open_,4,"Y")@Matrix.Translation((-.34,0,0))
class Coin:
    """a coin that stands and shows its face to the camera (-y); origin in its middle"""
    def __init__(s,r,th,tex,reeds=119):
        n=reeds*2; a=np.arange(n)/n*math.tau; R=r*np.where(np.arange(n)%2,1.,.985); f=mat("c"+tex,rough=.30,tex=tex,metal=.55,spec=.6,coat=.3,bump=.25); e=mat("cedge","#C4CBD6",.3,metal=.8); V=[(0,-th/2,0),(0,th/2,0)]; F=[]; UV=[]; mi=[]
        for y in(-th/2,th/2): V+=[(R[i]*math.cos(a[i]),y,R[i]*math.sin(a[i])) for i in range(n)]
        uv=lambda i,g=1: (.5+g*.5*math.cos(a[i%n]),.5+.5*math.sin(a[i%n]))
        for i in range(n):
            j=(i+1)%n; F.append((0,2+i,2+j)); UV+=[(.5,.5),uv(i),uv(j)]; mi.append(0); F.append((1,2+n+j,2+n+i)); UV+=[(.5,.5),uv(j,-1),uv(i,-1)]; mi.append(0); F.append((2+i,2+n+i,2+n+j,2+j)); UV+=[(0,0)]*4; mi.append(1)
        b=mesh("coin",V,F,[f,e],UV,mi,smooth=False); o=[b]
        for y in(-th/2,th/2): a_=np.arange(96)/96*math.tau; V2,F2=tube(np.stack([(r-.035)*np.cos(a_),0*a_+y,(r-.035)*np.sin(a_)],1),.03,8,True); o.append(mesh("crim",V2,F2,e))
        s.g=group("coing",o); s.all=o
    def pose(s,at,rot=(0,0,0),on=True): s.g.location=at; s.g.rotation_euler=rot; [show(c,on) for c in s.all]
def wireclip(k,col,d=.2,r=.036):
    """paper clip: width along x, legs hang down from the top bend (top at z=0), outer loop at y=-d, inner loop at y=+d; k units per mm"""
    P=[]
    def arc(cx,cz,R,a0,a1,n=14): return [(cx+R*math.cos(a),cz+R*math.sin(a)) for a in np.linspace(a0,a1,n)]
    inner=[(2.2,22.)]+[(2.2,z) for z in(18,13,9.5)]+arc(4.1,8.,1.9,math.pi,math.tau)+[(6.0,z) for z in(12,17,22,26)]; top=arc(3.,27.,3.,0,math.pi,22); outer=[(0.,z) for z in(25,19,13,7)]+arc(3.7,3.7,3.7,math.pi,math.tau,20)+[(7.4,z) for z in(8,13,18,24.)]
    for q in inner: P.append((q[0]-3.7,d,q[1]-30))
    for i,q in enumerate(top): u=i/(len(top)-1); P.append((q[0]-3.7,d*math.cos(math.pi*u),q[1]-30))
    for q in outer: P.append((q[0]-3.7,-d,q[1]-30))
    P=np.array(P)*[k,1,k]; m=mat("clip"+col,col,.28,metal=.35,spec=.6,coat=.6); o=mesh("clip",*tube(P,r,10),m); e=[ball("ce",tuple(P[0]),r,m,12),ball("ce",tuple(P[-1]),r,m,12)]; g=group("clipg",[o]+e); g["pts"]=0; return g,P
def twoside(name,front,back,rough=.6):
    """material with one picture on the front (where the normal points to) and another one on the back"""
    m=mat(name,rough=rough,tex=front,spec=.3); T=m.node_tree; b=T.nodes["Principled BSDF"]; im=[n for n in T.nodes if n.type=="TEX_IMAGE"][0]; i2=T.nodes.new("ShaderNodeTexImage"); i2.image=bpy.data.images.load(TEX+back+".png",check_existing=True); mp=T.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(-1,1,1); mp.inputs["Location"].default_value=(1,0,0); tc=T.nodes.new("ShaderNodeTexCoord"); T.links.new(tc.outputs["UV"],mp.inputs[0]); T.links.new(mp.outputs[0],i2.inputs[0]); g=T.nodes.new("ShaderNodeNewGeometry"); q=T.nodes.new("ShaderNodeMix"); q.data_type="RGBA"; T.links.new(g.outputs["Backfacing"],q.inputs[0]); T.links.new(im.outputs[0],q.inputs[6]); T.links.new(i2.outputs[0],q.inputs[7]); T.links.new(q.outputs[2],b.inputs["Base Color"]); return m
def turned(name,prof,mats,rule,n=72,closed=False):
    """profile [(radius, y)] turned around the y axis (a wheel rolling along x); rule(segment, angle 0..1) gives the material"""
    p=np.array(prof,float); a=np.arange(n)/n*math.tau; m=len(p); V=np.stack([(p[:,0,None]*np.cos(a)).ravel(),np.repeat(p[:,1],n),(p[:,0,None]*np.sin(a)).ravel()],1); F=[];mi=[]
    for i in range(m if closed else m-1):
        for q in range(n): F.append((i*n+q,i*n+(q+1)%n,(i+1)%m*n+(q+1)%n,(i+1)%m*n+q)); mi.append(rule(i,(q+.5)/n))
    o=mesh(name,V,F,mats,mi=mi); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); o.data.shade_auto_smooth(use_auto_smooth=True,angle=math.radians(35)) if hasattr(o.data,"shade_auto_smooth") else None; return o
def beachball(name,r,c0="#FFFFFF",c1="#F2404F",c2="#FFC93C",k=6):
    """a ball with stripes, so that one can see it roll"""
    ms=[mat("bb"+c,c,.28,coat=.8,spec=.5) for c in(c0,c1,c2)]; return turned(name,[(r*math.sin(q),-r*math.cos(q)) for q in np.linspace(0,math.pi,25)],ms,lambda i,a:2 if i<2 or i>21 else int(a*k)%2)
class TrafficLight:
    """red, yellow, green on a pole; pose(None|0|1|2)"""
    def __init__(s,at,to):
        x,y,z=at; box("tp",(x,y,(z+1.1)/2),(.10,.10,z+1.1),mat("tpm","#39404F",.5),.02,2); box("tb",(x,y,z+1.85),(.46,.40,1.42),mat("tbm","#1D2436",.5),.10,4); s.L=[]; d=np.array([to[0],to[1],0.]); d/=np.linalg.norm(d)
        for i,c in enumerate(("#FF3B3B","#FFC93C","#2EE57A")):
            q=tuple(np.array([x,y,z+2.28-.43*i])+d*.24); a=ball("lon",q,.17,mat("lon%d"%i,c,.3,emit=3.2),24); b=ball("lof",q,.17,mat("lof%d"%i,c,.5),24); b.active_material.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=tuple(v*.16 for v in lin(c)[:3])+(1,); s.L.append((a,b))
    def pose(s,k): [(show(a,i==k),show(b,i!=k)) for i,(a,b) in enumerate(s.L)]
