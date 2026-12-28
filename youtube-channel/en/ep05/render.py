import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D+"/../../ep05"]
from enlib import *; import lib
import verify as V
E=Episode(D); at=E.at

r0=np.random.default_rng(3); SEL=r0.choice(V.N,60,replace=False); PA=np.log10(np.concatenate([np.ones((60,1)),V.A[SEL]],1)); PB=np.log10(np.concatenate([np.ones((60,1)),V.B[SEL]],1))
def coin(c,x,y,s,h,a=1): c.drawCircle(x,y,60*s,P(YEL if h else "#5B6B8F",a)); text(c,"H" if h else "T",x,y+21*s,58*s,BG if h else FG,a,900)
def spin(c,x,y,s,t,a=1,w=6.5): q=math.cos(w*t); c.save(); c.translate(x,y-40*abs(math.sin(w*t/2))); c.scale(max(.05,abs(q)),1); coin(c,0,0,s,q>0,a); c.restore()
def stack(c,x,y,v,a,col=YEL,w=150):
    """每枚=10元，竖着摞"""
    n=v/10
    for i in range(int(math.ceil(n))): h=min(1,n-i); rr(c,x-w/2,y-(i+h)*26,w,24*h,7,col,a)
def hook(c,t):
    k="hook"; title(c,"Flip a coin, bet everything",t+1); h0=at(k,"Heads"); t<h0 and spin(c,W/2,500,3,t+.4,1-e(t,h0-.25,.25))
    for i,(h,l,col,ph) in enumerate(((1,"+50%",TEAL,"Heads"),(0,"−40%",RED,"Tails"))): a=e(t,at(k,ph)); x=560+i*800; coin(c,x-150,420,1.7,h,a); text(c,l,x+140,460,110,col,a,900)
    text(c,"average per round:  +5%",W/2,680,90,YEL,e(t,at(k,"that's a five")),900); text(c,"100 rounds in a row?",W/2,820,72,FG,e(t,at(k,"a hundred times")),800)
