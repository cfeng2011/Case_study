"""A dry spaghetti that breaks: an elastic rod in the plane (bending + stretching), held at both ends, bent to an arc.
Every place has its own strength; where the bending gets stronger than that, the rod breaks. Scaled units: length L, EI = mass per length = 1.
Writes the shape (30 or more pictures per unit of time), how strongly it is bent everywhere, and when it broke."""
import numpy as np, sys, os
L=5.4; N=108; h=L/N; TURN=3.2; K0=TURN/L                     # the arc turns by 3.2 rad when the first crack comes
def arc(turn,n=N):
    """middle line of a circular arc, both ends on z=0, middle at x=0"""
    k=turn/L; s=(np.arange(n+1)/n-.5)*L; R=1/k; return np.stack([R*np.sin(s*k),R*np.cos(s*k)-R*np.cos(turn/2)],1)
def bend(X):
    a=X[1:-1]-X[:-2]; b=X[2:]-X[1:-1]; return np.arctan2(a[:,1]*b[:,0]-a[:,0]*b[:,1],(a*b).sum(1))/h      # > 0: bent like the arc
def run(first=52,weak=((79,1.30),),T=9.,dt=.0004,every=50,g=.0027,EA=1600.,eta=.0004):
    X=arc(TURN); V=np.zeros_like(X); cut=np.zeros(N+1,bool); cut[first]=True; hold=np.zeros(N+1,bool); hold[[0,1,N-1,N]]=True; lim=np.full(N+1,1.75*K0); ev=[(0.,first)]
    for i,f in weak: lim[i]=f*K0
    # at a crack the node is doubled: links[i] joins node i and i+1; the right half gets its own copy of the node
    P=[]; U=[]; C=[]; parts=[(0,first),(first,N)]; Y=[X[a:b+1].copy() for a,b in parts]; W=[np.zeros_like(y) for y in Y]; kmax=[]
    for n in range(int(T/dt)+1):
        if n%every==0 or (n*dt<.17 and n%2==0):      # the first moments in very small steps, for the slow motion
            P.append([y.copy() for y in Y]); U.append(n*dt); C.append([tuple(p) for p in parts])
        new=None
        for q,(a,b) in enumerate(parts):
            y,w=Y[q],W[q]; F=np.zeros_like(y); e=np.diff(y,axis=0); l=np.linalg.norm(e,axis=1); u=e/l[:,None]; f=(EA*(l/h-1))[:,None]*u; F[:-1]+=f; F[1:]-=f
            if len(y)>2:
                ea,eb=e[:-1],e[1:]; th=np.arctan2(ea[:,0]*eb[:,1]-ea[:,1]*eb[:,0],(ea*eb).sum(1)); pa=np.stack([-ea[:,1],ea[:,0]],1)/(l[:-1]**2)[:,None]; pb=np.stack([-eb[:,1],eb[:,0]],1)/(l[1:]**2)[:,None]
                va,vb=w[1:-1]-w[:-2],w[2:]-w[1:-1]; dth=(pb*vb).sum(1)-(pa*va).sum(1); M=((th+eta*dth)/h)[:,None]
                F[:-2]-=M*pa; F[1:-1]+=M*(pa+pb); F[2:]-=M*pb; kk=-th/h; j=np.argmax(kk/lim[a+1:b]); kmax.append((n*dt,q,a+1+j,kk[j]/K0))
                if kk[j]>lim[a+1+j] and new is None and 2<j<len(kk)-3: new=(q,a+1+j)
            F[:,1]-=g*h; m=np.full(len(y),h); m[0]=m[-1]=h/2; w+=dt*F/m[:,None]; w[hold[a:b+1]]=0; y+=dt*w
        if new: q,i=new; a,b=parts[q]; j=i-a; parts[q:q+1]=[(a,i),(i,b)]; y,w=Y[q],W[q]; Y[q:q+1]=[y[:j+1].copy(),y[j:].copy()]; W[q:q+1]=[w[:j+1].copy(),w[j:].copy()]; ev.append((n*dt,i)); lim[max(0,i-9):i+10]=99.
    return U,P,C,ev,kmax
if __name__=="__main__":
    U,P,C,ev,km=run(); print("cracks",[(round(t,3),i,round((i/N-.5)*L,2)) for t,i in ev]); km=np.array(km)
    for t0 in(.01,.05,.1,.2,.4,.6,.8,1.2): m=km[(np.abs(km[:,0]-t0)<.0005)&(km[:,1]==1)]; print(t0,[(int(a),round(b,3)) for a,b in m[:1,2:]])
    Z=np.full((len(P),4,N+1,2),np.nan)      # picture, piece, node
    for n,(p,c) in enumerate(zip(P,C)):
        for q,(y,(a,b)) in enumerate(zip(p,c)): Z[n,q,a:b+1]=y
    np.savez(os.environ["WORK"]+"/s219/sim.npz",U=np.array(U),X=Z,ev=np.array([(float(t),int(i)) for t,i in ev])); print(len(U),"pictures")
