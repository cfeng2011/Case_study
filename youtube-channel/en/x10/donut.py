"""x10: the donut planet in Python: painter (torus.cpp), where each of the seven countries lies, and the proof that everybody touches everybody
python3 donut.py = proof and a test picture"""
import os,ctypes,subprocess,math,numpy as np,skia; H10=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); W10=WD+"/x10/"; SO=W10+"torus.so"
if not os.path.exists(SO) or os.path.getmtime(SO)<os.path.getmtime(H10+"/torus.cpp"): subprocess.check_call(["g++","-Ofast","-march=native","-shared","-fPIC","-o",SO+f".{os.getpid()}",H10+"/torus.cpp","-lm"]); os.replace(SO+f".{os.getpid()}",SO)
LT=ctypes.CDLL(SO); LT.torus.restype=None; A_=np.array([-2.5,3**.5/2]); B_=np.array([-.5,3**.5*1.5]); TUBE=.52
COL7=np.array([(255,90,120),(255,196,61),(70,214,140),(86,156,255),(255,140,66),(168,124,255),(86,218,246)],np.float32)
def centers():
    """(u,v) of the middle of every country"""
    Mi=np.linalg.inv(np.stack([A_,B_],1)); o={}
    for i in range(-9,10):
        for j in range(-9,10):
            u,v=Mi@np.array([i+.5*j,j*3**.5/2]); u%=1; v%=1; k=(i+3*j)%7; o.setdefault(k,(round(float(u),6)%1,round(float(v),6)%1))
    return [o[k] for k in range(7)]
UV=centers()
def place(u,v,r=TUBE,h=0.):
    """point and normal on the ring"""
    a=(u-.5)*2*math.pi; b=(v-.5)*2*math.pi; n=np.array([math.cos(b)*math.cos(a),math.cos(b)*math.sin(a),math.sin(b)]); return np.array([math.cos(a),math.sin(a),0.])+n*(r+h),n
def cam(tilt,yaw,roll=0.):
    """the ring lies flat and turns by yaw degrees; we look at it from tilt degrees above"""
    a,b,g=(math.radians(x) for x in(tilt,yaw,roll)); Z=np.array([[math.cos(b),-math.sin(b),0],[math.sin(b),math.cos(b),0],[0,0,1]]); X=np.array([[1,0,0],[0,math.sin(a),math.cos(a)],[0,-math.cos(a),math.sin(a)]]); G=np.array([[math.cos(g),-math.sin(g),0],[math.sin(g),math.cos(g),0],[0,0,1]]); return G@X@Z
def paint(c,cx,cy,R,M,st=None,bites=(),spr=.0,border=.016,lum=1.,ice=0.,light=(-.50,.62,.72),a=1.,col=None,halo=1.):
    """draws the donut on a skia canvas; R = size of the ring (middle of the tube)"""
    m=c.getTotalMatrix(); k=math.hypot(m.getScaleX(),m.getSkewY()); X=m.getScaleX()*cx+m.getTranslateX(); Y=m.getScaleY()*cy+m.getTranslateY(); r=R*k*(1+TUBE)+3; b=c.getDeviceClipBounds(); x0,y0,x1,y1=max(b.left(),int(X-r)),max(b.top(),int(Y-r)),min(b.right(),int(X+r)+1),min(b.bottom(),int(Y+r)+1)
    if x1<=x0 or y1<=y0: return
    w,h=x1-x0,y1-y0; o=np.zeros((h,w,4),np.uint8); V=ctypes.c_void_p; p=lambda q: V(q.ctypes.data); par=np.array([X-x0,Y-y0,R*k,*light,TUBE,spr,border,lum,ice],np.float32); MM=np.ascontiguousarray(M,np.float32).ravel(); bt=np.ascontiguousarray(np.array(bites,np.float32).reshape(-1,4)) if len(bites) else np.zeros((1,4),np.float32); C=np.ascontiguousarray(COL7 if col is None else col,np.float32); s=np.ones(7,np.float32) if st is None else np.ascontiguousarray(st,np.float32); LT.torus(p(o),w,h,w*4,p(par),p(MM),len(bites),p(bt),p(C),p(s)); im=skia.Image.frombytes(o.tobytes(),(w,h),skia.kBGRA_8888_ColorType)
    c.save(); c.resetMatrix()
    if halo>0: c.drawImage(im,x0,y0,skia.SamplingOptions(),skia.Paint(ImageFilter=skia.ImageFilters.Blur(26*k,26*k),ColorFilter=skia.ColorFilters.Blend(0xFF5A9CFF,skia.BlendMode.kSrcIn),Alphaf=.75*halo*a))
    c.drawImage(im,x0,y0,skia.SamplingOptions(),skia.Paint(Alphaf=a)); c.restore()
def touch():
    """who touches whom, found by walking over the map: pairs (a,b)"""
    n=900; u,v=np.meshgrid((np.arange(n)+.5)/n,(np.arange(n)+.5)/n); P=u[...,None]*A_+v[...,None]*B_; best=np.full((n,n),9.); I=np.zeros((n,n),int)
    for i in range(-9,10):
        for j in range(-9,10): d=((P-np.array([i+.5*j,j*3**.5/2]))**2).sum(-1); k=d<best; best[k]=d[k]; I[k]=(i+3*j)%7
    E=set()
    for ax in(0,1): a,b=I.ravel(),np.roll(I,1,ax).ravel(); k=a!=b; E|={tuple(sorted(x)) for x in zip(a[k].tolist(),b[k].tolist())}
    return E,I
if __name__=="__main__":
    import time; E,I=touch(); print("countries",len(set(I.ravel())),"pairs that touch",len(E),"of",7*6//2,"| neighbors of each:",[sum(k in e for e in E) for k in range(7)],"| size of each (share)",np.round(np.bincount(I.ravel())/I.size,3)); print("middles",UV)
    q=skia.Surface(1920,1080); c=q.getCanvas(); c.clear(0xFF0B1440); z=time.time(); paint(c,500,540,290,cam(38,20)); print(round(time.time()-z,2),"s"); paint(c,1390,300,190,cam(55,80),spr=1.,ice=1.); b=[(*(place(.30,.62,h=-.1)[0]),.34),(*(place(.37,.55,h=-.05)[0]),.30)]; paint(c,1390,800,190,cam(40,140),spr=1.,ice=1.,bites=b); q.makeImageSnapshot().save(W10+"donut.png",skia.kPNG)
