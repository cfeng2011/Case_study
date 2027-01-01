"""pack.npz: all 195 balls pushed together by a weak pull to the middle (own small physics: round bodies, no overlap). They start with the size of the map and change to the size their people need; the sum of all land stays the same, so the heap stays as big as it was.
python3 pack.py        pack.npz
python3 pack.py two    two.npz: the seven biggest and the other 188, each lying on a plate"""
import json,sys,os,math,numpy as np
D=os.path.dirname(os.path.abspath(__file__)); L=json.load(open(D+"/lands.json")); n=len(L); S_=.172; RMIN=3.
r0=np.maximum(RMIN,np.array([q["d0"] for q in L])/2*S_); r1=np.maximum(RMIN,np.array([q["d"] for q in L])/2*S_); FPS=60; ASP=1.75
def sm(u): u=np.clip(u,0,1); return u*u*(3-2*u)
def solve(p,r,it=45):
    """move the balls apart until none overlaps; big ones move less"""
    m=r*r
    for _ in range(it):
        d=p[:,None]-p[None]; q=np.hypot(d[...,0],d[...,1]); np.fill_diagonal(q,1e9); o=(r[:,None]+r[None]+1.2)-q; h=o>0
        if not h.any(): break
        u=d/np.maximum(q,1e-6)[...,None]; w=m[None]/(m[:,None]+m[None]); p=p+((o*h*w*.5)[...,None]*u).sum(1)
    return p
def step(p,v,r,g=.9):
    a=-p*np.array([1/ASP,ASP])*.007*g; v=(v+a)*.88; q=solve(p+v,r); v=.55*v+.45*(q-p); return q,np.clip(v,-26,26)
def heap_(r,half,steps=1500,seed=1):
    """balls lying on a plate (y=0, half as wide as half), y upwards is negative"""
    m=len(r); g=np.random.default_rng(seed); o=np.argsort(-r); p=np.zeros((m,2)); h=0.
    for k,j in enumerate(o): p[j]=(g.uniform(-half*.6,half*.6),-r[j]-k*9.)
    v=np.zeros((m,2))
    for i in range(steps):
        v[:,1]+=.55; v*=.93; v[:,0]-=p[:,0]*.0011; q=p+np.clip(v,-9,9)
        for _ in range(7):
            q=solve(q,r,4); q[:,1]=np.minimum(q[:,1],-r); w=np.maximum(0,half-r); q[:,0]=np.clip(q[:,0],-w,w)
        v=.5*v+.5*(q-p); p=q
    return p
if "two" in sys.argv:      # seven against all the others, for the balance
    S2=.100; C=np.array([q["c"] for q in L]); R=np.maximum(2.5,np.array([q["d"] for q in L])/2*S2); A=R[-7:],R[:-7]; o={}
    for i,r in enumerate(A): o["P%d"%i]=heap_(r,318.).astype(np.float32); o["r%d"%i]=r.astype(np.float32); o["c%d"%i]=(C[-7:],C[:-7])[i]; print(i,"height",round(float(-(o["P%d"%i][:,1]-r).min())),"width",round(float((o["P%d"%i][:,0]-r).min())),round(float((o["P%d"%i][:,0]+r).max())))
    np.savez_compressed(D+"/two.npz",**o); raise SystemExit
rg=np.random.default_rng(7); o=np.argsort(-r0); p=np.zeros((n,2)); a=rg.uniform(0,2*math.pi,n); k=np.empty(n); k[o]=np.arange(n); z=np.sqrt(k/n)*560+40; p[:,0]=np.cos(a)*z*1.3; p[:,1]=np.sin(a)*z*.75; v=np.zeros((n,2))
for i in range(900): p,v=step(p,v,r0,1.6)
N0,N1,N2=30,int(2.0*FPS),int(2.0*FPS); P=[]; 
for i in range(N0): p,v=step(p,v,r0); P.append(p)
for i in range(N1): u=sm((i+1)/N1); p,v=step(p,v,r0*(1-u)+r1*u); P.append(p)
for i in range(N2): p,v=step(p,v,r1); P.append(p)
P=np.array(P,np.float32); c=P[:, :, :].mean((0,)); np.savez_compressed(D+"/pack.npz",P=P,r0=r0,r1=r1,N=np.array([N0,N1,N2])); R0=(P[0]-r0[:,None]).min(0),(P[0]+r0[:,None]).max(0); R1=(P[-1]-r1[:,None]).min(0),(P[-1]+r1[:,None]).max(0); print("before",R0,"after",R1)
d=P[-1][:,None]-P[-1][None]; q=np.hypot(d[...,0],d[...,1]); np.fill_diagonal(q,1e9); print("largest overlap",round(float((r1[:,None]+r1[None]-q).max()),2),"px")
