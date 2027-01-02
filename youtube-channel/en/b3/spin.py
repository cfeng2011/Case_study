"""A body that spins freely: no force, no air (Euler's equations, solved step by step)."""
import numpy as np,math
def hat(a): return np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0.]])
def rot(v):
    """turn by the vector v (length = angle)"""
    a=np.linalg.norm(v)
    if a<1e-12: return np.eye(3)
    K=hat(np.asarray(v)/a); return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
def turnto(a,b):
    """the shortest turn that takes the direction a to the direction b"""
    a,b=(np.asarray(q,float)/np.linalg.norm(q) for q in(a,b)); c=np.cross(a,b); n=np.linalg.norm(c); return np.eye(3) if n<1e-9 and a@b>0 else rot(np.array([math.pi,0,0])) if n<1e-9 else rot(c/n*math.atan2(n,a@b))
class Spin:
    """I: the three moments of inertia; w: the spin at time 0 in body axes; axis: where the angular momentum points in the room. Time is counted in turns of the main spin; it also runs backward."""
    def __init__(s,I,w,axis=(0,0,1),t0=0.,t1=6.,n=720,start=0.):
        I=np.asarray(I,float); w=np.asarray(w,float); w=w/np.linalg.norm(w); s.n=n; h=math.tau/n; f=lambda q: np.cross(I*q,q)/I; R0=turnto(I*w,axis); s.I=I
        def go(sg,N):
            q=w.copy(); R=R0.copy(); o=[R.copy()]; W=[q.copy()]
            for _ in range(N):
                k1=f(q); k2=f(q+sg*h/2*k1); k3=f(q+sg*h/2*k2); k4=f(q+sg*h*k3); m=q+sg*h/2*(k1+k2)/2; q=q+sg*h/6*(k1+2*k2+2*k3+k4); R=R@rot(sg*h*m); R=turnto(R@(I*q),axis)@R; o.append(R.copy()); W.append(q.copy())
            return o,W
        a,b=go(1,int(round(t1*n))),go(-1,int(round(-t0*n))) if t0<0 else ([],[]); s.R=np.array(b[0][:0:-1]+a[0]); s.w=np.array(b[1][:0:-1]+a[1]); s.o=max(0,len(b[0])-1); s.start=start; s.ax=np.asarray(axis,float)
    def __call__(s,t):
        x=min(len(s.R)-1.001,max(0.,t*s.n+s.o)); k=int(x); u=x-k; A=s.R[k]; B=s.R[k+1]; D=A.T@B; v=np.array([D[2,1]-D[1,2],D[0,2]-D[2,0],D[1,0]-D[0,1]])/2; return A@rot(v*u)
    def flips(s,k):
        """times at which the body axis k lies across the angular momentum"""
        c=s.R[:,:,k]@s.ax; i=np.nonzero(np.sign(c[1:])*np.sign(c[:-1])<0)[0]; return (i+.5-s.o)/s.n
# a T-handle: crossbar along x (length 3, radius .24), stem along y (length 1.35, radius .26), y=0 at the centre of mass
def tee(L=3.,r=.24,l=1.35,q=.26):
    a,b=r*r*L,q*q*l; d=r*.9+l/2; y=b*d/(a+b); da,db=y,d-y; return np.array([a*(r*r/2+da*da)+b*(l*l/12+q*q/4+db*db),a*(L*L/12+r*r/4)+b*q*q/2,a*(L*L/12+r*r/4+da*da)+b*(l*l/12+q*q/4+db*db)]),y
if __name__=="__main__":
    I,y=tee(); print("T-handle",I/I[1],"centre of mass",y)
    for e in(.02,.01,.006,.004,.003): S=Spin(I,(0,1,e),(0,0,-1),-3,6); F=S.flips(1); print(e,"flips at turns",np.round(F,2),"tilt at -.52: %.1f deg, at 0: %.1f deg"%tuple(math.degrees(math.acos(-S(x)[2,1])) for x in(-.52,0)),"L kept",np.round(np.ptp([S.R[j]@(I*S.w[j]) for j in range(0,len(S.R),50)],axis=0).max(),9),"energy",np.round(np.ptp([(I*S.w[j])@S.w[j] for j in range(0,len(S.R),50)])/I[1],9))
    h,b,d=3.2,1.55,.16; J=np.array([h*h+d*d,h*h+b*b,b*b+d*d])/12; print("phone",J/J[0])
    for e in(.3,.2,.15,.1,.07,.05,.03,.02):
        for sg in(1,-1): S=Spin(J,(1,0,sg*e),(1,0,0),0,2); print(e*sg,[(round(x,2),round(float(S(x)[2,2]),2),round(float(S(x)[0,0]),2)) for x in np.arange(.5,1.6,.02) if S(x)[2,2]>.97 and S(x)[0,0]<-.9][:4])