def answer(c,t):
    k="answer"; a,b=at(k,"the average result"),at(k,"about eighty"); q=1-e(t,at(k,"But sit")-.2,.35)
    if q>0:   # 平均值的增长曲线
        n=max(2,int(101*min(1,max(0,t-.1)/(a+.3)))); X=lambda i:850+8.4*i; Y=lambda i:800-560*1.05**i/131.5; p=skia.Path(); p.moveTo(X(0),Y(0)); [p.lineTo(X(i),Y(i)) for i in range(1,n)]; line(c,850,803,1690,803,DIM,q,4); c.drawPath(p,P(YEL,q,11)); c.drawCircle(X(n-1),Y(n-1),16,P(YEL,q)); text(c,"100 rounds",1690,860,40,DIM,q,600,"r"); text(c,"the average player's money",850,860,40,DIM,q,600,"l")
    text(c,"average result",520,280,60,DIM,e(t,a),700); text(c,"131×",520,450,150,YEL,e(t,a),900); text(c,"people who lose money",1400,280,60,DIM,e(t,b),700); text(c,"86%",1400,450,150,RED,e(t,b),900)
    for i in range(100):
        x=260+(i%25)*58; y=600+(i//25)*70; g=e(t,at(k,"But sit")+i*.008); q=i<86 and t>b; c.drawCircle(x,y-16,10,P(RED if q else TEAL,g)); rr(c,x-10,y-3,20,30,9,RED if q else TEAL,g)
def two(c,t):
    k="two"; title(c,"One win and one loss costs you 10%",t)
    for r,(vs,ls,ps) in enumerate((((100,150,90),("win +50%","lose −40%"),("a hundred dollars","a hundred and fifty","down to ninety")),((100,60,90),("lose −40%","win +50%"),("Lose first","Lose first","Also ninety")))):
        x0=260+r*880; 
        for i,v in enumerate(vs):
            a=e(t,.1 if (r,i)==(0,0) else at(k,"Now try it") if (r,i)==(1,0) else at(k,ps[i])+(.45 if r and i==1 else 0)); x=x0+i*270; stack(c,x,760,v,a,YEL if v==100 else RED if v==90 else DIM); text(c,f"${v}",x,825,56,RED if v==90 else FG,a,800)
            if i: text(c,ls[i-1],x-135,300,40,DIM,a,700)
        text(c,"−10%",x0+540,480,72,RED,e(t,at(k,"It costs")+r*.15),900)
    line(c,W/2,260,W/2,840,PANEL,1,4)
def mult(c,t):
    k="mult"; title(c,"This money multiplies",t); q=1-e(t,at(k,"One point five")-.4,.3)
    if q>0: text(c,"+50%  −  40%  =  +10% ?",W/2,520,120,FG,q,900); strike(c,245,1670,480,t,at(k,"It doesn't add")+.1)
    text(c,"1.5 × 0.6 = 0.9",W/2,300,100,YEL,e(t,at(k,"One point five")),900); s=at(k,"you multiply"); n=int(max(0,min(50,(t-s)/2*50)))
    if t>at(k,"With fifty"):
        for i in range(51): v=.9**i; rr(c,300+i*26,800-400*v,20,max(3,400*v),4,(RED if i<=n else PANEL),1)
        text(c,"$100",310,385,40,DIM,1,700); text(c,"each step is one win and one loss, 50 steps",970,860,36,DIM,1,500)
    text(c,"≈ 50¢",1500,640,110,RED,e(t,at(k,"about fifty cents")),900)
def paths(c,PP,t,t1,x,y,w,h,lo,hi):
    n=max(2,int(101*min(1,max(0,t)/t1))); Y=lambda v:y+h*(hi-max(lo,min(hi,v)))/(hi-lo)
    for v in range(lo,hi+1,2): line(c,x,Y(v),x+w,Y(v),PANEL,1,2); text(c,{-4:"1¢",-2:"$1",0:"$100",2:"$10k",4:"$1M"}.get(v,""),x-18,Y(v)+12,32,DIM,1,500,"r")
    line(c,x,Y(0),x+w,Y(0),DIM,1,4)
    for p in PP:
        q=skia.Path(); q.moveTo(x,Y(p[0])); [q.lineTo(x+w*i/100,Y(p[i])) for i in range(1,n)]; c.drawPath(q,P(TEAL if p[-1]>0 else RED,.55,3))
def who(c,t):
    k="who"; title(c,"60 players, 100 rounds (log scale)",t); paths(c,PA,t-.3,4.5,360,230,900,620,-4,4); text(c,"anything below 1¢ is drawn at the bottom",810,900,32,DIM,1,500); a=e(t,at(k,"The richest")); b=e(t,at(k,"more than ninety"))
    text(c,"out of 100,000 players",1590,340,46,DIM,a,600); text(c,"richest 1%",1590,430,72,TEAL,a,900); text(c,"hold",1590,520,46,DIM,b,600); text(c,f"{round(V.TOP*100)}%",1590,680,150,YEL,b,900); text(c,"of the money",1590,760,46,DIM,b,600)
def fix(c,t):
    k="fix"; s=at(k,"Bet only"); title(c,"Same coin, bet only 1/4 each time",t); paths(c,PB,t-s,4,360,230,900,620,-4,4); text(c,"come out ahead",1590,400,56,DIM,e(t,at(k,"about sixty")),700); text(c,"69%",1590,570,160,TEAL,e(t,at(k,"about sixty")),900); text(c,"betting it all: 14%",1590,660,46,RED,e(t,at(k,"The coin")),700)
def end(c,t):
    k="end"; text(c,"The average goes up.",W/2,370,110,YEL,e(t,.1),900); text(c,"Most people go down.",W/2,520,110,FG,e(t,at(k,"while most")),900); a=at(k,"That average"); man(c,W/2,800,2.4,TEAL,e(t,at(k,"And you only")))
    for i in range(26): x=180+i*62.4; (abs(x-W/2)>60) and man(c,x,800,1.1,DIM,.6*e(t,a+i*.02))
def thumb(c):
    text(c,"+5% a round.",55,190,130,YEL,1,900,"l"); text(c,"86% of players",55,390,118,RED,1,900,"l"); text(c,"lose.",55,590,190,FG,1,900,"l"); coin(c,1112,200,2.1,1); coin(c,1112,505,2.1,0)
E.snd("answer",at("answer","about eighty"),"ding"); E.snd("mult",at("mult","about fifty cents"),"pop"); E.snd("fix",at("fix","about sixty"),"ding")
E.cli(dict(hook=hook,answer=answer,two=two,mult=mult,who=who,fix=fix,end=end),thumb)
