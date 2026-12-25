import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D]
from lib import *; import lib
import verify as V
E=Episode(D); at=E.at

r0=np.random.default_rng(3); SEL=r0.choice(V.N,60,replace=False); PA=np.log10(np.concatenate([np.ones((60,1)),V.A[SEL]],1)); PB=np.log10(np.concatenate([np.ones((60,1)),V.B[SEL]],1))
def coin(c,x,y,s,h,a=1): c.drawCircle(x,y,60*s,P(YEL if h else "#5B6B8F",a)); text(c,"正" if h else "反",x,y+21*s,58*s,BG if h else FG,a,900)
def stack(c,x,y,v,a,col=YEL,w=150):
    """每枚=10元，竖着摞"""
    n=v/10
    for i in range(int(math.ceil(n))): h=min(1,n-i); rr(c,x-w/2,y-(i+h)*26,w,24*h,7,col,a)
def hook(c,t):
    k="hook"; title(c,"抛一次硬币，押上全部",t)
    for i,(h,l,col,ph) in enumerate(((1,"+50%",TEAL,"正面"),(0,"−40%",RED,"反面"))): a=e(t,at(k,ph)); x=560+i*800; coin(c,x-150,420,1.7,h,a); text(c,l,x+140,460,110,col,a,900)
    text(c,"平均每轮  +5%",W/2,680,90,YEL,e(t,at(k,"每一轮")),900); text(c,"连玩 100 轮？",W/2,820,72,FG,e(t,at(k,"连玩")),800)
def answer(c,t):
    k="answer"; a,b=at(k,"平均变成"),at(k,"大约百分"); text(c,"平均",520,280,60,DIM,e(t,a),700); text(c,"131 倍",520,450,150,YEL,e(t,a),900); text(c,"亏钱的人",1400,280,60,DIM,e(t,b),700); text(c,"86%",1400,450,150,RED,e(t,b),900)
    for i in range(100):
        x=260+(i%25)*58; y=600+(i//25)*70; g=e(t,at(k,"可是真")+i*.008); q=i<86 and t>b; c.drawCircle(x,y-16,10,P(RED if q else TEAL,g)); rr(c,x-10,y-3,20,30,9,RED if q else TEAL,g)
def two(c,t):
    k="two"; title(c,"一赢一输，等于亏一成",t)
    for r,(vs,ls,ps) in enumerate((((100,150,90),("赢 +50%","输 −40%"),("一百块","变成一百五","剩下九十")),((100,60,90),("输 −40%","赢 +50%"),("先输后赢","先输后赢","也是九十")))):
        x0=260+r*880; 
        for i,v in enumerate(vs):
            a=e(t,at(k,ps[i])+(.45 if r and i==1 else 0)); x=x0+i*270; stack(c,x,760,v,a,YEL if v==100 else RED if v==90 else DIM); text(c,f"{v}",x,825,56,RED if v==90 else FG,a,800)
            if i: text(c,ls[i-1],x-135,300,40,DIM,a,700)
    line(c,W/2,260,W/2,840,PANEL,1,4)
def mult(c,t):
    k="mult"; title(c,"钱是乘出来的",t); text(c,"1.5 × 0.6 = 0.9",W/2,300,100,YEL,e(t,at(k,"一点五")),900); s=at(k,"就是连乘"); n=int(max(0,min(50,(t-s)/2*50)))
    if t>at(k,"一百轮里"):
        for i in range(51): v=.9**i; rr(c,300+i*26,800-400*v,20,max(3,400*v),4,(RED if i<=n else PANEL),1)
        text(c,"100 元",310,385,40,DIM,1,700); text(c,"每一赢一输为一步，共 50 步",970,860,36,DIM,1,500)
    text(c,"≈ 0.5 元",1500,640,110,RED,e(t,at(k,"只剩五毛")),900)
def paths(c,PP,t,t1,x,y,w,h,lo,hi):
    n=max(2,int(101*min(1,max(0,t)/t1))); Y=lambda v:y+h*(hi-max(lo,min(hi,v)))/(hi-lo)
    for v in range(lo,hi+1,2): line(c,x,Y(v),x+w,Y(v),PANEL,1,2); text(c,{-4:"1 分",-2:"1 元",0:"100 元",2:"1 万",4:"100 万"}.get(v,""),x-18,Y(v)+12,32,DIM,1,500,"r")
    line(c,x,Y(0),x+w,Y(0),DIM,1,4)
    for p in PP:
        q=skia.Path(); q.moveTo(x,Y(p[0])); [q.lineTo(x+w*i/100,Y(p[i])) for i in range(1,n)]; c.drawPath(q,P(TEAL if p[-1]>0 else RED,.55,3))
def who(c,t):
    k="who"; title(c,"60 个人的 100 轮（对数刻度）",t); paths(c,PA,t-.3,4.5,360,230,900,620,-4,4); text(c,"低于 1 分的，都画在最底下",810,900,32,DIM,1,500); a=e(t,at(k,"最富的")); b=e(t,at(k,"九成半"))
    text(c,"10 万人里",1590,340,46,DIM,a,600); text(c,"最富的 1%",1590,430,72,TEAL,a,900); text(c,"拿走",1590,520,46,DIM,b,600); text(c,f"{round(V.TOP*100)}%",1590,680,150,YEL,b,900); text(c,"的钱",1590,760,46,DIM,b,600)
def fix(c,t):
    k="fix"; s=at(k,"每次只押"); title(c,"同一枚硬币，每次只押 1/4",t); paths(c,PB,t-s,4,360,230,900,620,-4,4); text(c,"赚钱的人",1590,400,56,DIM,e(t,at(k,"大约七成")),700); text(c,"69%",1590,570,160,TEAL,e(t,at(k,"大约七成")),900); text(c,"全押时：14%",1590,660,46,RED,e(t,at(k,"硬币没变")),700)
def end(c,t):
    k="end"; text(c,"平均赚钱",W/2,370,110,YEL,e(t,.1),900); text(c,"≠ 你会赚钱",W/2,520,110,FG,e(t,at(k,"和你会")),900); a=at(k,"平均数属于"); man(c,W/2,800,2.4,TEAL,e(t,at(k,"只能活")))
    for i in range(26): x=180+i*62.4; (abs(x-W/2)>60) and man(c,x,800,1.1,DIM,.6*e(t,a+i*.02))
def thumb(c):
    text(c,"每轮赚5%",55,190,150,YEL,1,900,"l"); text(c,"86%的人",55,390,150,RED,1,900,"l"); text(c,"亏钱？",55,590,170,FG,1,900,"l"); coin(c,1070,200,2.2,1); coin(c,1070,510,2.2,0)
E.cli(dict(hook=hook,answer=answer,two=two,mult=mult,who=who,fix=fix,end=end),thumb)
