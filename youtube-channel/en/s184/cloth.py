"""A T-shirt and a pair of pants as real surfaces: two inflated sheets sewn together at the seams, open at the openings. And the T-shirt spread out flat: a disk with three holes. Writes cloth.npz. python3 cloth.py LOOK.png"""
import numpy as np,sys,os
from scipy.spatial import Delaunay
from scipy.sparse import coo_matrix,csr_matrix
from scipy.sparse.linalg import spsolve,splu
D=os.path.dirname(os.path.abspath(__file__)); h=.075
def curve(P,n=60):
    """soft line through the points (Catmull-Rom)"""
    P=np.asarray(P,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(Q)-2):
        u=np.linspace(0,1,n,endpoint=False)[:,None]; a,b,c,d=Q[i-1],Q[i],Q[i+1],Q[i+2]; o.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u**2+(3*b-a-3*c+d)*u**3))
    return np.vstack(o+[P[-1:]])
def even(P,h):
    P=np.asarray(P,float); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; n=max(2,int(round(L[-1]/h))); u=np.linspace(0,L[-1],n+1); return np.stack([np.interp(u,L,P[:,k]) for k in range(2)],1)
def inside(P,poly):
    x,y=P[:,0],P[:,1]; r=np.zeros(len(P),bool); j=len(poly)-1
    for i in range(len(poly)):
        (a,b),(c,d)=poly[i],poly[j]; k=((b>y)!=(d>y)); s=np.zeros(len(P)); s[k]=(c-a)*(y[k]-b)/(d-b)+a; r^=k&(x<s); j=i
    return r
def garment(seg,thick):
    """seg: [(name or '', polyline)…] around the outline; '' = seam"""
    B=[];N=[]
    for name,P in seg: q=even(P,h); B.append(q[:-1]); N+=[(name,len(q)-1)]
    b=np.vstack(B); nb=len(b); st=np.r_[0,np.cumsum([n for _,n in N])]; x0,y0=b.min(0); x1,y1=b.max(0); G=[]; k=0; y=y0
    while y<y1: G+=[(x+(h/2 if k%2 else 0),y) for x in np.arange(x0,x1,h)]; y+=h*.866; k+=1
    G=np.array(G); G=G[inside(G,b)]; d=np.min(np.linalg.norm(G[:,None]-b[None],axis=-1),1); P=np.vstack([b,G[d>.62*h]]); T=Delaunay(P).simplices; c=P[T].mean(1); T=T[inside(c,b)]; a=np.cross(np.c_[P[T[:,1]]-P[T[:,0]],np.zeros(len(T))],np.c_[P[T[:,2]]-P[T[:,0]],np.zeros(len(T))])[:,2]; T=T[abs(a)>1e-7]; a=a[abs(a)>1e-7]; T[a<0]=T[a<0][:,::-1]; a=abs(a)/2; n=len(P)
    seam=np.zeros(n,bool); loop={}
    for (name,k),s0 in zip(N,st):
        ix=[(s0+i)%nb for i in range(k+1)]
        if name=="": seam[ix]=True
        else: loop[name]=ix
    e=[P[T[:,(i+2)%3]]-P[T[:,(i+1)%3]] for i in range(3)]; I=[];J=[];V=[]
    for i in range(3):
        for j in range(3): I.append(T[:,i]); J.append(T[:,j]); V.append((e[i]*e[j]).sum(1)/(4*a))
    K=csr_matrix((np.concatenate(V),(np.concatenate(I),np.concatenate(J))),(n,n)); f=np.zeros(n); [np.add.at(f,T[:,i],a/3) for i in range(3)]; fr=~seam; phi=np.zeros(n); phi[fr]=spsolve(K[fr][:,fr].tocsc(),f[fr]); z=thick*np.sqrt(np.maximum(phi,0))
    bk=np.arange(n); bk[fr]=n+np.arange(fr.sum()); X=np.vstack([np.c_[P[:,0],-z,P[:,1]],np.c_[P[fr,0],z[fr],P[fr,1]]]); TT=np.vstack([T,bk[T][:,::-1]]); uv=np.vstack([P,P[fr]]); side=np.r_[np.zeros(len(T),int),np.ones(len(T),int)]; L={k:list(v)+[bk[i] for i in v[1:-1][::-1]] for k,v in loop.items()}; return X,TT,uv,side,L
