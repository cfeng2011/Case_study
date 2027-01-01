"""Rolling down a ramp without slipping: the speed only depends on where the weight sits. k = 2/5 for a ball, 1/2 for a disk, 1 for a thin ring; speeding up = g sin(slope) / (1+k)."""
import math,numpy as np
K=dict(ball=.4,disk=.5,ring=1.); AL=math.radians(15); S0,SF,SR,SE=-.9,6.9,7.6,10.4      # slope; where the board starts, finish line, end of the slope, cushion (way along the board, 0 is the start line)
_s=np.linspace(S0-1.2,SE+1,2400); _u=np.clip((_s-SR+.8)/1.6,0,1); _a=AL*(1-_u*_u*(3-2*_u)); _x=np.concatenate([[0],np.cumsum((np.cos(_a[1:])+np.cos(_a[:-1]))/2*np.diff(_s))]); _z=-np.concatenate([[0],np.cumsum((np.sin(_a[1:])+np.sin(_a[:-1]))/2*np.diff(_s))]); _x-=np.interp(3.6,_s,_x); _z-=_z[-1]-.16
def path(s): return float(np.interp(s,_s,_x)),float(np.interp(s,_s,_z)),float(np.interp(s,_s,_a))      # x, height, slope
class Run:
    """one racer: starts at t0, k says where the weight is, a0 = g sin(slope)"""
    def __init__(s,k,r,t0,a0): s.a=a0/(1+K[k]); s.r=r; s.t0=t0; s.tf=t0+math.sqrt(2*SF/s.a); s.ts=t0+math.sqrt(2*SR/s.a); s.v=s.a*(s.ts-t0); s.e=SE-r; s.tc=s.ts+(s.e-SR)/s.v
    def __call__(s,t):
        u=t-s.t0
        if u<=0: return 0.
        if t<s.ts: return s.a*u*u/2
        if t<s.tc: return SR+s.v*(t-s.ts)
        w=t-s.tc; return s.e-.42*math.exp(-3.6*w)*abs(math.sin(6.5*w))
def start_gravity(t,k): return 2*SF*(1+K[k])/t**2      # the slope's pull for which k needs the time t to the finish
if __name__=="__main__":
    a0=start_gravity(4.,"ring"); R={k:Run(k,.6,0,a0) for k in K}; print({k:round(r.tf,2) for k,r in R.items()}); t=R["ball"].tf; print("when the ball finishes:",{k:round(r(t)/SF*100) for k,r in R.items()},"% of the way")
