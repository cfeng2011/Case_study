"""A bowling alley: lane, gutters, dark pit, pins with faces, balls with faces, and the playback of a computed strike (bowlsim.py). 1 unit = 5 inches."""
from party import *
from bike import *
from faces import Face
from bowlsim import OL,COM,RB,PINS
TAU=math.tau; rad=math.radians
def uvball(name,r,m,nu=72,nv=36):
    """ball with texture coordinates, poles up and down"""
    V=[(r*math.sin(math.pi*j/nv)*math.cos(TAU*i/nu),r*math.sin(math.pi*j/nv)*math.sin(TAU*i/nu),r*math.cos(math.pi*j/nv)) for j in range(nv+1) for i in range(nu+1)]; F=[]; T=[]; q=nu+1
    for j in range(nv):
        for i in range(nu): F.append((j*q+i,(j+1)*q+i,(j+1)*q+i+1,j*q+i+1)); T+=[(i/nu,1-j/nv),(i/nu,1-(j+1)/nv),((i+1)/nu,1-(j+1)/nv),((i+1)/nu,1-j/nv)]
    return mesh(name,V,F,m,T)
def pinmesh(name="pin"):
    """white with two red rings; origin in the middle of its weight, as in the simulation"""
    n=40; h,r=OL[:,0],OL[:,1]; z=np.unique(np.concatenate([h,[1.79,1.93,2.05,2.19]])); R=np.interp(z,h,r); k=len(z); V=[(R[i]*math.cos(a),R[i]*math.sin(a),z[i]-COM) for i in range(k) for a in np.arange(n)/n*TAU]; F=[]; M=[]
    for i in range(k-1):
        c=(z[i]+z[i+1])/2; red=1.79<c<1.93 or 2.05<c<2.19
        for q in range(n): F.append((i*n+q,i*n+(q+1)%n,(i+1)*n+(q+1)%n,(i+1)*n+q)); M.append(1 if red else 0)
    F+=[tuple(range(n))[::-1],tuple((k-1)*n+q for q in range(n))]; M+=[0,0]; return mesh(name,V,F,[mat("pinw","#FFFFFF",.22,spec=.5,coat=.6,emit=.05),mat("pinr","#E8243C",.3,coat=.4)],None,M)
class Pin:
    """a pin with a face to the south; pose with a place and a quaternion (w,x,y,z) or a matrix"""
    N=0
    def __init__(s,src=None):
        s.o=pinmesh() if src is None else put(bpy.data.objects.new("pin",src.o.data)); s.o.rotation_mode="QUATERNION"; w,p,m=mat("eyew","#FFFFFF",.25,coat=.5),mat("pupil","#0B1020",.2,coat=.6),mat("mouth","#5A1626",.4)
        if src is None:
            s.e=[ball("pe",(d*.17,-.335,.20),.165,w,24) for d in(-1,1)]; s.q=[ball("pp",(d*.17,-.475,.20),.088,p,20) for d in(-1,1)]; s.ms=mesh("pm",*tube([(.15*a,-.475+.05*a*a,-.10-.055*(1-a*a)) for a in np.linspace(-1,1,9)],.026,8),m); s.mo=mesh("pm",*tube([(.072*math.cos(a),-.478,-.13+.088*math.sin(a)) for a in np.arange(14)/14*TAU],.027,8,True),m)
        else:
            cp=lambda o: put(bpy.data.objects.new(o.name,o.data)); s.e=[cp(o) for o in src.e]; s.q=[cp(o) for o in src.q]; s.ms,s.mo=cp(src.ms),cp(src.mo)
            for a,b in zip(s.e+s.q,src.e+src.q): a.location=b.location
        for o in s.e+s.q+[s.ms,s.mo]: o.parent=s.o
        s.all=[s.o,*s.e,*s.q,s.ms,s.mo]
    def pose(s,at,q=(1,0,0,0),look=(0,0),oh=False,on=True,face=True,closed=0.):
        s.o.location=at; s.o.rotation_quaternion=q
        for d,e,p in zip((-1,1),s.e,s.q): e.scale=(1,1,max(.06,1-closed)); p.scale=(1,1,max(.06,1-closed)); p.location=(d*.17+look[0]*.065,-.475+.02*abs(look[0]),.20+look[1]*.055)
        for o in s.all: show(o,on and (face or o is s.o))
        show(s.ms,on and face and not oh); show(s.mo,on and face and oh)
