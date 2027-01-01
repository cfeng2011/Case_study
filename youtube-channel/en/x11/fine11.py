"""x11: the same question with the finest map, 15 arc seconds (460 m): for every tile of ETOPO 2022 the heights of every country -> work/x11/fine/TILE.npz
python3 fine11.py ATLAS K N   (worker K of N)      python3 fine11.py table"""
import os,sys,json,subprocess,numpy as np
D11=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D11,D11+"/../x09"]; WD=os.environ.get("WORK","/tmp"); W11=WD+"/x11/"; S_=os.environ["S"]; DL=S_+"/dl/etopo15/"; B="https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif/ETOPO_2022_v1_15s_%s_surface.tif"
FA=json.load(open(D11+"/../x07/facts.json")); IX={f["c"]:i for i,f in enumerate(FA)}; NB=72000      # 1/8 m from -500 m
name=lambda la,lo: ("N%02d"%la if la>=0 else "S%02d"%-la)+("E%03d"%lo if lo>=0 else "W%03d"%-lo)      # north-west corner
def get(t):
    f=DL+t+".tif"
    if not os.path.exists(f) or os.path.getsize(f)<1e5: subprocess.run(["curl","-sS","-m","200","--retry","3","-A","Mozilla/5.0","-o",f+".part",B%t],check=True); os.rename(f+".part",f)
    return f
def heights(t):
    import height11 as h; return np.concatenate([a for _,a in h.rows(get(t))])
def borders(own,la,lo,n=3600,deg=15.):
    """number of the country for every point of a window (north-west corner la, lo)"""
    import skia
    s=skia.Surface.MakeRaster(skia.ImageInfo.MakeA8(n,n)); c=s.getCanvas(); c.clear(0); k=n/deg
    for cc,P in own.items():
        pa=skia.Paint(AntiAlias=False,Color=((IX[cc]+1)<<24)|0,BlendMode=skia.BlendMode.kSrc)
        for p in P:
            for o in (-360.,0.,360.):
                r=p[0]; x0,x1,y0,y1=r[:,0].min()+o,r[:,0].max()+o,r[:,1].min(),r[:,1].max()
                if x1<lo or x0>lo+deg or y1<la-deg or y0>la: continue
                q=skia.Path(); [q.addPoly([skia.Point(float((x+o-lo)*k),float((la-y)*k)) for x,y in a],True) for a in p]; q.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(q,pa)
    return np.frombuffer(s.makeImageSnapshot().tobytes(),np.uint8).reshape(n,-1)[:,:n].copy()
def main(atlas,k,n):
    from geo9 import countries
    own,_=countries(atlas,set(IX)); idm=np.load(WD+"/x09/id3.npy",mmap_mode="r"); F=np.load(W11+"F.npy",mmap_mode="r"); H,W=idm.shape; T=[(la,lo) for la in range(90,-90,-15) for lo in range(-180,180,15)]; os.makedirs(W11+"fine",exist_ok=True); g=[]
    for la,lo in T:
        a=np.asarray(idm[int((90-la)/180*H):int((105-la)/180*H),int((lo+180)/360*W):int((lo+195)/360*W)])
        if ((a>0)&(a<200)).any(): g.append((la,lo))
    for la,lo in g[k::n]:
        t=name(la,lo); f=W11+"fine/"+t+".npz"
        if os.path.exists(f): continue
        h=heights(t); i=borders(own,la,lo); m=i>0; w=np.broadcast_to(np.cos(np.radians(la-(np.arange(3600)+.5)/240))[:,None],h.shape)[m].astype(np.float64)
        y=((90-la+(np.arange(3600)+.5)/240)/180*8192).astype(int); x=((lo+180+(np.arange(3600)+.5)/240)/360*16384).astype(int); fc=np.asarray(F[y[0]:y[-1]+1,x[0]:x[-1]+1],np.float32)[np.ix_(y-y[0],x-x[0])]/8; i=i[m].astype(np.int64); u=sorted(set(i.tolist())); ix=np.zeros(256,int); ix[u]=range(len(u)); z=h[m]; q=lambda v: np.bincount(ix[i]*NB+np.clip(((v+500)*8).astype(np.int64),0,NB-1),w,len(u)*NB).reshape(len(u),NB).astype(np.float32)
        np.savez_compressed(f+".part.npz",u=np.array(u),h=q(z),f=q(np.maximum(z,np.where(fc[m]-z>25,fc[m],z))),top=np.array([z[i==c].max() for c in u])); os.rename(f+".part.npz",f); print(t,len(u),flush=True)
def table():
    A=np.zeros((196,NB)); B_=np.zeros((196,NB)); top=np.full(196,-999.)
    for f in sorted(os.listdir(W11+"fine")):
        if f.endswith(".npz") and "part" not in f: z=dict(np.load(W11+"fine/"+f)); A[z["u"]]+=z["h"]; B_[z["u"]]+=z["f"]; top[z["u"]]=np.maximum(top[z["u"]],z["top"])
    lv=lambda c,q: float(np.searchsorted(np.cumsum(c),q*c.sum())/8-500)
    return {f["c"]:dict(n=f["n"],half=lv(A[i+1],.5),way=lv(B_[i+1],.5),p10=lv(A[i+1],.1),p90=lv(A[i+1],.9),low=lv(A[i+1],.0005),top=float(top[i+1]),area=float(A[i+1].sum()*(.4633**2))) for i,f in enumerate(FA) if A[i+1].sum()>0},A
if __name__=="__main__":
    if sys.argv[1]=="table":
        T,_=table(); [print("%3d %-26s half %7.1f  way %7.1f  10%% %7.1f 90%% %7.1f lowest %7.1f top %6.0f  area %9.0f of %9.0f"%(k+1,v["n"],v["half"],v["way"],v["p10"],v["p90"],v["low"],v["top"],v["area"],FA[IX[c]]["area"])) for k,(c,v) in enumerate(sorted(T.items(),key=lambda a:a[1]["half"]))]; json.dump(T,open(W11+"fine.json","w"))
    else: main(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
