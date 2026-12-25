import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/.."]
from enlib import *; import lib
E=Episode(D); at=E.at
rng=np.random.default_rng(42); N=200_000
def sim(g):
    T=np.concatenate([[0],np.cumsum(g)]); x=rng.uniform(0,T[-1],N); i=np.searchsorted(T,x,side="right"); return T[i]-x
IDX=np.unique(np.geomspace(5,N,260).astype(int))
cm=lambda w:(np.cumsum(w)/np.arange(1,N+1))[IDX-1]
M1=cm(sim(np.full(N,10.))); M2=cm(sim(rng.exponential(10,N)))
UN=np.array([4,2,21,3,8,26,2,14]); assert UN.sum()==80
X0,XW=160,1600; px=lambda m:X0+XW*m/80
EV=np.arange(0,81,10.); UE=np.concatenate([[0],np.cumsum(UN)]).astype(float)
DART=np.random.default_rng(11).uniform(0,80,40)

def tl(c,ed,y,a=1,buses=True):
    line(c,X0,y,X0+XW,y,DIM,a,6)
    for m in ed:
        line(c,px(m),y-22,px(m),y+22,FG,a,5)
        if buses: bus(c,px(m),y-34,.72,YEL,a)
def s_hook(c,t):
    k="hook"; a=e(t,.05)
    line(c,470,330,470,850,DIM,a,14); rr(c,250,250,440,230,24,YEL,a)
    text(c,"every 10 min",470,342,60,BG,a,800); text(c,"(on average)",470,425,46,BG,a,700)
    man(c,620,850,2,TEAL,e(t,at(k,"You show")))
    line(c,160,852,1760,852,DIM,a,6)
    q=at(k,"five minutes"); r=at(k,"the answer is")+.3
    text(c,"Your average wait?",1260,330,72,FG,e(t,at(k,"How long")),700)
    if t<r:
        text(c,"5 min",1260,600,190,FG,e(t,q,.3),800)
        if t>at(k,"But if"): line(c,980,535,980+560*e(t,at(k,"But if"),.5),535,RED,1,14)
    else: text(c,"10 min",1260,600,150+60*e(t,r,.35),YEL,1,900)
    text(c,"(if buses come at random)",1260,700,44,DIM,e(t,at(k,"completely")),500)
    bus(c,1150,850,1.7,RED,e(t,at(k,"You're not")))
def s_reg(c,t):
    k="regular"; title(c,"The perfect bus line: every 10 minutes",t); y=560; tl(c,EV,y,e(t,.1))
    s0=at(k,"You might"); a=e(t,s0)
    pos=10*(3+.5-.5*math.cos((t-s0)*1.5)); man(c,px(pos),y+150,1.2,TEAL,a)
    line(c,px(pos),y+185,px(40),y+185,TEAL,a,12); text(c,f"wait {40-pos:.1f} min",px(35),y+255,48,TEAL,a,700)
    text(c,"0 to 10 min, 5 on average",W/2,340,80,YEL,e(t,at(k,"On average")),800)
def s_ran(c,t):
    k="random"; title(c,"Real buses: uneven gaps",t); y=560; u=e(t,at(k,"hit traffic"),1.6)
    ed=EV*(1-u)+UE*u; tl(c,ed,y)
    text(c,"Still one every 10 min on average",W/2,340,72,YEL,e(t,at(k,"The average")),800)
    for i in range(8):
        a=e(t,at(k,"two minutes") if UN[i]<5 else at(k,"more than")) if (UN[i]==2 or UN[i]>20) else 0
        m=(ed[i]+ed[i+1])/2; col=TEAL if UN[i]<5 else RED
        line(c,px(ed[i])+8,y+55,px(ed[i+1])-8,y+55,col,a,10); text(c,str(UN[i])+(" min" if UN[i]>5 else ""),px(m),y+125,50,col,a,700)
def s_dart(c,t):
    k="dart"; title(c,"A random arrival is a dart",t); y=620; hi=e(t,at(k,"far more"))
    for i in range(8):
        if UN[i]>12: rr(c,px(UE[i]),y-250,px(UE[i+1])-px(UE[i]),500,10,RED,.22*hi)
    tl(c,UE,y,1,False); s0=at(k,"like throwing"); n=0
    for j,m in enumerate(DART):
        ts=s0+j*.085; u=max(0,min(1,(t-ts)/.3))
        if u>0:
            yy=250+(y-250)*u*u-0; L=any(UE[i]<=m<UE[i+1] and UN[i]>12 for i in range(8))
            line(c,px(m),yy-70,px(m),yy-4,RED if L and hi>.5 else TEAL,1,6); c.drawCircle(px(m),yy-74,10,P(RED if L and hi>.5 else TEAL)); n+=L and u>=1
    if hi>0: text(c,f"{n} of 40 darts hit the 3 long gaps",W/2,330,62,YEL,e(t,at(k,"a long gap")),800)
    for i in range(8): text(c,f"{UN[i]}",px((UE[i]+UE[i+1])/2),y+90,44,RED if UN[i]>12 else DIM,1,700)
