import numpy as np
r=np.random.default_rng(42); N=200000
def wait(b):
    f=r.integers(0,2,(N,130),dtype=np.int8); h=(f[:,:-1]==1)&(f[:,1:]==b); assert h.any(1).all(); return h.argmax(1)+2
HT,HH=wait(0),wait(1)
if __name__=="__main__":
    print("正反",HT.mean(),"正正",HH.mean()); assert abs(HT.mean()-4)<.03 and abs(HH.mean()-6)<.04
    f=r.integers(0,2,(N,60)); i=f.argmax(1); w=f[np.arange(N),i+1].mean(); print("同一枚硬币 正正胜率",w); assert abs(w-.5)<.005
