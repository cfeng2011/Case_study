"""Prince Rupert's cube: a cube slides through a square hole in a cube of the same size. The cube with the hole lives in local axes: Z is its space diagonal, X points to a corner of its hexagonal outline."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
A=2.5; HS=A*1.012      # side of the cubes and of the hole; the largest hole that fits this way is 1.035
N_=Vector((1,1,1)).normalized(); U_=Vector((1,1,-2)).normalized(); W_=N_.cross(U_); RM=Matrix((U_,W_,N_))
CAM=Vector((0,-12.2,20.6)); C1=Vector((0,.55,3.0)); C2=Vector((0,.45,3.35))
def frame(z,x=None,y=None):
    z=Vector(z).normalized()
    if x is not None: x=(Vector(x)-z*Vector(x).dot(z)).normalized(); y=z.cross(x)
    else: y=(Vector(y)-z*Vector(y).dot(z)).normalized(); x=y.cross(z)
    return Matrix((x,y,z)).transposed().to_quaternion()
Q0=RM.transposed().to_quaternion(); Q1=frame(CAM-C1,x=(1,0,0)); D2=Vector((.78,-.46,.42)).normalized(); Q2=frame(D2,y=(0,.15,1))
def near(q,p): return q if q.dot(p)>=0 else -q
Q1=near(Q1,Q0); Q2=near(Q2,Q1)
def surf_z(x,y): return min((A/2-n.x*x-n.y*y)/n.z for n in [RM@Vector(v) for v in((1,0,0),(0,1,0),(0,0,1))])
def boolean(o,size,op,name):
    T=box("tool",(0,0,0),(size,size,12),o.data.materials[0]); k=o.modifiers.new("b","BOOLEAN"); k.operation=op; k.object=T; k.solver="EXACT"; bpy.context.view_layer.update(); e=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(T); o.modifiers.clear()
    r=put(bpy.data.objects.new(name,e)); e.materials.clear(); [e.materials.append(m) for m in(o.data.materials[0],mat("inside","#FFE9B8",.55,spec=.3))]
    e.polygons.foreach_set("material_index",np.array([1 if abs(p.normal.z)<1e-3 and max(abs(p.center.x),abs(p.center.y))>size/2-1e-3 else 0 for p in e.polygons],np.int32)); e.polygons.foreach_set("use_smooth",np.zeros(len(e.polygons),bool)); return r
def build():
    global whole,holed,core,blue,hexa,sq,fr,crown,key,fill,topsq
    room(wall=10.4); key,fill=lights(3000,820,size=5); board(10.4,11.6)
    ho=mat("host","#FF9A2E",.32,spec=.45,coat=.4); whole=box("whole",(0,0,0),(A,A,A),ho,.05,3); whole.data.transform(RM.to_4x4()); raw=box("raw",(0,0,0),(A,A,A),ho); raw.data.transform(RM.to_4x4()); holed=boolean(raw,HS,"DIFFERENCE","holed"); core=boolean(raw,HS*.992,"INTERSECT","core"); bpy.data.objects.remove(raw)
    blue=box("blue",(0,0,0),(A,A,A),mat("blue","#3D8BFF",.28,spec=.45,coat=.5),.05,3)
    g=mat("glow","#FFE14A",emit=8.); r=mat("glowr","#FF4B45",emit=6.); H=[RM@Vector(v)*(A/2) for v in((1,1,-1),(1,-1,-1),(1,-1,1),(-1,-1,1),(-1,1,1),(-1,1,-1))]; P_=[]
    for i in range(6): P_+=[H[i].lerp(H[(i+1)%6],j/14) for j in range(14)]
    hexa=mesh("hexa",*tube([p*1.012 for p in P_],.055,8,True),g); q=HS/2; S_=[]
    for a,b in(((-q,-q),(q,-q)),((q,-q),(q,q)),((q,q),(-q,q)),((-q,q),(-q,-q))): S_+=[(a[0]+(b[0]-a[0])*j/30,a[1]+(b[1]-a[1])*j/30) for j in range(30)]
    sq=mesh("sq",*tube([(x,y,surf_z(x,y)+.03) for x,y in S_],.055,8,True),r); q=A/2; topsq=mesh("topsq",*tube([(-q,-q,q+.03),(q,-q,q+.03),(q,q,q+.03),(-q,q,q+.03)],.06,8,True),r); topsq.parent=blue
    print("largest hole / side",round(math.sqrt(6)-math.sqrt(2),4),"pieces of the holed cube:",islands(holed),"volume left",round(vol(holed)/A**3,3),"core",round(vol(core)/A**3,3))
    fr=[Friend("green",-3.0,5.5,.2,1.05),Friend("pink",0,6.0,.2,1.05),Friend("purple",3.0,5.5,.2,1.05,lean=-.28)]
    go=mat("gold","#FFC52E",.22,metal=.9,spec=.6); n=60; a=np.arange(n+1)/n*math.tau; hi=.34+.34*np.abs(((a/math.tau*5)%1)*2-1); V=[(.62*math.cos(x),.62*math.sin(x),0) for x in a]+[(.74*math.cos(x),.74*math.sin(x),h) for x,h in zip(a,hi)]; F=[(i,i+1,i+n+2,i+n+1) for i in range(n)]; c=mesh("crown",V,F,go); k=c.modifiers.new("s","SOLIDIFY"); k.thickness=.07
    crown=group("cr",[c]+[ball("gem",(.76*math.cos(j*math.tau/5),.76*math.sin(j*math.tau/5),.72),.095,mat("gem"+str(j%2),("#FF3B5C","#3DB8FF")[j%2],.15,coat=.8,emit=.4),18) for j in range(5)])
def vol(o):
    bm=bmesh.new(); bm.from_mesh(o.data); v=abs(bm.calc_volume()); bm.free(); return v
def islands(o):
    bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); S=set(); n=0
    for v in bm.verts:
        if v in S: continue
        n+=1; st=[v]
        while st:
            x=st.pop()
            if x in S: continue
            S.add(x); st+=[e.other_vert(x) for e in x.link_edges]
    bm.free(); return n
def pose(t):
    two,same,hole,slide,straight,nothing,tip,outline,square,cutt,through,prince,won,six=[Q(k) for k in("two","same","hole","slide","straight","nothing","tip","outline","square","cutt","through","prince","won","six")]; end=Q("total",30.)
    rest=lambda s:Vector((s*1.62,.55,A/2+.0)); on=sm(t,straight+.05,.55)*(1-sm(t,tip-.05,.5)); fl=sm(t,tip,.9); go=sm(t,cutt+.55,.85); q=Q0.slerp(Q1,fl).slerp(Q2,go)
    c=rest(-1).lerp(Vector((0,.55,A/2)),0).lerp(C1,fl).lerp(C2,go); c.z+=hop(t,two+.05,.42,.45)+.05*math.sin(t*1.8)*fl; bob=Quaternion_z(.05*math.sin(t*1.1)*fl)
    cutd=t>cutt+.20
    for o,v in((whole,not cutd),(holed,cutd)): o.location=c; o.rotation_mode="QUATERNION"; o.rotation_quaternion=q; show(o,v)
    # the piece that comes out
    u=sm(t,cutt+.22,.75); z=q@Vector((0,0,1)); fall=max(0,t-cutt-.75); core.location=c+z*(3.4*u)+Vector((7.*fall,-1.0*fall,-5*fall*fall+1.5*fall)); core.rotation_mode="QUATERNION"; core.rotation_quaternion=q; show(core,cutd and fall<1.1)
    for o,a,b in((hexa,outline+.05,cutt+.1),(sq,square+.05,cutt+.22)): o.location=c; o.rotation_mode="QUATERNION"; o.rotation_quaternion=q; g=sm(t,a,.25); show(o,a<t<b)
    # the blue cube
    p=rest(1); p.z+=hop(t,two+.22,.42,.45); w=sm(t,slide,.35)*(1-sm(t,slide+.42,.4)); p.x+=.35*sm(t,slide-.35,.3)*(1-sm(t,slide+.42,.4))-.72*w*1.0+0
    p=p.lerp(rest(-1)+Vector((0,0,A+.002)),on); p.z+=1.5*math.sin(math.pi*on); aw=sm(t,tip-.05,.8); p=p.lerp(Vector((2.55,-2.75,A/2)),aw if t>tip-.05 else 0); 
    T0=through+.05; TD=1.75; bq=Matrix.Identity(3).to_quaternion()
    if t>through-.62:
        v=sm(t,through-.62,.62); s0=4.3; per=2*TD; x=(t-T0)/TD; s=s0 if x<0 else s0*math.cos(math.pi*x); g=C2+D2*s; g.z+=c.z-C2.z; p=p.lerp(g,v); bq=bq.slerp(near(Q2,bq),v)
    blue.location=p; blue.rotation_mode="QUATERNION"; blue.rotation_quaternion=bq; show(topsq,straight+.55<t<tip-.02)
    # friends, crown
    b_=(1.5,4.1,7.3,10.4,13.9,17.7,21.2,24.7,28.3); jy=lambda i:hop(t,through+1.0+.09*i,.45,.8)+hop(t,won+.1+.09*i,.42,.6)*(1 if i==1 else .5)
    for i,f in enumerate(fr): h=f.pose(t,None,f.see(tuple(blue.location) if t>through-.3 or t<tip else tuple(c)),1.-1.5*sm(t,nothing,.3)*(1-sm(t,outline,.4)),jy(i),[b+.4*i for b in b_],turn=(.18,0,-.18)[i]); f.hat=h
    k=sm(t,prince+.55,.5); f=fr[1]; [show(o,k>.01) for o in crown.children]; crown.location=Vector(f.hat)+Vector((0,-.50,.86+4.*(1-k))); crown.rotation_euler=(-.30,0,.0); [show(o,k<.05) for o in f.h.children_recursive if o.name.split(".")[0] in("cone","brim","pom")]
    camera((.35*math.sin(t*.25),CAM.y,CAM.z),(0,1.62,0.),9.15-.30*sm(t,0,4)-.75*fl*(1-go)-.1*go); anchor("host",tuple(c)); anchor("blue",tuple(p)); anchor("h0",tuple(rest(-1)+Vector((0,-A/2,-A/2)))); anchor("b0",tuple(rest(1)+Vector((0,-A/2,-A/2)))); anchor("crown",tuple(crown.location))
def Quaternion_z(a): return Euler((0,0,a)).to_quaternion()
if __name__=="__main__": build(); run(pose)
