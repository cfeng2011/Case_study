"""q04 "8 Ways Statistics Lie to You": every number in the script, computed or simulated. render.py reads runs.json, so the pictures show these very runs."""
import json,os,math,itertools
import numpy as np
D=os.path.dirname(os.path.abspath(__file__)); O={}
# 1 legs: an illustration (nobody has three), and the billionaire in the bar
legs=[2]*997+[1]*2+[0]; m=np.mean(legs); print(f"1 legs: average {m:.3f}; above average {np.mean(np.array(legs)>m):.1%}"); assert m<2
bar=[1e9]+[5e4]*99; print(f"  bar: average ${np.mean(bar):,.0f}"); assert np.mean(bar)>1e7
# 2 percent
assert 100*.5*1.5==75==100*1.5*.5; print("2 down 50 %, up 50 %: 75; other way round: 75; to recover from 50 you need +100 %")
# 3 bombers, my own model (not wartime data): hits land anywhere on the plane; a hit in an engine brings it down 9 times out of 10, a hit elsewhere 2 times out of 100
def shape():
    """top view, 1000 x 700: list of (kind, polygon)"""
    fus=[(500,20),(522,60),(530,140),(530,430),(515,640),(500,690),(485,640),(470,430),(470,140),(478,60)]
    wing=lambda s:[(500+s*30,210),(500+s*470,265),(500+s*475,310),(500+s*30,345)]
    tail=lambda s:[(500+s*12,585),(500+s*165,618),(500+s*165,650),(500+s*10,652)]
    eng=[(500+s*x-24,y,48,120) for s in(-1,1) for x,y in((150,170),(300,190))]
    return fus,[wing(-1),wing(1)],[tail(-1),tail(1)],eng
def inside(p,x,y):
    c=False
    for (x1,y1),(x2,y2) in zip(p,p[1:]+p[:1]):
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
    return c
fus,wings,tails,eng=shape(); r=np.random.default_rng(1943); pts=[]
while len(pts)<4000:
    x,y=r.uniform(20,980),r.uniform(15,695); E=any(a<=x<=a+w and b<=y<=b+h for a,b,w,h in eng)
    if E or any(inside(p,x,y) for p in [fus]+wings+tails): pts.append((x,y,E))
share=np.mean([p[2] for p in pts]); N=100; planes=[]; k=0
for i in range(N):
    n=int(r.poisson(3)); h=pts[k:k+n]; k+=n; planes.append((h,any(r.random()<(.9 if E else .02) for *_,E in h)))
back=[h for h,lost in planes if not lost]; A=[p for h,_ in planes for p in h]; B=[p for h in back for p in h]
f=lambda L:np.mean([p[2] for p in L]); print(f"3 bombers: engines are {share:.0%} of the surface; {N} planes, {len(back)} came back; hits in engines: all planes {f(A):.0%}, returned planes {f(B):.0%} ({len(B)} hits), lost planes {f([p for h,l in planes if l for p in h]):.0%}"); assert f(B)<f(A)/3
O["bomb"]=dict(shape=dict(fus=fus,wings=wings,tails=tails,eng=eng),lost=[int(l) for _,l in planes],all=[[round(x),round(y),int(E),int(l)] for h,l in planes for x,y,E in h],back=len(back),n=N)
# 4 kidney stones: Charig et al., BMJ 1986, open surgery and percutaneous nephrolithotomy
S=dict(blue=((81,87),(192,263)),yellow=((234,270),(55,80)))
for k,((a,b),(c,d)) in S.items(): print(f"4 {k}: small {a/b:.1%}, large {c/d:.1%}, together {(a+c)/(b+d):.1%} of {b+d}")
q=lambda k,i:S[k][i][0]/S[k][i][1]; T=lambda k:sum(x[0] for x in S[k])/sum(x[1] for x in S[k]); assert q("blue",0)>q("yellow",0) and q("blue",1)>q("yellow",1) and T("yellow")>T("blue")
assert [round(100*x) for x in (q("blue",0),q("yellow",0),q("blue",1),q("yellow",1),T("blue"),T("yellow"))]==[93,87,73,69,78,83]
# 5 twenty tests without any effect
p=1-.95**20; r=np.random.default_rng(20); X=r.random((200000,20))<.05; print(f"5 at least one false alarm in 20: {p:.2%}, simulated {X.any(1).mean():.2%}"); assert abs(p-.64)<.005
# 6 regression to the mean: 100 people roll two dice, twice
r=np.random.default_rng(2002); a=r.integers(1,7,(100,2)).sum(1); b=r.integers(1,7,(100,2)).sum(1); o=np.argsort(-a,kind="stable"); best,worst=o[:10],o[-10:]
print(f"6 dice: ten best {a[best].mean():.1f} then {b[best].mean():.1f}; ten worst {a[worst].mean():.1f} then {b[worst].mean():.1f}; everybody {a.mean():.1f} then {b.mean():.1f}"); assert b[best].mean()<a[best].mean()-2 and b[worst].mean()>a[worst].mean()+2
R=[(lambda x,y,s:(y[s[:10]].mean()<x[s[:10]].mean() and y[s[-10:]].mean()>x[s[-10:]].mean()))(x,y,np.argsort(-x,kind="stable")) for x,y in ((r.integers(1,7,(100,2)).sum(1),r.integers(1,7,(100,2)).sum(1)) for _ in range(2000))]; print(f"  same pattern in {np.mean(R):.1%} of 2,000 repeats"); assert np.mean(R)>.99
O["dice"]=dict(a=a.tolist(),b=b.tolist(),best=best.tolist(),worst=worst.tolist())
# 7 fifty voters, 10 columns x 5 rows, the top two rows are purple
P={(x,y) for x in range(10) for y in range(2)}; win=lambda g:sum(z in P for z in g)
rows=[[(x,y) for x in range(10)] for y in range(5)]; cols=[[(x,y) for x in(2*i,2*i+1) for y in range(5)] for i in range(5)]
def joined(g):
    g=set(g); s=[next(iter(g))]; seen={s[0]}
    while s:
        x,y=s.pop()
        for z in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if z in g and z not in seen: seen.add(z); s.append(z)
    return len(seen)==len(g)