def s_two(c,t):
    k="two"; title(c,"The simplest case",t); y=380; w=1500; x=210
    a1=e(t,at(k,"one is two")); a2=e(t,at(k,"the other"))
    rr(c,x,y,w*.1-8,130,14,TEAL,a1); text(c,"2",x+w*.05-4,y+82,46,BG,a1,800)
    rr(c,x+w*.1,y,w*.9*a2,130,14,RED,a2); text(c,"18 minutes",x+w*.55,y+88,64,BG,a2,800)
    text(c,"average gap = (2 + 18) ÷ 2 = 10 min",W/2,310,50,DIM,e(t,at(k,"The average gap")),600)
    p=e(t,at(k,"nine times")); text(c,"10%",x+w*.05,y+215,56,TEAL,p,800); text(c,"90% of arrivals land here",x+w*.55,y+215,56,RED,p,800)
    q=at(k,"So your"); text(c,"10% × 1  +  90% × 9",W/2,740,64,FG,e(t,q),600)
    text(c,"= 8.2 min",W/2,860,110,YEL,e(t,q+.5),900)
def s_sim(c,t):
    k="sim"; sw=at(k,"And here"); 
    if t<sw:
        title(c,"200,000 simulated passengers",t); x,y,w,h=300,240,1130,600; Y=lambda v:y+h-h*v/16
        for v in(0,5,10,15): line(c,x,Y(v),x+w,Y(v),PANEL,1,3); text(c,str(v),x-25,Y(v)+14,38,DIM,1,500,"r")
        text(c,"average wait (min)",x-60,y-20,34,DIM,1,500,"l"); text(c,"passengers (log scale) →",x+w,y+h+50,34,DIM,1,500,"r")
        n=max(2,int(len(IDX)*min(1,max(0,t-.4)/(at(k,"With random")+.2))))
        X=lambda i:x+w*math.log(IDX[i]/5)/math.log(N/5)
        for M,col,lab,ph in((M1,TEAL,"perfect: 5 min","they waited"),(M2,RED,"random: 10 min","With random")):
            p=skia.Path(); p.moveTo(X(0),Y(M[0])); [p.lineTo(X(i),Y(M[i])) for i in range(1,n)]; pp=P(col,1,8); pp.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p,pp)
            text(c,lab,x+w+25,Y(M[-1])+16,50,col,e(t,at(k,ph)),800,"l")
        text(c,"real buses",x+w+25,Y(7.5)+12,36,DIM,e(t,at(k,"Real bus")),500,"l")
    else:
        u=t-sw; title(c,"The gap passengers land in",u)
        for i,(l,v,col,t1) in enumerate((("Average gap on the sign",10,DIM,0),("Average gap passengers land in",20,YEL,at(k,"The average gap")-sw))):
            yy=330+i*250; g=e(u,t1,.9); text(c,l,260,yy,48,FG,e(u,t1),600,"l"); rr(c,260,yy+30,max(1,1150*v/20*g),110,14,col,min(1,g*3)); text(c,f"{v} min",290+1150*v/20*g,yy+108,66,col,g,800,"l")
def s_class(c,t):
    k="class"; title(c,"The inspection paradox",t); a=e(t,at(k,"Say a")); ask=e(t,at(k,"But ask"),1)
    for (x,cols,n,l,ph) in((250,15,90,"class of 90","One has"),(1290,5,10,"class of 10","the other has")):
        b=e(t,at(k,ph)); rr(c,x-50,230,cols*62+50,440,24,PANEL,a)
        for i in range(n): c.drawCircle(x+6+(i%cols)*62,290+(i//cols)*58,19,P(RED if n==90 and ask>i/90 else TEAL if n==90 else YEL,b))
        text(c,l,x-19+cols*31,735,48,FG,b,700)
    v=at(k,"the average answer"); text(c,"School says: 50",560,860,60,DIM,e(t,at(k,"The average class")),700)
    text(c,"Students say: 82",1360,860,68,YEL,e(t,v),900)
def s_end(c,t):
    k="end"; y=560; text(c,"You're not unlucky.",W/2,280,90,FG,e(t,at(k,"your gut is")),800); tl(c,UE,y,1); i=5
    rr(c,px(UE[i]),y+30,px(UE[i+1])-px(UE[i]),190,14,RED,.3*e(t,at(k,"You really"))); man(c,px(50),y+200,1.6,TEAL,e(t,.2))
def thumb(c):
    text(c,"A bus every",60,170,115,FG,1,900,"l"); text(c,"10 minutes.",60,310,115,FG,1,900,"l"); text(c,"Your wait?",60,440,80,DIM,1,800,"l"); text(c,"10.",60,625,190,YEL,1,900,"l")
    line(c,0,650,1280,650,DIM,1,8); bus(c,1060,650,2.6,RED); man(c,790,650,2.2)
E.cli(dict(hook=s_hook,regular=s_reg,random=s_ran,dart=s_dart,two=s_two,sim=s_sim,**{"class":s_class},end=s_end),thumb)
