"""python3 smoke.py NAME [PICTURES PER SECOND]: draws a film very small, every second frame, in a minute or two; lists every moment that stops the program and every dark picture. Run it before a long render."""
import sys,os,time,traceback; NM=sys.argv[1]; HZ=int(sys.argv[2]) if len(sys.argv)>2 else 30; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"en",NM)); os.chdir(sys.path[0]); sys.argv=["film.py"]; from film import *
from multiprocessing import get_context
G_=Game(H_); W_,H2=384,216
def work(ab):
    a,b=ab; f=surf(W_,H2); c=f.getCanvas(); c.scale(W_/1920,W_/1920); bad=[]; last=""; dark=[]
    for n in range(a,b):
        t=n/HZ
        try: G_.frame(c,t)
        except Exception as e:
            m=traceback.format_exc().strip().split("\n"); k=f"{type(e).__name__}: {e} | {m[-3].strip()[:120]}"
            if k!=last: bad.append((round(t,2),k)); last=k
            f=surf(W_,H2); c=f.getCanvas(); c.scale(W_/1920,W_/1920); continue
        if np.array(f.makeImageSnapshot().toarray())[::6,::6,:3].mean()<12: dark.append(round(t,2))
    return bad,dark
if __name__=="__main__":
    z=time.time(); n=int(G_.total*HZ); K=32; J=[(n*i//K,n*(i+1)//K) for i in range(K)]
    with get_context("fork").Pool(4,maxtasksperchild=4) as p: R=p.map(work,J,chunksize=1)
    print(n,"pictures in",round(time.time()-z),"s; faults:",[x for b,_ in R for x in b] or "none","; dark:",[x for _,d in R for x in d][:20] or "none")
