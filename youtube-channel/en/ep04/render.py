import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D+"/../../ep04"]
from enlib import *; import lib
import verify as V
E=Episode(D); at=E.at
def dots(c,x,y,cols,n,r,g,col,a=1,prog=1):
    p=P(col,a)
    for i in range(int(n*prog)): c.drawCircle(x+(i%cols)*g,y+(i//cols)*g,r,p)
def card(c,x,y,a,res="POSITIVE",col=RED):
    rr(c,x-190,y-130,380,260,24,FG,a); text(c,"Test result",x,y-55,42,"#5B6B8F",a,700); text(c,res,x,y+55,72,col,a,900)
def hook(c,t):
    k="hook"; title(c,"Positive = sick?",t); dots(c,150,270,40,1000,5,17,DIM,e(t,.2)); 
    a=e(t,at(k,"one person")); c.drawCircle(150+23*17,270+12*17,13,P(RED,a)); text(c,"1 in 1,000 is sick",482,770,46,DIM,a,700)
    text(c,"test is right: 99%",1330,300,64,TEAL,e(t,at(k,"right ninety")),800); z=at(k,"Your result"); q=at(k,"Your gut"); f=at(k,"The real")
    if t<q: card(c,1330,530,e(t,z)); text(c,"Odds you're sick?",1330,760,64,FG,e(t,at(k,"What are")),800)
    elif t<f: text(c,"99%",1330,620,240,FG,1,900)
    else: text(c,"9%",1330,640,300,YEL,e(t,f),900)
def count(c,t):
    k="count"; title(c,"100,000 people take the test",t); a=e(t,at(k,"Say a")); dots(c,170,250,90,2700,5,17.6,DIM,a,min(1,max(0,t-at(k,"Say a"))/1.5)); 
    text(c,"(illustration: each dot is about 37 people)",W/2,805,34,DIM,a,500); s,w=e(t,at(k,"A hundred of")),e(t,at(k,"The other"))
    if s>0 or w>0:
        rr(c,330,330,1260,330,30,BG,.94*max(s,w)); text(c,"sick",640,430,54,RED,s,700); text(c,"100",640,580,130,RED,s,900); text(c,"healthy",1240,430,54,TEAL,w,700); text(c,"99,900",1240,580,130,TEAL,w,900)
def pos(c,t):
    k="pos"; title(c,"Who tests positive?",t); a,b=at(k,"the test catches"),at(k,"one percent of the healthy"); z=at(k,"is nine")
    text(c,"100 sick people",170,280,50,RED,e(t,.1),700,"l"); dots(c,185,330,25,100,11,30,"#5B6B8F",e(t,.1)); dots(c,185,330,25,99,11,30,RED,e(t,a),e(t,a,1)); text(c,"99 positives",1130,390,84,RED,e(t,a+.4),900,"l")
    w=at(k,"But it also"); text(c,"99,900 healthy people",170,540,50,TEAL,e(t,w),700,"l"); rr(c,170,570,900,250,16,TEAL,.35*e(t,w)); rr(c,170,570,9+0*t,250,3,YEL,e(t,b)); text(c,"← 1% wrong",200,710,50,YEL,e(t,b),800,"l")
    text(c,"99,900 × 1%",1130,640,56,DIM,e(t,at(k,"And one percent")),600,"l"); text(c,"999 false alarms",1130,755,76,YEL,e(t,z),900,"l")
def ratio(c,t):
    k="ratio"; title(c,"Everyone who tested positive",t); a,b=at(k,"Ninety-nine are"),at(k,"Nine hundred"); f=e(t,at(k,"So only"))
    for i in range(1098):
        s=i%11==5 if False else i<99; g=a if s else b; u=e(t,g+(i%99)*.006)
        if u>0: c.drawCircle(165+(i//18)*17.6,250+(i%18)*30,7,P(RED if s else YEL,u*(1 if s else 1-.45*f)))
    text(c,"99 sick",1300,370,66,RED,e(t,a),900,"l"); text(c,"999 false alarms",1300,470,66,YEL,e(t,b),900,"l"); text(c,"1/11",1300,690,170,FG,f,900,"l"); text(c,"≈ 9%",1300,825,80,DIM,f,800,"l")
def why(c,t):
    k="why"; title(c,"Not a bad test. Just a huge crowd.",t); s=at(k,"A tiny"); m=at(k,"multiplied"); z=at(k,"drowns")
    for i,(l1,l2,l3,w,col,t0) in enumerate((("99,900","× 1%","999",1110,YEL,s),("100","× 99%","99",110,RED,z))):
        y=330+i*270; text(c,l1,190,y+75,60,FG,e(t,t0),800,"l"); text(c,l2,505,y+75,60,DIM,e(t,t0+.5 if i else m-.4),700,"l"); g=e(t,(t0+.8) if i else m+.5,.8); rr(c,740,y,max(1,w*.8*g),110,12,col,min(1,3*g)); text(c,l3,765+w*.8*g,y+80,76,col,g,900,"l")
def retest(c,t):
    k="retest"; title(c,"Test again",t); a,b=at(k,"a second"),at(k,"pushes"); 
    for i,(l,v,col,ts) in enumerate((("before",.1,DIM,.3),("one positive",9,YEL,at(k,"Testing again")),("two positives",91,TEAL,b+.3))):
        x=480+i*480; g=e(t,ts,.8); h=max(4,480*v/100*g); rr(c,x-120,790-h,240,h,12,col,min(1,3*g)); text(c,f"{v}%",x,760-h,84,col,g,900); text(c,l,x,860,48,FG,e(t,ts),700)
    text(c,"if the errors are independent",700,290,42,DIM,e(t,at(k,"If the two")),600)
def care(c,t):
    k="care"; title(c,"A different start, a different answer",t); a,b=at(k,"symptoms"),at(k,"you don't start"); 
    text(c,"random screening",560,340,56,DIM,e(t,.2),700); text(c,"start: 1 in 1,000",560,440,76,FG,e(t,.2),900); text(c,"symptoms or high risk",1360,340,56,DIM,e(t,a),700); text(c,"start: higher",1360,440,76,YEL,e(t,b),900); line(c,W/2,270,W/2,480,PANEL,1,5)
    z=at(k,"Ask your"); rr(c,460,600,1000,190,30,TEAL,e(t,z)); text(c,"Real result? Ask your doctor.",W/2,716,58,BG,e(t,z),900)
def end(c,t):
    k="end"; text(c,"“99% accurate”",W/2,370,100,FG,e(t,.1),900); a=at(k,"How rare"); text(c,"But how rare is the thing?",W/2,600,105,YEL,e(t,a),900)
def thumb(c):
    text(c,"99% accurate.",50,170,115,FG,1,900,"l"); text(c,"You test positive.",50,310,88,FG,1,900,"l"); text(c,"Sick?",50,570,130,DIM,1,900,"l"); text(c,"9%",430,640,225,YEL,1,900,"l"); c.save(); c.rotate(8,1065,480); card(c,1065,480,1); c.restore()
E.cli(dict(hook=hook,count=count,pos=pos,ratio=ratio,why=why,retest=retest,care=care,end=end),thumb)
