"""The ride: the car's speed, a ball on a string, a helium balloon on a string. Everything in the car feels gravity plus the push of the car; the balloon is lighter than the air around it, so for it both act the other way round."""
import math,numpy as np
G=7.6; A0=4.2; LP,LB=.90,1.45      # gravity, acceleration (units/s²), lengths of both strings
GB=.55*G      # a balloon with helium and rubber weighs about half of the air it replaces, and it has to push air out of its way
class Ride:
    """starts at film time go; slow: speed of time; brake: film time at which the brakes come on (time runs at full speed again)"""
    def __init__(s,go,total,slow=1.,brake=None):
        h=1/600; n=int((total+1)/h); s.h=h; t=np.arange(n)*h; s.t=t; sm=lambda a,d: (lambda u:u*u*(3-2*u))(np.clip((t-a)/d,0,1)); sp=np.full(n,slow) if brake is None else slow+(1-slow)*sm(brake-.20,.30)
        tau=np.concatenate([[0],np.cumsum(sp)[:-1]])*h; T=lambda q: float(np.interp(q,t,tau)); g0=T(go); a=A0*np.clip((tau-g0)/(.18 if slow==1 else .05),0,1); s.stop=None
        if brake is not None: x0=T(brake); k=int(np.searchsorted(tau,x0)); v0=np.sum((a*sp)[:k])*h; AB=.92*A0; u=tau-x0; D=v0/AB+.10; a=np.where(u>=0,-AB*np.clip(u/.10,0,1)*np.clip((D-u)/.10,0,1),a); s.stop=float(np.interp(x0+D,tau,t))
        v=np.maximum(0,np.cumsum(a*sp)*h)
        if brake is not None: v[int(np.searchsorted(tau,x0+D)):]=0
        s.a,s.v,s.x,s.tau=a,v,np.cumsum(v*sp)*h,tau; s.ball=s.swing(a,sp,G,LP,-1,.30); s.bal=s.swing(a,sp,GB,LB,1,.42); s.man=s.follow(a/A0,sp,8.,.5); s.sp=sp
    def swing(s,a,sp,g,L,sign,z):
        """angle of a string in the car (forward is positive): hanging ball sign -1, balloon sign +1"""
        th=om=0.; o=np.zeros(len(a)); c=2*z*math.sqrt(g/L)
        for i in range(len(a)): d=s.h*sp[i]; om+=(-(g/L)*math.sin(th)+sign*(g/G)*a[i]/L*math.cos(th)-c*om)*d; th+=om*d; o[i]=th
        return o
    def follow(s,a,sp,w,z):
        q=p=0.; o=np.zeros(len(a))
        for i in range(len(a)): d=s.h*sp[i]; p+=(w*w*(a[i]-q)-2*z*w*p)*d; q+=p*d; o[i]=q
        return o
    def __call__(s,t): i=min(len(s.t)-1,max(0,int(t/s.h))); return {k:float(getattr(s,k)[i]) for k in("a","v","x","ball","bal","man","tau","sp")}
class Film:
    """the whole Short: the ride, rewind, the same ride in slow motion, brakes"""
    def __init__(s,go,when,brake,total): s.go,s.w=go,when; s.r1=Ride(go,when+1); s.r2=Ride(when+.18,total,.20,brake); s.stop=s.r2.stop
    def __call__(s,t):
        if t<s.w-.45: return s.r1(t)
        if t<s.w+.05: u=(t-s.w+.45)/.5; u=u*u*(3-2*u); return s.r1(s.go+(s.w-.45-s.go)*(1-u))
        return s.r2(t)
if __name__=="__main__":
    import json,sys; B=json.load(open(sys.argv[1])); r=Film(B["go"],B["when"],B["brake"],B["total"])
    for t in np.arange(B["go"]-.4,B["total"],.6): q=r(t); print("%.2f s: a %.1f v %.1f x %.1f | ball %4.0f, balloon %4.0f, passenger %.2f"%(t,q["a"],q["v"],q["x"],math.degrees(q["ball"]),math.degrees(q["bal"]),q["man"]))
    print("stops at",round(r.stop,2),"| steady angle",round(math.degrees(math.atan(A0/G)),1))
