import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D]
from lib import *; import lib
import verify as V
E=Episode(D); at=E.at
IDX=np.unique(np.geomspace(5,V.N,200).astype(int)); CW=(np.cumsum(V.W)/np.arange(1,V.N+1))[IDX-1]*100; CR=np.zeros(len(IDX))
def find(cond):
    r=np.random.default_rng(1)
    while 1:
        p=r.permutation(100).tolist(); L=sorted(V.lens(p),reverse=True)
        if cond(L): return L
GOOD=find(lambda L:36<=L[0]<=44 and 4<=len(L)<=6); BAD=find(lambda L:60<=L[0]<=68 and 4<=len(L)<=6)
NUM=np.random.default_rng(5).permutation(100)+1
def box(c,x,y,s,lab,a=1,col=PANEL,op=None,lc=FG):
    rr(c,x-s/2,y-s/2,s,s,s*.14,col,a); text(c,str(lab) if op is None else str(op),x,y+s*.14,s*(.4 if op is None else .46),lc,a,800)
def grid(c,a,hl=()):
    for i in range(100):
        x,y=590+(i%10)*82,235+(i//10)*68; h=i in hl
        rr(c,x-34,y-28,68,56,9,YEL if h else PANEL,a); text(c,str(NUM[i] if h else i+1),x,y+11,30,BG if h else DIM,a,700)
def hook(c,t):
    k="hook"; text(c,"100 个囚犯  ·  100 个盒子",W/2,150,60,FG,e(t,0),700)
    o=at(k,"最多打开"); n=int(max(0,min(50,(t-o)/2*50))); order=np.random.default_rng(8).permutation(100)[:n]; grid(c,e(t,.2),set(order.tolist()))
    man(c,330,640,3,TEAL,e(t,at(k,"每人轮流"))); text(c,"找自己的号码",330,730,44,TEAL,e(t,at(k,"必须找到")),700)
    text(c,f"已开 {n}",1600,470,60,YEL,e(t,o),800); text(c,"最多 50 个",1600,545,44,DIM,e(t,o),600)
    text(c,"1 人失败",1600,680,56,RED,e(t,at(k,"只要有")),800); text(c,"= 全员处决",1600,755,56,RED,e(t,at(k,"全员处决")),800)
def naive(c,t):
    k="naive"; title(c,"随便开：每人 50%",t); s=at(k,"相当于"); n=int(max(0,min(100,(t-s)/2.6*100)))
    for i in range(100):
        x,y=330+(i%20)*66,270+(i//20)*66; on=i<n; c.drawCircle(x,y,26,P(YEL if on else PANEL,e(t,.3))); 
        if on: text(c,"正",x,y+10,28,BG,1,800)
    text(c,"½ × ½ × ½ × … 连乘 100 次",W/2,690,56,DIM,e(t,at(k,"一百个人")),600)
    z=e(t,at(k,"十的三十")); text(c,"≈ 1 / 10",W/2-40,850,130,RED,z,900); text(c,"30",W/2+275,795,70,RED,z,900)
CH=[(7,3),(3,8),(8,5),(5,7)]
def trick(c,t):
    k="trick"; title(c,"策略：跟着号码走",t); man(c,230,610,2.6,TEAL,e(t,.3)); text(c,"7 号",230,690,48,TEAL,e(t,.3),800)
    ts=[at(k,"先打开"),at(k,"里面写着"),at(k,"就接着"),at(k,"一路跟")]
    for i,(b,v) in enumerate(CH):
        x=560+i*330; a=e(t,ts[i]); op=e(t,ts[i]+.7); f=i==3
        text(c,f"{b} 号盒",x,400,44,DIM,a,700); rr(c,x-95,440,190,190,22,PANEL,a); rr(c,x-70,465,140,140,14,TEAL if f else YEL,op); text(c,str(v),x,570,100,BG,op,900)
        if i<3 and t>ts[i+1]: g=e(t,ts[i+1]); line(c,x+110,535,x+110+100*g,535,YEL,1,9); 
        if i<3: text(c,f"去 {v} 号",x+165,500,34,YEL,e(t,ts[i+1]),700)
    text(c,"找到自己！",1550,730,64,TEAL,e(t,ts[3]+1.2),900); text(c,"生还率 30% 以上",W/2,300,66,YEL,e(t,at(k,"三成以上")),800)
def ring(c,x,y,n,R,col,a=1,prog=1,lab=True):
    for j in range(n):
        th=-math.pi/2+2*math.pi*j/n; c.drawCircle(x+R*math.cos(th),y+R*math.sin(th),11 if n>35 or n<14 else 5,P(col if j<=prog*n else PANEL,a))
    if n>1: c.drawCircle(x,y,R,P(col,.35*a,4))
    if lab: text(c,str(n),x,y+(R*.17 if n>12 else 9),max(26,R*.5) if n>12 else 0.1,col,a,900)
def rings(c,L,cx,t,t0,bad):
    big=L[0]; ring(c,cx,430,big,190,RED if bad else TEAL,e(t,t0)); n=len(L)-1
    for i,m in enumerate(L[1:]):
        x=cx+(i-(n-1)/2)*150; R=min(62,8+m*4.2); ring(c,x,735,m,R if m>1 else 0,DIM,e(t,t0+.2+i*.12),1,False); text(c,str(m),x,835,34,DIM,e(t,t0+.2+i*.12),700)
def loop(c,t):
    k="loop"; title(c,"盒子会连成环",t); a=e(t,at(k,"会连成")); n=12; x,y,R=620,530,255; s=at(k,"从自己"); f=at(k,"遇到自己"); g=max(0,min(1,(t-s)/(f+.6-s)))
    for j in range(n):
        th=-math.pi/2+2*math.pi*j/n; box(c,x+R*math.cos(th),y+R*math.sin(th),84,NUM[j],a,YEL if t>s and j<=g*n else PANEL,None,BG if t>s and j<=g*n else FG)
    if t>s: th=-math.pi/2+2*math.pi*g; man(c,x+(R-105)*math.cos(th),y+(R-105)*math.sin(th)+35,1,TEAL)
    text(c,"起点 = 终点",x,y+15,40,TEAL,e(t,f),800)
    text(c,"环长 ≤ 50",1380,420,84,TEAL,e(t,f+.4),900); text(c,"一定找得到",1380,495,48,DIM,e(t,f+.4),600)
    b=at(k,"长度超过"); text(c,"环长 > 50",1380,660,84,RED,e(t,b),900); text(c,"盒子不够开",1380,735,48,DIM,e(t,b),600)
def key(c,t):
    k="key"; title(c,"超过 50 的环，最多只有一个",t); a,b=at(k,"没有它"),at(k,"有了它，")
    rings(c,GOOD,520,t,a-.2,False); rings(c,BAD,1400,t,b-.2,True); line(c,W/2,240,W/2,860,PANEL,1,4)
    text(c,"全员生还",520,905,56,TEAL,e(t,at(k,"所有人")),900); text(c,f"环上 {BAD[0]} 人一起失败",1400,905,56,RED,e(t,at(k,"环上的人")),900)
def sim(c,t):
    k="sim"; title(c,"模拟 20,000 次",t); curves(c,t,at(k,"成功率")+.6,[(CR,RED,"随便开  0%",at(k,"一次都")),(CW,TEAL,"沿环  31%",at(k,"百分之三"))],68,(0,20,40,60),"全员生还的比例",IDX,lambda v:f"{v}%")
def end(c,t):
    k="end"
    for i,(l,one,al,col,ts) in enumerate((("随便开",50,0,RED,.1),("沿环开",50,31,TEAL,.5))):
        y=300+i*300; a=e(t,ts); text(c,l,300,y+95,64,col,a,900)
        for j,(q,v,t2) in enumerate((("每个人",one,at(k,"成功的机会")),("全体",al,at(k,"大家的运气")))):
            yy=y+j*105; g=e(t,t2,.8); text(c,q,640,yy+48,40,DIM,a,600,"r"); rr(c,670,yy,max(8,900*v/50*g),68,10,DIM if j==0 else col,a); text(c,f"{v}%" if v or j==0 else "≈ 0",695+900*v/50*g,yy+52,52,FG,g,800,"l")
def thumb(c):
    text(c,"100个囚犯",55,170,130,FG,1,900,"l"); text(c,"全员活下来？",55,320,110,FG,1,900,"l"); text(c,"0% → 31%",55,540,175,YEL,1,900,"l")
    n=14
    for j in range(n): th=2*math.pi*j/n; box(c,1070+130*math.cos(th),230+130*math.sin(th),46,NUM[j],1,TEAL,None,BG)
    for i in range(16): man(c,50+i*79,700,1.15,TEAL)
E.cli(dict(hook=hook,naive=naive,trick=trick,loop=loop,key=key,sim=sim,end=end),thumb)
