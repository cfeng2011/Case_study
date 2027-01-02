"""An orange peeled in one strip along a spiral, and what it looks like rolled out flat (Bartholdi and Henriques, arXiv 1202.3033).
Darboux frame along the middle of the strip: T' = kg V - kn N, N' = kn T, V' = -kg T. On the orange kn = 1/R everywhere; flat means kn = 0. kg stays, so the strip is only bent, never stretched."""
import numpy as np,math
def spiral(n=5.5,ds=.02,p0=.30,R=1.):
    """middle line by length s (0 at the equator): geodesic curvature, angle from the top, angle around, inner and outer half width (in radians)"""
    D=math.pi/n; ph=np.linspace(p0*2*math.pi,(n-p0)*2*math.pi,200001); th=ph*D/(2*math.pi); b=D/(2*math.pi); g=np.sqrt(b*b+np.sin(th)**2); s=np.concatenate([[0],np.cumsum((g[1:]+g[:-1])/2*np.diff(ph))])*R
    # unit speed curve on the sphere: kg = (curve, first, second derivative)
    X=lambda t,p:np.stack([np.sin(t)*np.cos(p),np.sin(t)*np.sin(p),np.cos(t)],-1); x=X(th,ph); d1=np.gradient(x,ph,axis=0); d2=np.gradient(d1,ph,axis=0); kg=np.einsum("ij,ij->i",x,np.cross(d1,d2))/np.linalg.norm(d1,axis=1)**3/R
    kg[:3]=kg[3]; kg[-3:]=kg[-4]; s-=s[-1]/2; N=int(s[-1]*2/ds); u=np.linspace(s[0],s[-1],N+1); I=lambda a:np.interp(u,s,a); c=I(np.sin(th)/g); th_=I(th); return dict(s=u,kg=I(kg),th=th_,ph=I(ph),lo=np.minimum(th_,D/2)*c,hi=np.minimum(math.pi-th_,D/2)*c,n=n,R=R,D=D)
def frames(q,kn,T0=(0,1,0),N0=(0,0,-1)):
    """positions and frames along the strip for the normal curvature kn(s), fixed in the middle"""
    u,kg=q["s"],q["kg"]; M=len(u); m=M//2; h=u[1]-u[0]; P=np.zeros((M,3)); F=np.zeros((M,3,3)); T,N=np.array(T0,float),np.array(N0,float); F[m]=np.stack([T,np.cross(N,T),N])
    for sg in(1,-1):
        for i in range(m,M-1) if sg>0 else range(m,0,-1):
            k=i+sg; a=(kg[i]+kg[k])/2; b=(kn[i]+kn[k])/2; w=np.array([0,0,0.]); T,V,N_=F[i]; w=(a*N_+b*V)*h*sg; t_=np.linalg.norm(w)      # rotation vector of the frame
            if t_>1e-12: e=w/t_; c,s_=math.cos(t_),math.sin(t_); R_=lambda x:x*c+np.cross(e,x)*s_+e*(e@x)*(1-c); F[k]=np.stack([R_(T),R_(V),R_(N_)])
            else: F[k]=F[i]
            P[k]=P[i]+(F[i][0]+F[k][0])/2*h*sg
    return P,F
if __name__=="__main__":
    for n in(4.5,5.5,6.5,7.5):
        q=spiral(n,.02); P,F=frames(q,np.zeros(len(q["s"]))); P2,F2=frames(q,np.ones(len(q["s"]))); c=P2+(-F2[:,2]); 
        A=P[:,:2]; b=min((np.ptp(A@np.array([math.cos(a),math.sin(a)])),a) for a in np.linspace(0,math.pi,180)); a=b[1]; print("n",n,"length",round(q["s"][-1]*2,2),"narrowest",round(b[0],2),"at",round(math.degrees(a)),"other",round(np.ptp(A@np.array([-math.sin(a),math.cos(a)])),2),"width",round(2*q["hi"].max(),2),"closes on the ball:",np.abs(np.linalg.norm(c-c.mean(0),axis=1)-1).max().round(4))
