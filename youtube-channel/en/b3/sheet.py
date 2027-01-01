"""Paper with slits: a grid of cells that fall apart along cut lines, and the solver in sheet.cpp"""
import os,subprocess,numpy as np
D=os.path.dirname(os.path.abspath(__file__)); WD=os.environ["WORK"]
def grid(nx,ny,cell,cut,hole=None,snap=None):
    """nx*ny square cells. cut(x,y,vertical): is the grid edge with the middle (x,y) (in cells) cut? hole(i,j): cell missing? snap(x,y): moves a grid point (in cells), for round holes
    returns V (n,2) in units, F triangles, UV per corner, I[j][i] index of a grid point copy by cell corner"""
    par={}
    def find(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    ok=lambda i,j: 0<=i<nx and 0<=j<ny and not(hole and hole(i,j)); cells=[(i,j) for j in range(ny) for i in range(nx) if ok(i,j)]
    for i,j in cells:
        for a in(0,1):
            for b in(0,1): par[(i,j,a,b)]=(i,j,a,b)
    def join(p,q): par[find(p)]=find(q)
    for i,j in cells:
        if ok(i+1,j) and not cut(i+1,j+.5,True): join((i,j,1,0),(i+1,j,0,0)); join((i,j,1,1),(i+1,j,0,1))
        if ok(i,j+1) and not cut(i+.5,j+1,False): join((i,j,0,1),(i,j+1,0,0)); join((i,j,1,1),(i,j+1,1,0))
    ix={}; V=[]; F=[]; UV=[]
    def vid(i,j,a,b):
        r=find((i,j,a,b))
        if r not in ix: ix[r]=len(V); V.append(tuple(cell*z for z in(snap(i+a,j+b) if snap else (i+a,j+b))))
        return ix[r]
    for i,j in cells:
        p=[vid(i,j,a,b) for a,b in((0,0),(1,0),(1,1),(0,1))]; u=[((i+a)/nx,(j+b)/ny) for a,b in((0,0),(1,0),(1,1),(0,1))]
        for t in(((0,1,2),(0,2,3)) if (i+j)%2 else ((0,1,3),(1,2,3))): F.append([p[k] for k in t]); UV+=[u[k] for k in t]
    return np.array(V,float),np.array(F,int),np.array(UV),lambda i,j,a,b: ix[find((i,j,a,b))]
def solve(X0,F,handles,T,name,dt=1/30,steps=60,damp=2.,bend=1e-4,attach=0.,g=(0,0,0),ground=None,push=0.,center=(0,0,0),rest=None,w=None,folded=None,coin=None,side=None):
    """X0 (n,3) start; rest (n,2 or 3) flat shape; T (pictures, handles, 3). Returns (pictures, n, 3)
    folded: mask of points whose bends keep the angle of X0 (a crease); coin=(R,half thickness,mass,x,y,z,gravity,first picture), side: then also returns its height in every picture"""
    R=np.asarray(rest if rest is not None else X0,float); ed={}
    for a,b,c in F:
        for p,q,o in((a,b,c),(b,c,a),(c,a,b)): ed.setdefault((min(p,q),max(p,q)),[]).append(o)
    E=np.array(sorted(ed),np.int32); rng=np.random.default_rng(1); E=E[rng.permutation(len(E))]; B=np.array([v for v in ed.values() if len(v)==2],np.int32); X_=np.asarray(X0,float); lb=np.linalg.norm(R[B[:,0]]-R[B[:,1]],axis=1); cr=np.zeros(len(B),bool) if folded is None else folded[B[:,0]]|folded[B[:,1]]; lb[cr]=np.linalg.norm(X_[B[cr,0]]-X_[B[cr,1]],axis=1); L=lambda I: np.linalg.norm(R[I[:,0]]-R[I[:,1]],axis=1).astype(np.float32); d=WD+"/"+name; os.makedirs(d,exist_ok=True); exe=WD+"/sheet"
    if not os.path.exists(exe) or os.path.getmtime(exe)<os.path.getmtime(D+"/sheet.cpp"): subprocess.check_call(["g++","-O3","-march=native","-ffast-math","-o",exe,D+"/sheet.cpp"])
    T=np.asarray(T,np.float32); n=len(X0)
    with open(d+"/sheet.in","wb") as f:
        np.array([n,len(E),len(B),len(handles),len(T),steps,int(coin is not None)],np.int32).tofile(f); np.array([dt,damp,bend,attach,*g,-1e9 if ground is None else ground,push,*center],np.float32).tofile(f); np.asarray(X0,np.float32).tofile(f); np.asarray(w if w is not None else np.ones(n),np.float32).tofile(f); E.tofile(f); L(E).tofile(f); B.tofile(f); lb.astype(np.float32).tofile(f); np.asarray(handles,np.int32).tofile(f); T.tofile(f)
        if coin is not None: np.asarray(coin,np.float32).tofile(f); np.asarray(side,np.float32).tofile(f)
    print(subprocess.run([exe,d+"/sheet.in",d+"/sheet.out"],capture_output=True,text=True,check=True).stdout.strip()); P=np.fromfile(d+"/sheet.out",np.float32).reshape(len(T),n,3); return P if coin is None else (P,np.fromfile(d+"/sheet.out.coin",np.float32))
