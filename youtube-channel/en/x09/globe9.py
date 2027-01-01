"""x09: the globe in Python: camera, painting (globe.cpp), great circles on the screen, where a line crosses which country"""
import sys,os,ctypes,json,math,numpy as np,skia
D9=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); W9=WD+"/x09/"; PI=math.pi; RE=6371.0088
F9=json.load(open(D9+"/../x07/facts.json")); NM9=[f["n"] for f in F9]; CC9=[f["c"] for f in F9]; IX9={c:i for i,c in enumerate(CC9)}; N9=len(CC9)
Z9=np.load(D9+"/geo.npz"); WHO=Z9["who"]; OFF=np.concatenate([[0],np.cumsum(Z9["n"])]); PTS=Z9["pts"].astype(np.float64); HOF=np.concatenate([[0],np.cumsum(Z9["hn"])]); HULL=Z9["hull"]
unit=lambda v: v/np.linalg.norm(v)
def ll(lo,la): lo,la=math.radians(lo),math.radians(la); return np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)])
def lola(p): return math.degrees(math.atan2(p[1],p[0])),math.degrees(math.asin(max(-1.,min(1.,p[2]/np.linalg.norm(p)))))
BIGP=[int(max(np.flatnonzero(WHO==i),key=lambda p: HOF[p+1]-HOF[p] if 0 else float(np.ptp(PTS[OFF[p]:OFF[p+1]],axis=0).sum()))) for i in range(N9)]      # the biggest piece of every country
MID=np.array([unit(PTS[OFF[p]:OFF[p+1]].mean(0)) for p in BIGP])
def turn(f,roll=0.):
    """camera above the point f (unit vector), turned by roll degrees: rows right, up, towards us"""
    e=np.cross([0,0,1.],f); e=e/np.linalg.norm(e) if np.linalg.norm(e)>1e-6 else np.array([0,1.,0]); n=np.cross(f,e); a=math.radians(roll); return np.stack([e*math.cos(a)+n*math.sin(a),-e*math.sin(a)+n*math.cos(a),f])
def along(f,d,ang=0.):
    """camera above f, the direction d (tangent) points ang degrees up from the right side of the screen"""
    d=unit(d-f*(d@f)); u=np.cross(f,d); a=math.radians(ang); return np.stack([d*math.cos(a)-u*math.sin(a),d*math.sin(a)+u*math.cos(a),f])
def _q(M):
    """rotation matrix -> quaternion"""
    t=np.trace(M)
    if t>0: s=math.sqrt(t+1)*2; q=np.array([s/4,(M[2,1]-M[1,2])/s,(M[0,2]-M[2,0])/s,(M[1,0]-M[0,1])/s])
    else:
        i=int(np.argmax(np.diag(M))); j,k=(i+1)%3,(i+2)%3; s=math.sqrt(max(1e-12,1+M[i,i]-M[j,j]-M[k,k]))*2; q=np.zeros(4); q[0]=(M[k,j]-M[j,k])/s; q[i+1]=s/4; q[j+1]=(M[j,i]+M[i,j])/s; q[k+1]=(M[k,i]+M[i,k])/s
    return q/np.linalg.norm(q)
def _m(q): w,x,y,z=q; return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def mix(A,B,u):
    """from camera A to camera B on the shortest way"""
    if u<=0: return A
    if u>=1: return B
    a,b=_q(A),_q(B); d=float(a@b); b=b if d>=0 else -b; d=abs(d)
    if d>.9995: q=a+(b-a)*u
    else: w=math.acos(d); q=(a*math.sin((1-u)*w)+b*math.sin(u*w))/math.sin(w)
    return _m(q/np.linalg.norm(q))
def spin(M,deg):
    """the globe turns to the east by deg degrees (the camera goes around the axis)"""
    a=math.radians(deg); c,s=math.cos(a),math.sin(a); return M@np.array([[c,s,0],[-s,c,0],[0,0,1]])
class Line:
    """a straight line around the Earth: normal n, starting point a; where it goes into and out of which country (angle from the start)"""
    def __init__(s,n,start=None,back=False):
        s.n=unit(np.asarray(n,float)); s.n=-s.n if back else s.n; a=ll(*start) if start is not None else np.array([0,0,1.]); a=a-s.n*(a@s.n); s.a=unit(a); s.b=np.cross(s.n,s.a); d=PTS@s.n; s.cr={}
        for p in range(len(WHO)):
            i,j=OFF[p],OFF[p+1]; q=d[i:j]
            if q.min()>0 or q.max()<0: continue
            x=PTS[i:j]; k=np.flatnonzero((q[:-1]>0)!=(q[1:]>0)); u=q[k]/(q[k]-q[k+1]); y=x[k]*(1-u[:,None])+x[k+1]*u[:,None]; f=np.sort(np.arctan2(y@s.b,y@s.a)%(2*PI)); 
            if len(f): s.cr.setdefault(int(WHO[p]),[]).append((float(f[0]),float(f[-1]),p))
        s.first={}; s.lab={}
        for i,L in s.cr.items():
            L.sort(); s.first[i]=L[0][0]; w=max(L,key=lambda q:q[1]-q[0] if q[1]-q[0]<PI else 2*PI-(q[1]-q[0])); s.lab[i]=(w[0]+w[1])/2 if w[1]-w[0]<PI else 0.
    def at(s,f): return s.a*math.cos(f)+s.b*math.sin(f)
    def dir(s,f): return -s.a*math.sin(f)+s.b*math.cos(f)
