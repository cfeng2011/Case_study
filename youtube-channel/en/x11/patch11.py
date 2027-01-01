"""x11, step 5: fine maps (460 m) for close-ups: flags, borders, mountains and water levels of a window of the world, at 3 sizes
python3 patch11.py ATLAS NAME…   ($WORK/x11/p_NAME_{rgb,id,f,h}{0,1,2}.npy, patch.json)"""
import os,sys,json,time,numpy as np,skia,fcntl
D11=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D11,D11+"/../x09"]; WD=os.environ.get("WORK","/tmp"); W11=WD+"/x11/"; N=240
BOX=dict(eu=(-6,21,40,61,1),ie=(-11.5,-5,51,56,2),ls=(23,33,-34,-26,2),np=(78,94,24.5,32.5,2),tj=(65,82,35,45,2),am=(40,50,37,43.5,3),rw=(26,34,-6,1,2),cas=(36,56,36,52,1),bo=(-71,-56,-24,-8,1))
import bake9 as B; from geo9 import countries; import fine11 as FN; from bake11 import half,shade
def ground(b):
    """heights of the window"""
    lo0,lo1,la0,la1=b[:4]; R=[]
    for la in range(90,-90,-15):
        if la<=la0 or la-15>=la1: continue
        y0,y1=max(0,int(round((la-la1)*N))),min(3600,int(round((la-la0)*N))); R.append(np.concatenate([FN.heights(FN.name(la,lo))[y0:y1,max(0,int(round((lo0-lo)*N))):min(3600,int(round((lo1-lo)*N)))] for lo in range(-180,180,15) if lo<lo1 and lo+15>lo0],1))
    return np.concatenate(R).astype(np.float32)
def up(a,b,h,w,smooth=True):
    """the coarse world map under the window, as big as the window"""
    from scipy.ndimage import map_coordinates
    H,W=a.shape[:2]; y=(90-b[3]+(np.arange(h)+.5)/N)/180*H-.5; x=(b[0]+180+(np.arange(w)+.5)/N)/360*W-.5; y0,x0=int(y[0])-2,int(x[0])-2; q=np.asarray(a[y0:int(y[-1])+4,x0:int(x[-1])+4],np.float32); g=np.meshgrid(y-y0,x-x0,indexing="ij"); f=lambda v: map_coordinates(v,g,order=1 if smooth else 0,mode="nearest",output=np.float32); return f(q) if q.ndim==2 else np.stack([f(q[...,k]) for k in range(q.shape[2])],-1)
def cutring(r,b,m=2.):
    """a border line cut off a little outside of the window (the drawing library can't cope with lines that are too long)"""
    for ax,lim,sg in((0,b[0]-m,1),(0,b[1]+m,-1),(1,b[2]-m,1),(1,b[3]+m,-1)):
        if len(r)<3: return r
        q=np.roll(r,-1,0); d0=(r[:,ax]-lim)*sg; d1=(q[:,ax]-lim)*sg; o=[]
        for i in np.flatnonzero((d0>=0)|(d1>=0)):
            if d0[i]>=0: o.append(r[i])
            if (d0[i]>=0)!=(d1[i]>=0): u=d0[i]/(d0[i]-d1[i]); o.append(r[i]+(q[i]-r[i])*u)
        r=np.array(o) if o else np.zeros((0,2))
    return r
