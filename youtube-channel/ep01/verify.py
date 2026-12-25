"""验证视频里出现的每个数字。"""
import numpy as np
rng=np.random.default_rng(42); N=200_000
def sim(gaps):
    t=np.concatenate([[0],np.cumsum(gaps)]); x=rng.uniform(0,t[-1],N)
    i=np.searchsorted(t,x,side="right"); return (t[i]-x), gaps[i-1]
for name,g,ew,eg in [("准点",np.full(200_000,10.),5,10),("随机",rng.exponential(10,200_000),10,20),
                     ("2/18",np.tile([2.,18.],100_000),8.2,16.4)]:
    w,h=sim(g); print(f"{name}: 平均间隔 {g.mean():.2f} 平均等待 {w.mean():.2f} 遇到的间隔 {h.mean():.2f}")
    assert abs(w.mean()-ew)<.15 and abs(h.mean()-eg)<.3
c=np.array([90,10]); s=(c*c).sum()/c.sum(); print("班级平均",c.mean(),"学生视角",s); assert s==82