def area2(F,T): q=F[T]; u=q[:,1]-q[:,0]; v=q[:,2]-q[:,0]; return u[:,0]*v[:,1]-u[:,1]*v[:,0]
def triang(b,h):
    """triangles inside the closed outline b; its points come first"""
    x0,y0=b.min(0); x1,y1=b.max(0); G=[]; k=0; y=y0
    while y<y1: G+=[(x+(h/2 if k%2 else 0),y) for x in np.arange(x0,x1,h)]; y+=h*.866; k+=1
    G=np.array(G); G=G[inside(G,b)]; d=np.min(np.linalg.norm(G[:,None]-b[None],axis=-1),1); P=np.vstack([b,G[d>.62*h]]); T=Delaunay(P).simplices; T=T[inside(P[T].mean(1),b)]; ar=area2(P,T); T=T[abs(ar)>1e-7]; ar=ar[abs(ar)>1e-7]; T[ar<0]=T[ar<0][:,::-1]; return P,T
def disk(P,T,nb,ang):
    """the outline on a circle, every other point in the middle of its neighbours: never folds (Tutte)"""
    n=len(P); E=np.vstack([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]); E=np.unique(np.sort(E,1),axis=0); w=1/np.linalg.norm(P[E[:,0]]-P[E[:,1]],axis=1); K=coo_matrix((np.r_[w,w],(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),(n,n)).tocsr(); dg=np.asarray(K.sum(1)).ravel(); F=np.zeros((n,2)); F[:nb]=np.c_[np.cos(ang),np.sin(ang)]; A=(coo_matrix((dg[nb:],(np.arange(n-nb),)*2))-K[nb:][:,nb:]).tocsc(); lu=splu(A); rhs=K[nb:][:,:nb]@F[:nb]; F[nb:]=np.stack([lu.solve(rhs[:,k]) for k in(0,1)],1); return F
def carry(P,T,nb,Q0):
    """the map from the region of P to the region with the outline Q0 (point for point): both are spread over the same round disk"""
    R,U=triang(Q0,.06); la=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([P[:nb],P[:1]]),axis=0),axis=1))]; lb=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([Q0,Q0[:1]]),axis=0),axis=1))]; ang=2*np.pi*(.5*la[:-1]/la[-1]+.5*lb[:-1]/lb[-1]); f,g=disk(P,T,nb,ang),disk(R,U,nb,ang); o=np.zeros((len(P),2)); o[:nb]=Q0; G=g[U]; d=(G[:,1,0]-G[:,0,0])*(G[:,2,1]-G[:,0,1])-(G[:,1,1]-G[:,0,1])*(G[:,2,0]-G[:,0,0])
    for i in range(nb,len(P)):
        p=f[i]; a=((G[:,1,0]-p[0])*(G[:,2,1]-p[1])-(G[:,1,1]-p[1])*(G[:,2,0]-p[0]))/d; b=((G[:,2,0]-p[0])*(G[:,0,1]-p[1])-(G[:,2,1]-p[1])*(G[:,0,0]-p[0]))/d; c=1-a-b; k=int(np.argmax(np.minimum(np.minimum(a,b),c))); o[i]=a[k]*R[U[k,0]]+b[k]*R[U[k,1]]+c[k]*R[U[k,2]]
    return o
