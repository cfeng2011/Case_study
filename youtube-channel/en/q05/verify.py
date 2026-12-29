"""q05 "8 races": every race in the video, computed. The pictures read runs.json, so what you see is this calculation (slowed down or sped up), not an artist's guess."""
import json,os,math
import numpy as np
D=os.path.dirname(os.path.abspath(__file__)); O={}
def slide(p,g):
    """p: points of a track (x right, y down). Time at every point for a ball without friction that starts at rest; exact on every straight piece."""
    p=np.array(p,float); d=np.hypot(*np.diff(p,axis=0).T); v=np.sqrt(np.maximum(0,2*g*(p[:,1]-p[0,1]))); return np.concatenate([[0],np.cumsum(2*d/(v[1:]+v[:-1]))]),d.sum()
def thin(p,t,n=140):
    """same motion, fewer points: evenly spaced in time"""
    p=np.array(p,float); u=np.linspace(0,t[-1],n); return [[round(float(np.interp(z,t,p[:,0])),2),round(float(np.interp(z,t,p[:,1])),2)] for z in u]
def shape(p,n=110):
    """the track itself: evenly spaced along its length, with the direction that points into the track (the ball sits on the other side)"""
    p=np.array(p,float); s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; f=lambda z:np.array([np.interp(z,s,p[:,0]),np.interp(z,s,p[:,1])]); O_=[]
    for z in np.linspace(0,s[-1],n): d=f(min(s[-1],z+1.5))-f(max(0,z-1.5)); d/=np.hypot(*d); x=f(z); O_.append([round(float(v),3) for v in(x[0],x[1],-d[1],d[0])])
    return O_
# 1 three tracks: straight line, cycloid, steep drop then flat. Drawing units: 970 wide, 330 high
W,H=970,330; lo,hi=1e-3,2*math.pi-1e-3
for _ in range(80): m=(lo+hi)/2; lo,hi=(m,hi) if (m-math.sin(m))/(1-math.cos(m))<W/H else (lo,m)
th=lo; r=H/(1-math.cos(th)); u=np.linspace(0,1,6000)**2*th; cyc=np.c_[r*(u-np.sin(u)),r*(1-np.cos(u))]
line=np.c_[np.linspace(0,1,3000)**2*W,np.linspace(0,1,3000)**2*H]
b=math.radians(83); R=95; L=(H-R*(1-math.cos(b)))/math.sin(b); a=np.linspace(b,0,400); e1=np.array([L*math.cos(b),L*math.sin(b)]); arc=np.c_[e1[0]+R*(math.sin(b)-np.sin(a)),e1[1]+R*(np.cos(a)-math.cos(b))]
drop=np.r_[np.c_[np.linspace(0,1,3000)[:,None]**2*e1],arc[1:],np.c_[np.linspace(arc[-1,0],W,600)[1:],np.full(599,H)]]
T={}; k=1/slide(cyc,1)[0][-1]
for n,p in dict(A=line,B=cyc,C=drop).items(): t,l=slide(p,1); T[n]=t[-1]*k; O.setdefault("tracks",{})[n]=dict(t=round(T[n],4),pts=thin(p,t),shape=shape(p)); print(f"1 track {n}: length {l/W:.3f} (straight line {math.hypot(1,H/W):.3f}), time {T[n]:.3f} x the curve")
assert T["B"]<T["C"]<T["A"] and abs(T["B"]-1)<1e-9; O["cyc"]=dict(r=round(r,3),th=round(th,5),w=W,h=H); print(f"  the curve dips to {2*r/H:.2f} x the height of the finish; in real life, 1 m high: {th*math.sqrt(r/H/9.81):.2f} s against {math.sqrt(2*(1+(W/H)**2)/9.81):.2f} s")
assert abs(slide(cyc,1)[0][-1]-th*math.sqrt(r))/th/math.sqrt(r)<1e-4   # the formula for the cycloid agrees with the step-by-step sum
# nothing beats the cycloid: 3,000 random bumps on it are all slower
q=np.random.default_rng(1696); base=slide(cyc,1)[0][-1]; best=9
for _ in range(3000):
    c=q.normal(0,14,4); w=u/th; bump=sum(z*np.sin(math.pi*(i+1)*w) for i,z in enumerate(c)); p=cyc.copy(); p[:,1]+=bump
    if (p[1:,1]>p[0,1]).all(): best=min(best,slide(p,1)[0][-1]/base)
