"""x09: paints the globe once: every country in its flag (flag laid flat on the ground around the middle of the piece, not stretched over the map), at 4 sizes.
python3 bake9.py ATLAS   → $WORK/x09/rgb{0..4}.npy (height, width, 3) and id{0..4}.npy (0 sea, 1…195 country, 200 other land, 201 Antarctica); equirectangular, 16384 wide at size 0"""
import sys,os,time; D9=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D9)
import json,numpy as np,skia
from PIL import Image
from geo9 import countries
W=int(os.environ.get("TW","16384")); H=W//2; WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); O=WD+"/x09/"; FL=WD+"/x09/fl/"
F=json.load(open(D9+"/../x07/facts.json")); IX={f["c"]:i for i,f in enumerate(F)}
tx=lambda a: np.stack([(a[:,0]+180)/360*W,(90-a[:,1])/180*H],1)
def path(P,ox=0.,oy=0.,k=1.):
    p=skia.Path(); [p.addPoly([skia.Point(float((x-ox)*k),float((y-oy)*k)) for x,y in tx(r)],True) for r in P]; p.setFillType(skia.PathFillType.kEvenOdd); return p
def flagpic(c):
    """four flags carry holy words: here they get eyes or burn, so we use them without the writing"""
    f=f"{D9}/../x04/art/flags/flag_{c}.png" if c in("sa","ir","af","iq") else FL+c+".png"; im=Image.open(f).convert("RGB"); return np.asarray(im.resize((1600,1200)) if im.size!=(1600,1200) else im,np.float32)
def local(lo,la,lo0,la0):
    """flat coordinates around a point (distances and directions from the middle are true)"""
    lo,la,lo0,la0=map(np.radians,(lo,la,lo0,la0)); d=lo-lo0; cc=np.sin(la0)*np.sin(la)+np.cos(la0)*np.cos(la)*np.cos(d); c=np.arccos(np.clip(cc,-1,1)); k=np.where(c<1e-6,1.,c/np.maximum(1e-9,np.sin(c))); return k*np.cos(la)*np.sin(d),k*(np.cos(la0)*np.sin(la)-np.sin(la0)*np.cos(la)*np.cos(d))
def frame(r,lo0,la0):
    """where the flag lies for a piece with the outline r: middle and size in flat coordinates"""
    x,y=local(r[:,0],r[:,1],lo0,la0); w,h=np.ptp(x),np.ptp(y); q=min(2.2,max(.62,w/max(h,1e-9))); h=max(h,w/q)*1.03; return (x.min()+x.max())/2,(y.min()+y.max())/2,h*q,h
