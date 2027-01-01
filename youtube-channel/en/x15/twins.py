"""x15, the rule behind the game: two flags are laid on top of each other and 120 x 120 = 14,400 dots are compared. The same color at the same place = a match. A flag may be turned: from behind, upside down, on its side (8 ways).
Seven colors: white black red orange yellow green blue (light blue counts as blue, maroon as red). Which colors a flag has: x14/feat.json (looked at all of them). All flags are stretched to the same shape; Nepal lies on a white tablecloth.
python3 twins.py  -> dots.npz (the colors of all dots), twins.json (closest relative of every flag, in which position, how many dots)"""
import os,json,numpy as np; D=os.path.dirname(os.path.abspath(__file__)); F=json.load(open(D+"/../x14/feat.json")); CC=list(F); n=len(CC); IX={q:i for i,q in enumerate(CC)}; G=120; ALL=G*G
K="white black red orange yellow green blue".split(); DI=dict(white="milk",black="licorice",red="ketchup",orange="orange",yellow="cheese",green="veggies",blue="blueberries")
WAYS=["front","back","upside","upback","side","side2","side3","side4"]; _t=lambda a:np.swapaxes(a,-1,-2)
TURN=dict(front=lambda a:a,back=lambda a:a[...,::-1],upside=lambda a:a[...,::-1,::-1],upback=lambda a:a[...,::-1,:],side=_t,side2=lambda a:_t(a)[...,::-1],side3=lambda a:_t(a)[...,::-1,:],side4=lambda a:_t(a)[...,::-1,::-1])
def hsv(r): mx=r.max(-1); mn=r.min(-1); d=np.maximum(mx-mn,1e-6); R,G_,B=r[...,0],r[...,1],r[...,2]; return np.where(mx==R,((G_-B)/d)%6,np.where(mx==G_,(B-R)/d+2,(R-G_)/d+4))*60,np.where(mx>0,(mx-mn)/np.maximum(mx,1),0),mx/255
def names(r):
    h,s,v=hsv(r); k=np.full(r.shape[:-1],-1); k[(s<.18)&(v>=.55)]=0; k[(k<0)&(v<.25)]=1; c=k<0; k[c&((h<16)|(h>=300))]=2; k[c&(h>=16)&(h<38)]=3; k[c&(h>=38)&(h<68)]=4; k[c&(h>=68)&(h<170)]=5; k[c&(h>=170)&(h<300)]=6; return k
def dots():
    from PIL import Image
    A=[]
    for q in CC:
        im=np.asarray(Image.open(f"{os.environ['WORK']}/x14/fl/{q}.png").convert("RGBA"),np.float32); h,w,_=im.shape; y=((np.arange(G)+.5)/G*h).astype(int); x=((np.arange(G)+.5)/G*w).astype(int); A.append(im[y][:,x])
    A=np.stack(A); N=names(A[...,:3]); N[A[...,3]<128]=7; odd=[]
    for i,q in enumerate(CC):
        has={k for k,c in enumerate(K) if DI[c] in F[q]}
        for k in range(7):
            m=N[i]==k
            if m.any() and k not in has:
                o=next((z for z in {3:(4,2),4:(3,2),2:(3,4),5:(4,6),6:(5,),1:(6,2,5),0:(4,)}[k] if z in has),None); m.sum()>60 and odd.append((q,K[k],int(m.sum()),None if o is None else K[o]))
                if o is not None: N[i][m]=o
    print("colors a flag does not have -> nearest one:",odd); np.savez_compressed(D+"/dots.npz",N=N.astype(np.int8)); return N
# partners that say more than the first one in the list when several flags match equally well
SAY=dict(pl="id",mc="id",id="mc",ml="gn",gn="ml",td="ro",ro="td",fr="nl",nl="lu",lu="nl",it="hu",hu="it",pe="at",at="pe",ie="ci",ci="ie",**{"in":"ie"},ne="ie",mt="id")
def table(N,ways=WAYS):
    N=N.copy(); z=IX["np"]; N[z][N[z]==7]=0; M=np.zeros((len(ways),n,n),np.int32)
    for w,k in enumerate(ways):
        T=TURN[k](N)
        for i in range(n): M[w,i]=(N[i][None]==T).sum((1,2))
        np.fill_diagonal(M[w],-1)
    return M
if __name__=="__main__":
    N=dots(); M=table(N); X=M.max(0); b=X.max(1); R={}
    for i,q in enumerate(CC):
        j=int(X[i].argmax()); s=SAY.get(q)
        if s and X[i,IX[s]]==b[i]: j=IX[s]
        R[q]=dict(twin=CC[j],way=WAYS[int(M[:,i,j].argmax())],dots=int(b[i]),pct=round(100*b[i]/ALL,2))
    lim=.95*ALL; f=[M[:k].max(0).max(1) for k in(1,2,4,8)]
    for i,q in enumerate(CC): R[q]["round"]=next((r+1 for r in range(4) if f[r][i]>=lim),0)
    json.dump(R,open(D+"/twins.json","w"),indent=0); o=sorted(CC,key=lambda q:-R[q]["dots"]); print(" ".join(f"{q}={R[q]['twin']}:{R[q]['pct']}/{R[q]['way']}" for q in o)); print("rounds:",[[q for q in o if R[q]["round"]==r] for r in(1,2,3,4)]); print("left at:",{z:sum(R[q]["dots"]<z*ALL/100 for q in CC) for z in(95,90,85,80,75,70,65,60,55,50,45)})
    B=M[:1].max(0).max(1); print("front only, last ones:",[(CC[i],round(100*B[i]/ALL,1)) for i in np.argsort(B)[:6]])
