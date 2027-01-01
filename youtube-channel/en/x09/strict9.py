"""x09: which country can never be the last one? Strict test: for every pair (A dies whenever B dies) many lines through every single island of B, in all directions; they all have to hit A.
python3 strict9.py → never.json {A: [B, ...]}"""
import sys; from lib9 import *
P=Z["pts"].astype(float); off=np.concatenate([[0],np.cumsum(Z["n"])]); rg=np.random.default_rng(5)
PAIR=[tuple(map(int,l.split()[:2])) for l in open(W9+"surely.txt")]; ok={}
def through(j,per):
    """lines through points of country j: every island gets the same number, points on the border and between them"""
    o=[]
    for p in np.flatnonzero(WHO==j):
        a=P[off[p]:off[p+1]]; w=rg.random((per,1))*.999; x=a[rg.integers(0,len(a),per)]*w+a[rg.integers(0,len(a),per)]*(1-w); x[:per//2]=a[rg.integers(0,len(a),per//2)]; x/=np.linalg.norm(x,axis=1)[:,None]; d=rg.standard_normal((per,3)); n=np.cross(x,d); o.append(n/np.linalg.norm(n,axis=1)[:,None])
    return np.concatenate(o)
for j in sorted({b for a,b in PAIR}):
    np_=int((WHO==j).sum()); N=through(j,max(2000,1000000//np_)); H=hits(N); t=H[:,j]
    for a,b in PAIR:
        if b!=j: continue
        m=t&~H[:,a]; print(f"{NM[a]:22} always with {NM[b]:14} {np_:4} islands, {t.sum():9} lines, without {NM[a]}: {m.sum()}",flush=True)
        if not m.any(): ok.setdefault(CC[a],[]).append(CC[b])
print(len(ok),"can never win:",{NM[IX[a]]:[NM[IX[b]] for b in v] for a,v in ok.items()}); json.dump(ok,open(D9+"/never.json","w"))
