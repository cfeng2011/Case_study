"""A rope that cannot pass through itself (position based dynamics, numpy/scipy only): laid on a table as a drawn curve with its crossings (over/under), then pulled at both ends.
   lay(points, signs, r) -> start; pull(X, r, seconds, speed) -> one row of points per picture (30 a second)."""
import math,numpy as np
from scipy.linalg import solve_banded
from scipy.interpolate import CubicSpline
def spline(P,n=900):
    P=np.array(P,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)**.5)]; c=CubicSpline(d,P); return c(np.linspace(0,d[-1],n))
def even(X,l):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))]; n=int(round(d[-1]/l))+1; q=np.linspace(0,d[-1],n); return np.stack([np.interp(q,d,X[:,k]) for k in range(X.shape[1])],1)
def crossings(X):
    """(i,j,point) of every self-crossing in the plane, sorted by the first passage"""
    A,B=X[:-1,:2],X[1:,:2]; n=len(A); o=[]
    for i in range(n-2):
        p,r=A[i],B[i]-A[i]; q=A[i+2:]; s=B[i+2:]-q; den=r[0]*s[:,1]-r[1]*s[:,0]; den=np.where(np.abs(den)<1e-12,1e-12,den); w=q-p; t=(w[:,0]*s[:,1]-w[:,1]*s[:,0])/den; u=(w[:,0]*r[1]-w[:,1]*r[0])/den
        for k in np.nonzero((t>=0)&(t<1)&(u>=0)&(u<1))[0]: o.append((i+t[k],i+2+k+u[k],p+t[k]*r))
    return o
def lay(P,signs,r,l,bump=3.2):
    """P: points of the drawn curve; signs: for every crossing (in the order of their first passage) True if the first passage lies on top"""
    X=even(spline(P),l); C=crossings(X); assert len(C)==len(signs),(len(C),[tuple(np.round(c[2],2)) for c in C]); z=np.zeros(len(X)); k=np.arange(len(X)); w=bump*r/l
    for (i,j,_),top in zip(C,signs):
        a,b=(i,j) if top else (j,i); z=np.maximum(z,2.15*r*np.exp(-((k-a)/w)**4))      # only the upper one is lifted
    return even(np.c_[X,z+r],l),C
def relax(P,w,l,r,I,J,stiff,floor,it):
    n=len(P)
    for _ in range(it):
        # not through itself
        d=P[J]-P[I]; q=np.einsum("ij,ij->i",d,d); k=np.nonzero(q<4*r*r)[0]
        if len(k):
            a,b=I[k],J[k]; L=np.sqrt(q[k])+1e-9; s=(w[a]+w[b]); c=np.where(s>0,(2*r-L)/np.maximum(s,1e-9),0)[:,None]*d[k]/L[:,None]; D=np.zeros_like(P); m=np.zeros(n); np.add.at(D,a,-c*w[a][:,None]); np.add.at(D,b,c*w[b][:,None]); np.add.at(m,a,1); np.add.at(m,b,1); P+=D/np.maximum(1,m*.5)[:,None]
        # no sharp bends: stiff = the smallest radius of a bend
        for h in(2,4,8):
            ch=2*stiff*np.sin(h*l/2/stiff) if h*l/2/stiff<math.pi/2 else 2*stiff; d=P[h:]-P[:-h]; L=np.linalg.norm(d,axis=1)+1e-9; c=np.maximum(0,ch-L); u=(.30*c/L)[:,None]*d; D=np.zeros_like(P); D[h:]+=u*w[h:,None]; D[:-h]-=u*w[:-h,None]; P+=D
        if floor: P[:,2]=np.maximum(P[:,2],r)
        # the length stays: the whole chain at once
        for _ in range(2):
            d=np.diff(P,axis=0); L=np.linalg.norm(d,axis=1); e=d/L[:,None]; C=L-l; W=w[:-1]+w[1:]+1e-7; off=-w[1:-1]*np.einsum("ij,ij->i",e[:-1],e[1:]); M=np.zeros((3,n-1)); M[1]=W; M[0,1:]=off; M[2,:-1]=off; la=solve_banded((1,1),M,C); P[:-1]+=w[:-1,None]*la[:,None]*e; P[1:]-=w[1:,None]*la[:,None]*e
    return P
def pull(X,r,seconds,speed,stiff=.20,sub=10,it=6,g=6.,damp=.90,stop=1.02,settle=0.,log=None,tie=True):
    """both ends move outward (speed a function of the time, units per second); stops when the rope is tight (tie: a knot may stop it, too)"""; low_=9.
    n=len(X); l=np.linalg.norm(np.diff(X,axis=0),axis=1).mean(); I,J=np.triu_indices(n,int(np.ceil(3.3*r/l))); w=np.ones(n); w[[0,-1]]=0; P=X.copy(); V=np.zeros_like(P); out=[P.copy()]; dt=1/30/sub; tight=False
    for f in range(int(seconds*30)):
        for s in range(sub):
            t=(f+s/sub)/30-settle; v=0. if tight or t<0 else speed(t) if callable(speed) else speed; Q=P+V*dt*damp**(1/sub); Q[:,2]-=g*dt*dt; Q[0]=P[0]; Q[-1]=P[-1]; Q[0,0]-=v*dt; Q[-1,0]+=v*dt; Q=relax(Q,w,l,r,I,J,stiff,True,it); V=(Q-P)/dt; low=Q[:,2]<1.3*r; V[low,:2]*=.985; m=np.linalg.norm(V,axis=1); V*=np.minimum(1,9./np.maximum(m,1e-9))[:,None]; P=Q
        q=np.linalg.norm(np.diff(P,axis=0),axis=1).sum()/(l*(n-1)); d=P[J]-P[I]; near=np.sqrt(np.einsum("ij,ij->i",d,d).min())/(2*r); low_=min(low_,near)
        if not tight and f/30>settle+.3 and (q>stop or tie and near<.97): tight=True; P=out[-2].copy(); V*=0      # the knot is tight (it would have to pass through itself): two pictures back, and no more pulling
        out.append(P.copy())
        if log and f%log==0: print(f"{f/30:.1f}s ends {P[0,0]:.2f} {P[-1,0]:.2f} length x{q:.3f} nearest {near:.2f} z max {P[:,2].max():.2f}","tight" if tight else "",flush=True)
    print("nearest of all",round(low_,2),"(below .5 it would have passed through itself)"); return np.array(out)
