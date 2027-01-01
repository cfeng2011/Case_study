"""x10: planets that do not exist: a soccer ball (12 pentagons, 20 hexagons) and a ball with 100 random countries; painted as big maps for the globe painter; who touches whom; which wave each country goes in when everybody needs six neighbors
python3 balls.py = paints them into $WORK/x10/"""
import sys,os,math,json,ctypes,numpy as np; H10=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); W10=WD+"/x10/"
unit=lambda v: v/np.linalg.norm(v,axis=-1,keepdims=True)
def soccer():
    """centers of the 32 faces and how far each face is from the middle: 12 corners and 20 faces of an icosahedron"""
    g=(1+5**.5)/2; V=unit(np.array([(0,a,b*g) for a in(-1,1) for b in(-1,1)]+[(a,b*g,0) for a in(-1,1) for b in(-1,1)]+[(a*g,0,b) for a in(-1,1) for b in(-1,1)],float)); from itertools import combinations as co; e=min(np.linalg.norm(V[i]-V[j]) for i,j in co(range(12),2)); F=[t for t in co(range(12),3) if all(abs(np.linalg.norm(V[a]-V[b])-e)<1e-6 for a,b in co(t,2))]; assert len(F)==20
    h=unit(np.array([V[list(t)].sum(0) for t in F])); P=np.array([(V[a]*2+V[b])/3 for t in F for a in t for b in t if a!=b]); dp=max(float(P[0]@v) for v in V); dh=max(float(P[0]@v) for v in h); return np.concatenate([V,h]),np.array([dp]*12+[dh]*20)
def random_(n=100,seed=5):
    rg=np.random.default_rng(seed); c=unit(rg.normal(size=(n,3))); q=unit(rg.normal(size=(60000,3)))
    for _ in range(7): w=np.argmax(q@c.T,1); c=unit(np.array([q[w==i].sum(0) for i in range(n)]))
    return c,np.ones(n)
def pairs(c,d):
    """who touches whom: two countries touch where both are nearest at the same time"""
    from scipy.spatial import ConvexHull
    if len(c)==32: q=c@c.T; e=[(i,j) for i in range(32) for j in range(i) if q[i,j]>(.74 if i>11 and j>11 else .79 if (i>11)!=(j>11) else 2)]
    else: e={tuple(sorted((int(a[i]),int(a[j])))) for a in ConvexHull(c).simplices for i,j in((0,1),(1,2),(0,2))}
    return sorted(tuple(sorted(x)) for x in e)
def waves(n,E,k):
    nb=[set() for _ in range(n)]; [(nb[a].add(b),nb[b].add(a)) for a,b in E]; al=set(range(n)); o=[]
    while al:
        q=[i for i in al if len(nb[i]&al)<k]
        if not q: break
        al-=set(q); o.append(sorted(q))
    return o,al,nb