M="""AAABBBBCCC
AAADBBECCC
AADDBBEECC
ADDDBBEEEC
ADDDDEEEEC""".split()     # purple's map, by hand: A, B, C win 6 to 4; D and E are packed with yellow, 9 to 1
pur=[[(x,y) for y in range(5) for x in range(10) if M[y][x]==k] for k in "ABCDE"]
print("7 votes: rows",[win(g) for g in rows],"columns",[win(g) for g in cols],"purple's map",[win(g) for g in pur],"| most districts 20 votes can win:",20//6)
assert sum(win(g)>5 for g in pur)==3 and sum(win(g)>5 for g in cols)==0 and sum(win(g)>5 for g in rows)==2 and all(len(g)==10 and joined(g) for g in pur+rows+cols) and 20//6==3
O["maps"]=dict(rows=rows,cols=cols,purple=pur)
# 8 friends: a network of 36 people that grows by "new people join popular people" (Barabasi-Albert, 2 links each)
def net(n=36,m=2,seed=8):
    r=np.random.default_rng(seed); E=[(0,1),(0,2),(1,2)]; deg=[2,2,2]
    for v in range(3,n):
        w=np.array(deg,float); t=r.choice(v,m,replace=False,p=w/w.sum()); E+=[(int(x),v) for x in t]; deg+=[m]; [deg.__setitem__(x,deg[x]+1) for x in t]
    return E,deg
def less(E,deg): nb=[[] for _ in deg]; [(nb[a].append(b),nb[b].append(a)) for a,b in E]; return [deg[i]<np.mean([deg[j] for j in nb[i]]) for i in range(len(deg))]
E_,deg=net(); L=less(E_,deg); big=[np.mean(less(*net(1000,3,s))) for s in range(5)]; print(f"8 friends: {sum(L)} of {len(L)} in the drawn network have fewer friends than their friends have on average; networks of 1,000 people: {np.mean(big):.0%}; Facebook, 721 million users: 92.7 % (Ugander et al. 2011)"); assert np.mean(L)>.6
def layout(n,E,it=900,seed=3):
    r=np.random.default_rng(seed); X=r.uniform(-1,1,(n,2)); k=1/math.sqrt(n)*1.25
    for i in range(it):
        d=X[:,None]-X[None]; q=np.maximum(np.hypot(d[...,0],d[...,1]),1e-3); F=(d/q[...,None]*(k*k/q)[...,None]).sum(1)
        for a,b in E: v=X[a]-X[b]; l=max(np.hypot(*v),1e-3); f=v*l/k; F[a]-=f; F[b]+=f
        F-=X*.9; m=np.maximum(np.hypot(F[:,0],F[:,1]),1e-9); X+=F/m[:,None]*np.minimum(m,.1*(1-i/it)+.002)[:,None]
    X-=X.min(0); return X/X.max(0)
O["net"]=dict(xy=layout(len(deg),E_).round(4).tolist(),edges=E_,deg=deg,less=[int(x) for x in L])
json.dump(O,open(D+"/runs.json","w")); print("all numbers hold")
