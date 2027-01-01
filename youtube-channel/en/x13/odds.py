"""x13: what the ten thousand races say. python3 odds.py → luck.json (the words) and odds.json (the numbers for the pictures, the comments and the table)"""
import os,json,sys,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); H=os.path.dirname(os.path.abspath(__file__))
def spell(n):
    U="zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); T="0 0 twenty thirty forty fifty sixty seventy eighty ninety".split()
    if n<20: return U[n]
    if n<100: return T[n//10]+("" if n%10==0 else "-"+U[n%10])
    if n<1000: return U[n//100]+" hundred"+("" if n%100==0 else " "+spell(n%100))
    return spell(n//1000)+" thousand"+("" if n%1000==0 else " "+spell(n%1000))
def load():
    W=[]; F=[]; b=0
    while os.path.exists(f"{H}/wins/b{b:04d}.npz"): z=np.load(f"{H}/wins/b{b:04d}.npz"); W.append(z["win"].copy()); F.append(z["far"].copy()); b+=1
    return np.concatenate(W),np.concatenate(F)
if __name__=="__main__":
    W,F=load(); n=len(W); cnt=lambda w: np.bincount(w[w>=0],minlength=195); m=min(195,n); A=cnt(W[:m]); C=cnt(W); h=n//2; H1,H2=cnt(W[:h]),cnt(W[h:]); ch=int(C.argmax()); hc=int(H1.argmax()); rk=int((H2>H2[hc]).sum())+1; bob=int((W<0).sum())
    names=json.load(open(H+"/names.json")); N=lambda i:{"USA":"the USA","UK":"the UK"}.get(names[i],names[i])
    print("races",n,"Bob",bob,"first",m,": never",int((A==0).sum()),"histogram",np.bincount(A).tolist()); print("all: mean",C.mean(),"sd",C.std(),"min",[(names[i],int(C[i])) for i in np.argsort(C)[:4]],"max",[(names[i],int(C[i])) for i in np.argsort(-C)[:5]]); print("first half:",[(names[i],int(H1[i])) for i in np.argsort(-H1)[:4]],"→ second half",int(H2[hc]),"place",rk,"of 195; winner of the second half",names[int(H2.argmax())]); e=C.sum()/195; print("chi2",round(float(((C-e)**2/e).sum()),1),"(expected 194 +- 20)")
    st=sorted({int(round(x)) for x in np.geomspace(m,n,70)}); first=[int(np.flatnonzero(W==i)[0])+1 if (W==i).any() else 0 for i in range(195)]
    json.dump(dict(n=n,a195=A.tolist(),all=C.tolist(),h1=H1.tolist(),h2=H2.tolist(),bob=bob,steps=st,cum=[cnt(W[:x]).tolist() for x in st],first=first,champ=ch,half=hc,rank=rk,room=[float(F[:,i].mean()) for i in range(195)]),open(H+"/odds.json","w"))
    json.dump(dict(zero=spell(int((A==0).sum())).capitalize(),most=spell(int(A.max())),champ=N(ch),champw=spell(int(C[ch])),half=N(hc),halfn=spell(rk),bob=spell(bob)),open(H+"/luck.json" if n>=10000 else H+"/luck_test.json","w"),ensure_ascii=False); print(open(H+"/luck.json" if n>=10000 else H+"/luck_test.json").read())
