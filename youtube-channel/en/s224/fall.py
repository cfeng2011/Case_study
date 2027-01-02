"""Falling through a straight tunnel in the real Earth (density: PREM, Dziewonski and Anderson 1981), without air. tunnel(arc) → (minutes, place in km, speed in km/s) from one end to the other; arc: degrees between the two ends"""
import numpy as np
RE_KM=6371.; L_=[(0,1221.5,(13.0885,0,-8.8381,0)),(1221.5,3480,(12.5815,-1.2638,-3.6426,-5.5281)),(3480,5701,(7.9565,-6.4761,5.5283,-3.0807)),(5701,5771,(5.3197,-1.4836,0,0)),(5771,5971,(11.2494,-8.0298,0,0)),(5971,6151,(7.1089,-3.8045,0,0)),(6151,6346.6,(2.6910,.6924,0,0)),(6346.6,6356,(2.9,0,0,0)),(6356,6368,(2.6,0,0,0)),(6368,6371,(1.02,0,0,0))]
r_=np.linspace(0,RE_KM,60001); rho=np.zeros_like(r_)
for a,b,c in L_: m_=(r_>=a)&(r_<=b); x_=r_[m_]/RE_KM; rho[m_]=sum(k*x_**i for i,k in enumerate(c))
M_=np.cumsum(4*np.pi*(r_*1e3)**2*rho*1e3)*(r_[1]-r_[0])*1e3; g_=np.zeros_like(r_); g_[1:]=6.6743e-11*M_[1:]/(r_[1:]*1e3)**2
def tunnel(arc,dt=.25):
    h=np.radians(arc/2); p=RE_KM*np.cos(h); s=s0=RE_KM*np.sin(h)*1e3; v=0.; t=0.; T=[0.];S=[s/1e3];V=[0.]
    def acc(s): d=np.hypot(p,s/1e3); return -float(np.interp(d,r_,g_))*(s/1e3)/max(d,1e-9)
    a=acc(s)
    while True:
        v+=a*dt/2; s+=v*dt; a=acc(s); v+=a*dt/2; t+=dt; T.append(t/60); S.append(s/1e3); V.append(v/1e3)
        if v>=0 and t>60: break
    return np.array(T),np.array(S),np.array(V)
if __name__=="__main__":
    for a in(180,90,70,50,42): T,S,V=tunnel(a); print(a,f"{int(T[-1])}:{round(T[-1]%1*60):02d}",f"{abs(V).max()*3600/1.609344:,.0f} mph")
