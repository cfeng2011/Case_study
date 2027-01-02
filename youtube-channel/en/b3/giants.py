"""Landmarks with faces and small helpers for a zoom over many scales: Eyes (a face that hangs on any flat front), number() (real letters as a mesh), statue(), empire(), mug(), doorframe(), Ground (the polar-log ground of logtex.py), Sky."""
from party import *
FONT_=os.path.dirname(os.environ.get("SC_FONT","/tmp/claude-0/s/791909806012/scratchpad/fonts/sc.ttf"))+"/pop/Poppins-ExtraBold.ttf"
def sph(c,r,sc=(1,1,1),n=20,m=12):
    """vertices and faces of a ball (for meshes of several balls)"""
    V=[(0,0,-1)]+[(math.sin(b)*math.cos(a),math.sin(b)*math.sin(a),-math.cos(b)) for b in np.arange(1,m)/m*math.pi for a in np.arange(n)/n*math.tau]+[(0,0,1)]; V=np.array(V)*np.array(sc)*r+np.array(c); k=len(V)-1
    F=[(0,1+(i+1)%n,1+i) for i in range(n)]+[(1+j*n+i,1+j*n+(i+1)%n,1+(j+1)*n+(i+1)%n,1+(j+1)*n+i) for j in range(m-2) for i in range(n)]+[(k,1+(m-2)*n+i,1+(m-2)*n+(i+1)%n) for i in range(n)]; return V,F
def merge(P):
    V=[];F=[];z=0
    for v,f in P: V.append(np.asarray(v,float)); F+=[tuple(int(i)+z for i in q) for q in f]; z+=len(v)
    return np.concatenate(V),F
class Eyes:
    """two eyes and a mouth on the flat front of `parent`; the front looks to -y in the frame L (4x4, its scale is the size of the face); everything hangs on the parent"""
    def __init__(s,parent,L,gap=.40,mouth=-.62,wide=.34,flat=.42):
        s.L=L; g=gap; W,BK=mat("eyew","#FFFFFF",.25,coat=.5),mat("pupil","#0B1020",.2,coat=.6); M=mat("mouth","#5A1626",.4)
        s.w=mesh("ew",*merge([sph((d*g,0,0),.29,(1,flat,1)) for d in(-1,1)]),W); s.p=mesh("ep",*merge([sph((d*g,-.29*flat-.01,0),.165,(1,.42,1)) for d in(-1,1)]),BK); s.c=mesh("ec",*merge([tube([(d*g+.25*math.cos(a),-.05,.06-.16*math.sin(a)) for a in np.linspace(0,math.pi,11)],.045,8) for d in(-1,1)]),BK)
        s.s=mesh("es",*tube([(wide*u,-.03,mouth-.14*(1-u*u)) for u in np.linspace(-1,1,13)],.05,8),M); s.o=mesh("eo",*sph((0,0,mouth-.08),.20,(.80,.35,1)),M); s.f=mesh("ef",*tube([(wide*u*.8,-.03,mouth-.20+.10*(1-u*u)) for u in np.linspace(-1,1,13)],.05,8),M); s.all=[s.w,s.p,s.c,s.s,s.o,s.f]
        for o in s.all: o.parent=parent; o.matrix_basis=L
    def pose(s,look=(0,0),oh=False,closed=False,on=True,sad=False):
        x,z=look; n=max(1.,math.hypot(x,z)); s.p.matrix_basis=s.L@Matrix.Translation((.11*x/n,.0,.11*z/n)); show(s.w,on and not closed); show(s.p,on and not closed); show(s.c,on and closed); show(s.o,on and oh); show(s.s,on and not oh and not sad); show(s.f,on and not oh and sad)
def number(text_,m,w=.38,h=.25,deep=.012):
    """letters as a flat mesh, x right, y up, looking to +z, fitted into w × h around the middle"""
    cu=bpy.data.curves.new("t","FONT"); cu.body=text_; cu.font=bpy.data.fonts.load(FONT_,check_existing=True); cu.extrude=deep/2; cu.resolution_u=5; o=put(bpy.data.objects.new("t",cu)); bpy.context.view_layer.update(); d=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); P_=np.zeros(len(d.vertices)*3,np.float32); d.vertices.foreach_get("co",P_); P_=P_.reshape(-1,3); a,b=P_.min(0),P_.max(0); k=min(w/(b[0]-a[0]),h/(b[1]-a[1])); P_[:,:2]=(P_[:,:2]-(a[:2]+b[:2])/2)*k; d.vertices.foreach_set("co",P_.ravel()); d.materials.clear(); d.materials.append(m); d.update(); return put(bpy.data.objects.new("num"+text_,d))
