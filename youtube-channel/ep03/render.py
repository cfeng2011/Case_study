import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D]
from lib import *; import lib
import verify as V
E=Episode(D); at=E.at
IDX=np.unique(np.geomspace(5,V.N,260).astype(int)); cm=lambda w:(np.cumsum(w)/np.arange(1,V.N+1))[IDX-1]; C1,C2=cm(V.HT),cm(V.HH)
def coin(c,x,y,s,h,a=1):
    c.drawCircle(x,y,60*s,P(YEL if h else "#5B6B8F",a)); c.drawCircle(x,y,50*s,P(BG,.25*a,4*s)); text(c,"正" if h else "反",x,y+21*s,58*s,BG if h else FG,a,900)
def row(c,x,y,seq,t,t0,dt=.45,s=1):
    for i,h in enumerate(seq): coin(c,x+i*145*s,y-60*(1-e(t,t0+i*dt,.3)),s,h,e(t,t0+i*dt,.2))
def heads(c,t):
    text(c,"你",250,410,90,RED,e(t,.1),900); text(c,"我",250,710,90,TEAL,e(t,.1),900)
def hook(c,t):
    k="hook"; title(c,"谁抛得更少？",t); heads(c,t)
    for y,q,ph in ((375,(1,1),"连续两个"),(675,(1,0),"先正后反")):
        a=at(k,ph); text(c,"等到",430,y+20,48,DIM,e(t,a),600); coin(c,620,y,1.2,q[0],e(t,a)); coin(c,780,y,1.2,q[1],e(t,a+.3))
    s=at(k,"平均下来")
    for y in (375,675): text(c,"平均 ? 次",1350,y+35,100,FG,e(t,s),800)
def guess(c,t):
    k="guess"; title(c,"概率一样，等待不一样",t)
    for i,(q,col,n,ph) in enumerate((((1,0),TEAL,4,"平均要抛四次"),((1,1),RED,6,"平均要抛六次"))):
        y=370+i*300; ts=at(k,ph); coin(c,360,y,1.2,q[0],e(t,.2)); coin(c,520,y,1.2,q[1],e(t,.4)); text(c,"概率 1/4",780,y+20,60,DIM,e(t,at(k,"概率都是")),700)
        for j in range(n): rr(c,1000+j*88,y-38,76,76,12,col,e(t,ts+j*.09))
        text(c,f"{n} 次",1000+n*88+90,y+25,72,col,e(t,ts+.5),900)
def lane(c,t,k,who,col,evs,y=480):
    """evs: (时刻, 硬币, 标记)"""
    text(c,who,250,y+30,100,col,e(t,.1),900)
    for i,(ts,h,lab,lc) in enumerate(evs): coin(c,520+i*250,y-50*(1-e(t,ts,.3)),1.45,h,e(t,ts,.2)); text(c,lab,520+i*250,y+160,40,lc,e(t,ts+.3),700)
def mine(c,t):
    k="mine"; title(c,"我：失手了，还剩一个「正」",t); a,b,d=at(k,"我先等来"),at(k,"又是正面"),at(k,"接着等")
    lane(c,t,k,"我",TEAL,[(a,1,"有一个正",TEAL),(b,1,"没等到反",DIM),(d+.5,0,"等到了！",YEL)])
    g=e(t,at(k,"手里还是")); rr(c,665,370,210,310,24,TEAL,g,6); text(c,"手里还是有一个「正」",770,780,54,TEAL,g,800)
def yours(c,t):
    k="yours"; title(c,"你：失手了，从零开始",t); a,b=at(k,"你等的是"),at(k,"一旦来了")
    lane(c,t,k,"你",RED,[(a,1,"有一个正",RED),(b,0,"没等到正",DIM)]); z=at(k,"前功尽弃"); g=e(t,z)
    if t>z: line(c,440,400,440+410*g,560,RED,1,14)
    text(c,"进度清零",1350,470,110,RED,g,900); text(c,"重新等第一个「正」",1350,570,52,DIM,e(t,at(k,"从头开始")),600)
