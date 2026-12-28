import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D+"/../../ep03"]
from enlib import *; import lib
import verify as V
E=Episode(D); at=E.at
IDX=np.unique(np.geomspace(5,V.N,260).astype(int)); cm=lambda w:(np.cumsum(w)/np.arange(1,V.N+1))[IDX-1]; C1,C2=cm(V.HT),cm(V.HH)
def coin(c,x,y,s,h,a=1):
    c.drawCircle(x,y,60*s,P(YEL if h else "#5B6B8F",a)); c.drawCircle(x,y,50*s,P(BG,.25*a,4*s)); text(c,"H" if h else "T",x,y+21*s,58*s,BG if h else FG,a,900)
def row(c,x,y,seq,t,t0,dt=.45,s=1):
    for i,h in enumerate(seq): coin(c,x+i*145*s,y-60*(1-e(t,t0+i*dt,.3)),s,h,e(t,t0+i*dt,.2))
def heads(c,t):
    text(c,"You",195,410,90,RED,e(t,.1),900); text(c,"Me",195,710,90,TEAL,e(t,.1),900)
def hook(c,t):
    k="hook"; title(c,"Who flips less?",t); heads(c,t)
    for y,q,ph in ((375,(1,1),"heads, heads"),(675,(1,0),"heads, tails")):
        a=at(k,ph); text(c,"waiting for",415,y+13,37,DIM,e(t,a),600); coin(c,620,y,1.2,q[0],e(t,a)); coin(c,780,y,1.2,q[1],e(t,a+.3))
    s=at(k,"On average")
    for y in (375,675): text(c,"? flips on average",1350,y+35,100,FG,e(t,s),800)
def guess(c,t):
    k="guess"; title(c,"Same odds, different wait",t); _tie(c,t,k)
    for i,(q,col,n,ph) in enumerate((((1,0),TEAL,4,"Heads, tails takes"),((1,1),RED,6,"Heads, heads takes"))):
        y=370+i*300; ts=at(k,ph); coin(c,360,y,1.2,q[0],e(t,.2)); coin(c,520,y,1.2,q[1],e(t,.4)); text(c,"odds 1/4",780,y+20,60,DIM,e(t,at(k,"both patterns")),700)
        for j in range(n): rr(c,1000+j*88,y-38,76,76,12,col,e(t,ts+j*.09))
        text(c,f"{n} flips",1000+n*88+135,y+25,72,col,e(t,ts+.5),900)
def _tie(c,t,k): q=e(t,at(k,"it's a tie"))*(1-e(t,at(k,"Heads, tails takes")-.25,.25)); text(c,"tie?",1290,560,190,YEL,q,900); q>0 and strike(c,1090,1490,497,t,at(k,"It isn't"),RED,16)
def lane(c,t,k,who,col,evs,y=480):
    """evs: (时刻, 硬币, 标记)"""
    text(c,who,250,y+30,100,col,e(t,.1),900)
    for i,(ts,h,lab,lc) in enumerate(evs): coin(c,520+i*250,y-50*(1-e(t,ts,.3)),1.45,h,e(t,ts,.2)); text(c,lab,520+i*250,y+160,40,lc,e(t,ts+.3),700)
def mine(c,t):
    k="mine"; title(c,"Me: I miss, but I keep my heads",t); a,b,d=at(k,"I've got"),at(k,"flip heads again"),at(k,"keep waiting")
    lane(c,t,k,"Me",TEAL,[(a,1,"one heads",TEAL),(b,1,"not tails yet",DIM),(d+.5,0,"got it!",YEL)])
    g=e(t,at(k,"I still have")); rr(c,638,370,264,310,24,TEAL,g,6); text(c,"I still have a heads",770,780,54,TEAL,g,800)
def yours(c,t):
    k="yours"; title(c,"You: one miss, back to zero",t); a,b=at(k,"you need"),at(k,"you flip tails")
    lane(c,t,k,"You",RED,[(a,1,"one heads",RED),(b,0,"not heads",DIM)]); z=at(k,"everything you"); g=e(t,z)
    if t>z: line(c,440,400,440+410*g,560,RED,1,14)
    text(c,"all gone",1350,470,110,RED,g,900); text(c,"waiting for a first heads again",1350,570,52,DIM,e(t,at(k,"You start")),600)