print(f"  best of 3,000 random changes to the curve: {best:.5f} x its time"); assert best>1
# 2 drop and shot, no air: the height depends on time only. Then Newton's cannon
g=9.81; h=45; t=math.sqrt(2*h/g); print(f"2 drop from {h} m: {t:.2f} s, whatever the sideways speed; at 30 m/s it lands {30*t:.0f} m away; at 300 m/s {300*t:.0f} m")
def orbit(f,h=.16):
    """launched sideways from height h (Earth radius 1) at f x the speed of a circular orbit"""
    z=np.array([0,1+h,f/math.sqrt(1+h),0.]); P=[(0,1+h)]; dt=.002; A=lambda z:np.array([z[2],z[3],*(-z[:2]/np.hypot(*z[:2])**3)])
    for i in range(12000):
        a=A(z); b_=A(z+dt/2*a); c=A(z+dt/2*b_); d=A(z+dt*c); z=z+dt/6*(a+2*b_+2*c+d); i%12==0 and P.append((round(z[0],4),round(z[1],4)))
        if np.hypot(z[0],z[1])<1: return P,True,i*dt
        if i>400 and z[0]<0 and z[0]+dt*z[2]>=0 and z[1]>0: return P,False,i*dt
    return P,False,i*dt
O["orbit"]=[]
for f in(.45,.7,.86,1.): P,hit,tt=orbit(f); O["orbit"].append(dict(p=[[round(float(x),3),round(float(y),3)] for x,y in P],hit=hit)); print(f"  cannon at {f:.2f} x orbital speed: {'lands' if hit else 'never lands'}")
assert [z["hit"] for z in O["orbit"]]==[True,True,True,False]
# 3 moving walkway: 12 m floor, 40 m walkway, 8 m floor; walking 1.4 m/s, walkway 0.7 m/s, 12 s for the shoe
v,w,s=1.4,.7,12; f1,b1,f2=12,40,8; red=f1/v+s+b1/(v+w)+f2/v; t1=f1/v+2; x1=f1+2*(v+w); blue=t1+s+(f1+b1-x1-w*s)/(v+w)+f2/v
print(f"3 walkway: red (stops before) {red:.1f} s, blue (stops on it) {blue:.1f} s; saved {red-blue:.1f} s = {w*s/(v+w):.1f}; carried along {w*s:.1f} m while standing"); assert abs(red-blue-w*s/(v+w))<1e-9
O["walk"]=dict(v=v,w=w,s=s,f1=f1,b1=b1,f2=f2,red=[[0,0],[f1/v,f1],[f1/v+s,f1],[f1/v+s+b1/(v+w),f1+b1],[red,60]],blue=[[0,0],[f1/v,f1],[t1,x1],[t1+s,x1+w*s],[blue-f2/v,f1+b1],[blue,60]])
run=3.; print(f"  running {run} m/s for 10 s saves {(run-v)*10/v:.1f} s on the floor, {(run-v)*10/(v+w):.1f} s on the walkway"); assert (run-v)*10/v>(run-v)*10/(v+w)
# 4 wind: 500 miles there, 500 back, planes 500 mph, wind 250 mph
d,V=500,500; f=lambda w:(d/(V+w)*60,d/(V-w)*60); a_,b_=f(250); print(f"4 planes: still air {sum(f(0)):.0f} min; wind of 250: {a_:.0f} + {b_:.0f} = {a_+b_:.0f} min; wind of 100: {sum(f(100)):.0f} min"); assert round(a_)==40 and round(b_)==120 and all(sum(f(z))>120 for z in range(1,500))
O["wind"]=dict(still=[60,60],wind=[a_,b_])
# 5 rolling: a = g sin / (1 + c), c = 2/5 for a solid ball, 1 for a ring; size and mass cancel out
ac=lambda c,m,r:9.81*math.sin(math.radians(12))*m*r*r/(m*r*r+c*m*r*r); ball,ring=ac(.4,1,.1),ac(1,1,.1); print(f"5 rolling: ring takes {math.sqrt(ball/ring):.3f} x as long as the ball; forward share of the energy: ball {1/1.4:.0%}, ring {1/2:.0%}; marble and bowling ball differ by {abs(ac(.4,.005,.008)-ac(.4,6,.108)):.0e}")
assert ball>ring and abs(ac(.4,.005,.008)-ac(.4,6,.108))<1e-9 and all(ac(.4,.005,.008)>ac(1,m,z) for m in(.01,1,100) for z in(.01,.1,5)); O["ring"]=round(math.sqrt(ball/ring),4)
# 6 the bowl (upside-down cycloid): time to the bottom from any height, step by step
def fall(phi,n=20001):
    u=1-np.linspace(1,0,n)**2; f=phi*(1-u); p=np.c_[f+np.sin(f),-(1-np.cos(f))]; return slide(p,1)[0][-1]
