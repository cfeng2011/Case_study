"""逐人模拟 100 人登机 10 万次，把“最后一人坐到自己座位”的累计比例存成 plane_runs.json，供 stages.st_plane 画图。"""
import json,os,random
import numpy as np
R=random.Random(2026); N,n=100_000,100; ok=[]; left=set()
for _ in range(N):
    free=[True]*n; free[R.randrange(n)]=False            # 第一位乱坐
    for i in range(1,n-1):
        j=i if free[i] else R.choice([q for q in range(n) if free[q]]); free[j]=False
    z=free.index(True); left.add(z); ok.append(z==n-1)
idx=np.unique(np.geomspace(4,N,240).astype(int)); w=np.cumsum(ok)/np.arange(1,N+1)
json.dump(dict(flights=idx.tolist(),own=[round(float(x),5) for x in w[idx-1]]),open(os.path.dirname(os.path.abspath(__file__))+"/plane_runs.json","w"))
print("最后剩下的座位只可能是",sorted(left),"；坐到自己座位的比例",w[-1])
