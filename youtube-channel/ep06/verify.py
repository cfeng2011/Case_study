import numpy as np
r=np.random.default_rng(42); N=100000; n=100
P=np.argsort(r.random((N,n)),1).astype(np.int16)   # 99 = 最好
M=np.maximum.accumulate(P,1)
def pick(k):
    if k==0: return P[:,0]
    h=P>M[:,[k-1]]; h[:,:k]=False; i=np.where(h.any(1),h.argmax(1),n-1); return P[np.arange(N),i]
BEST=np.zeros(n); TOP=np.zeros(n)
for k in range(n): q=pick(k); BEST[k]=(q==99).mean(); TOP[k]=(q>=90).mean()
if __name__=="__main__":
    th=lambda k:k/n*sum(1/i for i in range(k,n))
    t=[1/n]+[th(k) for k in range(1,n)]; print("最优观察数 理论",int(np.argmax(t)),max(t),"模拟",BEST.argmax(),BEST[37])
    print("前十名: 最优",TOP.argmax(),TOP.max(),{k:round(TOP[k],3) for k in (10,15,18,20,22,25,37)})
    print("最好的在前37个",(P[:,:37]==99).any(1).mean())
    assert int(np.argmax(t))==37 and abs(BEST[37]-.371)<.006
