"""A hole as big as a dime in a folded sheet of paper, a quarter inside. Both ends of the fold are lifted; the paper bends but does not stretch, the coin falls as soon as it can."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
import numpy as np, sheet
K=2.2/24.26; RQ,RD,TH=24.26/2*K,17.91/2*K,1.75*K      # units per mm; radius of quarter and dime, thickness of the quarter
CELL=.08; NX,NY=62,58; W,H=NX*CELL,NY*CELL; GAP=TH/2+.03; LH=np.pi*GAP      # half the distance of the two layers, length of the bend
rc=RD/CELL
def gone(i,j): return np.hypot(i+.5-NX/2,j+.5-NY/2)<rc
def snap(x,y):
    """grid points at the edge of the hole move onto the circle"""
    n=sum(gone(x-a,y-b) for a in(0,1) for b in(0,1)); dx,dy=x-NX/2,y-NY/2; r=np.hypot(dx,dy)
    return (NX/2+dx*rc/r,NY/2+dy*rc/r) if 0<n<4 else (x,y)
V,F,UV,at=sheet.grid(NX,NY,CELL,lambda x,y,v:False,gone,snap); V=V-np.array([W/2,H/2])
def fold(phi):
    """the sheet with its lower half folded up in front (towards -y) by the angle phi; fold line at z=0"""
    s=V[:,1]; y=np.full(len(s),GAP); z=s-LH/2; m=s<LH/2
    if phi<1e-4: return np.stack([V[:,0],y,s-LH/2],1)
    a=np.clip((LH/2-s)/LH,0,1)*phi; r=LH/phi; yy=GAP-r*(1-np.cos(a)); zz=-r*np.sin(a); rest=np.maximum(0,-LH/2-s); yy-=np.sin(phi)*rest; zz-=np.cos(phi)*rest; return np.stack([V[:,0],np.where(m,yy,y),np.where(m,zz,z)],1)
def main():
    X=fold(np.pi); X[:,1]+=np.random.default_rng(2).normal(0,.002,len(X)); rest=np.stack([V[:,0],0*V[:,0],V[:,1]],1); ends=np.where((abs(V[:,0])>W/2-float(os.environ.get("CX",.45)))&(abs(V[:,1])<float(os.environ.get("CV_",.25))))[0]; nf=int(os.environ.get("NF",110)); PU=float(os.environ.get("PU",0)); AN=np.radians(float(os.environ.get("AN",52))); ZP=float(os.environ.get("ZP",RD)); ZD=float(os.environ.get("ZD",.6)); T=[]
    for k in range(nf):      # both ends swing up around the top of the hole
        u=np.clip((k-4)/70,0,1); u=u*u*(3-2*u); a=AN*u; sg=np.sign(V[ends,0]); x=X[ends,0]; z=X[ends,2]-ZP; T.append(np.stack([x*np.cos(a)-sg*z*np.sin(a)+sg*PU*u,X[ends,1],ZP-ZD*u+z*np.cos(a)+sg*x*np.sin(a)],1))
    z0=np.sqrt(RQ**2-RD**2)-GAP*0; side=np.where(V[:,1]>0,1.,-1.)
    P,zc=sheet.solve(X,F,ends,np.array(T),"s105",steps=int(os.environ.get("ST",400)),damp=2.,bend=float(os.environ.get("BE",1.5e-7)),g=(0,0,-6.),rest=rest,folded=abs(V[:,1])<LH/2+.12,coin=(RQ,TH/2,3000.,0,0,z0,-9.,8),side=side)
    i0=int(np.argmin(np.hypot(V[:,0]+RD,V[:,1]))); i1=int(np.argmin(np.hypot(V[:,0]-RD,V[:,1]))); d=np.linalg.norm(P[:,i0]-P[:,i1],axis=1)/K/25.4
    print("slot in inches every 10 pictures",np.round(d[::10],2),"\ncoin height",np.round(zc[::10],2),"\nhole",round(2*RD/K/25.4,3),"quarter",round(2*RQ/K/25.4,3),"half the edge",round(np.pi*RD/K/25.4,3)); np.savez_compressed(sheet.WD+"/s105/sim.npz",P=P,F=F,UV=UV,z=zc,d=d,e=ends,i=np.array([i0,i1]))
if __name__=="__main__": main()
