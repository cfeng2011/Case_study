"""A real strike, computed: ten pins and a ball with their true sizes and weights (Blender's Bullet engine).
1 unit = 5 inches. The ball comes from the south and rolls north (+y); the head pin stands at the origin.
   BL/bin/python b3/bowlsim.py scan              which pins does the ball touch, for many lines and angles
   BL/bin/python b3/bowlsim.py save OUT.npz x0 ANGLE SPEED [SEED]"""
import bpy,math,sys,os,numpy as np
from mathutils import Vector,Matrix,Quaternion
U=.2      # units per inch
PROF=np.array([(0,1.016),(.10,1.125),(.75,1.414),(2.25,1.953),(3.375,2.255),(4.5,2.383),(5.875,2.2815),(7.25,1.8515),(8.625,1.236),(9.375,.9825),(10,.8985),(10.875,.935),(11.75,1.047),(12.625,1.203),(13.5,1.2735)])*U      # height, radius: the official outline of a pin
def outline(n=60):
    """smooth outline (height, radius) with the round top"""
    from numpy.polynomial import polynomial as _
    h=PROF[2:,0]; r=PROF[2:,1]; m=np.gradient(r,h); x=np.linspace(h[0],h[-1],n); k=np.clip(np.searchsorted(h,x)-1,0,len(h)-2); d=h[k+1]-h[k]; u=(x-h[k])/d; y=(2*u**3-3*u**2+1)*r[k]+(u**3-2*u**2+u)*d*m[k]+(-2*u**3+3*u**2)*r[k+1]+(u**3-u**2)*d*m[k+1]; R=1.273*U; z0=13.727*U; a=np.linspace(-.17,math.pi/2,10)
    return np.concatenate([PROF[:2],np.stack([x,y],1)[:-1],np.stack([z0+R*np.sin(a),R*np.cos(a)],1)])