def fused(objs,m,voxel=.03,rounds=8,name="fused"):
    """several overlapping parts melted into one smooth body (a hand seen from very close)"""
    bpy.context.view_layer.update(); V=[];F=[];z=0
    for o in objs:
        M=o.matrix_world; V+=[M@v.co for v in o.data.vertices]; F+=[tuple(i+z for i in p.vertices) for p in o.data.polygons]; z+=len(o.data.vertices)
    q=mesh(name,V,F,m); r=q.modifiers.new("r","REMESH"); r.mode="VOXEL"; r.voxel_size=voxel; r.use_smooth_shade=True; k=q.modifiers.new("s","SMOOTH"); k.factor=.5; k.iterations=rounds; bpy.context.view_layer.update(); d=bpy.data.meshes.new_from_object(q.evaluated_get(bpy.context.evaluated_depsgraph_get())); q.modifiers.clear(); q.data=d; d.polygons.foreach_set("use_smooth",np.full(len(d.polygons),True)); d.update(); return q
def vis(g,on):
    for o in g.children_recursive: show(o,on)
def statue():
    """the Statue of Liberty, 1 high from the ground to the torch (real: 93 m), looks to -y; returns group, face"""
    c=mat("cop","#7FD0B4",.55,coat=.15,emit=.05); c2=mat("cop2","#5FB79B",.55); st=mat("sto","#E8D9BE",.8); s2=mat("sto2","#CDB993",.8); go=mat("gold","#FFC21F",.25,metal=.4,coat=.5,emit=.35); P_=[]
    st11=[((.34 if i%2 else .24)*math.sin(i*math.pi/11),(.34 if i%2 else .24)*math.cos(i*math.pi/11)) for i in range(22)]; P_.append(prism("fort",st11,0,.075,s2)); P_+=[box("b1",(0,0,.10),(.30,.30,.06),st,.01,2),box("b2",(0,0,.16),(.235,.235,.07),s2,.008,2)]
    V=[(d*w_,e*w_,z) for z,w_ in((.19,.098),(.47,.080)) for d,e in((-1,-1),(1,-1),(1,1),(-1,1))]; P_+=[mesh("ped",V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],st,smooth=False),box("cor",(0,0,.485),(.20,.20,.03),s2,.006,2),box("cr2",(0,0,.262),(.205,.205,.018),s2,.004,2)]+[box("win",(x,-.0925,.37),(.018,.012,.11),s2,.003,2) for x in(-.045,0,.045)]
    z=np.array([.50,.53,.60,.68,.74,.775,.80,.815]); R=np.array([.084,.082,.072,.060,.054,.049,.032,.022]); n=90; a=np.arange(n)/n*math.tau; fo=np.array([.10,.10,.10,.08,.05,.02,0,0]); V=[((r*(1+f*math.sin(11*t+4*zz))*math.cos(t),r*.86*(1+f*math.sin(11*t+4*zz))*math.sin(t),zz)) for zz,r,f in zip(z,R,fo) for t in a]; F=[(i*n+q,i*n+(q+1)%n,(i+1)*n+(q+1)%n,(i+1)*n+q) for i in range(len(z)-1) for q in range(n)]; P_.append(mesh("robe",V,F,c))
    P_.append(mesh("sash",*tube([(.050*math.cos(t)*1.05,.046*math.sin(t)*1.05,.715+.045*math.cos(t)) for t in np.arange(40)/40*math.tau],.008,8,True),c2))
    hd=(0,-.004,.858); P_+=[ball("hd",hd,.056,c,40),mesh("hair",*sph((0,.014,.866),.058,(1.04,.9,1)),c2)]
    P_+=[mesh("dia",*tube([(.054*math.cos(t),.004+.050*math.sin(t),.900-.010*math.sin(t)) for t in np.linspace(math.pi*.98,math.pi*2.02,21)],.008,8),c2)]
    for i in range(7): t=math.pi*(.04+.92*i/6); d=np.array([math.cos(t),-.06,math.sin(t)]); p0=np.array([0,-.030,.892])+.046*d*np.array([1,1,.55]); P_.append(mesh("ray",*tube([p0,p0+.062*d],np.array([.0075,.0015]),8),c2))
    P_+=[mesh("arm",*tube([(-.036,0,.772),(-.066,-.004,.815),(-.082,-.008,.865),(-.088,-.010,.915)],np.array([.024,.020,.016,.013]),14),c),ball("fst",(-.088,-.010,.920),.017,c,18),lathe("tor",[(0,0),(.007,0),(.010,.030),(.019,.036),(.019,.043),(0,.043)],c2,20)]; P_[-1].location=(-.088,-.010,.918); P_+=[lathe("fl",[(0,0),(.013,.006),(.016,.016),(.010,.028),(0,.040)],go,20)]; P_[-1].location=(-.088,-.010,.960)
    P_+=[mesh("ar2",*tube([(.038,0,.765),(.066,-.016,.735),(.062,-.046,.705)],np.array([.022,.019,.014]),12),c),ball("fs2",(.060,-.050,.702),.014,c,16),box("tab",(.052,-.058,.722),(.052,.010,.074),c2,.003,2)]; P_[-1].rotation_euler=(.10,-.22,0)
    g=group("lib",P_); e=Eyes(g,Matrix.Translation((0,-.058,.866))@Matrix.Scale(.050,4)); return g,e
