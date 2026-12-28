"""第二期问答“8 个听起来公平的赌局”：每个数字都有精确值和模拟。render.py 会读取 runs.json 里的真实模拟结果。"""
import json,math,os,random
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
R=np.random.default_rng(2027); D=os.path.dirname(os.path.abspath(__file__)); O={}
def keep(k,w):
    """把一串真实胜负压成累计比例，画面里的计数器照着它走"""
    w=np.asarray(w,float); N=len(w); i=np.unique(np.geomspace(4,N,220).astype(int)); O[k]=dict(n=i.tolist(),p=[round(float(x),5) for x in (np.cumsum(w)/np.arange(1,N+1))[i-1]])
def cards(N=2_040_000):
    c=np.array([[1,1],[0,0],[1,0]]); k=R.integers(0,3,N); s=R.integers(0,2,N); m=c[k,s]==1; o=c[k,1-s][m][:10**6]; keep("cards",o); return o.mean(),F(2,3),len(o)
def run6(N=200_000,n=100,L=6):
    f=R.integers(0,2,(N,n)); r=np.ones(N,int); m=r.copy()
    for i in range(1,n): r=np.where(f[:,i]==f[:,i-1],r+1,1); m=np.maximum(m,r)
    p=[F(0)]*L; p[1]=F(1)                     # 精确：p[j]=当前连续 j 次、还没到 L
    for i in range(1,n): q=[F(0)]*L; q[1]=sum(p[1:])/2; [q.__setitem__(j,p[j-1]/2) for j in range(2,L)]; p=q
    return (m>=L).mean(),1-sum(p),(n-L+1)
def santa(n,N): p=np.argsort(R.random((N,n)),1); return (p==np.arange(n)).any(1).mean(),float(1-sum(F((-1)**i,math.factorial(i)) for i in range(min(n,25)+1)))
DICE=dict(A=[4,4,4,4,0,0],B=[3]*6,C=[6,6,2,2,2,2],D=[5,5,5,1,1,1])
def dice():
    beat={a+b:F(sum(x>y for x in DICE[a] for y in DICE[b]),36) for a in DICE for b in DICE if a!=b}
    best={a:max((beat[b+a],b) for b in DICE if b!=a) for a in DICE}; tie=[(a,b) for a in DICE for b in DICE if a<b and set(DICE[a])&set(DICE[b])]; return best,tie
def stp(N=10**6): x=2.0**np.random.default_rng(11).geometric(.5,N); return (x>20).mean(),F(1,16),x.mean(),x.max(),(x==2).mean()
def six8(N=400_000):
    p6=p8=F(5,36); p7=F(6,36)
    @lru_cache(None)
    def w(a,b,s):   # 已见 6、已见 8、7 的次数 → 你赢的概率
        if a and b: return F(1)
        if s==2: return F(0)
        go=p7*w(a,b,s+1)+(0 if a else p6*w(1,b,s))+(0 if b else p8*w(a,1,s)); return go/(p7+(0 if a else p6)+(0 if b else p8))
    win=half=0; r=random.Random(5); W=[]
    for _ in range(N):
        a=b=s=0; first=None
        while True:
            x=r.randint(1,6)+r.randint(1,6)
            if x==6: a=1
            elif x==8: b=1
            elif x==7: s+=1
            if first is None and x in(6,7,8): first=x!=7; half+=first
            if a and b: win+=1; W.append(1); break
            if s==2: W.append(0); break
    keep("six8",W); return win/N,w(0,0,0),half/N,F(10,16)
def penney(N=200_000):
    r=random.Random(6); w=0; W=[]; P=[a+b+c for a in "HT" for b in "HT" for c in "HT"]
    for _ in range(N):
        s=""
        while s[-3:] not in("HHH","THH"): s+=r.choice("HT")
        w+=s[-3:]=="THH"; W.append(s[-3:]=="THH")
    def odds(a,b):   # Conway：b 先于 a 出现的概率
        c=lambda x,y:sum(2**(k-1) for k in(1,2,3) if x[-k:]==y[:k]); return F(c(a,a)-c(a,b),(c(a,a)-c(a,b))+(c(b,b)-c(b,a)))
    keep("penney",W); best={a:max((odds(a,b),b) for b in P if b!=a) for a in P}; O["best"]=[(a,v[1],str(v[0])) for a,v in best.items()]; return w/N,best["HHH"],min(v[0] for v in best.values())
def red(N=100_000):
    """十种喊“现在”的策略；一直不喊就算最后一张"""
    d=np.argsort(R.random((N,52)),1)<26; gone=np.cumsum(d,1); left_r=26-np.concatenate([np.zeros((N,1),int),gone[:,:-1]],1); left=52-np.arange(52); lead=2*left_r-left   # 翻第 i 张之前，剩余红减剩余黑
    def at(mask): i=np.where(mask.any(1),mask.argmax(1),51); return float(d[np.arange(N),i].mean())
    I=np.arange(52); S=[("say it at once",np.tile(I==0,(N,1))),("after 10 cards",np.tile(I==10,(N,1))),("after 26 cards",np.tile(I==26,(N,1))),("the last card",np.tile(I==51,(N,1))),("red leads by 1",lead>=1),("red leads by 2",lead>=2),("red leads by 3",lead>=3),("red leads by 5",lead>=5),("after two blacks",np.concatenate([np.zeros((N,2),bool),~d[:,:-2]&~d[:,1:-1]],1)),("60% red left",left_r/left>=.6)]
    reach=float((lead>=3).any(1).mean()); return [(n,at(m)) for n,m in S],reach
if __name__=="__main__":
    print("1 三张卡 另一面也红",cards()); print("2 百次里连续 6 次",*map(float,run6()))
    print("3 抽名字",santa(10,400_000),santa(100,60_000),santa(1000,4000)); print("4 怪骰子",dice()); print("5 圣彼得堡",stp()); print("6 六和八对两个七",*map(float,six8())); print("7 抛三次",penney()); s,reach=red(); print("8 喊红",*s,sep="\n   "); print("   剩余红曾领先 3 张的比例",reach)
    O["red"]=s
    # 断言：旁白里说到的每个数字
    from itertools import product
    q=[a+b for a,b in product(range(1,7),repeat=2)]; assert q.count(6)+q.count(8)==10 and q.count(7)==6
    assert round(sum(min(2**n,10**6)/2**n for n in range(1,200)))==21 and 2**19<10**6<2**20
    assert abs(santa(10,400_000)[0]-santa(1000,4000)[0])<.03 and 2*float(six8()[1])-1>2/38
    r2=np.argsort(np.random.default_rng(9).random((200_000,52)),1)<26; g=np.cumsum(r2,1); L=2*(26-np.concatenate([np.zeros((200_000,1),int),g[:,:-1]],1))-(52-np.arange(52)); ok=(L>=1).any(1)
    print("红多于黑的时刻从不出现",1-ok.mean(),1/27,"此时最后一张是红的比例",r2[~ok,51].mean()); assert abs(1-ok.mean()-1/27)<.002 and not r2[~ok,51].any()
    assert all(round(v*100)==50 for _,v in s)
    json.dump(O,open(D+"/runs.json","w"))