B=[fall(z*math.pi) for z in(.93,.8,.6,.4,.22,.05)]; print("6 bowl, time to the bottom from 93, 80, 60, 40, 22, 5 % of the way up:",[round(float(z),4) for z in B],"formula",round(math.pi,4)); assert max(B)-min(B)<2e-3 and abs(B[0]-math.pi)<2e-3
def round_bowl(z,n=20001): u=1-np.linspace(1,0,n)**2; f=z*(1-u); return slide(np.c_[np.sin(f),-(1-np.cos(f))],1)[0][-1]
print(f"  in a round bowl it is not a tie: {round_bowl(1.4)/round_bowl(.3):.3f} x as long from high up"); assert round_bowl(1.4)>1.05*round_bowl(.3)
# 7 lifeguards: 90 m along the beach, 20 m of sand, 38 m of water, 4 m/s running, 2 m/s swimming
X,a,b,vr,vs=90,20,38,4,2; tm=lambda x:math.hypot(x,a)/vr+math.hypot(X-x,b)/vs; xs=X*a/(a+b); G=np.linspace(0,X,90001); xo=float(G[np.argmin([tm(z) for z in G])]); R7={n:(x,tm(x)) for n,x in(("A",xs),("B",X),("C",xo))}
for n,(x,t) in R7.items(): print(f"7 lifeguard {n}: into the water after {x:.1f} m, there after {t:.1f} s")
s1,s2=xo/math.hypot(xo,a),(X-xo)/math.hypot(X-xo,b); print(f"  sines {s1:.3f} and {s2:.3f}: ratio {s1/s2:.3f} = speed ratio, the law of refraction"); assert R7["C"][1]<R7["B"][1]<R7["A"][1] and abs(s1/s2-vr/vs)<.01
O["guard"]=dict(X=X,a=a,b=b,vr=vr,vs=vs,paths={n:[round(x,2),round(t,2)] for n,(x,t) in R7.items()})
# 8 boarding: 12 rows, 6 seats a row, one aisle, 72 people, as in Steffen & Hotchkiss (2012). One person per row fits in the aisle; 4.6 s for a bag,
# 1.4 s per row and 2.5 s per person who has to get up again reproduce all three measured times within 4 %
def board(order,r,mean=4.6,step=1.4,swap=2.5,log=False):
    """order: list of (row 0..11 from the front, seat 0..5); returns the time until everybody sits. Seats 0 1 2 | 3 4 5, 0 and 5 at the window"""
    n=len(order); goal=[a for a,_ in order]; pos=[-1]*n; free=[0.]*n; cell={}; sat=set(); nxt=0; ev=[[] for _ in order]; done=0; t=0.; st=np.maximum(1.,r.gamma(3,mean/3,n)); stow=[None]*n
    while done<n:
        for i in sorted((j for j in range(nxt) if pos[j]>=0),key=lambda j:-pos[j]):
            if t+1e-9<free[i]: continue
            if pos[i]==goal[i]:
                if stow[i] is None:
                    a,s=order[i]; k=sum((a,z) in sat for z in((1,2) if s==0 else (2,) if s==1 else (4,3) if s==5 else (3,) if s==4 else ())); stow[i]=[t,t+st[i]+swap*k]; free[i]=stow[i][1]
                else: sat.add(order[i]); del cell[pos[i]]; pos[i]=-2; done+=1
            elif pos[i]+1 not in cell: del cell[pos[i]]; pos[i]+=1; cell[pos[i]]=i; ev[i].append(round(t,2)); free[i]=t+step
        if nxt<n and 0 not in cell: pos[nxt]=0; cell[0]=nxt; ev[nxt].append(round(t,2)); free[nxt]=t+step; nxt+=1
        t+=.05
    end=max(z[1] for z in stow); return (end,ev,[[round(float(y),2) for y in z] for z in stow]) if log else end
