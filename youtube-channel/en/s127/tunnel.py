"""Fall through a hole from pole to pole, without air, through the real Earth: density by depth from the reference model PREM (Dziewonski and Anderson 1981), in t per m3"""
import math,json,os
G=6.6743e-11; R=6371e3
LAY=((1221.5,(13.0885,0,-8.8381,0)),(3480.,(12.5815,-1.2638,-3.6426,-5.5281)),(5701.,(7.9565,-6.4761,5.5283,-3.0807)),(5771.,(5.3197,-1.4836,0,0)),(5971.,(11.2494,-8.0298,0,0)),(6151.,(7.1089,-3.8045,0,0)),(6346.6,(2.6910,.6924,0,0)),(6356.,(2.9,0,0,0)),(6368.,(2.6,0,0,0)),(6371.,(1.02,0,0,0)))
def rho(r):
    x=r/R
    for top,c in LAY:
        if r<=top*1e3+1e-6: return 1e3*(c[0]+c[1]*x+c[2]*x*x+c[3]*x**3)
    return 0.
N=6371; M=[0.]
for i in range(N): a=(i+.5)*1e3; M.append(M[-1]+4*math.pi*a*a*rho(a)*1e3)
def g(r,real=True):
    """pull in m/s2 at the distance r (m) from the center"""
    r=abs(r)
    if r<1: return 0.
    if not real: return 9.82*min(r/R,(R/r)**2)
    k=min(r/1e3,N-1e-9); j=int(k); m=M[j]+(M[j+1]-M[j])*(k-j)**1. if r<R else M[-1]; return G*m/(r*r)
def fall(real=True,dt=.5,h=0.):
    """times, places (+1 = where you jump in, -1 = the other side) and speeds until you stand still on the other side"""
    z=R+h; v=0.; t=0.; T=[0.];Z=[z/R];V=[0.]
    while True:
        a=lambda z: -math.copysign(g(z,real),z)
        k1v=a(z); k1z=v; k2v=a(z+dt/2*k1z); k2z=v+dt/2*k1v; k3v=a(z+dt/2*k2z); k3z=v+dt/2*k2v; k4v=a(z+dt*k3z); k4z=v+dt*k3v; z+=dt/6*(k1z+2*k2z+2*k3z+k4z); v+=dt/6*(k1v+2*k2v+2*k3v+k4v); t+=dt; T.append(t);Z.append(z/R);V.append(-v)
        if v>=0: return T,Z,V
if __name__=="__main__":
    print(f"mass {M[-1]:.4e} kg (known 5.97e24), g at the ground {g(R-1):.2f}, strongest {max(g(r*1e4) for r in range(1,637)):.2f} at {max(range(1,637),key=lambda r:g(r*1e4))*10} km from the center")
    for real in(False,True): T,Z,V=fall(real); print("real Earth" if real else "even Earth",f": other side after {T[-1]/60:.1f} min, {max(V):.0f} m/s = {max(V)*3.6:,.0f} km/h = {max(V)/.44704:,.0f} mph at the center, ends at {Z[-1]:.4f}")
