import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/.."]
from vlib import *; import lib
E=Short(D,[("ten","10"),("two hundred thousand","200,000"),("twenty-six","26"),("five","5")]); at=E.at
rng=np.random.default_rng(42); N=200_000
T=np.concatenate([[0],np.cumsum(rng.exponential(10,N))]); x=rng.uniform(0,T[-1],N); i=np.searchsorted(T,x,side="right"); W1=T[i]-x
assert abs(W1.mean()-10)<.1
IDX=np.unique(np.geomspace(5,N,260).astype(int)); M=(np.cumsum(W1)/np.arange(1,N+1))[IDX-1]
UN=np.array([4,2,21,3,8,26,2,14]); UE=np.concatenate([[0],np.cumsum(UN)]).astype(float); DART=np.random.default_rng(11).uniform(0,80,40)
LONG=[any(UE[i]<=m<UE[i+1] and UN[i]>12 for i in range(8)) for m in DART]; NL=sum(LONG)
def sign(c,x,y,s,a=1,g=1180):
    c.save(); c.translate(x,y); c.scale(s,s); line(c,0,60,0,(g-y)/s,DIM,a,20); rr(c,-300,-190,600,290,34,YEL,a)
    text(c,"BUS",0,-105,64,BG,a,900); text(c,"every 10 min",0,-10,82,BG,a,900); text(c,"on average",0,60,54,BG,a,700); c.restore()
def ground(c): line(c,60,1180,1020,1180,DIM,1,8)
def hook(c,t):
    k="hook"; q=at(k,"How long"); ground(c); z=1+.06*math.sin(math.pi*min(1,max(0,(t-q)/.4)))
    bus(c,-170+(1420*max(0,t+.18)/2.1)**1.02,1176,2.5,RED); sign(c,320,720,.86); b=e(t,at(k,"You show"),.7); man(c,1200-400*b,1180,3.4,TEAL,1)
    head(c,"How long will\nyou wait?",t,-1,YEL,340,112*z); countdown(c,t,E.cd,800,745,118)
def answer(c,t):
    k="answer"; n=at(k,"Nope"); r=at(k,"it's ten"); ground(c); man(c,800,1180,3.4)
    head(c,"Your average wait",t,-1,DIM,330,72)
    if t<r: 
        big(c,"5 min",CX,640,250,FG,t,-.05); line(c,230,560,230+620*e(t,n,.25),560,RED,1 if t>n else 0,26)
    else: big(c,"10 min",CX,640,270,YEL,t,r)
    text(c,"if buses come at random",CX,790,58,DIM,e(t,at(k,"If the")),700); bus(c,-200+560*e(t,at(k,"If the"),1.1),1176,2.7,RED)
Y0,YH=400,790; py=lambda m:Y0+YH*m/80
def why(c,t):
    k="why"; g=e(t,.05,.5); d0=at(k,"when you show"); hi=e(t,at(k,"land in"),.4); n=0
    for i in range(8):
        y1,y2=py(UE[i])+5,py(UE[i+1])-5; L=UN[i]>12; s2=e(t,at(k,"Some are two")) if UN[i]==2 else 0; s26=e(t,at(k,"Some are twenty")) if UN[i]==26 else 0
        rr(c,250,y1,560*g,max(4,y2-y1),min(16,(y2-y1)/2),RED if (L and hi>.02) or s26 else TEAL if s2 else PANEL,max(.34 if L or s26 else 0,s2,(.34+.4*s26*(1-hi)) if L else 0) if (L and hi>.02) or s26 or s2 else 1)
        if UN[i]>7: text(c,f"{UN[i]} min",770,(y1+y2)/2+18,50,FG if L else DIM,g,800,"r")
        elif UN[i]==2: text(c,"2 min",835,(y1+y2)/2+15,44,TEAL,s2,800,"l")
    for m in UE: bus(c,175,py(m)+24,.62,YEL,g)
    dur=max(.5,at(k,"long one")-d0-.2)
    for j,m in enumerate(DART):
        ts=d0+j*dur/40; u=(t-ts)/.22
        if u<=0: continue
        xx=300+(j*137%300); X=1120+(xx-1120)*min(1,u); c.drawCircle(X,py(m),15,P(YEL if LONG[j] and hi>.3 else FG)); n+=LONG[j] and u>=1
    if hi>0: text(c,f"{n} of 40 hit a long gap",CX,330,84,YEL,hi,900)
    else: text(c,"Gaps between buses",CX,330,84,FG,1,900)
def proof(c,t):
    k="proof"; r=at(k,"Ten minutes"); head(c,"200,000 passengers",t,-1,FG,330,84)
    y,=chart(c,t-.15,r-.1,IDX,[(M,YEL)],16,(0,5,10,15),"average wait (min)",470,590); big(c,"10 min",500,y-75,120,YEL,t,r)
def end(c,t):
    k="end"; line(c,60,1000,1020,1000,DIM,1,8); man(c,800,1000,3.4); sign(c,320,610,.8,1,1000); lockup(c,t,.15)
    head(c,"You're not unlucky.",t,at(k,"you're not"),YEL,330,96)
E.snd("answer",at("answer","it's ten"),"ding"); E.snd("answer",at("answer","Nope"),"pop"); E.snd("proof",at("proof","Ten minutes"),"ding"); E.snd("why",at("why","when you show"),"whoosh")
E.cli(dict(hook=hook,answer=answer,why=why,proof=proof,end=end))
