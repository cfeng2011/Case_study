"""Two paper rings glued crosswise, cut along the middle: every shape on the way is bent, never stretched. Four strips of (N+1) rows and (H+1) columns; column 0 is the cut edge.
strips A+ A- (upper ring, glued side by side) and B+ B- (lower ring). where(la,lb,frame): la, lb: 1 = closed ring, 0 = unrolled flat."""
import numpy as np
W,H,N=1.10,6,72; h=W/2/H; L=N*h; S=L/2; ss=np.arange(N+1)*h; uu=np.arange(H+1)*h
def _profile(a1,c=1.):
    """curvature along the ring: none where it is glued, softly more at the shoulders"""
    d=np.minimum(ss,L-ss); k=c*(1+a1*np.cos(2*np.pi*ss/L)); q=np.clip((d-W/2+.06)/.22,0,1); return k*q*q*(3-2*q)
def _curve(k):
    """places along a strip with curvature k, far point (row N/2) in the origin, heading +a there, bending towards +b"""
    m=N//2; f=np.concatenate([[0],np.cumsum((k[1:]+k[:-1])/2*h)]); f-=f[m]; g=(f[1:]+f[:-1])/2; a=np.concatenate([[0],np.cumsum(np.cos(g)*h)]); b=np.concatenate([[0],np.cumsum(np.sin(g)*h)]); return a-a[m],b-b[m],f
def _solve():
    lo,hi=-.9,3.
    for _ in range(60):
        a1=(lo+hi)/2; k=_profile(a1); k*=2*np.pi/np.trapezoid(k,ss); a,_,_=_curve(k); lo,hi=(a1,hi) if a[0]>0 else (lo,a1)
    return k
K0=_solve(); A1,B1,F1=_curve(K0); D=float(B1[0])      # D: height of the ring
def where(la,lb,O,R,far=None):
    """O: far point of ring B, R: its frame, columns e1 (along), e2 (to the inside), e3 (half B+). far: if given, ring A is unrolled around its own far point, which stays at far (B has to be flat then)"""
    e1,e2,e3=R.T; O=np.asarray(O,float); ab,bb,fb=_curve(K0*lb); aa,ba,fa=_curve(K0*la); dA=float(_curve(K0)[1][0]) if far is None else 0.; out=[]
    row=lambda i:O+ab[i]*e1+bb[i]*e2; nrm=lambda f:np.sin(f)*e1-np.cos(f)*e2
    if far is None:
        for i,sg in((0,1),(N,-1)):      # ring halves A+ at the start of B, A- at its end
            t=sg*(np.cos(fb[i])*e1+np.sin(fb[i])*e2); n=nrm(fb[i]); out.append((row(i)+uu[None,:,None]*t)+(-aa[:,None,None]*e3)+((ba[0]-ba)[:,None,None]*n))
        C=O+ab[:,None]*e1+bb[:,None]*e2; out+=[C[:,None]+sg*uu[None,:,None]*e3 for sg in(1,-1)]; return out
    n=-e2; F=np.asarray(far,float); q=lambda a,b:F-a[...,None]*e3-b[...,None]*n
    for sg in(1,-1): out.append(q(aa,ba)[:,None]+(sg*(-S+uu))[None,:,None]*e1)
    for j in(np.arange(H+1),N-np.arange(H+1)): out.append(q(aa[j],ba[j])[None]+(-S+ss)[:,None,None]*e1)
    return out
def normals(X):
    """one direction per point: the side on which ring A was glued on ring B"""
    o=[]
    for k,x in enumerate(X): a=np.gradient(x,axis=0); b=np.gradient(x,axis=1); n=np.cross(a,b); n/=np.linalg.norm(n,axis=-1)[...,None]+1e-12; o.append(n*(1,-1,-1,1)[k])
    return o
if __name__=="__main__":
    import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/../b3"); from paper import sheet,tile
    print("ring height",round(D,3),"length",round(L,3),"closed",round(A1[0],4),round(A1[-1],4),"turn",round((F1[-1]-F1[0])/np.pi,3))
    Rx=np.stack([(0,-1,0),(0,0,1),(1,0,0)],1).astype(float); R2=np.stack([(1,0,0),(0,1,0),(0,0,-1)],1).astype(float); c,s=np.cos(.6),np.sin(.6); Z=np.array([(c,-s,0),(s,c,0),(0,0,1)])
    X=[where(1,1,(0,0,0),Z@Rx),where(1,.3,(0,0,2.),R2),where(1,0.,(0,0,2.),R2),where(1.,0.,(0,0,2.),R2,(0,-D,2.)),where(.6,0.,(0,0,2.),R2,(0,-D,2.)),where(.2,0.,(0,0,2.),R2,(0,-D,2.)),where(0,0.,(0,0,2.),R2,(0,-D,2.))]
    for x in X: print([round(float(abs(np.linalg.norm(np.diff(q,axis=0),axis=-1)/h-1).max()),4) for q in x], "sides",[round(float(v),2) for v in (normals(x)[0][0,0]@normals(x)[2][0,0],normals(x)[1][0,0]@normals(x)[2][-1,0],normals(x)[0][-1,0]@normals(x)[3][0,0])])
    import skia; cl=lambda k,i,j:(235,70,85) if k<2 else (60,125,240)
    import paper
    def look(x):      # open strips: repeat the last row
        return sheet([np.concatenate([q,q[::-1]],0) for q in x],cam=(0,-15,6.),to=(0,0,2.),wide=9.5,w=260,cols=lambda k,i,j:cl(k,i,j))
    tile([look(x) for x in X],sys.argv[1],7)
