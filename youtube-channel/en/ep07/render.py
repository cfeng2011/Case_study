import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D+"/../../ep07"]
from enlib import *; import lib
import verify as V
E=Episode(D); at=E.at

CA,CB="#5AA9FF",YEL
def pill(c,x,y,l,col,a=1,s=1): c.drawCircle(x,y,52*s,P(col,a)); text(c,l,x,y+22*s,60*s,BG,a,900)
def stone(c,x,y,r,a=1): 
    p=skia.Path(); q=[1,.86,1.05,.9,1.02,.84,1,.92]
    for i,m in enumerate(q): th=i*math.pi/4; f=(p.moveTo if i==0 else p.lineTo); f(x+r*m*math.cos(th),y+r*m*math.sin(th))
    p.close(); c.drawPath(p,P("#A7B0C4",a))
def duel(c,y,l,r,lab,a,b,win):
    text(c,lab,W/2,y-75,44,DIM,max(a,b),600)
    for v,col,g,d in ((l,CA,a,-1),(r,CB,b,1)):
        w=6.2*v*g; x=W/2-20-w if d<0 else W/2+20; g>0 and rr(c,x,y-45,max(4,w),90,12,col,g*(1 if (d<0)==(win<0) or win==0 else .5)); text(c,f"{v}%",W/2+d*(6.2*v*g+45),y+22,62,FG,g,900,"r" if d<0 else "l")
def heads(c,t0=1): pill(c,200,230,"A",CA,t0); pill(c,1720,230,"B",CB,t0)
def hook(c,t):
    k="hook"; title(c,"Which one is better?",t); heads(c,e(t,.2))
    for i,(l,ph,w) in enumerate((("Small stones","For small","A"),("Large stones","For large","A"),("Everyone together","But put","B"))):
        a=e(t,at(k,ph)); y=370+i*170; rr(c,460,y-65,1000,130,22,PANEL,a); i<2 and stone(c,540,y,18+22*i,a); text(c,l,800,y+20,56,FG,a,700); pill(c,1285,y,w,CA if w=="A" else CB,e(t,at(k,ph)+(1 if i<2 else at(k,"and B wins")-at(k,ph))),.85); text(c,"wins",1392,y+16,44,DIM,e(t,at(k,ph)+(1 if i<2 else at(k,"and B wins")-at(k,ph))),700)
    text(c,"BMJ, 1986",W/2,860,40,DIM,e(t,at(k,"This is real")),600)
def data(c,t):
    k="data"; title(c,"Split by size: A wins both",t); heads(c); duel(c,430,93,87,"small stones",e(t,at(k,"A, ninety"),.7),e(t,at(k,"B, eighty"),.7),-1 if t>at(k,"B, eighty")+.5 else 0); duel(c,680,73,69,"large stones",e(t,at(k,"A, seventy"),.7),e(t,at(k,"B, sixty"),.7),-1 if t>at(k,"B, sixty")+.5 else 0)
def total(c,t):
    k="total"; title(c,"Add them up: A loses",t); heads(c); duel(c,470,78,83,"all patients",e(t,at(k,"A drops"),.7),e(t,at(k,"B gets"),.7),1 if t>at(k,"B gets")+.5 else 0); text(c,"A wins every round, loses the match",W/2,740,84,RED,e(t,at(k,"A wins every")),900)
