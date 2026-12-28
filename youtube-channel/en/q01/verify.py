"""8 道题的答案：先精确计算，再模拟核对。"""
import numpy as np
from math import pi,comb
R=np.random.default_rng(2027)
def rope(): return 100/(2*pi)                                   # 绳子多 1 米，离地厘米数，与球的大小无关
def potato(): return 1/.02                                       # 干物质 1 公斤占 2%
def speed(v,d=30): return 2*d/(d/30+d/v)                         # 去程 30，返程 v 的全程平均
def hosp():
    p=lambda n,k:sum(comb(n,j) for j in range(k,n+1))/2**n        # 严格多于 60%：15 人至少 10，45 人至少 28
    s=lambda n,k:(R.binomial(n,.5,(2000,365))>=k).sum(1)
    return 365*p(15,10),365*p(45,28),s(15,10).mean(),s(45,28).mean()
def plane(N=20000,n=100):
    ok=0; ends=set()
    for _ in range(N):
        free=list(range(n)); s=int(R.integers(n)); taken={s}; pend=s   # pend：被占掉座位、还没登机的人
        while pend not in(0,n-1):
            c=[0]+list(range(pend+1,n)); x=c[int(R.integers(len(c)))]; pend=x   # 这个人只能从 1 号座和后面的座里随机挑
        ok+=pend==0
    return ok/N
def plane_full(N=4000,n=100):
    """不走捷径，逐人模拟"""
    ok=0; left=set()
    for _ in range(N):
        free=np.ones(n,bool); s=R.integers(n); free[s]=False
        for i in range(1,n-1):
            j=i if free[i] else R.choice(np.flatnonzero(free)); free[j]=False
        z=int(np.flatnonzero(free)[0]); left.add(z); ok+=z==n-1
    return ok/N,left
def money(T,N=100,M=400):
    m=np.full((M,N),100); idx=np.arange(M)[:,None]
    for t in range(T):
        g=m>0; to=(np.arange(N)+R.integers(1,N,(M,N)))%N; m=m-g; np.add.at(m,(np.broadcast_to(idx,(M,N))[g],to[g]),1)
    s=np.sort(m,1)[:,::-1]; tot=s.sum(1); return s[:,:10].sum(1).mean()/tot.mean(),s[:,50:].sum(1).mean()/tot.mean(),s[:,0].mean(),(m<20).mean()
def monty(N=300000):
    car=R.integers(3,size=N); ruined=(car==2).mean(); ok=car!=2; return ruined,(car[ok]==0).mean(),(car[ok]==1).mean(),1-(car==0).mean()
def dice(N=1000000):
    alive=np.ones(N,bool); even=np.ones(N,bool); L=np.zeros(N,int)
    while alive.any():
        r=R.integers(1,7,N); L+=alive; even&=~(alive&(r%2==1)); alive&=(r!=6)
    k=L[even]; return k.mean(),even.mean(),[(k==i).mean() for i in(1,2,3)],L.mean()
if __name__=="__main__":
    print("绳子 cm",rope(),"英寸",rope()/2.54); print("土豆 kg",potato()); print("返程 90/120/1000/1e9 的平均",[round(speed(v),2) for v in(90,120,1000,1e9)])
    h=hosp(); print("医院 天/年 小,大（精确）小,大（模拟）",h); p=plane(); q=plane_full(); print("飞机",p,q)
    mo=monty(); print("主持人摔倒：开出汽车、不换赢、换赢、经典换赢",mo); d=dice(); print("骰子：平均、留下比例、1/2/3 次占比、不加条件的平均",d)
    assert abs(rope()-15.9)<.05 and potato()==50 and round(speed(1000))==58 and round(h[0])==55 and round(h[1])==25 and abs(p-.5)<.02 and q[1]=={0,99} and abs(d[0]-1.5)<.01 and abs(mo[1]-.5)<.01
