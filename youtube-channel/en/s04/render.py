import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D+"/../../ep02"]
from vlib import *; import lib
import verify as V
E=Short(D,[("A hundred","100"),("fifty","50"),("thirty-one percent","31%"),("twenty thousand","20,000")],hold={"trick":.95}); at=E.at
assert round(V.W.mean()*100)==31 and V.R.sum()==0 and 1e30<2**100<2e30
IDX=np.unique(np.geomspace(5,V.N,220).astype(int)); CW=(np.cumsum(V.W)/np.arange(1,V.N+1))[IDX-1]*100; CR=np.zeros(len(IDX))
def find(cond):
    r=np.random.default_rng(1)
    while 1:
        L=sorted(V.lens(r.permutation(100).tolist()),reverse=True)
        if cond(L): return L
GOOD=find(lambda L:36<=L[0]<=44 and 4<=len(L)<=6); BAD=find(lambda L:60<=L[0]<=68 and 4<=len(L)<=6)
NUM=np.random.default_rng(5).permutation(100)+1; ORD=np.random.default_rng(8).permutation(100)
def hook(c,t):
    k="hook"; head(c,"What are\ntheir odds?",t,-1,YEL,320,104); o=at(k,"can open"); n=int(max(0,min(50,(t-o)/1.1*50))); on=set(ORD[:n].tolist()); f=e(t,at(k,"If even"),.3)
    for i in range(100):
        x,y=208+(i%10)*74,520+(i//10)*66; h=i in on; g=e(t,-.3+i*.004,.3); rr(c,x-33,y-28,66,56,10,(RED if f>.5 else YEL) if h else PANEL,g); text(c,str(NUM[i] if h else i+1),x,y+12,32,BG if h else DIM,g,800)
    text(c,f"1 fails = nobody goes free" if t>at(k,"If even") else f"opened: {n} of 50" if n else "find your own number",CX,1210,56,RED if t>at(k,"If even") else FG,1,900)
    if 0<=t-E.cd<3*CD: c.drawCircle(CX,817,175,P(BG,.9)); countdown(c,t,E.cd,CX,817,135)
def answer(c,t):
    k="answer"; z=at(k,"basically zero"); m=at(k,"About one"); head(c,"Opening at random",t,-1,FG,330,92)
    if t<z: text(c,"½ × ½ × ½ × …",CX,690,102,YEL,e(t,.05),900); text(c,"100 times in a row",CX,800,64,DIM,e(t,.35),800)
    elif t<m: big(c,"≈ 0%",CX,760,330,RED,t,z)
    else:
        text(c,"1 in",CX,540,110,DIM,e(t,m),900); q="1,000,000,000,|000,000,000,|000,000,000,000".split("|"); n=int((t-m)/1.3*40)
        for i,s in enumerate(q): p=sum(map(len,q[:i])); text(c,s[:max(0,n-p)],150,690+i*130,108,RED,1,900,"l")
P4=[(300,560),(740,560),(740,985),(300,985)]; CH=[(7,3),(3,8),(8,5),(5,7)]
def trick(c,t):
    k="trick"; h=at(k,"thirty-one"); T0=[at(k,"Open the box"),at(k,"Open that"),at(k,"Keep going"),at(k,"Keep going")+.45]; OP=[at(k,"It hides"),T0[1]+.5,T0[2]+.3,T0[3]+.3]
    head(c,"One rule: 31%",t,h,YEL,330,110)
    for i,((x,y),(b,v)) in enumerate(zip(P4,CH)):
        a=1 if i==0 else e(t,T0[i],.3); f=i==3; act=t>T0[i] and (i==3 or t<T0[i+1])
        rr(c,x-120,y-105,240,240,30,PANEL,max(.35,a)); 
        if act: rr(c,x-120,y-105,240,240,30,YEL,.9,8)
        text(c,f"box {b}",x,y-50,48,FG if a>.5 else DIM,max(.4,a),800); g=pop(t,OP[i],.3)
        if g>0: c.save(); c.translate(x,y+48); c.scale(g,g); rr(c,-70,-62,140,124,18,TEAL if f else YEL); text(c,str(v),0,38,104,BG,1,900); c.restore()
        if i<3:
            u=e(t,T0[i+1]-.12,.3); (x1,y1),(x2,y2)=P4[i],P4[i+1]; dx,dy=(x2>x1)-(x2<x1),(y2>y1)-(y2<y1); s0=(x1+dx*135,y1+15+dy*(125 if dy else 0)); L=170 if dx else 175; 
            if u>0: line(c,s0[0],s0[1],s0[0]+dx*L*u,s0[1]+dy*L*u,YEL,1,12); q=(s0[0]+dx*L*u,s0[1]+dy*L*u); [line(c,q[0],q[1],q[0]-dx*26+w*dy*26,q[1]-dy*26+w*dx*26,YEL,u,12) for w in(-1,1)]
    man(c,520,870,2.2,TEAL); text(c,"No. 7",520,925,46,TEAL,1,900); text(c,"found it!",300,1175,60,TEAL,e(t,OP[3]+.1),900)
def ring(c,x,y,n,R,col,a=1,prog=1.,lab=True):
    for j in range(n):
        th=-math.pi/2+2*math.pi*j/n; c.drawCircle(x+R*math.cos(th),y+R*math.sin(th),10 if n>35 or n<14 else 6,P(col if j<=prog*n else PANEL,a))
    if n>1: c.drawCircle(x,y,R,P(col,.35*a,4))
    if lab: text(c,str(n),x,y+R*.2,R*.6,col,a,900)
def rings(c,L,y,t,t0,bad):
    ring(c,255,y,L[0],150,RED if bad else TEAL,e(t,t0),e(t,t0,1.1)); xs=[(520,y-70),(660,y-70),(800,y-70),(590,y+70),(730,y+70)]
    for i,m in enumerate(L[1:]): R=min(56,8+m*4.2); ring(c,*xs[i],m,R if m>1 else 0,DIM,e(t,t0+.25+i*.1),1,False)
def why(c,t):
    k="why"; g=at(k,"So they"); b=at(k,"unless"); a0=.12; head(c,"The boxes form loops",t,-1,FG,330,88)
    rings(c,GOOD,580,t,a0,False); text(c,"every loop ≤ 50: all walk free",CX-20,790,56,TEAL,e(t,g),900); rings(c,BAD,985,t,b,True); text(c,f"one loop of {BAD[0]}: all {BAD[0]} fail",CX-20,1195,56,RED,e(t,b+.3),900)
def proof(c,t):
    k="proof"; r=at(k,"Thirty-one"); head(c,"20,000 simulations",t,-1,FG,330,92)
    ya,yb=chart(c,t-.15,r-.1,IDX,[(CR,RED),(CW,TEAL)],60,(0,20,40,60),"all 100 go free (%)",470,590); big(c,"31% with the rule",610,yb+112,72,TEAL,t,r,900,600); text(c,"0% at random",530,ya-30,54,RED,e(t,r+.3),900)
def end(c,t):
    k="end"; w,l=at(k,"win"),at(k,"or lose"); head(c,"All or nothing",t,-1,FG,330,100)
    for x0,col,t0,lab in((95,TEAL,w,"31%: all win"),(515,RED,l,"69%: some fail")):
        a=.25+.75*e(t,t0,.25)
        for i in range(100): c.save(); man(c,x0+20+(i%10)*37,470+(i//10)*50,.52,DIM if t<t0 else col if col==TEAL or i<BAD[0] else DIM,a); c.restore()
        text(c,lab,x0+186,1010,52,col,e(t,t0),900)
    lockup(c,t,.15)
E.snd("answer",at("answer","basically zero"),"ding"); E.snd("trick",at("trick","thirty-one"),"ding"); [E.snd("trick",x,"pop") for x in(at("trick","It hides"),at("trick","Open that")+.5,at("trick","Keep going")+.3,at("trick","Keep going")+.75)]; E.snd("why",at("why","unless"),"whoosh"); E.snd("proof",at("proof","Thirty-one"),"ding")
E.cli(dict(hook=hook,answer=answer,trick=trick,why=why,proof=proof,end=end))