def one(nm,own,rest):
    z=time.time(); b=BOX[nm]; lo0,lo1,la0,la1=b[:4]; hh=ground(b); h,w=hh.shape; print(nm,w,h,flush=True); B.W,B.H=360*N,180*N; ox,oy=(lo0+180)*N,(90-la1)*N; rgb=up(np.load(WD+"/x09/rgb0.npy",mmap_mode="r"),b,h,w); idm=np.zeros((h,w),np.uint8); g0=up(np.load(WD+"/x09/id0.npy",mmap_mode="r"),b,h,w,False).astype(np.uint8); PA=[]
    def put(P,code,paint):
        for o in(-360.,0.,360.):
            r=P[0]; 
            if r[:,0].max()+o<lo0 or r[:,0].min()+o>lo1 or r[:,1].max()<la0 or r[:,1].min()>la1: continue
            Q=[cutring(np.stack([q[:,0]+o,q[:,1]],1).astype(float),b) for q in P]; Q=[q for q in Q if len(q)>2]; k=B.path(Q,ox,oy); PA.append(k); s=skia.Surface.MakeRaster(skia.ImageInfo.MakeA8(w,h)); c=s.getCanvas(); c.clear(0); c.drawPath(k,skia.Paint(AntiAlias=False,Color=0xFF000000)); m=np.frombuffer(s.makeImageSnapshot().tobytes(),np.uint8).reshape(h,-1)[:,:w]; yy,xx=np.nonzero(m); idm[yy,xx]=code
            for j in range(0,len(yy),2000000): a,e=yy[j:j+2000000],xx[j:j+2000000]; rgb[a,e]=paint(lo0+(e+.5)/N-o,la1-(a+.5)/N)
    for n,P in rest: [put(p,201 if n=="Antarctica" else 200,lambda lo,la: np.array((88,98,136),np.float32)) for p in P]
    for c in sorted(own,key=lambda c:-max(B.area(p[0]) for p in own[c])):
        P=sorted(own[c],key=lambda p:-B.area(p[0]))
        if all(p[0][:,0].max()+o<lo0 or p[0][:,0].min()+o>lo1 or p[0][:,1].max()<la0 or p[0][:,1].min()>la1 for p in P for o in(-360.,0.,360.)): continue
        im=B.flagpic(c); fh,fw=im.shape[:2]; A0=B.area(P[0][0]); r=P[0][0]; mid=((r[:,0].min()+r[:,0].max())/2,(r[:,1].min()+r[:,1].max())/2); F0=B.frame(r,*mid)
        if c=="ru": mid=(98.,62.); F0=B.frame(r,*mid)
        for p in P:
            r=p[0]; c0=mid; f=F0; x,y=B.local(r[:,0],r[:,1],*mid); inside=abs(x.mean()-F0[0])<F0[2]*.5 and abs(y.mean()-F0[1])<F0[3]*.5
            if p is not P[0] and (B.area(r)>.06*A0 or not inside): c0=((r[:,0].min()+r[:,0].max())/2,(r[:,1].min()+r[:,1].max())/2); f=B.frame(r,*c0)
            def paint(lo,la,c0=c0,f=f):
                x,y=B.local(lo,la,*c0); u=np.clip(((x-f[0])/f[2]+.5)*fw-.5,0,fw-1.001); v=np.clip((.5-(y-f[1])/f[3])*fh-.5,0,fh-1.001); i,j=u.astype(int),v.astype(int); a,e=(u-i)[:,None],(v-j)[:,None]; return (im[j,i]*(1-a)+im[j,i+1]*a)*(1-e)+(im[j+1,i]*(1-a)+im[j+1,i+1]*a)*e
            put(p,B.IX[c]+1,paint)
    sea=(idm==0)&(g0>0)      # the coarse map shows land here: take the color of water
    if sea.any(): q=rgb[sea]; L=q.sum(1); rgb[sea]=np.array([40.,118.,186.])
    F=up(np.load(W11+"f0.npy",mmap_mode="r"),b,h,w)/8; f=np.where(hh>=0,hh,F); cz=nm=="cas"; lim,low,dd=(27.,-28.,1.6) if cz else (58.,-430.,1.5); bs=(idm>0)&(((F>=26.9)&(F<=28.7)&(hh<27)&(nm=="cas"))|((F>=57.9)&(F<=59.6)&(hh<58)&(lo0<35)&(lo1>36)&(la0<31)&(la1>33))); f=np.where(bs,lim+dd*np.clip((hh-low)/(lim-low),0,1),f); f[idm==0]=0; print("  flags",round(time.time()-z),"s",flush=True)
    for lv in range(3):
        if lv: hh,f=half(hh),half(f); rgb=np.stack([half(rgb[...,k]) for k in range(3)],-1); idm=idm[::2,::2]
        n,m=hh.shape; q=shade(np.maximum(hh,0),np.pi*B.np.float64(6371008.8)/180/N*2**lv,(4.2,5.6,7.4)[lv],la1-(np.arange(n)+.5)/N*2**lv); c=np.where((idm>0)[...,None],rgb*q[...,None]+np.maximum(0,q-1.12)[...,None]*60,rgb); s=skia.Surface(m,n); k=s.getCanvas(); k.clear(0); k.scale(.5**lv,.5**lv); pa=skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1,1,1,.92),Style=skia.Paint.kStroke_Style,StrokeWidth=(3.4,2.6,2.0)[lv]*2**lv,StrokeJoin=skia.Paint.kRound_Join); [k.drawPath(p,pa) for p in PA]; a=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3].astype(np.float32)[...,None]/255; c=c*(1-a)+np.array([244,247,255],np.float32)*a; pre=f"{W11}p_{nm}_"
        np.save(f"{pre}rgb{lv}.npy",np.clip(c,0,255).astype(np.uint8)); np.save(f"{pre}id{lv}.npy",idm.copy()); np.save(f"{pre}h{lv}.npy",np.clip(np.round(hh),-32000,32000).astype(np.int16)); np.save(f"{pre}f{lv}.npy",np.clip(np.ceil(f*8),0,65535).astype(np.uint16))
    with open(W11+"patch.lock","w") as k: fcntl.flock(k,fcntl.LOCK_EX); j=json.load(open(W11+"patch.json")) if os.path.exists(W11+"patch.json") else {}; j[nm]=b; json.dump(j,open(W11+"patch.json","w"))
    print("  done",nm,round(time.time()-z),"s",flush=True)
if __name__=="__main__":
    own,rest=countries(sys.argv[1],set(B.IX)); [one(n,own,rest) for n in sys.argv[2:]]
