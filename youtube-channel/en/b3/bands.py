"""A chain of rubber bands (a Brunnian chain): every band is folded in half, and the fold goes through the two ends of the band before it. No two bands are linked; take one away, and all come off.
path(): middle line of one band, x along the chain, y across, z up; the fold is at x = -ZB, the two ends at x = PITCH-.1"""
import numpy as np
PITCH,R,HB,ZB,YB,WB=.66,.105,.12,.36,.14,.38      # from band to band, thickness, height of the ends, height and half width of the fold, half width of the ends
def path(m=72):
    xt=PITCH-.12; up=[(-ZB,YB,0),(-.72*ZB,YB,.70*ZB),(-.02,YB+.01,ZB),(.22,.31,.21),(.40,.345,HB+.01),(xt-.02,.20,HB),(xt+.02,0,HB)]; P=up+[(x,-y,z) for x,y,z in up[-2::-1]]; lo=[(x,y,-z) for x,y,z in up]; P+=[(x,-y,z) for x,y,z in lo[1:]]+[(x,y,z) for x,y,z in lo[-2:0:-1]]; P=np.array(P); n=len(P); o=[]
    for i in range(n):
        a,b,c,d=P[i-1],P[i],P[(i+1)%n],P[(i+2)%n]
        for u in np.linspace(0,1,8,endpoint=False): o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    o=np.array(o); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[o,o[:1]],axis=0),axis=1))]; o=np.r_[o,o[:1]]; q=np.linspace(0,L[-1],m,endpoint=False); return np.stack([np.interp(q,L,o[:,k]) for k in range(3)],1)
def sm(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def _track():
    """the way a strand takes, seen from the side: (arc length from the fold, x, z); positive = upper layer, negative = lower layer, and on beyond the lower end"""
    xt=PITCH-.12; U=np.array([(-ZB,0.),(-.93*ZB,.38*ZB),(-.72*ZB,.70*ZB),(-.38*ZB,.95*ZB),(-.02,ZB),(.10,.86*ZB),(.22,.21),(.40,HB+.01),(xt+.02,HB)]); L=np.r_[0,np.cumsum(np.hypot(*np.diff(U,axis=0).T))]; far=np.array([[L[-1]+3.,xt+3.02,HB]]); R_=np.c_[L,U]; D=np.r_[R_,far]; return np.r_[D[:0:-1]*[-1,1,-1],R_],L[-1]
TRK,SUP=_track()
def slip(P,u):
    """the band lets go of the one before it, u from 0 to 1: pulled at its lower end, the band runs along its own way like a rope: the upper end comes back, goes down through the two ends of its neighbor and follows below"""
    up=P[:,2]>=0; q=np.array([np.argmin(np.hypot(TRK[:,1]-x,TRK[:,2]-z)) for x,y,z in P]); d=np.linspace(TRK[0,0],TRK[-1,0],900); X=np.interp(d,TRK[:,0],TRK[:,1]); Z=np.interp(d,TRK[:,0],TRK[:,2]); k=(np.hypot(X[None]-P[:,0,None],Z[None]-P[:,2,None])+9*((d[None]>0)!=up[:,None])*(np.abs(P[:,2,None])>.03)).argmin(1); s0=d[k]; D=u*(SUP+.42); s=s0-D; x=np.interp(s,TRK[:,0],TRK[:,1]); z=np.interp(s,TRK[:,0],TRK[:,2])
    lim=.11+.75*np.maximum(0,np.abs(s+.0)-.20); y=np.sign(P[:,1])*np.minimum(np.abs(P[:,1]),np.maximum(lim,.11)) if u>0 else P[:,1]; a=sm(np.array(u/.12)); w=.5*a; return np.stack([P[:,0]*(1-a)+x*a,P[:,1]*(1-a)+y*a,P[:,2]*(1-a)+z*a],1)
