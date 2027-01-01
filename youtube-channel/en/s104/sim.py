"""A postcard with cuts in, out, in, out and once along the middle, pulled open by twelve threads."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
import numpy as np, sheet
N,K=12,5; CELL=.06; w=K; NX,NY=N*K,8*K      # strips, cells per strip; 3.6 x 2.4
def cut(x,y,vert):
    if vert:
        if x%w or not 0<x<NX: return False
        k=x//w; m=abs(y-NY/2)      # distance from the middle line
        return m<NY/2-w if k%2 else m>w
    return y==NY/2 and w<x<NX-w
V,F,UV,at=sheet.grid(NX,NY,CELL,cut)
R=float(os.environ.get("RR",2.78)); CZ=0.
def main():
    X=np.zeros((len(V),3)); X[:,0]=V[:,0]-NX*CELL/2; X[:,2]=V[:,1]-NY*CELL/2; rest=X.copy(); X[:,1]=np.random.default_rng(3).normal(0,.004,len(X)); h=[];tg=[]
    for s in(1,-1):
        for k in range(1,N,2):
            j=NY-1 if s>0 else 0; b=1 if s>0 else 0
            a=np.radians(165-30*(k-1)/2)*s
            for i,a_,dx in((k*w-1,1,0.),): h.append(at(i,j,a_,b)); tg.append((R*np.cos(a),0.,R*np.sin(a)))
    nf=95; u=np.clip(np.arange(nf)/62,0,1); u=u*u*(3-2*u); T=np.array([X[h]*(1-q)+np.array(tg)*q for q in u]); P=sheet.solve(X,F,h,T,"s104",steps=int(os.environ.get("ST",400)),damp=3.,bend=float(os.environ.get("BE",3e-7)),push=1.2,rest=rest)
    r=np.hypot(P[-1][:,0],P[-1][:,2]); print("loop of",len(V),"points; free hole radius",round(float(r.min()),2),"depth",np.round([P[-1][:,1].min(),P[-1][:,1].max()],2)); np.savez_compressed(sheet.WD+"/s104/sim.npz",P=P,F=F,UV=UV,h=np.array(h))
if __name__=="__main__": main()
