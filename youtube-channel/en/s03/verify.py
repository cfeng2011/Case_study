"""生日问题：365 天等可能、互相独立。"""
import numpy as np
def exact(n): return 1-np.prod((365-np.arange(n))/365)
r=np.random.default_rng(42); N=100_000
B=np.sort(r.integers(0,365,(N,23)),axis=1); HIT=(B[:,1:]==B[:,:-1]).any(1)
if __name__=="__main__":
    print("23 人",exact(23),"模拟",HIT.mean(),"50 人",exact(50),"对数",23*22//2); assert round(exact(23)*100,1)==50.7 and abs(HIT.mean()-exact(23))<.006 and round(exact(50)*100)==97 and 23*22//2==253
    b=np.sort(r.integers(0,365,(N,50)),axis=1); print("50 人模拟",(b[:,1:]==b[:,:-1]).any(1).mean())
