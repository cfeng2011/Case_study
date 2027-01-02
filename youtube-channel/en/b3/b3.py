"""Blender side of the 3D Shorts (free, `pip install bpy` in its own venv, path-traced with Cycles on the CPU).
A scene file defines build() and pose(t); run(pose) renders the frames FROM:TO:STEP and writes where 3D points land on the screen (anchors) for the lettering, which real.py draws on top.
   BL/bin/python en/NAME/scene.py OUT FROM TO [STEP] [WIDTH] [SAMPLES]"""
import bpy,bmesh,math,json,os,sys,time,numpy as np
from mathutils import Vector,Matrix,Euler
from bpy_extras.object_utils import world_to_camera_view
WIDE=float(os.environ.get("WIDE","1")); WIDEY=float(os.environ.get("WIDEY","0")); WIDEX=float(os.environ.get("WIDEX","0"))      # 16:9 pictures: the upright picture in the middle, this much wider, and moved up
HERE=os.path.dirname(os.path.abspath(__file__)); TEX=HERE+"/tex/"; _m={}; ANCH={}
def lin(h,a=1.):
    f=lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
    return (*[f(int(h[i:i+2],16)/255) for i in(1,3,5)],a)
def reset(bg="#1B2C57",amb=.55,look="AgX - Medium High Contrast",view="AgX",expo=0.):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine="CYCLES"; c=s.cycles; c.device="CPU"; c.use_denoising=True; c.denoiser="OPENIMAGEDENOISE"; c.denoising_quality="FAST"; c.denoising_prefilter=os.environ.get("DNP","ACCURATE"); c.use_light_tree=False; c.use_fast_gi=True; c.fast_gi_method="REPLACE"; c.ao_bounces_render=1; c.max_bounces=int(os.environ.get("MB","3")); c.diffuse_bounces=1; c.glossy_bounces=int(os.environ.get("GB","2")); c.transmission_bounces=3; c.transparent_max_bounces=6; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4; c.use_adaptive_sampling=False; c.seed=1
    r=s.render; r.use_persistent_data=True; r.image_settings.file_format="JPEG"; r.image_settings.quality=95; r.film_transparent=False; s.view_settings.view_transform=view; s.view_settings.look=look if view=="AgX" else "None"; s.view_settings.exposure=expo
    w=bpy.data.worlds.new("w"); s.world=w; w.use_nodes=True; b=w.node_tree.nodes["Background"]; b.inputs[0].default_value=lin(bg); b.inputs[1].default_value=amb; _m.clear(); return s
