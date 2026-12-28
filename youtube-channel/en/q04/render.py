import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D]
from qlib import *; from stages4 import *; import qlib
q,a="q","a"
QS=[
dict(st=st_legs,name="Legs",ask="How many people have more legs than average?",opts=("about half","almost everybody","almost nobody"),ans=1,take="One extreme value bends an average.",take_at="It only takes",
 ev=dict(how=(q,"How many people"),three=(a,"Practically nobody"),some=(a,"But some people"),avg=(a,"So the average"),you=(a,"And if you have"),one=(a,"It only takes"),bar=(a,"When a billionaire"),ten=(a,"the average guest"),cent=(a,"And nobody else"))),
dict(st=st_half,name="Down 50%, up 50%",ask="Where are you now?",opts=("25% down","back to the start","25% up"),ans=0,take="Always ask: percent of what?",take_at="So whenever",
 ev=dict(fall=(q,"A stock falls"),rise=(q,"Then it goes up"),where=(q,"Where are you"),start=(a,"You start with"),lose=(a,"and you lose half"),fifty=(a,"That leaves"),win=(a,"Now you win"),of=(a,"But that's fifty"),t25=(a,"Twenty-five dollars"),so=(a,"So you end"),same=(a,"The percentage is"),back=(a,"To get all"),ask=(a,"So whenever"),what=(a,"Percent of what"))),
dict(st=st_bomber,name="Bullet holes",ask="Where do you add armor?",opts=("where the holes are","the same everywhere","where there are none"),ans=2,take="Ask what's missing from the picture.",take_at="So they're missing",
 ev=dict(home=(q,"The bombers come"),wings=(q,"In the wings"),body=(q,"the body"),tail=(q,"the tail"),eng=(q,"But hardly any"),armor=(q,"Where do you add"),avoid=(a,"Bullets don't"),but=(a,"But the planes"),miss=(a,"So they're missing"),hole=(a,"A hole on"),wald=(a,"During the war"),every=(a,"And you see it"),drop=(a,"A dropout"),book=(a,"and you read"),others=(a,"The others"))),
dict(st=st_stones,name="Two treatments",ask="Which one does better overall?",opts=("Yellow","Blue","it's a tie"),ans=0,take="Yellow had the easier job.",take_at="So yellow didn't",
 ev=dict(two=(q,"Two treatments"),small=(q,"Blue does better"),large=(q,"Blue also"),all=(q,"Now put"),which=(q,"Which one does"),s=(a,"Small stones"),s1=(a,"Blue wins."),l=(a,"Large stones"),l1=(a,"Blue wins again"),t=(a,"All together"),t1=(a,"Now yellow wins"),how=(a,"How can"),hard=(a,"Most of the hard"),easy=(a,"and most of the easy"),so=(a,"So yellow didn't"),name=(a,"This is called"))),
dict(st=st_pills,name="Twenty sugar pills",ask="How likely is at least one false alarm?",opts=("5%","64%","100%"),ans=1,take='Test enough things, and one will "work".',take_at="So most of",
 ev=dict(test=(q,"You test twenty"),sugar=(q,"In truth"),false=(q,"But every test"),how=(q,"How likely"),safe=(a,"One test is"),quiet=(a,"It stays quiet"),now=(a,"But now twenty"),t36=(a,"And that only"),so=(a,"So most of"),lucky=(a,"some pill gets"),head=(a,"That's the one"),other=(a,"And nobody"))),
dict(st=st_praise,name="Praise or yell?",ask="What does that prove?",opts=("yelling works","praise makes you lazy","nothing at all"),ans=2,take="After something extreme, expect something normal.",take_at="Watch it happen",
 ev=dict(praise=(q,"After praise"),yell=(q,"After yelling"),prove=(q,"What does that prove"),perfect=(a,"A perfect flight"),gone=(a,"And next time"),terrible=(a,"A terrible flight"),too=(a,"And that goes"),dice=(a,"Watch it happen"),best=(a,"We praise"),worst=(a,"and we yell"),again=(a,"Then everyone"),bw=(a,"The best got"),wb=(a,"The worst got"),word=(a,"And the dice"))),
dict(st=st_votes,name="Fifty voters",ask="How many of the 5 districts can purple win?",opts=("2","3","4"),ans=1,take="Same votes, new lines, new winner.",take_at="Nobody changed",
 ev=dict(thirty=(q,"Thirty are"),twenty=(q,"twenty are"),split=(q,"You split"),how=(q,"How many districts"),rows=(a,"Cut the map into rows"),r2=(a,"and purple wins two"),cols=(a,"Cut it into columns"),c0=(a,"and purple wins none"),watch=(a,"But now watch"),pack=(a,"We pack"),lose=(a,"Purple loses"),winn=(a,"And it wins"),nobody=(a,"Nobody changed"),lines=(a,"Only the lines"),gerry=(a,"In eighteen twelve"),shape=(a,"with a district"),name=(a,"A newspaper"))),
dict(st=st_friends,name="Your friends",ask="How many people have fewer friends than their friends?",opts=("50%","70%","93%"),ans=2,take="Popular people are on everybody's list.",take_at="So every list",
 ev=dict(count=(q,"Count your"),then=(q,"Then count"),fb=(q,"On Facebook"),res=(a,"Researchers counted"),sounds=(a,"It sounds"),who=(a,"But think about"),thou=(a,"Someone with a thousand"),three=(a,"Someone with three"),every=(a,"So every list"),yours=(a,"Yours, too"),no=(a,"So no"),just=(a,"It's just math"))),
]
def icon(c,i,t):
    if i==0: [walker(c,-78+j*78,92,1.15,2,(SLATE,YEL,SLATE)[j],1,t*3+j) for j in range(3)]
    elif i==1: line(c,-120,-50,-30,-50,FG,1,11); line(c,-30,-50,20,70,RED,1,11); line(c,20,70,110,10,GRN,1,11)
    elif i==2: plane(c,-122,-74,.244,1,t=t); holes(c,-122,-74,.244,[z for z in _BK if _part(*z)!="eng"][:46],YEL,1,4.6)
    elif i==3: box(c,-120,-50,112,120,"93",BLUE,1,68); box(c,10,-50,112,120,"87",YEL,1,68)
    elif i==4: [pill(c,-84+j%3*84,-26+j//3*76,.8,HUE[(j*3+2)%10]) for j in range(6)]
    elif i==5: bubble(c,-90,-70,190,84,"NO!!!",1,-40,52,RED); jet(c,30,84,.95,-8)
    elif i==6: votes(c,t,-125,-52,25,"purple")
    else: Q=((0,8),(-104,-34),(96,-46),(-86,74),(100,64),(10,-86)); [line(c,0,8,*z,"#5870AD",1,6) for z in Q[1:]]; [head(c,*z,25,TEAL) for z in Q[1:]]; head(c,0,8,42,YEL)
from stages4 import _BK,_part
class Q4(Quiz):
    HEAD="8 ways statistics lie to you"; icon=staticmethod(icon)
    ROWS=(("0–3","statistics can sell you anything","Zero to three",DIM),("4–6","you're hard to fool","Four to six",TEAL),("7–8","nobody can lie to you","Seven or eight",YEL))
def thumb(c):
    backdrop(c,2,1280,720); x,y,k=1035,688,4.3; walker(c,x,y,k,2,SLATE,1,0); c.save(); c.translate(x,y); c.scale(k,k); [line(c,q,-58,q*1.25,-7,YEL,1,14) for q in(-10,10)]; c.restore()
    text(c,"Most people have",54,150,fit("Most people have",104,900,690),FG,1,900,"l"); text(c,"MORE LEGS",50,300,fit("MORE LEGS",170,900,690),YEL,1,900,"l"); text(c,"than average",54,430,fit("than average",130,900,640),FG,1,900,"l"); text(c,"(really)",54,560,86,TEAL,1,900,"l")
E=Q4(D,QS)
if __name__=="__main__": E.cli(thumb)
