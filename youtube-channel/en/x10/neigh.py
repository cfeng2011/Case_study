"""x10, the facts: which of the 195 countries touch each other on land (neighbors.json: 313 pairs, taken from the borders of the globe itself, checked against two lists), and the game: in round k a country needs k neighbors.
python3 neigh.py = the whole game and its special cases; python3 neigh.py labels = the best place for a number inside every country (labels.json)"""
import json,os,sys,collections; D10=os.path.dirname(os.path.abspath(__file__))
F=json.load(open(D10+"/../x07/facts.json")); C=[f["c"] for f in F]; NM={f["c"]:f["n"] for f in F}; PAIRS=[tuple(p) for p in json.load(open(D10+"/neighbors.json"))]
def nb(P):
    G={c:set() for c in C}
    for a,b in P: G[a].add(b); G[b].add(a)
    return G
def game(P=PAIRS,stop=9):
    """[(round, wave, the countries that go at the same time)]"""
    G=nb(P); al=set(C); W=[]
    for k in range(1,stop):
        w=0
        while al:
            out=sorted((c for c in al if len(G[c]&al)<k),key=lambda c:NM[c])
            if not out: break
            w+=1; al-=set(out); W.append((k,w,out))
    return W
NB=nb(PAIRS); WAVES=game(); RND={c:(k,w) for k,w,o in WAVES for c in o}
def strict(order):
    """order = [(second, code, round)]: nobody may go as long as it has enough neighbors, and at the end of a round nobody with too few may be left"""
    al=set(C); bad=[]; L=sorted(order)
    for n,(t,c,k) in enumerate(L):
        m=len(NB[c]&al)
        if m>=k: bad.append((round(t,2),c,m,"still has enough for round",k))
        al.discard(c)
        if n+1==len(L) or L[n+1][2]!=k: bad+=[(round(t,2),q,len(NB[q]&al),"should be gone after round",k) for q in al if len(NB[q]&al)<k]
    return bad
if __name__=="__main__":
    if len(sys.argv)>1:
        import math,numpy as np; sys.path.append(D10+"/../x09"); from globe9 import BIGP,PTS,OFF,turn,unit,lola,W9; from scipy.ndimage import distance_transform_edt as edt
        I=[np.load(f"{W9}id{k}.npy",mmap_mode="r") for k in range(5)]; o={}
        for i,c in enumerate(C):
            q=PTS[OFF[BIGP[i]]:OFF[BIGP[i]+1]]; f=unit(q.mean(0)); M=turn(f); p=q@M.T; d=np.arccos(np.clip(p[:,2],-1,1)); r=max(1e-5,float(d.max())); n=360; g=np.linspace(-r,r,n); X,Y=np.meshgrid(g,g); R=np.hypot(X,Y); s=np.where(R>0,np.sin(R)/np.maximum(R,1e-12),1.); V=np.stack([X*s,Y*s,np.cos(R)],-1)@M
            px=2*r/n; k=max(0,min(4,int(math.log2(max(1,px/(2*math.pi/16384)))))); w=I[k].shape[1]; u=((np.arctan2(V[...,1],V[...,0])/(2*math.pi)+.5)*w).astype(int)%w; v=np.clip(((.5-np.arcsin(np.clip(V[...,2],-1,1))/math.pi)*w/2).astype(int),0,w//2-1); m=np.asarray(I[k][v,u]==i+1); m=np.pad(m,1)
            e=edt(m)[1:-1,1:-1]*px; a,b=np.unravel_index(int(np.argmax(e-1e-4*R)),e.shape); z=V[a,b]; lo,la=lola(z); o[c]=[round(lo,4),round(la,4),round(float(e[a,b]),6)]
        json.dump(o,open(D10+"/labels.json","w")); print({c:o[c] for c in("no","cl","hr","vn","fr","us","ca","it","va","mc","ki","at","ru","id")}); sys.exit()
    d=collections.Counter(len(NB[c]) for c in C); print(len(PAIRS),"pairs",sorted(d.items())); n=195
    for k,w,o in WAVES: n-=len(o); print(f"round {k}, wave {w}: {len(o)} out, {n} left:",", ".join(f"{NM[c]} ({len(NB[c])})" for c in o))
    for name,add in(("Hans Island: Canada-Denmark",[("ca","dk")]),("Kosovo as part of Serbia",[("rs","al")]),("Gibraltar",[("es","gb")]),("British bases on Cyprus",[("cy","gb")]),("India-Sri Lanka",[("in","lk")]),("Namibia-Zimbabwe",[("na","zw")]),("Singapore-Malaysia",[("sg","my")]),("Mauritania-Morocco",[("mr","ma")]),("all of them",[("ca","dk"),("rs","al"),("es","gb"),("cy","gb"),("in","lk"),("na","zw"),("sg","my"),("mr","ma")])):
        W2=game(PAIRS+add); R2={c:(k,w) for k,w,o in W2 for c in o}; print("with",name+":",[(NM[c],RND[c],R2[c]) for c in C if RND[c][0]!=R2[c][0]],"| left after round 4:",sum(R2[c][0]>4 for c in C),"| last round:",max(k for k,_ in R2.values()))