def ambient(v): bpy.context.scene.world.node_tree.nodes["Background"].inputs[1].default_value=v
def mat(name,col="#FFFFFF",rough=.7,tex=None,rep=(1,1),spec=.4,emit=0.,sheen=0.,metal=0.,coat=0.,bump=0.,alpha=1.,sss=0.,rot=0.,trans=0.):
    if name in _m: return _m[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; T=m.node_tree; b=T.nodes["Principled BSDF"]; I=b.inputs; I["Base Color"].default_value=lin(col); I["Roughness"].default_value=rough; I["Specular IOR Level"].default_value=spec; I["Metallic"].default_value=metal; I["Sheen Weight"].default_value=sheen; I["Coat Weight"].default_value=coat; I["Alpha"].default_value=alpha; I["Transmission Weight"].default_value=trans
    if emit: I["Emission Color"].default_value=lin(col); I["Emission Strength"].default_value=emit
    if sss: I["Subsurface Weight"].default_value=sss; I["Subsurface Radius"].default_value=(1.,.4,.2); I["Subsurface Scale"].default_value=.15
    if tex:
        n=T.nodes.new("ShaderNodeTexImage"); n.image=bpy.data.images.load(TEX+tex+".png",check_existing=True); g=T.nodes.new("ShaderNodeMapping"); g.inputs["Scale"].default_value=(*rep,1); g.inputs["Rotation"].default_value=(0,0,rot); u=T.nodes.new("ShaderNodeTexCoord"); T.links.new(u.outputs["UV"],g.inputs[0]); T.links.new(g.outputs[0],n.inputs[0])
        if col!="#FFFFFF": q=T.nodes.new("ShaderNodeMix"); q.data_type="RGBA"; q.blend_type="MULTIPLY"; q.inputs[0].default_value=1; q.inputs[7].default_value=lin(col); T.links.new(n.outputs[0],q.inputs[6]); T.links.new(q.outputs[2],I["Base Color"])
        else: T.links.new(n.outputs[0],I["Base Color"])
        if emit: T.links.new(n.outputs[0],I["Emission Color"])
        if bump: k=T.nodes.new("ShaderNodeBump"); k.inputs["Strength"].default_value=bump; k.inputs["Distance"].default_value=.05; T.links.new(n.outputs[0],k.inputs["Height"]); T.links.new(k.outputs[0],I["Normal"])
    _m[name]=m; return m
def put(o): bpy.context.scene.collection.objects.link(o); return o
def mesh(name,V,F,mats,uv=None,mi=None,smooth=True):
    """V (n,3); F (m,4) or (m,3) or list of lists; uv per corner (sum of corners,2); mi material index per face"""
    d=bpy.data.meshes.new(name); d.from_pydata([tuple(v) for v in np.asarray(V,float)],[],[tuple(int(i) for i in f) for f in F]); [d.materials.append(m) for m in (mats if isinstance(mats,(list,tuple)) else [mats])]
    if uv is not None: L=d.uv_layers.new(); L.data.foreach_set("uv",np.asarray(uv,np.float32).ravel())
    if mi is not None: d.polygons.foreach_set("material_index",np.asarray(mi,np.int32))
    d.polygons.foreach_set("use_smooth",np.full(len(d.polygons),bool(smooth))); d.update(); return put(bpy.data.objects.new(name,d))
def move(o,V): o.data.vertices.foreach_set("co",np.asarray(V,np.float32).ravel()); o.data.update()
def cuv(d,s=1.):
    """texture coordinates from the box a face looks at"""
    L=d.uv_layers.new() if not d.uv_layers else d.uv_layers[0]
    for p in d.polygons:
        n=[abs(q) for q in p.normal]; k=n.index(max(n)); a,b=((1,2),(0,2),(0,1))[k]
        for i in p.loop_indices: v=d.vertices[d.loops[i].vertex_index].co; L.data[i].uv=(v[a]*s,v[b]*s)
def box(name,at,size,m,bevel=0.,seg=4,uvs=.25,smooth=True):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); [setattr(v,"co",Vector((v.co.x*size[0],v.co.y*size[1],v.co.z*size[2]))) for v in bm.verts]
    if bevel: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bevel,min(size)*.499),segments=seg,profile=.5,affect="EDGES")
    d=bpy.data.meshes.new(name); bm.to_mesh(d); bm.free(); d.materials.append(m); cuv(d,uvs); d.polygons.foreach_set("use_smooth",np.full(len(d.polygons),bool(smooth and bevel))); o=put(bpy.data.objects.new(name,d)); o.location=at
    if bevel and smooth: d.shade_auto_smooth(use_auto_smooth=True,angle=math.radians(40)) if hasattr(d,"shade_auto_smooth") else None
    return o
def ball(name,at,r,m,seg=48,scale=(1,1,1)):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=r); d=bpy.data.meshes.new(name); bm.to_mesh(d); bm.free(); d.materials.append(m); d.polygons.foreach_set("use_smooth",np.full(len(d.polygons),True)); o=put(bpy.data.objects.new(name,d)); o.location=at; o.scale=scale; return o
def tube(P,r,n=10,closed=False):
    """vertices and faces of a tube along points P (k,3); r number or one per point"""
    P=np.asarray(P,float); k=len(P); T=np.gradient(P,axis=0) if not closed else np.roll(P,-1,0)-np.roll(P,1,0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-12; N=np.zeros_like(P); u=np.array([0,0,1.]) if abs(T[0,2])<.9 else np.array([1.,0,0])
    for i in range(k): u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u)+1e-12; N[i]=u
    B=np.cross(T,N); a=np.arange(n)/n*math.tau; R=np.broadcast_to(np.asarray(r,float),(k,)); V=(P[:,None]+R[:,None,None]*(np.cos(a)[None,:,None]*N[:,None]+np.sin(a)[None,:,None]*B[:,None])).reshape(-1,3); F=[]
    for i in range(k if closed else k-1): j=(i+1)%k; F+=[(i*n+q,i*n+(q+1)%n,j*n+(q+1)%n,j*n+q) for q in range(n)]
    if not closed: F+=[tuple(range(n))[::-1],tuple((k-1)*n+q for q in range(n))]
    return V,F
