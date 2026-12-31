"""The bedroom of the blanket puzzles: room, bed, sleepers, scissors, quilts (cloth plane: u to the right, v toward the pillow, h up)."""
from b3 import *
def room(night=.72,expo=.22):
    S=reset("#2A3F78",night,expo=expo)
    for i in range(15): box(f"fl{i}",(0,-17+1.9*i,-4.5),(44,1.86,.4),mat(f"floor{i%3}",("#FFFFFF","#E9DCD0","#DCCBBB")[i%3],rough=.5,tex="floor",rep=(.30+.02*(i%4),.6),spec=.35),.03,2,.16)
    box("wall",(0,10.2,6),(44,.4,24),mat("wall",rough=.9,tex="wall",rep=(1.1,1.1),spec=.1),0,uvs=.16); box("skirt",(0,9.9,-3.7),(44,.3,1.3),mat("white","#EFE9DD",.5),.05); return S
def bed(w=8.5,l=11.1,back=6.7):
    """w wide; the mattress runs from back down to back-l"""
    y=back-l/2; oak=mat("oak",rough=.45,tex="oak",rep=(.5,1.1),spec=.4,coat=.15); box("frame",(0,y,-2.35),(w+.8,l+.8,.9),oak,.12); [box("leg",(a*(w/2-.15),y+b*(l/2-.15),-3.5),(.62,.62,1.6),oak,.1) for a in(-1,1) for b in(-1,1)]; box("headb",(0,back+.45,.35),(w+1,.5,5.4),oak,.24,6); box("mat",(0,y,-1.),(w,l,2.),mat("sheet","#F3F0E8",.95,spec=.1,sheen=.2),.42,8)
class Sleeper:
    def __init__(s,x,y,r=1.18,skin="#FFD338",cap="#2B6FD0",pil=(5.4,2.3,.95),lean=.30):
        s.r=r; s.x,s.y=x,y; s.z=.27+r; pil and box("pillow",(x,y+.1,.32),pil,mat("pillow","#FFFFFF",.95,spec=.1,sheen=.3),.46,10); s.skin=mat("skin"+skin,skin,.42,spec=.35,coat=.2,emit=.10); s.h=ball("head",(x,y,s.z),r,s.skin); k=r/1.18; s.k=k; s.eyes=[]
        for d in(-.42,.42):
            V,F=tube([(d*k+.27*k*math.cos(a),0,-.17*k*math.sin(a)) for a in np.linspace(0,math.pi,12)],.045*k,8); s.eyes.append((ball("eye",(0,0,0),.29*k,mat("eyew","#FFFFFF",.25,coat=.5)),ball("pup",(0,0,0),.165*k,mat("pupil","#0B1020",.2,coat=.6)),mesh("lid",V,F,mat("pupil")),d))
        c=mat("cap"+cap,cap,.9,sheen=.3); br=ring("brim",1.1,.17,mat("wool","#FFFFFF",1.,sheen=.4)); br.location.z=.46; g=group("capg",[lathe("cone",[(1.12,.42),(1.05,.66),(.86,1.0),(.62,1.35),(.38,1.72),(.16,2.1),(.02,2.28)],c),br,ball("pom",(0,0,2.36),.27,mat("wool"))]); g.parent=s.h; g.rotation_euler=(-.62,lean,0); g.scale=(k,k,k)
    def pose(s,t,look=(0,-1),closed=0.,up=0.,blinks=(),turn=0.):
        """look: where the pupils go (-1..1); closed 0..1; up: hop"""
        cl=max(closed,1. if any(abs(t-b)<.07 for b in blinks) else 0.); s.h.location=(s.x,s.y-.12*closed,s.z+up+.03*math.sin(t*1.8+s.x)); s.h.rotation_euler=(-.10,0,turn); H=Vector(s.h.location); R=Matrix.Rotation(-.42,3,"X"); k=s.k
        for ew,pu,ld,d in s.eyes:
            v=R@Vector((d,-1.02,.18)).normalized(); f=H+v*1.10*k; ew.location=f; pu.location=f+(v*.17+Vector((look[0]*.09,0,look[1]*.05+.02)))*k; [setattr(o,"scale",(1,1,max(.02,1-cl))) for o in(ew,pu)]; show(ew,cl<.6); show(pu,cl<.6); show(ld,cl>=.6); ld.location=H+R@Vector((0,-1.10,.24))*k; ld.rotation_euler=(-.42,0,0)
        return H
    def glow(s,v): s.skin.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=v
