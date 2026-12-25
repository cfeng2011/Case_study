import numpy as np
from math import comb
r=np.random.default_rng(42); N=100000
X=r.random((N,100))<.5
A=np.cumprod(np.where(X,1.5,.6),1); B=np.cumprod(np.where(X,1.125,.9),1)   # 全押 / 只押 1/4
F=np.sort(A[:,-1])[::-1]; TOP=F[:N//100].sum()/F.sum()
p=lambda u,d:sum(comb(100,k) for k in range(101) if u**k*d**(100-k)>1)/2**100
if __name__=="__main__":
    print("理论平均倍数",1.05**100,"样本平均",F.mean(),"中位数",np.median(F),.9**50)
    print("亏钱 模拟",(A[:,-1]<1).mean(),"理论",1-p(1.5,.6)); print("最富1%占比",TOP)
    print("押1/4赚钱 模拟",(B[:,-1]>1).mean(),"理论",p(1.125,.9),"中位数",np.median(B[:,-1]))
    # 理论占比：财富加权后赢的次数 ~ Bin(100, .75/1.05)
    f=np.linspace(0,1,101); g=.5*np.log(1+.5*f)+.5*np.log(1-.4*f); print("最优比例",f[g.argmax()])
    assert round((1-p(1.5,.6))*100)==86 and round(p(1.125,.9)*100)==69 and abs(f[g.argmax()]-.25)<1e-9 and int(1.05**100)==131 and TOP>.9
