"""When which domino is hit (n) and how far the picture is zoomed out (v), both counted in dominoes; used by the 3D scene and by the lettering and sounds."""
import numpy as np
def curve(K):
    """smooth, never turning back between two equal directions: times and values"""
    x=np.array([a for a,_ in K],float); y=np.array([b for _,b in K],float); h=np.diff(x); assert (h>0).all(),K; d=np.diff(y)/h; m=np.zeros(len(x)); m[0],m[-1]=d[0],d[-1]
    for i in range(1,len(x)-1): m[i]=0 if d[i-1]*d[i]<=0 else (h[i-1]+h[i])*3/((2*h[i]+h[i-1])/d[i-1]+(h[i]+2*h[i-1])/d[i])
    def f(t):
        if t<=x[0]: return float(y[0])
        if t>=x[-1]: return float(y[-1])
        i=int(np.searchsorted(x,t)-1); u=(t-x[i])/h[i]; return float((2*u**3-3*u*u+1)*y[i]+(u**3-2*u*u+u)*h[i]*m[i]+(3*u*u-2*u**3)*y[i+1]+(u**3-u*u)*h[i]*m[i+1])
    return f
class Row:
    def __init__(s,b):
        g=b.__getitem__; s.CH=1.36; s.CA=g("a_")-.05; s.HIT=g("a_")+.50; s.FL=(g("tiny")+.42,g("oa")-.10); s.POP=g("just")-.75; F0,F1=s.FL; a_,nsx,door,ntw,hous,ntf,lbty,ntn,empi,just,mor,spac,total=[g(k) for k in("a_","nsx","door","ntw","hous","ntf","lbty","ntn","empi","just","mor","spac","total")]
        s.V1=curve([(0,26.25),(s.CH,27.35)]); s.V2=curve([(s.CH,1.05),(g("howm")-.1,2.2),(F0-.35,1.25),(F0,1.36),(F0+.45,5.5),(F1-.35,24.6),(F1,27.0),(s.CA,27.4)])
        s.V3=curve([(s.CA,1.0),(a_+.48,1.25),(a_+.95,3.4),(nsx+.10,13.2),(nsx+.62,15.1),(ntw-.05,15.55),(ntw+.52,18.95),(ntf-.05,19.5),(ntf+.85,23.35),(ntn-.10,23.8),(ntn+.70,27.05),(just-.05,27.55),(mor+.1,31.0),(spac+.20,41.2),(total+.1,41.55)])
        s.N1=curve([(-.30,25.2),(.25,27.0),(.62,28.0),(.98,29.0),(s.CH+.3,29.6)])
        s.N3=curve([(s.HIT,1.0),(a_+.95,3.6),(nsx+.05,13.6),(nsx+.75,15.2),(door+.10,16.02),(ntw+.02,17.0),(ntw+.55,19.2),(hous+.12,20.02),(ntf-.05,20.9),(ntf+.85,24.0),(lbty+.02,25.02),(ntn-.12,26.0),(ntn+.70,28.1),(empi+.55,29.02),(just+.02,30.0),(mor+.12,32.2),(spac+.12,43.0)])
    def v(s,t): return s.V1(t) if t<s.CH else s.V2(t) if t<s.CA else s.V3(t)
    def n(s,t): return s.N1(t) if t<s.CH else 0. if t<s.HIT or t<s.CA else s.N3(t)
    def hits(s,t0,t1,dt=.005):
        """[(time, domino)] of all hits between two times"""
        o=[]; a=s.n(t0); t=t0
        while t<t1:
            t+=dt; b=s.n(t); o+=[(t,k) for k in range(int(a)+1,int(b)+1)] if b>a else []; a=b
        return o
