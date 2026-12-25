"""后续各期核心数字的模拟验证。选题在这里过不了断言，就不做。"""
import numpy as np
r=np.random.default_rng(7)
def ok(n,got,want,tol): print(f"{n}: 模拟 {got:.4f} 理论 {want:.4f}"); assert abs(got-want)<tol
# ep02 一百个囚犯：沿循环开盒，最长循环<=50 才全员获释
def longest(p):
    seen=np.zeros(100,bool); m=0
    for i in range(100):
        n=0
        while not seen[i]: seen[i]=True; i=p[i]; n+=1
        m=max(m,n)
    return m
ok("ep02 囚犯策略",np.mean([longest(r.permutation(100).tolist())<=50 for _ in range(20000)]),1-sum(1/k for k in range(51,101)),.012)
# ep03 等到 正正 平均6次，等到 正反 平均4次
f=r.integers(0,2,(100000,120))
for n,b,w in(("正正",1,6),("正反",0,4)):
    h=(f[:,:-1]==1)&(f[:,1:]==b); assert h.any(1).all(); ok("ep03 "+n,(h.argmax(1)+2).mean(),w,.06)
# ep04 99%准确的检测，千分之一患病率：阳性者真患病的概率
sick=r.random(5_000_000)<.001; pos=np.where(sick,r.random(sick.size)<.99,r.random(sick.size)<.01)
ok("ep04 阳性真患病",sick[pos].mean(),.00099/(.00099+.00999),.006)
# ep05 赢+50% 输-40%：期望每轮+5%，但100轮后多数人亏
k=r.binomial(100,.5,1_000_000); from math import comb
ok("ep05 100轮后亏钱的人",(1.5**k*.6**(100-k)<1).mean(),sum(comb(100,j) for j in range(101) if 1.5**j*.6**(100-j)<1)/2**100,.003)
# ep06 100位候选人，先看37个再选：选中最好的概率
def sec():
    p=r.permutation(100); b=p[:37].max(); q=p[37:]; w=np.flatnonzero(q>b); return len(w)>0 and q[w[0]]==99
ok("ep06 37%法则",np.mean([sec() for _ in range(40000)]),.37*sum(1/i for i in range(37,100)),.01)
# ep07 辛普森悖论：Charig 等 1986 肾结石数据
A,B=((81,87),(192,263)),((234,270),(55,80)); q=lambda x:x[0]/x[1]; t=lambda X:sum(a for a,_ in X)/sum(b for _,b in X)
assert q(A[0])>q(B[0]) and q(A[1])>q(B[1]) and t(A)<t(B); print(f"ep07 分组A都赢，合计A {t(A):.1%} < B {t(B):.1%}")
