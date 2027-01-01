"""Five balls with their own bounce: after every landing a ball comes back to E times the height before."""
import math
H0,FALL=3.2,.42; G=2*H0/FALL**2; EE=(0.,.5,.9,1.,1.1); FF=8      # the last one is followed in real time until landing number FF+1, then the film runs faster
def landings(e,t0,n=90):
    """[(time of landing, height of the next flight), ...]"""
    L=[(t0+FALL,H0*e)]
    while len(L)<n and L[-1][1]>.03: t,h=L[-1]; L.append((t+2*math.sqrt(2*h/G),h*e))
    return L
def at(e,t,t0):
    """(height of the lowest point, speed, seconds since the last landing, seconds until the next, flights so far)"""
    if t<=t0: return H0,0.,9.,9.,0
    L=landings(e,t0)
    if t<L[0][0]: u=t-t0; return H0-G*u*u/2,-G*u,9.,L[0][0]-t,0
    for i,(a,h) in enumerate(L):
        if h<=.03: return 0.,0.,t-a,9.,i+1
        d=2*math.sqrt(2*h/G)
        if t<a+d: v=math.sqrt(2*G*h); u=t-a; return v*u-G*u*u/2,v-G*u,u,a+d-t,i+1
    raise ValueError
def height(n): return 2*1.1**n      # metres, first drop from two metres
MOON=384400-6371-1737      # km from surface to surface, on average
if __name__=="__main__":
    print("first bounce that reaches the Moon:",next(n for n in range(999) if height(n)/1000>=MOON),[f"{n}: {height(n)/1000:,.1f} km" for n in(73,89,100,114,128,199,200)]); print([[round(a,2) for a,h in landings(e,.55,10)] for e in EE])