def bake(name,c,d,rgb,W=8192,line=.0042,col=(246,248,255)):
    """equirectangular: id 1…n, colors with borders; 4 sizes"""
    H=W//2; lo=(np.arange(W)+.5)/W*2*np.pi-np.pi; n=len(c); I=np.zeros((H,W),np.uint8); C=np.zeros((H,W,3),np.uint8); rgb=np.asarray(rgb,np.float32)
    for y in range(H):
        la=np.pi/2-(y+.5)/H*np.pi; v=np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.full(W,np.sin(la))],1); s=v@c.T/d; o=np.argpartition(-s,1,1)[:,:2]; a=np.take_along_axis(s,o,1); sw=a[:,1]>a[:,0]; i=np.where(sw,o[:,1],o[:,0]); j=np.where(sw,o[:,0],o[:,1]); nv=c[i]/d[i,None]-c[j]/d[j,None]; e=(v*nv).sum(1)/np.linalg.norm(nv,axis=1); I[y]=i+1; m=np.clip((line-np.abs(e))/.0012+.5,0,1)[:,None]; f=1-.10*np.clip(1-np.abs(e)/.05,0,1)[:,None]; C[y]=(rgb[i]*f*(1-m)+np.array(col,np.float32)*m+.5).astype(np.uint8)
    for k in range(4): np.save(f"{W10}{name}_rgb{k}.npy",C); np.save(f"{W10}{name}_id{k}.npy",I); C=((C[::2,::2].astype(np.uint16)+C[1::2,::2]+C[::2,1::2]+C[1::2,1::2]+2)//4).astype(np.uint8); I=I[::2,::2].copy()
PAL=[(255,90,95),(255,200,61),(57,217,138),(77,148,255),(255,138,60),(165,123,255),(85,214,245),(255,122,184),(150,220,80),(240,240,250)]
def paints(n,E,seed=2):
    """colors so that neighbors differ"""
    nb=[[] for _ in range(n)]; [(nb[a].append(b),nb[b].append(a)) for a,b in E]; rg=np.random.default_rng(seed); o=[-1]*n; use=[0]*len(PAL)
    for i in rg.permutation(n): free=[q for q in range(len(PAL)-1) if all(o[j]!=q for j in nb[i])]; o[i]=min(free,key=lambda q:(use[q],rg.random())); use[o[i]]+=1
    return [PAL[q] for q in o]
def many(n=2600,W=4096):
    """a planet with very many tiny countries, only to look at"""
    from scipy.spatial import cKDTree; H=W//2; i=np.arange(n)+.5; z=1-2*i/n; w=np.pi*(1+5**.5)*i; rg=np.random.default_rng(3); c=unit(np.stack([np.sqrt(1-z*z)*np.cos(w),np.sqrt(1-z*z)*np.sin(w),z],1)+rg.normal(0,.35/n**.5,(n,3))); T=cKDTree(c); lo=(np.arange(W)+.5)/W*2*np.pi-np.pi; C=np.zeros((H,W,3),np.uint8); I=np.ones((H,W),np.uint8); col=np.array(PAL,np.float32)[rg.integers(0,len(PAL)-1,n)]
    for y in range(H): la=np.pi/2-(y+.5)/H*np.pi; v=np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.full(W,np.sin(la))],1); d,j=T.query(v,2); e=(d[:,1]**2-d[:,0]**2)/(2*np.linalg.norm(c[j[:,1]]-c[j[:,0]],axis=1)); m=np.clip((.0026-e)/.0012+.5,0,1)[:,None]; C[y]=(col[j[:,0]]*(1-m)+np.array((246,248,255))*m+.5).astype(np.uint8)
    for k in range(4): np.save(f"{W10}many_rgb{k}.npy",C); np.save(f"{W10}many_id{k}.npy",I); C=((C[::2,::2].astype(np.uint16)+C[1::2,::2]+C[::2,1::2]+C[1::2,1::2]+2)//4).astype(np.uint8); I=I[::2,::2].copy()
if __name__=="__main__" and sys.argv[1:]==["many"]: many()
elif __name__=="__main__":
    c,d=soccer(); E=pairs(c,d); deg=np.bincount(np.array(E).ravel()); print("soccer ball:",len(E),"borders; neighbors",sorted(set(zip([5]*12+[6]*20,deg.tolist())))); print("five:",waves(32,E,5)[0],"six:",[len(w) for w in waves(32,E,6)[0]],"left",len(waves(32,E,6)[1]),"average",2*len(E)/32)
    bake("socc",c,d,[(28,30,40)]*12+[(244,246,250)]*20,line=.006,col=(120,126,140)); bake("land",c,d,paints(32,E),line=.0075)
    for seed in range(5,40):
        r,e=random_(100,seed); P=pairs(r,e); w,al,nb=waves(100,P,6)
        if not al and 7<=len(w)<=11: break
    print("100 countries: seed",seed,len(P),"borders, average",2*len(P)/100,"waves of six:",[len(x) for x in w],"degrees",np.bincount([len(x) for x in nb])); np.savez(H10+"/hundred.npz",c=r,E=np.array(P)); bake("hund",r,e,paints(100,P,4),line=.0055)
    for k in range(4): os.path.exists(f"{W10}hund_id{k}.npy") or print("missing",k)