def crowd(c,x,n1,a1,a2,col):
    for i in range(350):
        big=i>=n1; px=x+(i%25)*28; py=300+(i//25)*32; a=a2 if big else a1; c.drawCircle(px,py,11 if big else 5.5,P(RED if big else TEAL,a))
def why(c,t):
    k="why"; title(c,"Who got the hard cases?",t); q=1-e(t,at(k,"Of A's")-.35,.3)
    if q>0:   # 两种治疗合起来：小结石 315/357，大结石 247/343
        for x,r,l,v,col,ts in ((560,44,"small stones","88%",TEAL,.1),(1360,96,"large stones","72%",RED,at(k,"Large stones"))): g=q*e(t,ts); stone(c,x,390,r,g); text(c,l,x,570,54,FG,g,700); text(c,v,x,730,150,col,q*e(t,ts+.3),900); text(c,"success, both treatments",x,800,40,DIM,q*e(t,ts+.3),600)
    a,b=at(k,"Of A's"),at(k,"Of B's"); f,g=at(k,"two hundred and sixty"),at(k,"only eighty"); crowd(c,210,87,e(t,a),e(t,f),CA); crowd(c,1040,270,e(t,b),e(t,g),CB); pill(c,130,310,"A",CA,e(t,a),.8); pill(c,1810,310,"B",CB,e(t,b),.8)
    text(c,"263 large stones",546,850,64,RED,e(t,f),900); text(c,"80 large stones",1376,850,64,RED,e(t,g),900); text(c,"each dot is one patient, big red dots are large stones",W/2,225,36,DIM,e(t,a),500)
def school(c,t):
    k="school"; title(c,"Two teachers, one class average each",t)
    for j,(x,col,ph,sc) in enumerate(((560,CA,"One gets mostly",(38,45,42,50,40,85,47,44)),(1360,CB,"The other gets",(85,92,88,45,90,94,86,89)))):
        a=e(t,at(k,ph)); man(c,x,440,2.2,col,1)
        for i,s in enumerate(sc): h=s*2.6; rr(c,x-270+i*68,770-h,48,h,8,RED if s<60 else TEAL,e(t,at(k,ph)+.2+i*.07))
        line(c,x-290,770,x+290,770,DIM,a,4)
    v=at(k,"class averages")
    for x,m,l in ((560,48.9,"avg 49"),(1360,83.6,"avg 84")): g=e(t,v,.6); g>0 and (line(c,x-300,770-m*2.6,x-300+600*g,770-m*2.6,YEL,1,7),text(c,l,x+315,770-m*2.6+16,48,YEL,g,900,"l"))
    text(c,"red: struggling   green: strong   (illustration)",W/2,840,40,DIM,e(t,at(k,"The other gets")),600)
def fix(c,t):
    k="fix"; title(c,"Give both sides the same patients",t); heads(c); a=e(t,at(k,"If half")); text(c,"half small, half large",W/2,290,54,TEAL,a,800); [stone(c,W/2-420+d*840,275,18+24*d,a) for d in (0,1)]; duel(c,530,83,78,"adjusted success rate",e(t,at(k,"A would"),.7),e(t,at(k,"and B about"),.7),-1 if t>at(k,"and B about")+.5 else 0); text(c,"A wins again",W/2,780,90,CA,e(t,at(k,"The result flips")),900)
def care(c,t):
    k="care"; title(c,"Should you split the data?",t); a,b=at(k,"both the choice"),at(k,"and the result")
    def nd(x,y,l,col,g): rr(c,x-190,y-60,380,120,24,col,g); text(c,l,x,y+20,54,BG,g,800)
    def arrow(x1,y1,x2,y2,g):
        if g<=0: return
        X,Y=x1+(x2-x1)*g,y1+(y2-y1)*g; line(c,x1,y1,X,Y,FG,1,8); th=math.atan2(y2-y1,x2-x1); [line(c,X,Y,X-34*math.cos(th+d),Y-34*math.sin(th+d),FG,1,8) for d in (.5,-.5)]
    q=1-e(t,at(k,"It depends")-.2,.25)
    if q>0:   # 数据越切越细
        s1,s2,s3=(sm(t,z,.6) for z in (at(k,"split the data"),at(k,"into groups"),at(k,"into groups")+.7)); C=[TEAL,YEL,RED,CA]
        for i in range(8): x=960+(i-3.5)*120+(-1 if i<4 else 1)*70*s1+(-1 if i%4<2 else 1)*34*s2+(-1 if i%2==0 else 1)*14*s3; rr(c,x-60,410,120.6,210,10*s3,"#5B6B8F",q); s1>0 and rr(c,x-60,410,120.6,210,10*s3,C[(i//4)*2] if s2<.5 else C[i//2] if s3<.5 else C[i%4],q*s1)
        text(c,"No.",960,810,130,RED,q*e(t,at(k,"No.")),900)
    nd(960,340,"stone size",RED,e(t,at(k,"It depends"))); nd(480,680,"treatment",CA,e(t,at(k,"It depends")+.2)); nd(1440,680,"result",YEL,e(t,at(k,"It depends")+.4)); arrow(840,410,560,605,e(t,a)); arrow(1080,410,1360,605,e(t,b)); arrow(690,680,1235,680,.999*e(t,at(k,"It depends")+.6)); text(c,"The numbers alone won't tell you",W/2,860,60,YEL,e(t,at(k,"The numbers")),800)
def end(c,t):
    k="end"; text(c,"78%  vs  83%",W/2,390,130,FG,e(t,.1),900); text(c,"Same kind of people?",W/2,620,110,YEL,e(t,at(k,"Are they")),900)
def thumb(c):
    text(c,"Wins every group.",55,190,128,FG,1,900,"l"); text(c,"Loses overall?",55,370,140,YEL,1,900,"l")
    pill(c,140,570,"A",CA,1,1.4); text(c,"78%",240,615,130,CA,1,900,"l"); pill(c,740,570,"B",CB,1,1.4); text(c,"83%",840,615,130,CB,1,900,"l")
E.snd("hook",at("hook","and B wins"),"ding"); E.snd("total",at("total","A wins every"),"pop"); E.snd("fix",at("fix","The result flips"),"ding")
E.cli(dict(hook=hook,data=data,total=total,why=why,school=school,fix=fix,care=care,end=end),thumb)