class Scissors:
    """two halves around a pivot, the tip points to +x"""
    def __init__(s,k=1.):
        steel=mat("steel","#DCE4EE",.42,metal=.55,spec=.6); red=mat("handle","#E8483F",.35,coat=.4); H=[]
        for q in(1,-1):
            V=[(0,-.13*q,-.03),(2.2,.0,-.03),(0,.13*q,-.03),(0,-.13*q,.03),(2.2,.0,.03),(0,.13*q,.03)]; b=mesh("blade",V,[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)],steel,smooth=False); b.location.z=.035*q; V,F=tube([(0,0,0),(-.55,-.10*q,0),(-.95,-.30*q,0)],[.12,.11,.10],10); st=mesh("stem",V,F,red); rg=ring("grip",.36,.105,red); rg.location=(-1.28,-.42*q,0); rg.scale=(1.18,.86,1); H.append(group("half",[b,st,rg]))
        s.g=group("scis",H+[ball("pivot",(0,0,.06),.11,mat("brass","#D9A441",.3,metal=.9))]); s.h=H; s.g.scale=(k,k,k)
    def pose(s,at,angle=0.,open_=.1,tilt=0.,on=True):
        s.g.location=at; s.g.rotation_euler=(tilt,0,angle); s.h[0].rotation_euler=(0,0,-open_); s.h[1].rotation_euler=(0,0,open_); [show(o,on) for g in s.h for o in g.children]; [show(o,on) for o in s.g.children if o.type=="MESH"]
def quilt(cells,size=1.,N=12,puff=1.):
    """cells: (left, bottom, fabric 0..5) in units of patches -> vertices, faces, texture corners"""
    u=np.linspace(0,1,N+1); U,W=np.meshgrid(u,u); h=.045+.17*puff*(np.clip(1-(2*U-1)**4,0,1)*np.clip(1-(2*W-1)**4,0,1))**.55; X=[];F=[];UV=[]; q=lambda a,b:a*(N+1)+b
    for n,(i,j,k) in enumerate(cells):
        X.append(np.stack([(i+U).ravel()*size,(j+W).ravel()*size,h.ravel()],1)); o=n*(N+1)**2
        for a in range(N):
            for b in range(N): F.append((o+q(a,b),o+q(a,b+1),o+q(a+1,b+1),o+q(a+1,b))); UV+=[((k+.004+.992*u[y])/6,u[x]*.992+.004) for x,y in((a,b),(a,b+1),(a+1,b+1),(a+1,b))]
    return np.concatenate(X),F,UV
def cut(name,V,F,UV,lines,m):
    """the part of a cloth on the left side of every line ((x0,y0),(x1,y1)); returns the object and its vertices"""
    o=mesh(name,V,F,m,UV); bm=bmesh.new(); bm.from_mesh(o.data)
    for (x0,y0),(x1,y1) in lines: n=Vector((y1-y0,-(x1-x0),0)).normalized(); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],dist=1e-5,plane_co=(x0,y0,0),plane_no=n,clear_outer=True,clear_inner=False)
    bm.to_mesh(o.data); bm.free(); o.data.polygons.foreach_set("use_smooth",np.full(len(o.data.polygons),True)); P=np.zeros(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get("co",P); return o,P.reshape(-1,3).astype(float)
def bend(X,Y,H,e0=-1e9,e1=1e9,r=.42,b=1.):
    """cloth coordinate X beyond the edges e0/e1 hangs down (b=1) or stays flat (b=0): new X, extra Z and the height added along the bent normal"""
    x=X.copy(); z=np.zeros_like(X); 
    for e_,s in((e0,-1),(e1,1)):
        d=np.maximum(0,(X-e_)*s); m=d>0
        if not m.any(): continue
        L=r*math.pi/2; a=np.minimum(d,L); k=max(b/r,1e-6); th=k*a; ya=np.sin(th)/k; za=(1-np.cos(th))/k; q=np.maximum(0,d-L); ya+=q*np.cos(th); za+=q*np.sin(th); x=np.where(m,e_+s*(ya+H*np.sin(th)),x); z=np.where(m,-za+H*np.cos(th)-H,z)
    return x,z
def dim(key,fill,lamp,shade,sl,d,k0,f0,l0,amb):
    key.data.energy=k0*(1-.985*d); fill.data.energy=f0*(1-.45*d); lamp.data.energy=l0*(1-d); ambient(amb*(1-.83*d)); shade.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=1.6*(1-.98*d); [q.glow(.10*(1-.75*d)) for q in sl]
