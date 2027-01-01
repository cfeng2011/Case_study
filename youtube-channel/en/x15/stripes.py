"""x15: which flags are basically three equal stripes (51 at 90 percent of the dots or more), how many such flags exist (147 with seven colors if they may be turned), after how many random choices a twin is likely (15). Writes stripes.json"""
import json,os,itertools,math,numpy as np; D=os.path.dirname(os.path.abspath(__file__))
if __name__=="__main__":
    N=np.load(D+"/dots.npz")["N"].astype(int); CC=list(json.load(open(D+"/../x14/feat.json"))); P=[c for c in itertools.product(range(7),repeat=3) if c[0]!=c[1]!=c[2]]; G=N.shape[1]; h=G//3
    def tri(a): return max((sum(np.bincount(np.clip(b[i*h:i*h+h].ravel(),0,7),minlength=8)[c[i]] for i in range(3))/G/G,w,c) for w,b in(("lying",a),("standing",a.T)) for c in P)
    T={q:tri(N[i]) for i,q in enumerate(CC)}; L=sorted((q for q in CC if T[q][0]>=.9),key=lambda q:(-round(T[q][0],4),q)); U=sorted({min(c,c[::-1]) for c in P}); p=np.array([sum(min(c,c[::-1])==u for c in P) for u in U])/len(P)
    def none(k):
        """chance that k random flags are all different"""
        e=np.zeros(k+1); e[0]=1
        for q in p: e[1:]+=q*e[:-1]
        return e[k]*math.factorial(k)
    k=next(k for k in range(2,60) if none(k)<.5); assert len(U)==147 and len(L)==51 and k==15; json.dump(dict(flags=L,all=U,half=k,none51=none(51)),open(D+"/stripes.json","w")); print(len(L),"flags,",len(U),"different ones, twins likely after",k,round(1-none(k),3),"| 51 all different: 1 in",round(1/none(51)))
