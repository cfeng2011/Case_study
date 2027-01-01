"""Soft balls: runs soft.cpp and keeps the results; also the ball mesh and the points on it where a face sits."""
import os,subprocess,hashlib,math,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); WK=os.environ.get("WORK","/tmp")+"/soft"; os.makedirs(WK,exist_ok=True)
def sphere(n=4):
    p=(1+5**.5)/2; V=[(-1,p,0),(1,p,0),(-1,-p,0),(1,-p,0),(0,-1,p),(0,1,p),(0,-1,-p),(0,1,-p),(p,0,-1),(p,0,1),(-p,0,-1),(-p,0,1)]; V=[np.array(v)/math.sqrt(1+p*p) for v in V]; F=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    for _ in range(n):
        M={}; G=[]
        def mid(a,b):
            k=(min(a,b),max(a,b))
            if k not in M: v=V[a]+V[b]; M[k]=len(V); V.append(v/np.linalg.norm(v))
            return M[k]
        for a,b,c in F: x,y,z=mid(a,b),mid(b,c),mid(c,a); G+=[(a,x,z),(b,y,x),(c,z,y),(x,y,z)]
        F=G
    return np.array(V),np.array(F)
VS,FS=sphere(4)
def simulate(**k):
    """frames x points x 3 for the settings k (see soft.cpp)"""
    src=open(HERE+"/soft.cpp").read(); h=hashlib.md5((src+repr(sorted(k.items()))).encode()).hexdigest()[:14]; out=f"{WK}/{h}.npy"
    if not os.path.exists(out):
        ex=f"{WK}/soft_{hashlib.md5(src.encode()).hexdigest()[:10]}"
        if not os.path.exists(ex): subprocess.run(["g++","-O3","-march=native","-ffast-math","-o",ex+f".{os.getpid()}",HERE+"/soft.cpp"],check=True); os.replace(ex+f".{os.getpid()}",ex)
        m=f"{WK}/{h}.{os.getpid()}.in"; open(m,"wb").write(np.array([len(VS),len(FS)],np.int32).tobytes()+VS.astype(np.float32).tobytes()+FS.astype(np.int32).tobytes()); b=f"{WK}/{h}.{os.getpid()}.out"; subprocess.run([ex,m,b]+[f"{a}={v}" for a,v in k.items()],check=True); d=open(b,"rb").read(); nf,nv=np.frombuffer(d[:8],np.int32); A=np.frombuffer(d[8:],np.float32).reshape(nf,nv,3); np.save(f"{WK}/{h}.{os.getpid()}.npy",A); os.replace(f"{WK}/{h}.{os.getpid()}.npy",out); os.remove(m); os.remove(b)
    return np.load(out)
if __name__=="__main__":
    import sys,time
    for k in [float(a) for a in sys.argv[1:]] or (400,150,60,30,15):
        t=time.time(); A=simulate(k=k,T=4.0); z=A[:,:,2]; c=z.mean(1); print(f"k={k:6.0f} {time.time()-t:.1f} s | middle height at 0.5 s steps",[round(float(c[i]),2) for i in range(0,len(c),15)],"| lowest",[round(float(z[i].min()),2) for i in range(0,len(c),15)],"| ok",bool(np.isfinite(A).all()))
