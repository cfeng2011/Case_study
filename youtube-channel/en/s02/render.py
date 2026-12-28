import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D+"/../../ep03"]
from vlib import *; import lib
import verify as V
E=Short(D,[("two hundred thousand","200,000")]); at=E.at
assert abs(V.HT.mean()-4)<.03 and abs(V.HH.mean()-6)<.04
IDX=np.unique(np.geomspace(5,V.N,260).astype(int)); cm=lambda w:(np.cumsum(w)/np.arange(1,V.N+1))[IDX-1]; A,B=cm(V.HT),cm(V.HH)
def coin(c,x,y,r,f,a=1,sx=1.):
    if a<=0: return
    c.save(); c.translate(x,y); c.scale(max(.06,abs(sx)),1); c.drawCircle(0,0,r,P(YEL if f=="H" else TEAL,a)); c.drawCircle(0,0,r*.84,P(BG,.16*a,r*.05)); text(c,f,0,r*.38,r*1.08,BG,a,900); c.restore()
def cards(c,t,t1,t2,y=520,hl=None):
    for x,fs,t0,n in((70,"HT",t1,0),(560,"HH",t2,1)):
        a=1 if hl is None or hl==n else .4; rr(c,x,y,450,330,34,PANEL,1)
        for i,f in enumerate(fs):
            u=t-t0-i*.16; sx=math.cos(max(0,1-u/.55)*3*math.pi) if u<.55 else 1; coin(c,x+130+i*190,y+165,82,f if sx>0 else "HT"[f=="H"],a*(.0 if u<0 else 1),sx)
def hook(c,t):
    k="hook"; head(c,"Which one\ntakes longer?",t,-1,YEL,340,112); cards(c,t,-.35,at(k,"keep flipping"))
    text(c,"or",CX,703,56,DIM,e(t,at(k,"Or keep")),900)
    text(c,"flip until you see it",CX,935,52,DIM,1,700); countdown(c,t,E.cd,CX,1075,112)
def answer(c,t):
    k="answer"; f,s=at(k,"four flips"),at(k,"six"); head(c,"On average",t,-1,DIM,340,76); cards(c,t,-2,-2,430)
    big(c,"4",295,1010,300,TEAL,t,f); text(c,"flips",295,1110,70,TEAL,e(t,f+.1),800); big(c,"6",785,1010,300,RED,t,s); text(c,"flips",785,1110,70,RED,e(t,s+.1),800)
NX=(210,490,770)
def lane(c,y,fs,pos,lab,col,a=1,msg="",ma=0,mc=FG):
    rr(c,60,y-60,900,350,30,PANEL,.55*a); text(c,"waiting for",100,y+4,44,DIM,a,700,"l"); 
    for i,f in enumerate(fs): coin(c,378+i*64,y-12,27,f,a)
    for i,n in enumerate(("start","H",fs)):
        line(c,NX[i]+50,y+110,NX[i+1]-50,y+110,DIM,.6*a,8) if i<2 else None
        c.drawCircle(NX[i],y+110,46,P(BG,a)); c.drawCircle(NX[i],y+110,46,P(col if i==2 else DIM,a,6)); text(c,n,NX[i],y+110+(12 if i else 11),40 if i else 32,FG,a,900)
    c.drawCircle(NX[0]+(NX[1]-NX[0])*pos,y+110,58,P(YEL,a,13)); text(c,msg,CX-30,y+250,58,mc,ma*a,900)
def why(c,t):
    k="why"; g=e(t,.1,.6); m1=at(k,"just another"); s1=at(k,"still one"); w2=at(k,"But if"); m2=at(k,"a tails"); z=at(k,"Back to")
    head(c,"You just flipped heads",t,-1,FG,330,84)
    a1=1-.6*e(t,w2,.3); a2=.35+.65*e(t,w2,.3)
    lane(c,470,"HT",g,"",TEAL,a1,"still one flip away",e(t,s1),TEAL); lane(c,880,"HH",g*(1-e(t,z,.45)),"",RED,a2,"back to zero",e(t,z),RED)
    for m,y,f,en in((m1,470,"H",w2),(m2,880,"T",99)):
        u=t-m+.15
        if u>0 and t<en+.3: coin(c,845,y-2,56,f,min(1,u*6),math.cos(max(0,1-u/.5)*3*math.pi) if u<.5 else 1)
def proof(c,t):
    k="proof"; f,s=at(k,"Four flips"),at(k,"Six flips"); head(c,"200,000 games each",t,-1,FG,330,88)
    ya,yb=chart(c,t-.15,f-.15,IDX,[(A,TEAL),(B,RED)],8,(0,2,4,6,8),"average number of flips",470,590); big(c,"4 flips",560,ya+125,104,TEAL,t,f); big(c,"6 flips",560,yb-32,104,RED,t,s)
def end(c,t):
    k="end"; o=at(k,"One of them"); head(c,"Same coin. Same odds.",t,-1,FG,330,88); cards(c,t,-2,-2,430,0 if t>o else None)
    text(c,"4 flips",295,850,76,TEAL,1,900); text(c,"6 flips",785,850,76,RED,1-.6*e(t,o),900); text(c,"forgives mistakes",295,930,48,YEL,e(t,at(k,"forgives")),800); lockup(c,t,.15)
E.snd("answer",at("answer","four flips"),"ding"); E.snd("answer",at("answer","six"),"ding"); E.snd("why",at("why","just another")-.1,"pop"); E.snd("why",at("why","a tails")-.1,"pop"); E.snd("why",at("why","Back to"),"whoosh")
E.cli(dict(hook=hook,answer=answer,why=why,proof=proof,end=end))
