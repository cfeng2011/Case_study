"""Two tracks with the same start and finish; one has a dip. A marble that rolls without losses speeds up by (5/7) g sin(slope). Time and place by small steps."""
import math,numpy as np
RAMP,DROP=1.5,.38; D0,DW,DB,DEEP=1.8,2.05,2.3,1.35; XF=D0+2*DW+DB+.45; XE=XF+1.55; ZT=1.55; X0=-.85      # ramp; dip: begins, each slope, bottom, depth; finish line; end; height of the level part; where the board starts
def smooth(u): u=np.clip(u,0,1); return (1-np.cos(np.pi*u))/2
def height(x,dip):
    x=np.asarray(x,float); u=x/RAMP; z=ZT+DROP*(1-smooth((u+.45)/1.45))/(1-smooth(.45/1.45)); return z-(DEEP*(smooth((x-D0)/DW)-smooth((x-D0-DW-DB)/DW)) if dip else 0)
class Track:
    def __init__(s,dip): s.x=np.linspace(X0-.6,XE+.6,6000); s.z=height(s.x,dip); d=np.hypot(np.diff(s.x),np.diff(s.z)); q=np.concatenate([[0],np.cumsum(d)]); s.q=q-np.interp(0,s.x,q); s.a=-np.arctan(np.gradient(s.z,s.x)); s.sf=float(np.interp(XF,s.x,s.q)); s.se=float(np.interp(XE,s.x,s.q)); s.s0=float(np.interp(X0,s.x,s.q))
    def at(s,q): return tuple(float(np.interp(q,s.q,v)) for v in(s.x,s.z,s.a))      # place, height, slope after the way q
class Roll:
    """the whole run for the pull g: way and speed against time"""
    def __init__(s,T,g,r):
        h=1/400; q=v=0.; s.h=h; Q=[0.];V=[0.]; s.tf=s.te=None; s.r=r; s.e=T.se-r
        while q<s.e and len(Q)<40000:
            v+=g*math.sin(T.at(q)[2])*h; q+=v*h; Q.append(q);V.append(v)
            if s.tf is None and q>=T.sf: s.tf=(len(Q)-1)*h
        s.te=(len(Q)-1)*h; s.Q,s.V=np.array(Q),np.array(V)
    def __call__(s,t):
        if t<=0: return 0.,0.
        if t>=s.te: w=t-s.te; return s.e-.35*math.exp(-3.6*w)*abs(math.sin(6.5*w)),0.
        i=t/s.h; k=int(i); k2=min(k+1,len(s.Q)-1); return float(s.Q[k]+(s.Q[k2]-s.Q[k])*(i-k)),float(s.V[k])
class Replay:
    """film time to run time for the second showing: quickly to the dip (at the film time tk), slowly through it until the first finish (ta), then on"""
    def __init__(s,g2,tk,ta,T1): n=7200; t=g2+np.arange(n)/600; sm=lambda a,d: (lambda u:u*u*(3-2*u))(np.clip((t-a)/d,0,1)); a=.31*T1/(tk-g2); b=.69*T1/(ta-tk); sp=a+(b-a)*sm(tk-.2,.4)+(.8-b)*sm(ta+.1,.4); s.t=t; s.tau=np.concatenate([[0],np.cumsum(sp)[:-1]])/600; s.b=b
    def __call__(s,t): return float(np.interp(t,s.t,s.tau)) if t>s.t[0] else 0.
    def when(s,tau): return float(np.interp(tau,s.tau,s.t))
def pull(T,t,r): return (Roll(T,1.,r).tf/t)**2      # the pull that brings a marble to the finish in the time t
if __name__=="__main__":
    A,B=Track(False),Track(True); g=1.; a,b=Roll(A,g,.36),Roll(B,g,.36); print(f"way to the finish: level {A.sf:.2f}, dip {B.sf:.2f} ({(B.sf/A.sf-1)*100:.0f}% longer); time {a.tf:.2f} and {b.tf:.2f} ({(1-b.tf/a.tf)*100:.0f}% less); speed at the finish {a(a.tf)[1]:.3f} {b(b.tf)[1]:.3f}"); print("when the dip marble finishes, the level one is at",round(A.at(a(b.tf)[0])[0],2),"of",round(XF,2))
    for i in range(0,len(b.Q),40):      # does it stay on the track?
        x,z,s=B.at(b.Q[i]); k=(B.at(b.Q[i]+.01)[2]-B.at(b.Q[i]-.01)[2])/.02; push=1.4*math.cos(s)-b.V[i]**2*k
        if push<.25: print("light at",round(x,2),round(push,2))
