"""The two glued rings with half a twist in each, one to the left, one to the right, cut along the middle: two paper hearts, linked.
Checked here: which halves hang together at the corners, how often the two hearts are linked (Gauss integral), and that the bands don't touch in the final picture."""
import numpy as np
from rings import W,H,N,uu,ss,S
K=1.22; BR=.86; L=2*S*K; w=BR*W/2; U=BR*uu; sg_=ss*K
R_=(L-w)/(np.pi+3.0); B_=.5*R_; A_=2*R_+B_      # radius of a lobe, straight part at the notch, straight part at the tip
def smooth(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def line(s):
    """centre line of the left half, from the tip (0,0) over the left lobe to the notch: place and direction"""
    q=np.array([-1,1.])/np.sqrt(2); p=np.array([1,1.])/np.sqrt(2); s=np.asarray(s,float); u=np.clip((s-A_)/R_,0,np.pi); ce=A_*q+R_*p
    P=np.where((s<A_)[:,None],s[:,None]*q,np.where((s<A_+np.pi*R_)[:,None],ce-R_*np.cos(u)[:,None]*p+R_*np.sin(u)[:,None]*q,A_*q+2*R_*p-(s-A_-np.pi*R_)[:,None]*q)); T=np.cos(u)[:,None]*q+np.sin(u)[:,None]*p; return P,T
def half(eps=1):
    """the left half as a band: N+1 rows, H+1 columns, column 0 = cut edge; flat at both corners, half a turn in between"""
    s=sg_-w/2; P,T=line(s); m=A_+np.pi*R_/2; x=np.interp(s,[w/2,A_*.80,m,A_+np.pi*R_+B_*.1,L-1.5*w],[0,.24,.5,.76,1.]); x=np.convolve(np.pad(x,6,mode="edge"),np.hanning(15)[1:-1]/np.hanning(15)[1:-1].sum(),"valid") if True else x
    f=np.pi*x; Rt=np.stack([T[:,1],-T[:,0]],1); q=np.concatenate([np.cos(f)[:,None]*Rt,eps*np.sin(f)[:,None]],1); C=np.concatenate([P,0*P[:,:1]],1); return C[:,None]+(U-w/2)[None,:,None]*q[:,None]
def heart(eps=1):
    """(left band, right band) in the plane x (right), y (up), z (towards the viewer), tip at the origin; both run from the tip to the notch"""
    a=half(eps); b=a*np.array([-1,1,1]); return a,b
def rot(ax,a): c,s=np.cos(a),np.sin(a); i,j={"x":(1,2),"y":(2,0),"z":(0,1)}[ax]; M=np.eye(3); M[i,i]=c; M[j,j]=c; M[i,j]=-s; M[j,i]=s; return M
def place(X,al,ti,at,mid=(0,2.3,0)): M=rot("y",al)@rot("z",ti); return (X-np.array(mid))@M.T+np.array(mid)+np.array(at)
def link(A,B):
    a1,b1=np.roll(A,-1,0),np.roll(B,-1,0); am,bm=(A+a1)/2,(B+b1)/2; d=am[:,None]-bm[None]; x=np.cross((a1-A)[:,None],(b1-B)[None]); return float((np.einsum("ijk,ijk->ij",d,x)/np.linalg.norm(d,axis=2)**3).sum()/(4*np.pi))
def final(eps=1,al=.50,ti=.20,dx=1.12,dy=.34,sgn=1):
    """the four bands [red+ , red- , blue+ , blue-] of the last picture, in viewer's coordinates; order of the rows as in the scene"""
    a,b=heart(eps); h1=[place(x,sgn*al,ti,(-dx,dy,0)) for x in(a,b)]; h2=[place(x,-sgn*al,-ti,(dx,-dy,0)) for x in(a,b)]
    return [h1[0],h2[0],h1[1][::-1],h2[1]]      # heart 1: red+ from tip to notch, blue+ from notch to tip; heart 2: both start at the tip
def loops(X):
    """closed middle lines of the two hearts, same direction as in the glued rings"""
    m=H//2; cut=lambda x:x[3:-3,m]; return np.concatenate([cut(X[0]),cut(X[2])]),np.concatenate([cut(X[1]),cut(X[3][::-1])])
if __name__=="__main__":
    best=[]
    for sgn in(1,-1):
        for al in(.35,.5,.65,.8):
            for ti in(.1,.2,.3):
                for dx in(.9,1.1,1.3,1.5):
                    for dy in(.2,.35,.5):
                        X=final(1,al,ti,dx,dy,sgn); P=np.concatenate([X[0].reshape(-1,3),X[2].reshape(-1,3)]); Q=np.concatenate([X[1].reshape(-1,3),X[3].reshape(-1,3)]); d=np.sqrt(((P[:,None]-Q[None])**2).sum(-1)).min(); best.append((round(float(d),3),sgn,al,ti,dx,dy))
    best.sort(reverse=True); print("lobe",round(R_,2),"length",round(L,2))
    for b in best[:400:25]: X=final(1,*[b[2],b[3],b[4],b[5],b[1]]); print(b,"link",round(link(*loops(X)),2))
