import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D]
from qlib import *; from stages5 import *; import qlib
q,a="q","a"
QS=[
dict(st=st_tracks,win=3.0,name="Three tracks",ask="Which ball gets there first?",opts=("the straight line","the curve","the steep drop"),ans=1,take="The shortest way isn't the fastest way.",take_at="The curve starts steep",
 ev=dict(three=(q,"Three balls"),same=(q,"The same start"),fin=(q,"and the same finish"),last=(a,"And the straight line"),steep=(a,"The curve starts steep"),dives=(a,"It even dives"),year=(a,"In sixteen ninety-six"),newton=(a,"Isaac Newton"),wheel=(a,"The answer is this curve"))),
dict(st=st_drop,win=3.03,name="Drop or shoot",ask="Which one hits the ground first?",opts=("the dropped one","the shot one","both at once"),ans=2,take="Going sideways doesn't change the fall.",take_at="Stop the race",
 ev=dict(two=(q,"Two balls"),drops=(q,"One just drops"),shot=(q,"The other is shot"),side=(a,"Moving sideways"),stop=(a,"Stop the race"),air=(a,"If there's no air"),faster=(a,"Shoot the ball faster"),enough=(a,"But shoot it fast"),never=(a,"Then it keeps"),sat=(a,"That's what a"))),
dict(st=st_walkway,win=4.13,name="The shoelace",ask="Who gets there first?",opts=("Red","Blue","it's a tie"),ans=1,take="Rest where you're fast, run where you're slow.",take_at="Rest where",
 ev=dict(two=(q,"Two people"),shoe=(q,"and both have to stop"),red=(q,"Red stops"),blue=(q,"Blue stops"),who=(q,"Who gets there"),both=(a,"Both of them"),moves=(a,"But while blue"),none=(a,"While red"),so=(a,"So if you need"),run=(a,"And if you can run"),floor=(a,"Run on the normal"),more=(a,"That saves more"),rest=(a,"Rest where"))),
dict(st=st_wind,win=3.3,name="There and back",ask="Who's home first?",opts=("the one with wind","the one without","it's a tie"),ans=1,take="It hurts for longer than it helps.",take_at="It's against you",
 ev=dict(two=(q,"Two planes"),still=(q,"One has no wind"),wind=(q,"The other has wind"),front=(q,"and from the front"),feels=(a,"It feels like"),clock=(a,"But look at the clock"),forty=(a,"The wind helps"),hurts=(a,"And then it hurts"),longer=(a,"It's against you"),slow=(a,"because the way back"),never=(a,"And if the wind"))),
dict(st=st_roll,win=3.0,name="Ball or ring",ask="Which one is down first?",opts=("the ring","the ball","it's a tie"),ans=1,take="Size and weight don't matter. Shape does.",take_at="Size doesn't",
 ev=dict(ball=(q,"A solid ball"),ring=(q,"and a hollow ring"),same=(q,"The same weight"),out=(a,"The ring has"),spin=(a,"So more of its"),fwd=(a,"and less into"),strange=(a,"And now it gets"),size=(a,"Size doesn't"),marble=(a,"A marble"),both=(a,"And both of them"))),
dict(st=st_bowl,win=3.0,name="High or low",ask="Which one is at the bottom first?",opts=("the high one","the low one","it's a tie"),ans=2,take="From any height, the same time.",take_at="It works from",
 ev=dict(bowl=(q,"One bowl"),rim=(q,"One starts"),low=(q,"The other starts"),let=(q,"You let them"),far=(a,"The high one has"),steep=(a,"But it starts"),cancel=(a,"And the two"),any=(a,"It works from"),only=(a,"But only in"),seen=(a,"And you've seen"),one1=(a,"It's the winning"),huy=(a,"Christiaan Huygens"),clock=(a,"when he was trying"))),
dict(st=st_guard,win=4.4,name="Lifeguards",ask="Who gets there first?",opts=("straight ahead","the shortest swim","in between"),ans=2,take="The fastest way has a bend.",take_at="The fastest way",
 ev=dict(help=(q,"Someone needs"),three=(q,"Three lifeguards"),twice=(q,"They run twice"),swim=(a,"Going straight"),run=(a,"The shortest swim"),bend=(a,"The fastest way"),light=(a,"Light does"),water=(a,"When it goes"),dog=(a,"And so does"),prof=(a,"A math professor"),throws=(a,"thirty-five times"),almost=(a,"Elvis was almost"))),
dict(st=st_board,win=4.7,name="Boarding",ask="Which plane is done first?",opts=("perfect order","random","it's a tie"),ans=1,take="Perfect order can be the slow way.",take_at="At random, people",
 ev=dict(two=(q,"Two planes"),perfect=(q,"One boards"),random=(q,"The other lets"),same=(a,"In perfect order"),bag=(a,"One person puts"),spread=(a,"At random, people"),once=(a,"so many of them"),phys=(a,"A physicist"),six=(a,"Perfect order took"),less=(a,"Random took"),faster=(a,"And even faster"),wnd=(a,"Window seats"),mid=(a,"then the middle"),aisle=(a,"then the aisle"))),
]
def icon(c,i,t):
    u=(t*.42+i*.13)%1.25
    if i==0:
        for j,n in enumerate("ABC"): path(c,[(-136+x*.285,-52+y*.285) for x,y in TR[n]["rail"][:-1]],LC[j],1,8); m=len(TR[n]["p"])-1; p=TR[n]["p"][min(m,int(m*min(1,u/TR[n]["t"])))]; ball(c,-136+p[0]*.285,-52+p[1]*.285-3,13,LC[j],u*600)
    elif i==1:
        z=min(1,u)**2; [c.drawCircle(-70+q*150*k/6,-66+150*(k/6)**2,3,P(DIM)) for q in(0,1) for k in range(7)]; line(c,-120,104,130,104,GRASS,1,10); ball(c,-70,-66+150*z,17,YEL); ball(c,-70+150*min(1,u),-66+150*z,17,RED,u*400)
    elif i==2: rr(c,-120,66,240,24,12,"#0B1326"); c.save(); c.clipRect(skia.Rect.MakeLTRB(-116,66,116,90)); [path(c,[(-150+k*34+t*50%34,71),(-141+k*34+t*50%34,78),(-150+k*34+t*50%34,85)],TEAL,1,5) for k in range(10)]; c.restore(); rr(c,-120,66,240,24,12,TEAL,1,4); walker(c,-50+t*20%100,66,.95,2,BLUE); shoe(c,34+t*20%100,-52,25,.25+t*.1%.7,YEL)
    elif i==3: streaks(c,-150,150,-50,100,t,300,1,9); fly(c,20,-18+4*math.sin(t*3),1.25,False,YEL); fly(c,-10,60+4*math.sin(t*3+2),1.25,True,BLUE)
    elif i==4: poly(c,((-140,-20),(140,96),(-140,96)),"#2C4079"); line(c,-140,-20,140,96,"#8FA6DA",1,6); z=min(1,u)**2; [f(c,-120+k+230*z*w,-48+(k+230*z*w)*.414,27,col,(k+230*z*w)*2.1) for f,k,w,col in((ring,8,.7,YEL),(ball,60,.78,RED))]
    elif i==5:
        g=lambda f:(27*1.3*(f+math.sin(f)),84-27*1.75*(1-math.cos(f))); path(c,[(g(f)[0]*1.12,g(f)[1]+17) for f in np.linspace(-3.0,3.0,40)],"#8FA6DA",1,9)
        for s0,col in((.97,YEL),(.36,RED)): f,q=swing(s0,min(1,u)); ball(c,*g(f),16,col,q)
    elif i==6: c.save(); q=skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-128,-104,262,206),18,18)); c.clipPath(q,skia.ClipOp.kIntersect,True); rr(c,-128,-104,262,206,0,WAT); rr(c,-128,40,262,70,0,SAND); line(c,-128,40,134,40,FG,.8,5); path(c,[(-96,84),(38,40),(94,-52)],BLUE,1,7,(12,10)); swimmer(c,96,-60,t); ball(c,-96,84,16,BLUE); c.restore()
    else:
        for r_ in range(6):
            for s_ in range(4): on=((r_*5+s_*7)%24)<(t*7)%30; rr(c,-112+r_*40,(-72,-34,28,66)[s_],30,28,7,(RED,YEL,TEAL)[(r_+s_)%3] if on else "#33456F")