class BBall:
    """a bowling ball: marbled body that rolls, three finger holes, and a face that stays upright"""
    def __init__(s,tex="swirl",col="#FFFFFF",r=RB,big=.92,holes=True,name="bb"):
        s.r=r; s.b=uvball(name,r,mat("bbm%s%s"%(tex,col),col,.14,tex=tex,spec=.6,coat=.9,emit=.06)); s.b.rotation_mode="QUATERNION"; s.h=[]; s.f=Face(big); s.q=Matrix.Identity(3)
        if holes:
            for a,b in((-.20,.98),(.20,.98),(0.,1.42)): v=Vector((math.sin(a),-math.cos(b)*math.cos(a),math.sin(b))).normalized(); o=ball("hole",tuple(v*r*.965),.125*r/.85,mat("holem","#060A18",.9,spec=.1),20); o.parent=s.b; s.h.append(o)
        s.all=[s.b,*s.h]
    def pose(s,c,roll=None,look=(0,-.3),mood=1.,closed=0.,on=True,up=-.40,oh=False,face=True,sq=1.):
        """roll: rotation matrix (3x3) of the body"""
        s.b.location=c; s.b.rotation_quaternion=(roll or Matrix.Identity(3)).to_quaternion(); s.b.scale=(1,1,1) if sq==1 else (1/math.sqrt(sq),1/math.sqrt(sq),sq); [show(o,on) for o in s.all]; s.f.pose(c,s.r,look,mood,closed,on and face,up,oh,sq); s.at=c
def rollm(axis,d,r=RB): return Matrix.Rotation(d/r,3,Vector(axis))
class Strike:
    """plays a simulated strike: pins and ball at the time ts of the simulation"""
    def __init__(s,f): z=np.load(f); s.t,s.P,s.Q=z["t"],z["P"],z["Q"].copy(); s.touch={int(k):float(v) for k,v in z["touch"]}; d=np.sum(s.Q[1:]*s.Q[:-1],2)<0; g=np.cumprod(np.where(d,-1.,1.),0); s.Q[1:]*=g[:,:,None]; s.v=(s.P[8,10]-s.P[2,10])/(s.t[8]-s.t[2])
    def at(s,ts):
        """(11,3) places and (11,4) turns; the ball is the last one"""
        if ts<=s.t[2]: P=s.P[2].copy(); Q=s.Q[2].copy(); P[10]=s.P[2,10]+s.v*(ts-s.t[2]); d=np.linalg.norm(s.v)*(ts-s.t[2]); a=Vector((-s.v[1],s.v[0],0)).normalized(); Q[10]=(Matrix.Rotation(d/RB*.85,3,a)@Matrix(np.array(quat(s.Q[2,10])))).to_quaternion(); return P,Q
        i=min(len(s.t)-2,int(np.searchsorted(s.t,ts))-1); u=min(1.,(ts-s.t[i])/(s.t[i+1]-s.t[i])); P=s.P[i]*(1-u)+s.P[i+1]*u; Q=s.Q[i]*(1-u)+s.Q[i+1]*u; return P,Q/np.linalg.norm(Q,axis=1)[:,None]
def quat(q):
    from mathutils import Quaternion
    return Quaternion([float(v) for v in q]).to_matrix()
def alley(y0=-22.,panel="#2A2F86",side="#3B2E8F",X=0.,deep=13.,top=5.0):
    """lane (top at z=0, 8.3 wide), gutters, side walls, a dark pit behind the pins and a board above it"""
    o=[]; y1=6.84; W=4.15; L=mesh("lane",[(X-W,y0,0),(X+W,y0,0),(X+W,y1,0),(X-W,y1,0)],[(0,1,2,3)],mat("lanem","#FFFFFF",.16,tex="lane",spec=.5,coat=.7),[(0,y0/16.6),(1,y0/16.6),(1,y1/16.6),(0,y1/16.6)]); o.append(L); o.append(box("tail",(X,y1+.02,-.5),(2*W,.10,1.),mat("tailm","#5A3A22",.6)))
    g=mat("gutm","#2A3354",.35,metal=.3,spec=.5); a=np.linspace(math.pi,TAU,13)
    for q in(-1,1):
        c=X+q*(W+.95); V=[(c+.95*math.cos(b),y,.0+.72*math.sin(b)) for y in(y0,y1) for b in a]; n=len(a); o.append(mesh("gut",V,[(i,i+1,n+i+1,n+i) for i in range(n-1)],g)); o.append(box("cap",(X+q*(W+1.9+.45),(y0-1.6)/2,-.10),(.9,-1.6-y0,.5),mat("capm","#FF8A3D",.35,coat=.4),.12)); o.append(box("kick",(X+q*(W+1.9+.45),(deep-1.6)/2,2.2),(.9,deep+1.6,7.4),mat("kickm"+side,side,.5,coat=.2),.10))
    k=mat("dark","#03040A",1.,spec=0.); o.append(box("pitb",(X,deep+.3,2.5),(14.,.3,12.),k)); o.append(box("pitf",(X,(deep+y1)/2+.1,-1.9),(14.,deep-y1,.2),k)); o.append(box("pitc",(X,(deep+y1)/2+.6,top+.25),(12.,deep-y1,.1),k))
    for q in(-1,1): o.append(box("pits",(X+q*6.02,(deep+y1)/2+.2,2.),(.06,deep-y1,9.),k))
    o.append(box("mask",(X,y1-.2,top+3.2),(13.9,.5,6.4),mat("maskm"+panel,panel,.5,coat=.2),.12)); o.append(box("maskl",(X,y1-.5,top+.16),(13.9,.16,.22),mat("maskl","#FFD23F",.4,emit=1.2),.05)); return o
def melon(name="melon",r=RB): return BBall("melon","#FFFFFF",r,.92,False,name)
