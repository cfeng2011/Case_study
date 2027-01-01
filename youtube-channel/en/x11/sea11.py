"""x11: the globe with mountains and a rising sea in Python (sea.cpp); fine maps for close-ups (patch11.py) are used by themselves when the camera comes near"""
import sys,os; D11=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D11+"/../x09"]
from globe9 import *
W11=WD+"/x11/"
class Set_(ctypes.Structure): _fields_=[("rgb",ctypes.c_void_p*6),("id",ctypes.c_void_p*6),("f",ctypes.c_void_p*6),("h",ctypes.c_void_p*6),("w",ctypes.c_int*6),("ht",ctypes.c_int*6),("n",ctypes.c_int),("wrap",ctypes.c_int),("a0",ctypes.c_float),("a1",ctypes.c_float),("b0",ctypes.c_float),("b1",ctypes.c_float)]
def maps(pre,ids,n,box=(0.,1.,0.,1.),wrap=1):
    """the maps PRE{rgb,f,h}K.npy and IDS K.npy as one set; they stay on disk and are shared by all workers"""
    L=[[np.load(f"{p}{k}.npy",mmap_mode="r") for k in range(n)] for p in(pre+"rgb",ids,pre+"f",pre+"h")]; s=Set_(); s.n=n; s.wrap=wrap; s.a0,s.a1,s.b0,s.b1=box
    for j,nm in enumerate(("rgb","id","f","h")):
        q=getattr(s,nm)
        for k in range(n): q[k]=L[j][k].ctypes.data
    for k in range(n): s.ht[k],s.w[k]=L[1][k].shape
    return s,L
class Sea(Globe):
    def __init__(s,light=(-.46,.52,.72)):
        s.L=ctypes.CDLL(W11+"sea.so"); s.L.sea.restype=None; s.light=unit(np.array(light)); s.base=maps(W11,W9+"id",5); s.P=[]
        f=W11+"patch.json"
        if os.path.exists(f):
            for n,b in json.load(open(f)).items(): s.P.append((n,b,maps(W11+"p_"+n+"_",W11+"p_"+n+"_id",3,((b[0]+180)/360,(b[1]+180)/360,(90-b[3])/180,(90-b[2])/180),0)))
    def near(s,M,R):
        """the fine map under the middle of the picture"""
        lo,la=lola(M[2]); q=[p for p in s.P if p[1][0]<lo<p[1][1] and p[1][2]<la<p[1][3]]; return max(q,key=lambda p:p[1][4]) if q and R>1500 else None
    def paint(s,c,cx,cy,R,M,g=None,level=0.,sea=1.,rim=.75,glow=1.,lum=1.,clip=None,a=1.,t=0.,box=None,drain=0.,**_):
        m=c.getTotalMatrix(); k=math.hypot(m.getScaleX(),m.getSkewY()); X=m.getScaleX()*cx+m.getTranslateX(); Y=m.getScaleY()*cy+m.getTranslateY(); r=R*k; b=c.getDeviceClipBounds(); x0,y0,x1,y1=max(b.left(),int(X-r-2)),max(b.top(),int(Y-r-2)),min(b.right(),int(X+r+3)),min(b.bottom(),int(Y+r+3))
        if clip: x0,y0,x1,y1=max(x0,int(clip[0]*k)),max(y0,int(clip[1]*k)),min(x1,int(clip[2]*k)),min(y1,int(clip[3]*k))
        if box: sx,sy,tx,ty=m.getScaleX(),m.getScaleY(),m.getTranslateX(),m.getTranslateY(); x0,y0,x1,y1=max(x0,int(box[0]*sx+tx)),max(y0,int(box[1]*sy+ty)),min(x1,int(box[2]*sx+tx)+1),min(y1,int(box[3]*sy+ty)+1)
        if x1<=x0 or y1<=y0: return
        g=g or Ground(); w,h=x1-x0,y1-y0; o=np.zeros((h,w,4),np.uint8); V=ctypes.c_void_p; pt=s.near(M,R*k); S_=(Set_*2)(s.base[0],pt[2][0] if pt else s.base[0]); par=np.array([X-x0,Y-y0,r,*s.light,sea,rim,lum,level,k,drain,min(1.,max(0.,(R*k-1500)/900)) if pt else 0.],np.float32); MM=np.ascontiguousarray(M,np.float32).ravel(); p=lambda q: V(q.ctypes.data); st=np.ascontiguousarray(g.st,np.float32)
        s.L.sea(p(o),w,h,w*4,p(par),p(MM),S_,2 if pt else 1,p(st))
        if glow>0: c.drawCircle(cx,cy,R*1.16,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((cx,cy),R*1.16,[skia.Color4f(.35,.65,1.,.0),skia.Color4f(.35,.65,1.,.62*glow*a),skia.Color4f(.30,.50,1.,.20*glow*a),skia.Color4f(.30,.45,1.,0.)],[.84,.865,.92,1.])))
        im=skia.Image.frombytes(o.tobytes(),(w,h),skia.kBGRA_8888_ColorType); c.save(); c.resetMatrix(); c.drawImage(im,x0,y0,skia.SamplingOptions(),skia.Paint(Alphaf=a)); c.restore()
if __name__=="__main__":
    import time; G=Sea(); k=float(os.environ.get("K","1")); V_=eval(sys.argv[1]); C=int(os.environ.get("COLS","3")); W_,H_=640,360; n=len(V_); s=skia.Surface(int(W_*C*k),int(H_*math.ceil(n/C)*k)); c=s.getCanvas(); c.clear(0xFF070D2A); c.scale(k,k); z=time.time()
    for j,(lo,la,R,lev) in enumerate(V_): x,y=(j%C)*W_,(j//C)*H_; c.save(); c.clipRect(skia.Rect.MakeXYWH(x,y,W_,H_)); c.translate(x,y); G.paint(c,W_/2,H_/2,R,turn(ll(lo,la)),None,lev); c.restore()
    print(round((time.time()-z)/n,2),"s a picture"); s.makeImageSnapshot().save(sys.argv[2])