def empire(k=1.45):
    """the Empire State Building, 1 high with its antenna (real: 443 m; the roof is at .86), k times as broad as the real one so that the face fits; looks to -y; returns group, face"""
    w=mat("esb",tex="esb",rough=.7,spec=.25); t=mat("esbt","#E9DABB",.7); m=mat("esbm","#C9D3E2",.3,metal=.5,coat=.3); P_=[]
    def bl(wx,wy,z0,z1):
        o=box("es",(0,0,(z0+z1)/2),(wx*k,wy*k,z1-z0),w,0,uvs=1/.062); P_.append(o); P_.append(box("et",(0,0,z1+.002),(wx*k*1.012,wy*k*1.012,.008),t,0))
    bl(.255,.135,0,.050); bl(.205,.115,.05,.185); bl(.160,.102,.185,.262); bl(.126,.088,.262,.600); bl(.108,.074,.600,.665); bl(.084,.060,.665,.722)
    P_+=[lathe("mst",[(0,.722),(.034,.722),(.034,.745),(.024,.755),(.021,.835),(.025,.842),(.018,.858),(.006,.866),(.005,.90),(.0022,.905),(.0016,1.0),(0,1.0)],m,28)]; P_+=[box("fin",(d*.024,0,.775),(.012,.010,.075),m,.002,2) for d in(-1,1)]
    g=group("esb",P_); e=Eyes(g,Matrix.Translation((0,-.088*k/2-.002,.520))@Matrix.Scale(.098,4)); return g,e
def mug(col="#F2404F"):
    """1 high"""
    m=mat("mug"+col,col,.3,coat=.7); h=[(.0+.40+.30*math.sin(a),0,.50-.30*math.cos(a)) for a in np.linspace(.25,math.pi-.25,16)]; return group("mug",[lathe("mu",[(0,0),(.36,0),(.41,.04),(.43,.96),(.41,1.0),(.38,.97),(.36,.10),(0,.08)],m,48),lathe("cof",[(0,.86),(.385,.86)],mat("cof","#5A3420",.2,coat=.5),40),mesh("hnd",*tube(h,.055,12),m)])
def doorframe(col="#3E7BFA"):
    """a door in its frame, 1 high (the frame is 1.05), looks to -y"""
    w=mat("dfr","#FFFFFF",.45,coat=.3); d=mat("dlf"+col,col,.35,coat=.5); p=mat("dpn"+col,col,.5); g=mat("gold","#FFC21F",.25,metal=.4,coat=.5,emit=.35); o=[box("jl",(-.245,0,.52),(.05,.10,1.04),w,.008,2),box("jr",(.245,0,.52),(.05,.10,1.04),w,.008,2),box("jt",(0,0,1.045),(.54,.10,.05),w,.008,2),box("lf",(0,0,.51),(.44,.045,1.02),d,.006,2)]
    for x in(-.105,.105):
        for z,h in((.24,.30),(.70,.44)): o.append(box("pn",(x,-.026,z),(.14,.018,h),p,.008,2))
    return group("door",o+[ball("kn",(.175,-.050,.48),.022,g,20),box("st",(0,-.09,.008),(.60,.22,.016),mat("sto"),.004,2)])
