"""The three ropes: A looks like B, but the crossing in the middle is swapped; B is a real knot; C is a wild coil that is no knot. python3 s217/sim.py -> $WORK/s217/rope_A.npy …"""
import sys,os,time,numpy as np; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from ropesim import *
r,l=.115,.062; SET=.9
def pretzel(sx=.60,sy=.43,y0=-.72,far=5.2):
    """the open trefoil t^3-3t, t^4-4t^2, turned upside down, its ends laid flat to the left and to the right"""
    t=np.linspace(-1.99,1.99,41); x=(t**3-3*t)*sx; y=-(t**4-4*t**2)*sy+y0; L=[(-far,y0-.05),(-far*.75,y0-.06),(-far*.5,y0-.08),(-2.0,y0-.10)]; return L+list(zip(x,y))+[(-a,b) for a,b in L[::-1]]
def coil(k=5,a=.13,bx=1.1,by=.85,wob=.1,y0=-.72,far=5.2,cy=.05):
    """loops like a telephone cord, one over the other"""
    t=np.linspace(-np.pi*(k-.30),np.pi*(k-.30),16*k); x=a*t-bx*np.sin(t); y=cy-by*np.cos(t)*(1+wob*np.sin(1.7*t)); L=[(-far,y0),(-far*.78,y0-.02),(-far*.58,y0-.04)]; return L+list(zip(x,y))+[(-p,q) for p,q in L[::-1]]
ROPES=dict(A=(pretzel,lambda n:[False]*n,3.0,2.3),B=(pretzel,lambda n:[False,True,False],2.4,2.3),C=(coil,lambda n:[True]*n,3.5,7.0))      # drawing, which passage is on top, seconds, speed
def run(n,log=None):
    f,S,T,v=ROPES[n]; P=f(); k=len(crossings(even(spline(P),l))); X,C=lay(P,S(k),r,l); R=pull(X,r,SET+T,lambda t:min(1.,t/.35)*(v if v<4 or t<2.1 else 1.6),settle=SET,sub=20 if v>4 else 10,it=6,log=log,tie=n=="B"); return R[int(SET*30):],k
if __name__=="__main__":
    out=os.environ["WORK"]+"/s217"; os.makedirs(out,exist_ok=True); Z={}
    for n in(sys.argv[1:] or "ABC"): z=time.time(); Z[n],k=run(n,12); print(n,k,"crossings",Z[n].shape,round(time.time()-z,1),"s",flush=True); np.save(f"{out}/rope_{n}.npy",Z[n].astype(np.float32))
