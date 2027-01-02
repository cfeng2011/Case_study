"""A face for anything round (balloons, bubbles, planets), and a balloon that can be blown up."""
from party import *
class Face:
    """eyes and a mouth on a ball with the radius r around a point; built for r=1.18, scaled"""
    def __init__(s,big=1.):
        s.b=big; s.e=[]
        for d in(-.42,.42):
            V,F=tube([(d/abs(d)*.0+.27*math.cos(a),0,-.17*math.sin(a)) for a in np.linspace(0,math.pi,12)],.045,8); s.e.append((ball("eye",(0,0,0),.29*big,mat("eyew","#FFFFFF",.25,coat=.5)),ball("pup",(0,0,0),.165*big,mat("pupil","#0B1020",.2,coat=.6)),mesh("lid",V,F,mat("pupil")),d))
        s.m=mesh("mouth",*tube(s._m(1.),.05,8),mat("mouth","#5A1626",.4)); s.o=mesh("mo",*tube([(.14*math.cos(a),0,.17*math.sin(a)) for a in np.arange(20)/20*math.tau],.055,8,True),mat("mouth"))
    def _m(s,mood,w=.34): return [(1.19*math.sin(u*w)*math.cos(e_),-1.19*math.cos(u*w)*math.cos(e_),1.19*math.sin(e_)) for u in np.linspace(-1,1,15) for e_ in(-.36-.15*mood*(1-u*u)+.05*mood,)]
    def pose(s,c,r,look=(0,-.3),mood=1.,closed=0.,on=True,up=-.45,oh=False,sq=1.):
        """c: middle; up: how far the face is turned up (-) or down; oh: a round open mouth"""
        k=r/1.18; C=Vector(c); R=Matrix.Rotation(up,3,"X")
        for ew,pu,ld,d in s.e:
            v=(R@Vector((d,-1.02,.18))).normalized(); f=C+Vector((v.x,v.y,v.z*sq))*1.08*r; ew.location=f; pu.location=f+(v*.17+Vector((look[0]*.09,0,look[1]*.05+.02)))*k*s.b
            for o in(ew,pu): o.scale=(k,k,k*max(.02,1-closed)); show(o,on and closed<.6)
            ld.location=f+v*.10*k; ld.scale=(k,k,k); ld.rotation_euler=(up,0,0); show(ld,on and closed>=.6)
        move(s.m,tube(s._m(mood),.05,8)[0]); s.m.location=C; s.m.scale=(k,k,k*sq); s.m.rotation_euler=(up+.10,0,0); show(s.m,on and not oh); v=(R@Vector((0,-1.02,-.42))).normalized(); s.o.location=C+Vector((v.x,v.y,v.z*sq))*1.02*r; s.o.scale=(k,k,k); s.o.rotation_euler=(up,0,0); show(s.o,on and oh)
class Balloon:
    """mouth of the balloon at `at`, it points up (or along `rot`); r: its radius; the skin gets lighter when it is stretched"""
    N=34; M=48
    def __init__(s,name,col,neck=.17,alpha=1.): s.nk=neck; s.m=mat("bal"+col,col,.16,spec=.7,coat=.9,emit=.10,alpha=alpha); s.o=mesh(name,*s._v(1.),s.m)
    def prof(s,r):
        n=s.nk; p0=math.asin(min(.95,n/r)); q=np.linspace(p0,math.pi,s.N-4); w=np.exp(-((q-p0)/.75)**2); R=r*np.sin(q)*(1-.10*w); Z=-r*np.cos(q)*1.10; Z=Z-Z[0]+.30; R[0]=n; return np.concatenate([[n*1.25,n*1.25,n,n],R]),np.concatenate([[-.30,-.22,-.16,.12],Z])
    def _v(s,r): R,Z=s.prof(r); a=np.arange(s.M)/s.M*math.tau; V=np.stack([(R[:,None]*np.cos(a)).ravel(),(R[:,None]*np.sin(a)).ravel(),np.repeat(Z,s.M)],1); F=[(i*s.M+q,i*s.M+(q+1)%s.M,(i+1)*s.M+(q+1)%s.M,(i+1)*s.M+q) for i in range(len(R)-1) for q in range(s.M)]; return V,F
    def mid(s,r): R,Z=s.prof(r); return float(Z[int(np.argmax(R))])
    def pose(s,at,r,rot=(0,0,0),on=True,wob=0.,t=0.):
        show(s.o,on)
        if not on: return
        V=s._v(r)[0]
        if wob: a=np.arctan2(V[:,1],V[:,0]); g=1+wob*np.sin(3*a+19*t)*np.sin(np.clip(V[:,2]/(2.2*r),0,1)*math.pi); V[:,0]*=g; V[:,1]*=g
        move(s.o,V); s.o.location=at; s.o.rotation_euler=rot
