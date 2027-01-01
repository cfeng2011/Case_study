"""The sprinkler seen from above: middle line of the two arms, the hub, and beads that swim with the computed flow (flow.cpp). Numbers must be the same as in flow.cpp."""
import numpy as np,math
RI,RO,HI,HO,XB,RB,YE=.16,.235,.56,.635,1.25,.50,.85
def arm(n=40,x0=.45,end=YE):
    """points along the right arm, from the hub to the nozzle; the left one is the same, turned half around"""
    P=[(x,0.) for x in np.linspace(x0,XB,8)[:-1]]+[(XB+RB*math.sin(a),-RB+RB*math.cos(a)) for a in np.linspace(0,math.pi/2,n)]+[(XB+RB,y) for y in np.linspace(-RB,-end,6)[1:]]; return np.array(P)
class Flow:
    def __init__(s,f,S=80.,mean=True):
        d=np.fromfile(f,np.int32,2); s.nx,s.ny=int(d[0]),int(d[1]); q=np.fromfile(f,np.float32,offset=8).reshape(2,s.ny,s.nx,2); s.u=np.array(q[1 if mean else 0]); s.sol=np.isnan(s.u[...,0]); s.u[s.sol]=0; s.S=S
    def at(s,p):
        """speed (1 = mean speed in the arms) at points p (k,2)"""
        x=p[:,0]*s.S+s.nx/2-.5; y=p[:,1]*s.S+s.ny/2-.5; i=np.clip(np.floor(x).astype(int),0,s.nx-2); j=np.clip(np.floor(y).astype(int),0,s.ny-2); a=np.clip(x-i,0,1)[:,None]; b=np.clip(y-j,0,1)[:,None]; u=s.u; return (u[j,i]*(1-a)+u[j,i+1]*a)*(1-b)+(u[j+1,i]*(1-a)+u[j+1,i+1]*a)*b