def calc(c,t):
    k="calc"; title(c,"Let's do the math",t); q="Me first"; r="Now you"; a,b=at(k,q),at(k,r); A=[at(k,"takes two flips on"),at(k,"takes two more"),at(k,"Total, four")]; B=[at(k,"two flips. Then"),at(k,"you gamble"),at(k,"three flips"),at(k,"two rounds"),at(k,"Total, six")]
    text(c,"Me",230,410,90,TEAL,e(t,a),900)
    for i,(l,w,ts) in enumerate((("heads: 2 flips",2,A[0]),("tails: 2 flips",2,A[1]))): rr(c,360+i*370,325,355,120,14,TEAL,e(t,ts)); text(c,l,537+i*370,403,46,BG,e(t,ts),800)
    text(c,"= 4 flips",1490,410,84,YEL,e(t,A[2]),900,"l")
    text(c,"You",230,690,90,RED,e(t,b),900)
    for r_ in (0,1):
        y=565+r_*140; tt=(B[0],B[1]) if r_==0 else (B[3],B[3]+.2); rr(c,360,y,355,120,14,RED,e(t,tt[0])); text(c,"heads: 2 flips",537,y+77,46,BG,e(t,tt[0]),800); rr(c,730,y,177,120,14,"#C9483D",e(t,tt[1])); text(c,"+1 flip",818,y+78,44,FG,e(t,tt[1]),800)
        text(c,f"round {r_+1}: 3 flips",950,y+78,48,DIM,e(t,B[2] if r_==0 else B[3]+.3),700,"l")
    text(c,"= 6 flips",1490,712,84,YEL,e(t,B[4]),900,"l")
def sim(c,t):
    k="sim"; title(c,"200,000 simulated games each",t); curves(c,t,at(k,"took six")+.4,[(C1,TEAL,"HT: 4 flips",at(k,"took four")),(C2,RED,"HH: 6 flips",at(k,"took six"))],9,(0,2,4,6,8),"average number of flips",IDX)
def twist(c,t):
    k="twist"; title(c,"Same coin, first pattern wins",t); row(c,330,400,(0,0,1),t,at(k,"Suppose we"),.5,1.1); f=at(k,"first heads"); rr(c,570,315,160,170,22,YEL,e(t,f),6); text(c,"first heads",650,560,44,YEL,e(t,f),700)
    d=at(k,"very next"); line(c,770,400,900,310,DIM,e(t,d),7); line(c,770,400,900,520,DIM,e(t,d),7); coin(c,980,300,1.1,1,e(t,d)); coin(c,980,530,1.1,0,e(t,d))
    text(c,"You win  50%",1090,325,72,RED,e(t,d+.4),900,"l"); text(c,"I win  50%",1090,555,72,TEAL,e(t,d+.4),900,"l"); text(c,"The race is fifty-fifty",W/2,780,84,YEL,e(t,at(k,"Suddenly")),900)
def end(c,t):
    k="end"; text(c,"Same odds",W/2,360,100,FG,e(t,.1),900); text(c,"≠ same wait",W/2,500,100,YEL,e(t,at(k,"don't mean")),900); a=at(k,"What matters")
    text(c,"After my miss, I keep",470,700,54,TEAL,e(t,a),700,"c"); coin(c,850,682,.8,1,e(t,a)); text(c,"After yours, nothing",1330,700,54,RED,e(t,a+.4),700)
def thumb(c):
    coin(c,170,190,1.9,1); coin(c,410,190,1.9,1); text(c,"6",570,255,210,RED,1,900,"l"); text(c,"flips",710,250,96,RED,1,900,"l"); coin(c,170,450,1.9,1); coin(c,410,450,1.9,0); text(c,"4",570,515,210,TEAL,1,900,"l"); text(c,"flips",710,510,96,TEAL,1,900,"l"); text(c,"Same odds. Why?",55,672,96,YEL,1,900,"l"); text(c,"?",1090,470,380,YEL,1,900)
E.snd("guess",at("guess","Heads, heads takes"),"ding"); E.snd("sim",at("sim","took six"),"ding"); E.snd("twist",at("twist","Suddenly"),"pop")
E.cli(dict(hook=hook,guess=guess,mine=mine,yours=yours,calc=calc,sim=sim,twist=twist,end=end),thumb)