seats=[(a,s) for a in range(12) for s in range(6)]; btf=[(a,s) for a in range(11,-1,-1) for s in(0,5,1,4,2,3)]
def rnd(r): return [seats[i] for i in r.permutation(72)]
def wma(r): return [z for g in((0,5),(1,4),(2,3)) for L in [[(a,s) for a in range(12) for s in g]] for z in [L[i] for i in r.permutation(len(L))]]
r=np.random.default_rng(72); K=[(board(btf,r),board(rnd(r),r),board(wma(r),r)) for _ in range(300)]; K=np.array(K); mm=lambda x:f"{int(x//60)}:{int(x%60):02d}"
print(f"8 boarding, 300 runs: perfect order {mm(K[:,0].mean())}, random {mm(K[:,1].mean())}, window first {mm(K[:,2].mean())}; random beats perfect order in {np.mean(K[:,1]<K[:,0]):.1%}, window first beats random in {np.mean(K[:,2]<K[:,1]):.1%}. Real test: 6:11, 4:44, 4:13")
assert np.mean(K[:,1]<K[:,0])>.97 and all(abs(a/b-1)<.05 for a,b in zip(K.mean(0),(371,284,253)))
for seed in range(400):   # show two typical runs: the first pair that lands within 3 s of the measured times
    r=np.random.default_rng(seed); o1,o2=btf,rnd(r); e1,ev1,s1_=board(o1,r,log=True); e2,ev2,s2_=board(o2,r,log=True)
    if abs(e1-371)<3 and abs(e2-284)<3: break
else: raise SystemExit("no typical pair")
o3=wma(r); e3,ev3,s3_=board(o3,r,log=True); print(f"  the boardings in the video (seed {seed}): {mm(e1)}, {mm(e2)}, window first {mm(e3)}"); assert e3<e2<e1
def busy(s,T): return float(np.mean([sum(a<=t<b for a,b in s) for t in np.arange(0,T,1.)]))
print(f"  people stowing at the same time, on average: {busy(s1_,e1):.1f} and {busy(s2_,e2):.1f}; at most {max(sum(a<=t<b for a,b in s1_) for t in np.arange(0,e1,1.))} and {max(sum(a<=t<b for a,b in s2_) for t in np.arange(0,e2,1.))}")
O["board"]=dict(order=dict(seat=[list(z) for z in o1],ev=ev1,stow=s1_,end=round(e1,2)),rand=dict(seat=[list(map(int,z)) for z in o2],ev=ev2,stow=s2_,end=round(e2,2)))
json.dump(O,open(D+"/runs.json","w"),separators=(",",":")); print("all numbers hold; runs.json",os.path.getsize(D+"/runs.json"),"bytes")