def calc(c,t):
    k="calc"; title(c,"算账",t); q="我的账是"; r="你的账是"; a,b=at(k,q),at(k,r); A=[at(k,"平均两次，再"),at(k,"平均两次，一共"),at(k,"一共四次")]; B=[at(k,"要两次"),at(k,"再赌一次"),at(k,"一轮三次"),at(k,"平均要赌两轮"),at(k,"一共六次")]
    text(c,"我",230,410,90,TEAL,e(t,a),900)
    for i,(l,w,ts) in enumerate((("等正  2 次",2,A[0]),("等反  2 次",2,A[1]))): rr(c,360+i*370,325,355,120,14,TEAL,e(t,ts)); text(c,l,537+i*370,405,54,BG,e(t,ts),800)
    text(c,"= 4 次",1500,415,100,YEL,e(t,A[2]),900,"l")
    text(c,"你",230,690,90,RED,e(t,b),900)
    for r_ in (0,1):
        y=565+r_*140; tt=(B[0],B[1]) if r_==0 else (B[3],B[3]+.2); rr(c,360,y,355,120,14,RED,e(t,tt[0])); text(c,"等正  2 次",537,y+80,54,BG,e(t,tt[0]),800); rr(c,730,y,177,120,14,"#C9483D",e(t,tt[1])); text(c,"赌 1 次",818,y+78,44,FG,e(t,tt[1]),800)
        text(c,f"第 {r_+1} 轮  3 次",950,y+78,48,DIM,e(t,B[2] if r_==0 else B[3]+.3),700,"l")
    text(c,"= 6 次",1500,715,100,YEL,e(t,B[4]),900,"l")
def sim(c,t):
    k="sim"; title(c,"各模拟 200,000 局",t); curves(c,t,at(k,"平均六次")+.4,[(C1,TEAL,"正反  4 次",at(k,"平均四次")),(C2,RED,"正正  6 次",at(k,"平均六次"))],9,(0,2,4,6,8),"平均抛掷次数",IDX)
def twist(c,t):
    k="twist"; title(c,"同一枚硬币，比谁先到",t); row(c,330,400,(0,0,1),t,at(k,"如果我们"),.5,1.1); f=at(k,"第一个正面"); rr(c,570,315,160,170,22,YEL,e(t,f),6); text(c,"第一个「正」",650,560,44,YEL,e(t,f),700)
    d=at(k,"下一抛"); line(c,770,400,900,310,DIM,e(t,d),7); line(c,770,400,900,520,DIM,e(t,d),7); coin(c,980,300,1.1,1,e(t,d)); coin(c,980,530,1.1,0,e(t,d))
    text(c,"你赢  50%",1090,325,72,RED,e(t,d+.4),900,"l"); text(c,"我赢  50%",1090,555,72,TEAL,e(t,d+.4),900,"l"); text(c,"胜率一半一半",W/2,780,84,YEL,e(t,at(k,"胜率却是")),900)
def end(c,t):
    k="end"; text(c,"同样的概率",W/2,360,100,FG,e(t,.1),900); text(c,"≠ 同样的等待",W/2,500,100,YEL,e(t,at(k,"不等于")),900); a=at(k,"失手之后")
    text(c,"我失手后：还有",600,700,54,TEAL,e(t,a),700,"c"); coin(c,850,682,.8,1,e(t,a)); text(c,"你失手后：什么都没有",1320,700,54,RED,e(t,a+.4),700)
def thumb(c):
    coin(c,170,190,1.9,1); coin(c,410,190,1.9,1); text(c,"6次",570,250,170,RED,1,900,"l"); coin(c,170,450,1.9,1); coin(c,410,450,1.9,0); text(c,"4次",570,510,170,TEAL,1,900,"l"); text(c,"概率一样，为什么？",55,670,95,YEL,1,900,"l"); text(c,"?",1090,470,380,YEL,1,900)
E.cli(dict(hook=hook,guess=guess,mine=mine,yours=yours,calc=calc,sim=sim,twist=twist,end=end),thumb)