OL=outline(); COM=5.85*U; RB=4.25*U      # middle of the mass, radius of the ball
S3=math.sqrt(3)/2; PINS=[(c*12*U,r*12*S3*U) for r in range(4) for c in [q-r/2 for q in range(r+1)]]      # pin 1..10: rows from the front, left to right
def _obj(n,V,F): d=bpy.data.meshes.new(n); d.from_pydata([tuple(map(float,v)) for v in V],[],F); d.update(); o=bpy.data.objects.new(n,d); bpy.context.scene.collection.objects.link(o); return o
def _box(n,at,s): x,y,z=[q/2 for q in s]; o=_obj(n,[(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); o.location=at; return o
def _rb(o,kind,shape,mass=1.,fr=.3,re=.5,damp=(.04,.1)):
    bpy.context.view_layer.objects.active=o; bpy.ops.rigidbody.object_add(); b=o.rigid_body; b.type=kind; b.collision_shape=shape; b.mass=mass; b.friction=fr; b.restitution=re; b.linear_damping,b.angular_damping=damp; b.use_margin=True; b.collision_margin=0. if shape!="SPHERE" else 0.; b.use_deactivation=False; return b
def simulate(x0=.5,ang=5.,speed=55.,T=1.6,seed=0,fps=960,keep=2,spin=.85,walls=True,fr=.25,re=.62,jit=.004,start=-3.2,sweep=None):
    """ball aims at the point x0 beside the head pin (at y=0), moving to the left by ang degrees; returns times, places, turns, first touches"""
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.fps=fps; s.gravity=(0,0,-9.81/.127); N=int(T*fps); s.frame_start=1; s.frame_end=N; bpy.ops.rigidbody.world_add(); w=s.rigidbody_world; w.substeps_per_frame=2; w.solver_iterations=40; w.point_cache.frame_start=1; w.point_cache.frame_end=N; R=np.random.default_rng(seed)
    _rb(_box("lane",(0,-6.58,-.5),(8.3,26.84,1.)),"PASSIVE","BOX",fr=fr,re=.35)
    for q in(-1,1): _rb(_box("gut",(q*5.1,-6.58,-1.2),(1.8,26.84,1.)),"PASSIVE","BOX",fr=.3,re=.2); walls and _rb(_box("kick",(q*6.5,2.5,2.),(1.,22.,9.)),"PASSIVE","BOX",fr=.3,re=.55)
    _rb(_box("pit",(0,10.5,-2.3),(14.,7.3,1.)),"PASSIVE","BOX",fr=.8,re=.05); _rb(_box("cush",(0,13.2,2.5),(14.,1.,10.)),"PASSIVE","BOX",fr=.8,re=.03)
    k=20; n=len(OL); a=np.arange(k)/k*math.tau; V=[(r*math.cos(t),r*math.sin(t),h-COM) for h,r in OL for t in a]; P=[]
    for i,(x,y) in enumerate(PINS): o=_obj("pin%d"%(i+1),V,[tuple(range(k))[::-1],tuple((n-1)*k+q for q in range(k))]+[(i*k+q,i*k+(q+1)%k,(i+1)*k+(q+1)%k,(i+1)*k+q) for i in range(n-1) for q in range(k)]); o.location=(x+R.normal(0,jit),y+R.normal(0,jit),COM+.002); _rb(o,"ACTIVE","CONVEX_HULL",1.58,fr,re,(.02,.06)); P.append(o)
    g=math.radians(ang); d=np.array([-math.sin(g),math.cos(g),0]); b=_obj("ball",*_sph(RB)); _rb(b,"ACTIVE","SPHERE",6.8,.12,re,(.0,.0)); p0=np.array([x0,0,RB+.001])+d*(start/math.cos(g)); b.rotation_mode="QUATERNION"; ax=Vector((-d[1],d[0],0))
    for f in range(1,5): u=(f-1)/fps; b.location=tuple(p0+d*speed*u); b.rotation_quaternion=Quaternion(ax,speed*spin/RB*u); b.keyframe_insert("location",frame=f); b.keyframe_insert("rotation_quaternion",frame=f)
    b.rigid_body.kinematic=True; b.rigid_body.keyframe_insert("kinematic",frame=1); b.rigid_body.kinematic=True; b.rigid_body.keyframe_insert("kinematic",frame=4); b.rigid_body.kinematic=False; b.rigid_body.keyframe_insert("kinematic",frame=5)
    if sweep:      # (t0, t1): a bar comes down behind the strike and pushes north
        w_=_box("sweep",(0,-2.6,1.05),(8.2,.3,1.7)); _rb(w_,"ACTIVE","BOX",20,.4,.05); w_.rigid_body.kinematic=True
        for t_,y_,z_ in((0,-2.6,6.),(max(.01,sweep[0]-.25),-2.6,6.),(sweep[0],-2.6,1.05),(sweep[1],7.3,1.05),(T,7.3,1.05)): w_.location=(0,y_,z_); w_.keyframe_insert("location",frame=int(t_*fps)+1)
    O=P+[b]; L=[]; M=[]; touch={}; hs,rs=OL[:,0]-COM,OL[:,1]; hh=np.linspace(hs[0],hs[-1],160); rr=np.interp(hh,hs,rs)
    for f in range(1,N+1):
        s.frame_set(f); W=[o.matrix_world.copy() for o in O]; c=np.array(W[10].translation)
        for i in range(10):
            if i+1 in touch: continue
            q=np.array(W[i].inverted()@Vector(c)); dz=q[2]; dr=math.hypot(q[0],q[1])
            if math.hypot(dr,dz)<3.2 and np.hypot(dr-rr,dz-hh).min()<RB+.012: touch[i+1]=(f-1)/fps
        if (f-1)%keep==0: L.append([tuple(m.translation) for m in W]); M.append([tuple(m.to_quaternion()) for m in W])
    L=np.array(L); M=np.array(M); up=np.array([[(Quaternion(q)@Vector((0,0,1))).z for q in m[:10]] for m in M[-1:]])[0]; fell=[i+1 for i in range(10) if up[i]<.8 or L[-1,i,2]<COM-.3]
    return dict(t=np.arange(len(L))*keep/fps,P=L,Q=M,touch=touch,fell=fell)
def _sph(r,n=24):
    V=[(0,0,r)]; F=[]
    for i in range(1,n//2):
        for j in range(n): a=math.pi*i/(n//2); b=j/n*math.tau; V.append((r*math.sin(a)*math.cos(b),r*math.sin(a)*math.sin(b),r*math.cos(a)))
    V.append((0,0,-r)); q=lambda i,j:1+(i-1)*n+j%n
    for j in range(n): F.append((0,q(1,j),q(1,j+1))); F.append((len(V)-1,q(n//2-1,j+1),q(n//2-1,j)))
    for i in range(1,n//2-1):
        for j in range(n): F.append((q(i,j),q(i+1,j),q(i+1,j+1),q(i,j+1)))
    return V,F
if __name__=="__main__":
    if sys.argv[1]=="scan":
        import time
        for a in(0.,3.,6.):
            for x in np.arange(-.1,1.01,.1):
                z=time.time(); r=simulate(x,a,T=1.3); print("angle %.0f  offset %.1f in  touched %s  fell %d %s  %.1f s"%(a,x/U,sorted(r["touch"],key=r["touch"].get),len(r["fell"]),"STRIKE" if len(r["fell"])==10 else "left "+str([i for i in range(1,11) if i not in r["fell"]]),time.time()-z),flush=True)
    else:
        o=sys.argv[2]; x,a,v=map(float,sys.argv[3:6]); r=simulate(x,a,v,T=float(sys.argv[7]) if len(sys.argv)>7 else 2.,seed=int(sys.argv[6]) if len(sys.argv)>6 else 0,sweep=tuple(map(float,sys.argv[8].split(","))) if len(sys.argv)>8 else None); np.savez_compressed(o,t=r["t"],P=r["P"].astype(np.float32),Q=r["Q"].astype(np.float32),touch=np.array([(k,v) for k,v in r["touch"].items()])); print("saved",o,r["P"].shape,r["touch"],r["fell"])