def film_mat(name="film",a0=.05,a1=.80,em=.30):
    """the skin of a soap bubble: clear in the middle, bright and colored at the rim"""
    from b3 import _m
    if name in _m: return _m[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; T=m.node_tree; b=T.nodes["Principled BSDF"]; I=b.inputs; I["Roughness"].default_value=.03; I["Specular IOR Level"].default_value=.8; L=T.nodes.new("ShaderNodeLayerWeight"); L.inputs[0].default_value=.38
    c=T.nodes.new("ShaderNodeValToRGB"); E=c.color_ramp.elements; E[0].position=.05; E[0].color=lin("#CFEFFF"); E[1].position=1.; E[1].color=lin("#9CC4FF")
    for p,q in((.30,"#8FF0E0"),(.48,"#FFF09A"),(.64,"#FF9AD2"),(.80,"#B79BFF")): e=E.new(p); e.color=lin(q)
    n=T.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=1.3; g=T.nodes.new("ShaderNodeTexCoord"); T.links.new(g.outputs["Object"],n.inputs["Vector"]); ad=T.nodes.new("ShaderNodeMath"); ad.operation="MULTIPLY_ADD"; T.links.new(n.outputs[0],ad.inputs[0]); ad.inputs[1].default_value=.55; ad2=T.nodes.new("ShaderNodeMath"); ad2.operation="SUBTRACT"; T.links.new(L.outputs["Facing"],ad2.inputs[0]); ad2.inputs[1].default_value=.27; T.links.new(ad2.outputs[0],ad.inputs[2]); T.links.new(ad.outputs[0],c.inputs[0]); T.links.new(c.outputs[0],I["Base Color"]); T.links.new(c.outputs[0],I["Emission Color"]); I["Emission Strength"].default_value=em
    p=T.nodes.new("ShaderNodeMath"); p.operation="POWER"; T.links.new(L.outputs["Facing"],p.inputs[0]); p.inputs[1].default_value=1.7; r=T.nodes.new("ShaderNodeMath"); r.operation="MULTIPLY_ADD"; T.links.new(p.outputs[0],r.inputs[0]); r.inputs[1].default_value=a1-a0; r.inputs[2].default_value=a0; T.links.new(r.outputs[0],I["Alpha"]); _m[name]=m; return m
def soft_mat(name,col="#FFFFFF",a=.35,pw=2.2,em=.5):
    """smoke and steam: dense in the middle of a ball, gone at its rim"""
    from b3 import _m
    if name in _m: return _m[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; T=m.node_tree; I=T.nodes["Principled BSDF"].inputs; I["Base Color"].default_value=lin(col); I["Roughness"].default_value=1.; I["Specular IOR Level"].default_value=0.; I["Emission Color"].default_value=lin(col); I["Emission Strength"].default_value=em
    L=T.nodes.new("ShaderNodeLayerWeight"); L.inputs[0].default_value=.5; i=T.nodes.new("ShaderNodeMath"); i.operation="SUBTRACT"; i.inputs[0].default_value=1.; T.links.new(L.outputs["Facing"],i.inputs[1]); p=T.nodes.new("ShaderNodeMath"); p.operation="POWER"; T.links.new(i.outputs[0],p.inputs[0]); p.inputs[1].default_value=pw; q=T.nodes.new("ShaderNodeMath"); q.operation="MULTIPLY"; T.links.new(p.outputs[0],q.inputs[0]); q.inputs[1].default_value=a; T.links.new(q.outputs[0],I["Alpha"]); _m[name]=m; return m
