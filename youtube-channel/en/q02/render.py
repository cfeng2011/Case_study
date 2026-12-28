import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D]
from qlib import *; from stages2 import *; import qlib
q,a="q","a"
QS=[
dict(st=st_cards,name="Three cards",ask="How often is the other side red?",opts=("1 out of 2 times","2 out of 3 times","3 out of 4 times"),ans=1,take="Count the red sides, not the cards.",take_at="Two of the three",
 ev=dict(rr=(q,"One is red"),bb=(q,"One is blue"),rb=(q,"And one is"),pull=(q,"I pull one"),table=(q,"and put it"),see=(q,"The side you see"),bet=(q,"I bet you"),feel=(a,"It feels like"),dont=(a,"But don't count"),sides=(a,"Count the red"),three=(a,"There are three"),two3=(a,"Two of the three"),so=(a,"So two times"),mil=(a,"A million"))),
dict(st=st_run,name="The streak",ask="100 flips: how often do I get 6 in a row?",opts=("about 5%","about 30%","about 80%"),ans=2,take="Real luck is streakier than you think.",take_at="But in a hundred",
 ev=dict(flip=(q,"You flip a coin"),six=(q,"six times in a row"),look=(a,"here's one"),look2=(a,"here's another"),rare=(a,"With only six"),odds=(a,"It's one chance"),hundred=(a,"But in a hundred"),prof=(a,"A math professor"),coin=(a,"His students"),made=(a,"or just make"),none=(a,"If there was"),fake=(a,"he called"))),
dict(st=st_names,name="Names in a hat",ask="1,000 people: how often do I win?",opts=("almost every time","nothing changes","almost never"),ans=1,take="On average, it's one person. Always.",take_at="On average",
 ev=dict(put=(q,"Ten people put"),draw=(q,"and everyone draws"),win=(q,"I win that bet"),thou=(q,"Now, what if"),less=(a,"With a thousand"),more=(a,"But there are also"),cancel=(a,"The two cancel"),nobody=(a,"And the chance"),thirty7=(a,"about thirty-seven"))),
dict(st=st_efron,name="Strange dice",ask="Who's the favorite?",opts=("me, every time","you, picking first","nobody, it's even"),ans=0,take="No die is the best, so never choose first.",take_at="so you never want",
 ev=dict(show=(q,"Here are four"),pick=(q,"You pick any"),then=(q,"Then I pick"),roll=(q,"We both roll"),high=(q,"and the higher"),who=(q,"Who's the favorite"),beat=(a,"Because whichever"),r=(a,"Red beats"),b=(a,"Blue beats"),g=(a,"Green beats"),y=(a,"And yellow"),best=(a,"There is no best"),gates=(a,"Bill Gates says"),tried=(a,"once tried"),look=(a,"Gates looked"),told=(a,"and told Buffett"))),
dict(st=st_petersburg,name="The infinite ticket",ask="How often do you make a profit?",opts=("1 time in 2","1 time in 4","1 time in 16"),ans=2,take="An infinite average can still be a bad deal.",take_at="But I'm not",
 ev=dict(flip=(q,"I flip a coin"),one=(q,"If that's the first"),two=(q,"The second flip"),three=(q,"The third"),dbl=(q,"It doubles"),ticket=(q,"A ticket costs"),paper=(q,"and on paper"),how=(q,"How often"),half=(a,"Half of all"),profit=(a,"To make a profit"),four=(a,"four tails"),where=(a,"So where does"),line=(a,"Every line"),never=(a,"and the table never"),rich=(a,"But I'm not"),million=(a,"pay you a million"),stops=(a,"the table stops"),worth=(a,"and your ticket"),paid=(a,"You paid"))),
dict(st=st_sixeight,name="Two sevens",ask="Who's the favorite?",opts=("you","me","nobody, it's even"),ans=1,take="My order doesn't matter. That's my head start.",take_at="But I don't care",
 ev=dict(roll=(q,"We keep rolling"),you=(q,"You're waiting"),me=(q,"I'm waiting"),seven=(q,"And seven is"),start=(a,"So for a good"),six=(a,"and you only"),games=(a,"We played"),edge=(a,"That may not"),roul=(a,"But it's a bigger"))),
dict(st=st_penney,name="Heads, heads, heads",ask="How often do I win?",opts=("1 out of 2 times","2 out of 3 times","7 out of 8 times"),ans=2,take="My pattern is on the way to yours.",take_at="I'm done",
 ev=dict(you=(q,"You win with"),me=(q,"I win with"),both=(q,"In any three"),only=(a,"You can only win"),eight=(a,"That's one chance"),tails=(a,"If they're not"),right=(a,"right before"),l1=(a,"Tails, heads, heads"),l2=(a,"heads, heads. I'm"),l3=(a,"heads. I'm done"),done=(a,"one flip before"),every=(a,"And it works"))),
dict(st=st_deck,name="Say now",ask="With a perfect strategy, how often do you win?",opts=("half the time","about 60%","about 70%"),ans=0,take="You're always betting on the last card.",take_at="So you're really",
 ev=dict(turn=(q,"I turn over"),now=(q,"say, now"),red=(q,"If the next card"),wait=(a,"Say you wait"),small=(a,"That gives you"),never=(a,"But in one deck"),comes=(a,"never comes"),eats=(a,"That eats up"),neat=(a,"Here's the neat"),next=(a,"the next card is"),last=(a,"as the very last"),really=(a,"So you're really"),fixed=(a,"and that one was"),ten=(a,"I tried ten"),fair=(a,"The only fair"))),
]
def icon(c,i,t):
    if i==0: k=math.cos(t*2.2); face(c,-52,4,96,140,RED,1); face(c,62,4,96,140,RED if k>0 else BLUE,1,k)
    elif i==1: [coin(c,-94+j*38,14-10*math.sin(t*3+j*.6),27,"H") for j in range(6)]
    elif i==2: rr(c,-40,-92,80,54,8,FG); text(c,"Eva",0,-52,38,"#1B2742",1,900); hat(c,0,-14,.82)
    elif i==3: [ndie(c,-60+j%2*120,-36+j//2*88,76,(4,3,2,5)[j],ED[j][0]) for j in range(4)]
    elif i==4: text(c,"∞",0,70,220,YEL,1,900)
    elif i==5: die(c,-56,4,92,1+int(t*2)%6,1,-8); die(c,58,4,92,6-int(t*2)%6,1,10)
    elif i==6: trio(c,0,-36,34,"HHH"); trio(c,0,54,34,"THH")
    else: pcard(c,-46,4,150,7); pcard(c,56,4,150,36)
class Q2(Quiz):
    HEAD="8 bets. Only 1 is fair."; icon=staticmethod(icon)
    ROWS=(("0–3","keep your money in your pocket","Zero to three",DIM),("4–6","that's really good","Four to six",TEAL),("7–8","remind me never to bet against you","Seven or eight",YEL))
def thumb(c):
    backdrop(c,2,1280,720); text(c,"You pick",44,195,144,FG,1,900,"l"); text(c,"first.",44,345,144,FG,1,900,"l"); text(c,"I still win.",44,600,144,YEL,1,900,"l")
    for i,(x,y,n,d) in enumerate(((880,165,4,-8),(1115,225,3,7),(1125,480,6,-6),(890,420,5,9))): ndie(c,x,y,215,n,ED[i][0],1,d)
E=Q2(D,QS)
if __name__=="__main__": E.cli(thumb)
