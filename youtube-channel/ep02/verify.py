import numpy as np
r=np.random.default_rng(42); N=20000
def lens(p):
    seen=set(); L=[]
    for i in range(len(p)):
        n=0
        while i not in seen: seen.add(i); i=p[i]; n+=1
        if n: L.append(n)
    return L
W=np.array([max(lens(r.permutation(100).tolist()))<=50 for _ in range(N)]); R=(r.random((N,100))<.5).all(1)
if __name__=="__main__":
    th=1-sum(1/k for k in range(51,101)); print("沿环",W.mean(),th,"随便",R.sum()); assert abs(W.mean()-th)<.012 and R.sum()==0 and round(W.mean()*100)==31
    assert 1e30<2**100<2e30
    # 单个囚犯沿环成功率仍为一半
    def c0(p):
        i=p[0]; n=1
        while i: i=p[i]; n+=1
        return n
    s=np.mean([c0(r.permutation(100).tolist())<=50 for _ in range(N)]); print("单人",s); assert abs(s-.5)<.015