class Q5(Quiz):
    HEAD="8 races. Which one wins?"; SUB="Pick the winner. Keep score."; icon=staticmethod(icon)
    ROWS=(("0–3","please never bet on horses","Zero to three",DIM),("4–6","you've got a good eye","Four to six",TEAL),("7–8","nobody should bet against you","Seven or eight",YEL))
def thumb(c):
    backdrop(c,2,1280,720); c.save(); c.translate(-14,-22); c.scale(1.16,1.16); [rail(c,n,LC[i],1,1,.75) for i,n in enumerate("ABC")]
    fx,fy=X1+970*K1,Y1+330*K1+RB; line(c,fx+86,fy-62,fx+86,fy-178,FG,1,8); [rr(c,fx-22+k%4*27,fy-178+k//4*24,27.5,24.5,0,FG if (k+k//4)%2 else "#0B1220") for k in range(12)]
    for i,(n,u) in enumerate((("A",.8),("B",.8),("C",.8))): x,y,q=on_track(n,u); c.drawCircle(x+4,y-20,52,P(BG,.55)); ball(c,x,y-24,47,LC[i],q,n)
    c.restore(); text(c,"WHICH BALL",470,142,fit("WHICH BALL",130,900,760),FG,1,900,"l"); text(c,"WINS?",640,300,188,YEL,1,900,"l")
E=Q5(D,QS)
if __name__=="__main__": E.cli(thumb)