class Globe:
    LV=5
    def __init__(s,light=(-.46,.52,.72)):
        s.rgb=[np.load(f"{W9}rgb{k}.npy",mmap_mode="r") for k in range(s.LV)]; s.id=[np.load(f"{W9}id{k}.npy",mmap_mode="r") for k in range(s.LV)]; s.w=np.array([a.shape[1] for a in s.id],np.int32); P_=ctypes.c_void_p; s.pr=(P_*s.LV)(*[a.ctypes.data for a in s.rgb]); s.pi=(P_*s.LV)(*[a.ctypes.data for a in s.id]); s.L=ctypes.CDLL(W9+"globe.so"); s.light=unit(np.array(light)); s.st=np.zeros((256,4),np.float32); s._buf={}
    def paint(s,c,cx,cy,R,M,st=None,sea=1.,aS=1.,aL=1.,side=1,rim=.75,glow=1.):
        """draws the globe on the canvas: middle cx,cy and radius R in the units of the picture"""
        m=c.getTotalMatrix(); k=math.hypot(m.getScaleX(),m.getSkewY()); X=m.getScaleX()*cx+m.getTranslateX(); Y=m.getScaleY()*cy+m.getTranslateY(); r=R*k; b=c.getDeviceClipBounds(); W,H=b.right(),b.bottom()
        x0,y0,x1,y1=max(0,int(X-r-2)),max(0,int(Y-r-2)),min(W,int(X+r+3)),min(H,int(Y+r+3))
        if x1<=x0 or y1<=y0: return
        w,h=x1-x0,y1-y0; o=np.zeros((h,w,4),np.uint8); st=(s.st if st is None else st).astype(np.float32); par=np.array([X-x0,Y-y0,r,*s.light,sea,aS,aL,side,rim],np.float32); MM=np.asarray(M,np.float32).ravel()
        V=ctypes.c_void_p; s.L.globe(V(o.ctypes.data),w,h,w*4,V(par.ctypes.data),V(MM.ctypes.data),s.LV,s.pr,s.pi,V(s.w.ctypes.data),V(st.ctypes.data))
        if glow>0 and side>0: a=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((cx,cy),R*1.16,[skia.Color4f(.35,.65,1.,.0),skia.Color4f(.35,.65,1.,.62*glow),skia.Color4f(.30,.50,1.,.22*glow),skia.Color4f(.30,.45,1.,0.)],[.84,.865,.92,1.])); c.drawCircle(cx,cy,R*1.16,a)
        im=skia.Image.frombytes(o.tobytes(),(w,h),skia.kBGRA_8888_ColorType); c.save(); c.resetMatrix(); c.drawImage(im,x0,y0); c.restore()
def spot(M,cx,cy,R,p): q=M@p; return cx+R*q[0],cy-R*q[1],q[2]
def trace(M,cx,cy,R,L,f0=0.,f1=2*PI,front=True,n=180):
    """the visible part of a line between the angles f0 and f1 as a path"""
    k=max(8,int(n*abs(f1-f0)/(2*PI))+2); f=np.linspace(f0,f1,k); P=np.outer(np.cos(f),L.a)+np.outer(np.sin(f),L.b); q=P@M.T; z=q[:,2] if front else -q[:,2]; X,Y=cx+R*q[:,0],cy-R*q[:,1]; p=skia.Path(); on=False
    for i in range(k):
        if z[i]>=0:
            if not on:
                if i>0 and z[i]-z[i-1]>1e-9: u=z[i]/(z[i]-z[i-1]); p.moveTo(float(X[i]+(X[i-1]-X[i])*u),float(Y[i]+(Y[i-1]-Y[i])*u)); p.lineTo(float(X[i]),float(Y[i]))
                else: p.moveTo(float(X[i]),float(Y[i]))
                on=True
            else: p.lineTo(float(X[i]),float(Y[i]))
        elif on: u=z[i-1]/(z[i-1]-z[i]); p.lineTo(float(X[i-1]+(X[i]-X[i-1])*u),float(Y[i-1]+(Y[i]-Y[i-1])*u)); on=False
    return p
def half(M,cx,cy,R,n,k=40):
    """the front half of a whole line, fast"""
    v=M@n; s=math.hypot(v[0],v[1]); a=np.array([-v[1]/s,v[0]/s,0.]) if s>1e-9 else np.array([1.,0,0]); b=np.cross(v,a); b=b if b[2]>0 else -b; f=np.linspace(0,PI,k); X=cx+R*(a[0]*np.cos(f)+b[0]*np.sin(f)); Y=cy-R*(a[1]*np.cos(f)+b[1]*np.sin(f)); p=skia.Path(); p.addPoly([skia.Point(float(x),float(y)) for x,y in zip(X,Y)],False); return p
_K=[(0.,(255,255,240,.0)),(.04,(255,255,240,1.)),(.16,(255,190,70,1.)),(.40,(235,70,25,1.)),(.90,(95,22,24,.97)),(1.7,(33,27,42,.955))]
def burn(u):
    """a country u seconds after the hit: white, orange, red, black"""
    if u<=0: return (0,0,0,0.)
    for (a,p),(b,q) in zip(_K,_K[1:]):
        if u<b: f=(u-a)/(b-a); return tuple(x+(y-x)*f for x,y in zip(p,q))
    return _K[-1][1]
def states(dead,t,mark={},dim=0.,keep=()):
    """colors of all numbers at second t. dead: second of the hit for every country; mark {country: (r,g,b,a)}; dim: all that is not in keep goes dark"""
    st=np.zeros((256,4),np.float32); u=t-dead; st[1:N9+1][u>=1.7]=_K[-1][1]
    for i in np.flatnonzero((u>0)&(u<1.7)): st[i+1]=burn(float(u[i]))
    if dim>0:
        for i in range(N9):
            if i not in keep and u[i]<0: st[i+1]=(16,22,54,dim)
        st[200]=(16,22,54,dim); st[201]=(30,38,76,dim)
    for i,v in mark.items(): st[i+1]=v
    return st
