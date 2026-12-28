import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D]
from vlib import *; import lib
import verify as V
E=Short(D,[("Twenty-three","23"),("Fifty point seven percent","50.7%"),("two hundred and fifty-three","253"),("a hundred thousand","100,000"),("fifty people","50 people"),("ninety-seven percent","97%")]); at=E.at
SIM=V.HIT.mean()*100; assert abs(SIM-50.7)<.6
PC=[YEL,TEAL,RED,"#8EA2FF","#F58FD0"]; R=296; OX,OY=540,850
PT=[(OX+R*math.sin(2*math.pi*i/23),OY-R*math.cos(2*math.pi*i/23)) for i in range(23)]; PAIRS=[(i,j) for d in range(1,12) for i in range(23) for j in [(i+d)%23]]; assert len(set(map(frozenset,PAIRS)))==253==len(PAIRS)
CF=np.random.default_rng(4).uniform(0,1,(46,5))
def confetti(c,t,a=1):
    for x,y,v,q,h in CF:
        c.save(); c.translate(60+x*960+18*math.sin(t*2+q*9),(y*1400+t*(90+130*v))%1400+160); c.rotate(q*360+t*140*(v-.5)); rr(c,-9,-5,18,10,2,PC[int(h*5)],.55*a); c.restore()
def guest(c,i,s=1.,col=None,a=1):
    x,y=PT[i]; col=col or PC[i%5]; c.save(); c.translate(x,y+34); c.scale(s,s); c.drawCircle(0,-52,17,P(col,a)); rr(c,-19,-32,38,50,17,col,a)
    p=skia.Path(); p.moveTo(-14,-64); p.lineTo(0,-98); p.lineTo(14,-64); p.close(); c.drawPath(p,P(FG,a)); c.drawCircle(0,-98,5,P(YEL,a)); c.restore()
def party(c,t,hl=(),dim=1.):
    for i in range(23): h=i in hl; guest(c,i,(1.25 if h else 1)*(1+.05*math.sin(t*5+i)),RED if h else None,1 if h or not hl else dim)
def hook(c,t):
    k="hook"; confetti(c,t); head(c,"Do two of them\nshare a birthday?",t,-1,YEL,310,100); party(c,t)
    if t<E.cd: text(c,"23",OX,OY+58,190,FG,1,900); text(c,"people",OX,OY+118,50,DIM,1,800)
    countdown(c,t,E.cd,OX,OY+15,125)
def answer(c,t):
    k="answer"; f=at(k,"Fifty point"); b=at(k,"better than"); confetti(c,t+8,.6); head(c,"Better than a coin flip",t,b,FG,340,86); h=t>b
    if h: g=e(t,b,.5); (x1,y1),(x2,y2)=PT[4],PT[15]; line(c,x1,y1,x1+(x2-x1)*g,y1+(y2-y1)*g,RED,.9*(1-e(t,f,.2)*.6),9)
    party(c,t+8,(4,15) if h else (),.45); 
    if t>f: rr(c,OX-235,OY-85,470,190,36,BG,.92*e(t,f,.2)); big(c,"50.7%",OX,OY+65,170,YEL,t,f)
def why(c,t):
    k="why"; p=at(k,"The math"); s=at(k,"And twenty"); q=at(k,"two hundred"); f=at(k,"That's a lot"); n=int(253*max(0,min(1,(t-s)/(f-.35-s))))
    head(c,"Don't count people." if t<p else "Count the pairs.",t,-1,FG if t<p else YEL,340,96)
    for i,j in PAIRS[:n]: line(c,*PT[i],*PT[j],TEAL,.42,3)
    party(c,t+14); 
    if n: rr(c,OX-190,OY-80,380,180,36,BG,.9); text(c,str(n),OX,OY+30,130,YEL,1,900); text(c,"pairs",OX,OY+82,46,DIM,1,800)
def proof(c,t):
    k="proof"; h=at(k,"About half"); head(c,"100,000 parties",t,-1,FG,330,92); m=20; z=38; x0=CX-(m-1)*z/2-10; n=int(400*max(0,min(1,(t-.2)/(h-.1))))
    for i in range(400):
        on=i<n; hit=on and V.HIT[i]; c.drawCircle(x0+(i%m)*z,430+(i//m)*z*.86,14,P(YEL if hit else DIM if on else PANEL,1 if hit or not on else .55))
    text(c,"yellow = a match (first 400 shown)",CX-10,1105,42,DIM,1,600); big(c,f"{SIM:.1f}% had a match",CX-10,1200,84,YEL,t,h,900,760)
def end(c,t):
    k="end"; s=at(k,"ninety"); x,y,w,h=150,410,720,480; X=lambda n:x+w*n/60; Y=lambda v:y+h-h*v; head(c,"How many people?",t,-1,FG,330,92); g=60*min(1,.25+t/1.0*.75)
    for v in(0,.5,1): line(c,x,Y(v),x+w,Y(v),PANEL,1,4); text(c,f"{int(v*100)}%",x-18,Y(v)+14,40,DIM,1,700,"r")
    p=skia.Path(); p.moveTo(X(1),Y(0)); [p.lineTo(X(n),Y(V.exact(n))) for n in range(2,61) if n<=g]; c.drawPath(p,P(YEL,1,12))
    for n,t0,lab,dx,dy in((23,-1,"23 → 51%",36,62),(50,s,"50 → 97%",150,112)):
        a=e(t,t0,.25)
        if a and n<=g: c.drawCircle(X(n),Y(V.exact(n)),19,P(FG,a)); text(c,lab,X(n)+dx,Y(V.exact(n))+dy,54,YEL if n==50 else FG,a,900,"l" if n==23 else "r")
    text(c,"people at the party →",x+w,y+h+56,38,DIM,1,600,"r"); lockup(c,t,.15)
E.snd("answer",at("answer","Fifty point"),"ding"); E.snd("answer",at("answer","better than"),"pop"); E.snd("why",at("why","And twenty"),"whoosh"); E.snd("proof",at("proof","About half"),"ding"); E.snd("end",at("end","ninety"),"ding")
E.cli(dict(hook=hook,answer=answer,why=why,proof=proof,end=end))
