"""Checks of the engine against known answers. python3 test_phys.py"""
import numpy as np,time
from phys import World
def say(n,got,want,tol): ok=abs(got-want)<=tol; print("ok  " if ok else "BAD ",f"{n}: {got:.4g} (expected {want:.4g} ± {tol:.2g})"); return ok
R=[]
# 1 free fall: 1 s under 900 px/s² = 450 px
w=World(1,e=1); w.add(500,100,10); [w.step() for _ in range(60)]; R.append(say("free fall after 1 s, px",w.x[0,1]-100,450,4))
# 2 a ball with e=1 comes back to the height it fell from
w=World(1,e=1,mu=0,sub=16); w.wall(-9999,1000,9999,1000,0); w.add(500,500,10); y=[]; [(w.step(),y.append(w.x[0,1])) for _ in range(60*20)]; R.append(say("height after 20 s of perfect bounces, px",990-min(y[-150:]),490,25))
# 3 e=.5: second height = a quarter
w=World(1,e=.5,mu=0,sub=16); w.wall(-9999,1000,9999,1000,0); w.add(500,500,10); y=[]; [(w.step(),y.append(w.x[0,1])) for _ in range(200)]; y=np.array(y); k=np.argmax(y>985); R.append(say("bounce height with e=.5, px",990-y[k:k+60].min(),122.5,8))
# 4 two balls head on, masses 1 and 3, e=1: known speeds
w=World(2,g=(0,0),e=1,mu=0,vth=0); w.add(300,500,10,300,0,m=1); w.add(600,500,10,-100,0,m=3); [w.step() for _ in range(60)]; R.append(say("light ball after head-on hit, px/s",w.v[0,0],-300,3)); R.append(say("heavy ball after head-on hit, px/s",w.v[1,0],100,3))
# 5 gas in a ring keeps its energy
rg=np.random.default_rng(1); w=World(400,g=(0,0),e=1,mu=0,sub=8,gas=1); w.ring(540,540,500)
while w.n<400:
    p=540+rg.uniform(-450,450,2)
    if np.hypot(*(p-540))<470 and (w.n==0 or np.hypot(*(w.x[:w.n]-p).T).min()>21): a=rg.uniform(0,6.28); w.add(*p,10,400*np.cos(a),400*np.sin(a))
E0=(w.v**2).sum(); [w.step() for _ in range(600)]; R.append(say("gas energy after 10 s, share",(w.v**2).sum()/E0,1,.005)); R.append(say("balls outside the ring",(np.hypot(*(w.x-540).T)>495).sum(),0,0))
# 6 a pile comes to rest without sinking into itself
w=World(3000,e=.3,mu=.2,sub=8,iters=4); w.wall(100,0,100,1000,6); w.wall(980,0,980,1000,6); w.wall(100,1000,980,1000,6); k=0; t0=time.time()
for f in range(900):
    if f%4==0 and w.n<3000:
        for q in range(16): w.n<3000 and w.add(140+q*53+rg.uniform(-15,15),40+rg.uniform(-2,2),7,0,400)
    w.step()
t1=time.time()-t0; d=np.hypot(*(w.x[:,None,:]-w.x[None,:,:]).transpose(2,0,1)); d[np.arange(3000),np.arange(3000)]=99; R.append(say("deepest overlap in a pile of 3,000, share of the diameter",1-d.min()/14,0,.12)); R.append(say("mean speed of the pile after 15 s, px/s",np.hypot(*w.v.T).mean(),0,12)); R.append(say("balls lost",((w.x[:,1]>1005)|(w.x[:,0]<95)|(w.x[:,0]>985)).sum(),0,0)); print(f"3,000 balls: {t1/900*1000:.1f} ms per frame")
print("ALL OK" if all(R) else "FAILED")