m=lambda P: [(-x,y) for x,y in P][::-1]
# T-shirt, counterclockwise from the lower left corner
hem=[(-1.42,-2.25),(0,-2.33),(1.42,-2.25)]; sr=curve([(1.42,-2.25),(1.34,-.8),(1.36,.55)]); und=[(1.36,.55),(2.18,.02)]; slr=[(2.18,.02),(2.72,.82)]; top=curve([(2.72,.82),(1.75,1.62),(.66,1.98)]); nk=curve([(.66,1.98),(.36,1.62),(0,1.50),(-.36,1.62),(-.66,1.98)])
SH=[("hem",curve(hem)),("",np.vstack([sr,und[1:]])),("R",slr),("",top),("neck",nk),("",m(top)),("L",m(slr)),("",np.vstack([m(und),np.array(m(sr))[1:]]))]
# pants: waist, two legs
w_=[(1.05,1.95),(0,1.90),(-1.05,1.95)]; out=curve([(1.62,-2.3),(1.42,-.4),(1.28,1.0),(1.05,1.95)]); inn=curve([(.52,-2.3),(.30,-.8),(0,.42)]); lr=[(.52,-2.3),(1.62,-2.3)]
PA=[("R",lr),("",out),("waist",curve(w_)),("",m(out)),("L",m(lr)),("",np.vstack([m(inn),np.array(inn)[::-1][1:]])[::-1] if False else np.vstack([np.array([(-x,y) for x,y in inn]),np.array(inn)[::-1][1:]]))]
if __name__=="__main__":
    X,T,uv,side,L=garment(SH,1.02); print("shirt",len(X),"points",len(T),"triangles",{k:len(v) for k,v in L.items()},"deep",round(float(X[:,1].max()),2))
    RO,XS,RS,RN=2.95,1.52,.55,.66; arc=lambda c,r,a0,a1,n: np.c_[c+r*np.cos(np.linspace(a0,a1,n+1)),r*np.sin(np.linspace(a0,a1,n+1))]; lin=lambda a,b,n: np.c_[np.linspace(a,b,n+1),np.zeros(n+1)]
    cnt=[len(even(P,h))-1 for _,P in SH]; p=np.pi; Q0=np.vstack([q[:-1] for q in(arc(0,RO,-p,0,cnt[0]),lin(RO,XS+RS,cnt[1]),arc(XS,RS,0,-p,cnt[2]),lin(XS-RS,RN,cnt[3]),arc(0,RN,0,-p,cnt[4]),lin(-RN,-XS+RS,cnt[5]),arc(-XS,RS,0,-p,cnt[6]),lin(-XS-RS,-RO,cnt[7]))]); nb=len(Q0)      # the front goes below, the back above
    nf=int((side==0).sum()); Pf=uv[:uv.shape[0]-0]; front=np.unique(T[side==0]); n0=front.max()+1; f0=carry(uv[:n0],T[side==0],nb,Q0); sm_=np.zeros(n0,bool); k0=0
    for (nm,_),c_ in zip(SH,cnt): ix=[(k0+i)%nb for i in range(c_+1)]; k0+=c_; sm_[ix]|=(nm=="")
    F=np.vstack([f0,f0[~sm_]*[1,-1]]); F[:n0][sm_,1]=0; ar=area2(F,T); print("folded",int((ar<=0).sum()),"of",len(ar))
    X2,T2,uv2,side2,L2=garment(PA,1.0); print("pants",len(X2),len(T2),{k:len(v) for k,v in L2.items()})
    np.savez_compressed(D+"/cloth.npz",X=X,T=T,uv=uv,side=side,F=F,X2=X2,T2=T2,uv2=uv2,side2=side2,**{"l_"+k:np.array(v) for k,v in L.items()},**{"p_"+k:np.array(v) for k,v in L2.items()}); print(os.path.getsize(D+"/cloth.npz")//1024,"KB")
    import skia; W=900; sf=skia.Surface(W*3,W); c=sf.getCanvas(); c.clear(0xFF14203C)
    def tri(P,T,o,z,col):
        for t,k in zip(T,col): p=skia.Path(); p.addPoly([skia.Point(float(o+P[i][0]*z),float(W/2-P[i][1]*z)) for i in t],True); c.drawPath(p,skia.Paint(Color=k,AntiAlias=True)); c.drawPath(p,skia.Paint(Color=0x66000000,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=.7))
    cl=lambda uv,T,side: [0xFF2E9BFF if s else (0xFFFFC93C if abs(uv[t][:,0].mean())>1.42 and uv[t][:,1].mean()>-.2 else 0xFF35C9A5) for t,s in zip(T,side)]
    fr=side==0; tri(np.c_[X[:,0],X[:,2]],T[fr],W/2,150,cl(uv,T[fr],side[fr])); tri(F,T,W*1.5,150,cl(uv,T,side)); fr=side2==0; tri(np.c_[X2[:,0],X2[:,2]],T2[fr],W*2.5,150,[0xFF6A8BFF]*int(fr.sum())); sf.makeImageSnapshot().save(sys.argv[1],skia.kPNG)