class Ground:
    """the ground around (x0,y0): a disc whose picture shifts with the zoom; curved like the Earth when the zoom is far out"""
    def __init__(s,x0,y0,r0=.02,r1=420.,nr=210,na=144):
        s.r=np.exp(np.linspace(math.log(r0),math.log(r1),nr)); a=np.arange(na)/na*math.tau; s.cs,s.sn=np.cos(a),np.sin(a); V=s.v(1e12); F=[(i*na+q,i*na+(q+1)%na,(i+1)*na+(q+1)%na,(i+1)*na+q)[::1] for i in range(nr-1) for q in range(na)]; lg=(np.log10(s.r)+3)/10; uv=[(x/na,lg[y]) for i in range(nr-1) for q in range(na) for x,y in((q,i),(q+1,i),(q+1,i+1),(q,i+1))]
        m=bpy.data.materials.new("land"); m.use_nodes=True; T=m.node_tree; b=T.nodes["Principled BSDF"]; I=b.inputs; I["Roughness"].default_value=.75; I["Specular IOR Level"].default_value=.25; n=T.nodes.new("ShaderNodeTexImage"); n.image=bpy.data.images.load(TEX+"logland.png",check_existing=True); n.extension="EXTEND"; g=T.nodes.new("ShaderNodeMapping"); u=T.nodes.new("ShaderNodeTexCoord"); T.links.new(u.outputs["UV"],g.inputs[0]); T.links.new(g.outputs[0],n.inputs[0]); T.links.new(n.outputs[0],I["Base Color"])
        em=T.nodes.new("ShaderNodeEmission"); mx=T.nodes.new("ShaderNodeMixShader"); cd=T.nodes.new("ShaderNodeCameraData"); mr=T.nodes.new("ShaderNodeMapRange"); mr.interpolation_type="SMOOTHSTEP"; T.links.new(cd.outputs["View Distance"],mr.inputs[0]); T.links.new(mr.outputs[0],mx.inputs[0]); T.links.new(b.outputs[0],mx.inputs[1]); T.links.new(em.outputs[0],mx.inputs[2]); T.links.new(mx.outputs[0],T.nodes["Material Output"].inputs[0]); s.g,s.em,s.mr=g,em,mr
        s.o=mesh("ground",V,F,m,uv); s.o.location=(x0,y0,0); s.last=None
    def v(s,R): b=s.r/R; x,z=R*np.sin(b),-2*R*np.sin(b/2)**2; return np.stack([(x[:,None]*s.cs).ravel(),(x[:,None]*s.sn).ravel(),np.repeat(z,len(s.cs))],1)
    def pose(s,mpu,fog,power,near=34.,far=150.,clear=0.):
        """mpu: metres per unit; fog: color of the horizon"""
        s.g.inputs["Location"].default_value[1]=math.log10(mpu)/10; R=6.371e6/mpu; R=R if R<2e5 else 2e9
        if s.last!=R: move(s.o,s.v(R)); s.last=R
        s.em.inputs[0].default_value=(*fog,1); s.em.inputs[1].default_value=power; s.mr.inputs["From Min"].default_value=near; s.mr.inputs["From Max"].default_value=far; s.mr.inputs["To Max"].default_value=1-clear
class Sky:
    """background with two colors: at the horizon and above; what lights the scene stays the same soft white"""
    def __init__(s):
        T=bpy.context.scene.world.node_tree; N=T.nodes; b=N["Background"]; out=N["World Output"]; tc=N.new("ShaderNodeTexCoord"); sp=N.new("ShaderNodeSeparateXYZ"); T.links.new(tc.outputs["Generated"],sp.inputs[0]); s.mr=N.new("ShaderNodeMapRange"); s.mr.interpolation_type="SMOOTHSTEP"; T.links.new(sp.outputs[2],s.mr.inputs[0]); s.mx=N.new("ShaderNodeMix"); s.mx.data_type="RGBA"; T.links.new(s.mr.outputs[0],s.mx.inputs[0]); s.b2=N.new("ShaderNodeBackground"); T.links.new(s.mx.outputs[2],s.b2.inputs[0]); lp=N.new("ShaderNodeLightPath"); ms=N.new("ShaderNodeMixShader"); T.links.new(lp.outputs["Is Camera Ray"],ms.inputs[0]); T.links.new(b.outputs[0],ms.inputs[1]); T.links.new(s.b2.outputs[0],ms.inputs[2]); T.links.new(ms.outputs[0],out.inputs[0]); s.b=b
    def pose(s,low,high,power=1.,z0=0.,w=.5,light=("#DDEBFF",.8)):
        s.mr.inputs["From Min"].default_value=z0; s.mr.inputs["From Max"].default_value=z0+w; s.mx.inputs[6].default_value=(*low,1); s.mx.inputs[7].default_value=(*high,1); s.b2.inputs[1].default_value=power; s.b.inputs[0].default_value=lin(light[0]); s.b.inputs[1].default_value=light[1]