def ring(name,R,r,m,n=48,k=14): a=np.arange(n)/n*math.tau; V,F=tube(np.stack([R*np.cos(a),R*np.sin(a),0*a],1),r,k,True); return mesh(name,V,F,m)
def crisp(o,deg=35):
    """flat faces stay flat, only edges with small angles are smoothed"""
    d=o.data; d.polygons.foreach_set("use_smooth",np.full(len(d.polygons),True)); d.set_sharp_from_angle(angle=math.radians(deg)) if hasattr(d,"set_sharp_from_angle") else None; d.update(); return o
def lathe(name,prof,m,n=64):
    """profile [(radius,z)…] turned around the z axis"""
    p=np.asarray(prof,float); a=np.arange(n)/n*math.tau; V=np.stack([(p[:,0,None]*np.cos(a)).ravel(),(p[:,0,None]*np.sin(a)).ravel(),np.repeat(p[:,1],n)],1); F=[(i*n+q,i*n+(q+1)%n,(i+1)*n+(q+1)%n,(i+1)*n+q) for i in range(len(p)-1) for q in range(n)]; return mesh(name,V,F,m)
def group(name,objs): g=put(bpy.data.objects.new(name,None)); [setattr(o,"parent",g) for o in objs]; return g
def aim(o,at,to,up="Y"): o.location=at; o.rotation_euler=(Vector(to)-Vector(at)).to_track_quat("-Z",up).to_euler()
def area(name,at,to,size,power,col="#FFFFFF",spread=180):
    l=bpy.data.lights.new(name,"AREA"); l.energy=power; l.size=size; l.color=lin(col)[:3]; l.spread=math.radians(spread); o=put(bpy.data.objects.new(name,l)); aim(o,at,to); return o
def sun(name,to,power,angle=6,col="#FFFFFF"): l=bpy.data.lights.new(name,"SUN"); l.energy=power; l.angle=math.radians(angle); l.color=lin(col)[:3]; o=put(bpy.data.objects.new(name,l)); aim(o,(0,0,0),to); return o
def camera(at,to,wide):
    """wide: how many units fit across the picture at the distance of the target"""
    s=bpy.context.scene
    if s.camera is None: d=bpy.data.cameras.new("c"); d.sensor_fit="HORIZONTAL"; d.sensor_width=36; s.camera=put(bpy.data.objects.new("c",d))
    o=s.camera; aim(o,at,to); o.data.lens=36*(Vector(to)-Vector(at)).length/(wide*WIDE); o.data.shift_x=WIDEX; o.data.shift_y=WIDEY
def show(o,on): o.hide_render=not on
def sm(t,a,d): u=max(0.,min(1.,(t-a)/d)); return u*u*(3-2*u)
def lerp(a,b,u): return a+(b-a)*u
def anchor(name,p): ANCH[name]=p
def run(pose):
    """pose(t) moves everything to where it is at second t"""
    a=sys.argv; out=a[1]; os.makedirs(out,exist_ok=True); F0,F1=int(a[2]),int(a[3]); st=int(a[4]) if len(a)>4 else 1; W=int(a[5]) if len(a)>5 else 810; spp=int(a[6]) if len(a)>6 else 8; H=int(a[7]) if len(a)>7 else W*16//9
    s=bpy.context.scene; r=s.render; r.resolution_x,r.resolution_y=W,H; s.cycles.samples=spp; r.threads_mode="FIXED"; r.threads=int(os.environ.get("BT","4")); G={}; z=time.time(); n=0; SK={int(x) for x in os.environ.get("SKIP","").split(",") if x}
    for f in ([int(x) for x in os.environ["FRAMES"].split(",")] if "FRAMES" in os.environ else range(F0,F1,st)):
        if f in SK: continue
        p=f"{out}/p{f:05}.jpg"; ANCH.clear(); pose(f/30); bpy.context.view_layer.update(); q={k:world_to_camera_view(s,s.camera,Vector(v)) for k,v in ANCH.items()}; json.dump({k:[round(v.x*1080,1),round((1-v.y)*1080*H/W,1)] for k,v in q.items()},open(f"{out}/p{f:05}.json","w"))
        if os.path.exists(p) and os.environ.get("KEEP"): continue
        r.filepath=p; bpy.ops.render.render(write_still=True); n+=1
        if n%25==1: print("frame",f,round((time.time()-z)/n,2),"s each",flush=True)
    print("DONE",n,"frames",round(time.time()-z),"s",flush=True)
