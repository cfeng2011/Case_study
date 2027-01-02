"""The figure eight knot the way sailors tie it, with the two ends joined: control points, smoothed. `python3 fig8.py` checks that it really is that knot (determinant 5) and how thick the rope may be."""
import numpy as np,math
H=.55
C_=[(0,-2.15,0),(0,-.82,H),(0,.62,-H),(.92,1.42,0),(.02,2.32,H),(-1.0,1.55,0),(-.52,1.02,-H),(.06,.55,H),(.98,-.20,0),(0,-.86,-H),(-.98,-.20,0),(-.50,.98,H),(-.06,1.62,0),(0,2.36,-H),(.30,3.02,0),(1.15,3.05,0),(1.95,2.05,0),(2.15,.35,0),(1.90,-1.45,0),(1.05,-2.55,0),(.25,-2.72,0)]
def curve(N=420,lay=True):
    P=np.array(C_,float); n=len(P); M=60; u=np.arange(M)/M; Q=[]
    for i in range(n):
        a,b,c,d=P[i-1],P[i],P[(i+1)%n],P[(i+2)%n]; Q.append(.5*((2*b)+np.outer(u,c-a)+np.outer(u*u,2*a-5*b+4*c-d)+np.outer(u**3,-a+3*b-3*c+d)))
    Q=np.concatenate(Q)
    def ev(Q,N): R=np.concatenate([Q,Q[:1]]); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(R,axis=0),axis=1))]); t=np.arange(N)/N*s[-1]; return np.stack([np.interp(t,s,R[:,j]) for j in range(3)],1)
    Q=ev(Q,840); k=np.exp(-.5*(np.arange(-40,41)/11.)**2); k/=k.sum(); Q=np.stack([np.convolve(np.concatenate([Q[-40:,j],Q[:,j],Q[:40,j]]),k,"valid") for j in range(3)],1); Q=ev(Q,N)
    if lay: Q=np.stack([Q[:,1],-Q[:,0],Q[:,2]],1)
    Q-=(Q.max(0)+Q.min(0))/2; return Q/np.abs(Q[:,0]).max()
def sep(P):
    N=len(P); d=np.linalg.norm(np.roll(P,-1,0)-P,axis=1); L=d.sum(); a=np.concatenate([[0],np.cumsum(d)[:-1]]); D=np.linalg.norm(P[:,None]-P[None],axis=-1); S=np.abs(a[:,None]-a[None]); S=np.minimum(S,L-S); return D[S>2.2*D].min()
def det(P,ang=.013):
    """the determinant of the knot from its crossings (colouring matrix)"""
    c,s=math.cos(ang),math.sin(ang); X=np.stack([c*P[:,0]-s*P[:,1],s*P[:,0]+c*P[:,1],P[:,2]],1); N=len(X); Cx=[]
    for i in range(N):
        a,b=X[i],X[(i+1)%N]
        for j in range(i+2,N):
            if (j+1)%N==i: continue
            p,q=X[j],X[(j+1)%N]; r_,s_=b[:2]-a[:2],q[:2]-p[:2]; den=r_[0]*s_[1]-r_[1]*s_[0]
            if abs(den)<1e-12: continue
            w=p[:2]-a[:2]; u=(w[0]*s_[1]-w[1]*s_[0])/den; v=(w[0]*r_[1]-w[1]*r_[0])/den
            if 0<=u<1 and 0<=v<1: Cx.append((i+u,j+v) if a[2]+u*(b[2]-a[2])>p[2]+v*(q[2]-p[2]) else (j+v,i+u))      # (place above, place below)
    un=sorted(u for _,u in Cx); n=len(Cx); arc=lambda x: sum(1 for u in un if u<=x)%n; M=np.zeros((n,n))
    for k,(o,u) in enumerate(Cx): M[k,arc(o)]+=2; M[k,arc(u-1e-9)]-=1; M[k,arc(u+1e-9)]-=1
    return n,round(abs(np.linalg.det(M[:-1,:-1])))
if __name__=="__main__":
    P=curve(); print("box",np.round(P.max(0)-P.min(0),2),"closest",round(float(sep(P)),3),"crossings, determinant",det(P)); t=np.arange(420)/420*math.tau
    print("closed braid",det(np.stack([(2+np.cos(2*t))*np.cos(3*t),(2+np.cos(2*t))*np.sin(3*t),np.sin(4*t)],1)),"trefoil",det(np.stack([(2+np.cos(1.5*2*t))*np.cos(2*t),(2+np.cos(1.5*2*t))*np.sin(2*t),np.sin(1.5*2*t)],1)))
