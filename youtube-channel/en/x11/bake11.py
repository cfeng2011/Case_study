"""x11, step 4: the maps for the painter: the flags on the real mountains (light from the north-west), the height of the ground, and the level at which every point gets wet, each at 5 sizes.
A point is wet when it is lower than the sea. Places that are lower than today's sea stay dry until the water finds a way in (flood11.py); the basin of the Caspian Sea fills up through the Kuma-Manych pass at 27 m, the Jordan valley at 58 m (both measured with the 460 m map).
python3 bake11.py → $WORK/x11/{h,f}{0..4}.npy, rgb{0..4}.npy"""
import os,sys,time,numpy as np
D11=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp"); W11=WD+"/x11/"; H,W=8192,16384; RE=6371008.8
row=lambda la: int(round((90-la)/180*H)); col=lambda lo: int(round((lo+180)/360*W))
def basin(h,start,lim,box,low,d):
    """points lower than lim around start; the water falls to the lowest place first, then it rises there like in a bathtub: a point gets wet between lim and lim+d"""
    la1,la0,lo0,lo1=box; y0,y1,x0,x1=row(la1),row(la0),col(lo0),col(lo1); q=h[y0:y1,x0:x1]; g=q<lim; from scipy.ndimage import label
    L,_=label(g,np.ones((3,3))); k=L==L[row(start[0])-y0,col(start[1])-x0]; print("basin",start,int(k.sum()),"points"); return (slice(y0,y1),slice(x0,x1)),k,lim+d*np.clip((q-low)/(lim-low),0,1)
def half(a): return (a[::2,::2]+a[1::2,::2]+a[::2,1::2]+a[1::2,1::2])*.25
def shade(h,mpp,ex,la):
    """light from the north-west on the mountains: around 1 = flat ground; mpp = meters per point (north-south), la = latitude of every row"""
    c=np.cos(np.radians(np.clip(la,-82,82)))[:,None]; gy=np.empty_like(h); gy[1:-1]=(h[:-2]-h[2:])/(2*mpp); gy[0]=gy[1]; gy[-1]=gy[-2]; gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*mpp)/c; gx*=ex; gy*=ex; n=1/np.sqrt(1+gx*gx+gy*gy); lx,ly,lz=-.50,.50,.707; d=(-gx*lx-gy*ly+lz)*n; return np.clip(.34+.94*d,.30,1.42).astype(np.float32)
if __name__=="__main__":
    z=time.time(); S9=WD+"/x09/"; h=np.load(W11+"h_raw.npy"); idm=np.load(S9+"id0.npy"); F=np.load(W11+"F.npy").astype(np.float32)/8
    if os.path.exists(W11+"h_bed.npy"):      # no ice: the ground below it
        b=np.load(W11+"h_bed.npy",mmap_mode="r"); k=idm==201; gl=np.zeros_like(k); y0,y1,x0,x1=row(84),row(59.4),col(-74.5),col(-10.5); gl[y0:y1,x0:x1]=idm[y0:y1,x0:x1]==200; k|=gl; hb=h.copy(); hb[k]=np.maximum(b[k],-60); print("without ice",int(k.sum()),"points",flush=True)
    else: hb=h
    f=np.where(hb>=0,hb,np.where(idm>0,F,0.)); f[idm==201]=np.maximum(0,hb[idm==201]); f[idm==0]=0
    s,k,v=basin(h,(42.,51.),27.,(50.5,35.5,43.2,57.5),-28.,1.6); g=f[s]; g[k]=np.where(idm[s][k]>0,v[k],0)
    s,k,v=basin(h,(31.5,35.5),58.,(33.6,29.9,34.95,36.2),-430.,1.5); g=f[s]; g[k]=np.where(idm[s][k]>0,v[k],0)
    print("levels",round(time.time()-z),"s",flush=True); hh=hb
    for lv in range(5):
        if lv: hh=half(hh); f=half(f)
        n,m=hh.shape; la=90-(np.arange(n)+.5)/n*180; mpp=np.pi*RE/n; ex=(9.,10.5,12.5,15.,18.)[lv]; np.save(f"{W11}h{lv}.npy",np.clip(np.round(hh),-32000,32000).astype(np.int16)); np.save(f"{W11}f{lv}.npy",np.clip(np.ceil(f*8),0,65535).astype(np.uint16))
        rgb=np.load(f"{S9}rgb{lv}.npy",mmap_mode="r"); ids=np.load(f"{S9}id{lv}.npy",mmap_mode="r"); out=np.empty_like(rgb)
        for y in range(0,n,1024):
            a,b=max(0,y-2),min(n,y+1026); q=np.maximum(hh[a:b],0); q=shade(q,mpp,ex,la[a:b])[y-a:y-a+min(1024,n-y)]; i=ids[y:y+1024]>0; c=rgb[y:y+1024].astype(np.float32); c=np.where(i[...,None],c*q[...,None]+np.maximum(0,q-1.12)[...,None]*60,c); out[y:y+1024]=np.clip(c,0,255).astype(np.uint8)
        np.save(f"{W11}rgb{lv}.npy",out); print("size",lv,n,round(time.time()-z),"s",flush=True)