def area(r): x,y=local(r[:,0],r[:,1],r[:,0].mean(),r[:,1].mean()); return abs(float(np.dot(x,np.roll(y,1))-np.dot(y,np.roll(x,1))))/2
def main(atlas):
    z=time.time(); rgb=np.zeros((H,W,3),np.uint8); idm=np.zeros((H,W),np.uint8); own,other=OWN,REST
    def put(P,code,paint):
        for o in (-360.,0.,360.): put1([np.stack([r[:,0]+o,r[:,1]],1) for r in P],code,paint)
    def put1(P,code,paint):
        a=np.concatenate([tx(r) for r in P[:1]]); x0,y0=np.floor(a.min(0)).astype(int)-1; x1,y1=np.ceil(a.max(0)).astype(int)+2; x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
        if x1<=x0 or y1<=y0: return
        s=skia.Surface.MakeRaster(skia.ImageInfo.MakeA8(int(x1-x0),int(y1-y0))); q=s.getCanvas(); q.clear(0); pa=skia.Paint(AntiAlias=False,Color=0xFF000000); k=path(P,x0,y0); q.drawPath(k,pa)
        if max(x1-x0,y1-y0)<40: pa.setStyle(skia.Paint.kStrokeAndFill_Style); pa.setStrokeWidth(1.2); q.drawPath(k,pa)      # a small island is at least a dot
        m=np.frombuffer(s.makeImageSnapshot().tobytes(),np.uint8).reshape(int(y1-y0),-1)[:,:int(x1-x0)]
        yy,xx=np.nonzero(m); yy=yy+y0; xx=xx+x0; idm[yy,xx]=code; rgb[yy,xx]=paint((xx+.5)/W*360-180,90-(yy+.5)/H*180)
    for n,P in other:
        col=(206,218,234) if n=="Antarctica" else (88,98,136); [put(p,201 if n=="Antarctica" else 200,lambda lo,la,col=col: np.array(col,np.uint8)) for p in P]
    k=int((90+84.8)/180*H); idm[k:]=201; rgb[k:]=(206,218,234)
    order=sorted(own,key=lambda c:-max(area(p[0]) for p in own[c]))
    for c in order:
        P=sorted(own[c],key=lambda p:-area(p[0])); im=flagpic(c); fh,fw=im.shape[:2]; A0=area(P[0][0]); r=P[0][0]; mid=((r[:,0].min()+r[:,0].max())/2,(r[:,1].min()+r[:,1].max())/2); F0=frame(r,*mid)
        if c=="ru": mid=(98.,62.); F0=frame(r,*mid)
        for p in P:
            r=p[0]; c0=mid; f=F0; x,y=local(r[:,0],r[:,1],*mid); inside=abs(x.mean()-F0[0])<F0[2]*.5 and abs(y.mean()-F0[1])<F0[3]*.5
            if p is not P[0] and (area(r)>.06*A0 or not inside): c0=((r[:,0].min()+r[:,0].max())/2,(r[:,1].min()+r[:,1].max())/2); f=frame(r,*c0)
            def paint(lo,la,c0=c0,f=f):
                x,y=local(lo,la,*c0); u=np.clip(((x-f[0])/f[2]+.5)*fw-.5,0,fw-1.001); v=np.clip((.5-(y-f[1])/f[3])*fh-.5,0,fh-1.001); i,j=u.astype(int),v.astype(int); a,b=(u-i)[:,None],(v-j)[:,None]; return ((im[j,i]*(1-a)+im[j,i+1]*a)*(1-b)+(im[j+1,i]*(1-a)+im[j+1,i+1]*a)*b+.5).astype(np.uint8)
            put(p,IX[c]+1,paint)
    print("flags painted",round(time.time()-z),"s",flush=True)
    # the sea: deep blue, lighter near the land, a fine net of latitudes and longitudes
    land=(idm[::8,::8]>0).astype(np.float32)
    from scipy.ndimage import gaussian_filter
    near=gaussian_filter(land,5,mode=("nearest","wrap"))*.6+gaussian_filter(land,16,mode=("nearest","wrap"))*.5; base=np.stack([14+34*near,46+92*near,112+92*near],-1); rg=np.random.default_rng(4); base+=gaussian_filter(rg.normal(0,1,near.shape),3,mode=("nearest","wrap"))[...,None]*16
    for y in range(0,H,1024):
        k=idm[y:y+1024]==0; yy,xx=np.nonzero(k); fy=np.clip((yy+y+.5)/8-.5,0,H//8-1.001); fx=np.clip((xx+.5)/8-.5,0,W//8-1.001); i,j=fx.astype(int),fy.astype(int); a,b=(fx-i)[:,None],(fy-j)[:,None]; v=(base[j,i]*(1-a)+base[j,i+1]*a)*(1-b)+(base[j+1,i]*(1-a)+base[j+1,i+1]*a)*b; rgb[y:y+1024][k]=np.clip(v,0,255).astype(np.uint8)
    print("sea",round(time.time()-z),"s",flush=True)
    for lv in range(5):
        k=2**lv
        if lv: rgb=((rgb[::2,::2].astype(np.uint16)+rgb[1::2,::2]+rgb[::2,1::2]+rgb[1::2,1::2]+2)//4).astype(np.uint8); idm=idm[::2,::2].copy() if lv else idm
        h,w=idm.shape; out=rgb.copy()
        # borders: about one point wide at every size
        for x0 in range(0,w,4096):
            x1=min(w,x0+4096); s=skia.Surface(x1-x0,h); q=s.getCanvas(); q.clear(0); q.translate(-x0,0); q.scale(1/k,1/k); pa=skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1,1,1,.92),Style=skia.Paint.kStroke_Style,StrokeWidth=(1.9,1.7,1.45,1.2,1.0)[lv]*k,StrokeJoin=skia.Paint.kRound_Join)
            for p in PA: q.drawPath(p,pa)
            a=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3].astype(np.float32)[...,None]/255; out[:,x0:x1]=(out[:,x0:x1]*(1-a)+np.array([244,247,255],np.float32)*a+.5).astype(np.uint8)
        np.save(f"{O}rgb{lv}.npy",out); np.save(f"{O}id{lv}.npy",idm); print("size",lv,w,round(time.time()-z),"s",flush=True)
if __name__=="__main__":
    OWN,REST=countries(sys.argv[1],set(IX)); cut=lambda r: r if r[:,1].min()>-85 else r[r[:,1]>-85.1]
    PA=[path([np.stack([r[:,0]+o,r[:,1]],1) for r in P]) for PP in list(OWN.values())+[q for n,q in REST if n!="Antarctica"] for P in PP for o in (-360.,0.,360.) if o==0 or (P[0][:,0].max()>180-1e-6 if o<0 else P[0][:,0].min()<-180+1e-6)]; main(sys.argv[1])
