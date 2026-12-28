import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D]
from qlib import *; from stages3 import *; import qlib
q,a="q","a"
QS=[
dict(st=st_billion,name="A billion seconds",ask="A billion seconds: how long is that?",opts=("3 years","32 years","300 years"),ans=1,take="Million, billion, trillion: each one is 1,000 times the last.",take_at="Million, billion, trillion",
 ev=dict(mil=(q,"A million seconds"),days=(q,"about twelve"),how=(q,"So how long"),sound=(a,"A billion sounds"),thou=(a,"But it's a thousand"),turn=(a,"So twelve days"),tril=(a,"And a trillion"),yrs=(a,"That's more than"),paint=(a,"Back then"),rhyme=(a,"Million, billion, trillion"),**{"not":(a,"They're not")})),
dict(st=st_ask,name="Yes or no",ask="How many yes-or-no questions do I need?",opts=("33","about 1,000","about 1 million"),ans=0,take="Every answer cuts the crowd in half.",take_at="Every answer cuts",
 ev=dict(think=(q,"Think of any"),yesno=(q,"I'm only allowed"),how=(q,"How many do"),list=(a,"Put everyone"),half=(a,"Is your person"),out=(a,"Yes or no, half"),same=(a,"Then I ask"),ten=(a,"After ten"),twenty=(a,"After twenty"),thirty3=(a,"And after thirty"),cuts=(a,"Every answer cuts"))),
dict(st=st_moon,name="Earth and Moon",ask="How far apart do you put them?",opts=("half a meter","2 meters","7 meters"),ans=2,take="Almost every picture of it is wrong.",take_at="In most pictures",
 ev=dict(shrink=(q,"Shrink the Earth"),moon=(q,"and the Moon"),far=(q,"How far"),thirty=(a,"That's thirty"),most=(a,"In most pictures"),real=(a,"This is what"),gap=(a,"And when the Moon"),me=(a,"Mercury"),ve=(a,"Venus"),ma=(a,"Mars"),ju=(a,"Jupiter"),sa=(a,"Saturn"),ur=(a,"Uranus"),ne=(a,"Neptune"),fit=(a,"They all fit"))),
dict(st=st_jar,name="The jar",ask="When was the jar half full?",opts=("at 11:30","at 11:45","at 11:59"),ans=2,take="With doubling, you notice it when it's almost too late.",take_at="That's the trouble",
 ev=dict(bact=(q,"The bacteria"),noon=(q,"At noon"),half=(q,"When was it"),dbl=(a,"If they double"),back=(a,"Now go back"),five5=(a,"At eleven fifty-five"),still=(a,"Five minutes"),trouble=(a,"That's the trouble"),long=(a,"For a long time"),then=(a,"And then everything"))),
dict(st=st_crowd,name="All of us",ask="How much space does everyone on Earth need?",opts=("one big city","all of France","all of Africa"),ans=0,take="All of us, shoulder to shoulder, fit into Tokyo.",take_at="Tokyo is bigger",
 ev=dict(stand=(q,"Everyone on Earth"),square=(q,"Each person"),space=(q,"How much space"),four=(a,"Four people"),fourm=(a,"So four million"),eight=(a,"And eight point"),tokyo=(a,"Tokyo is",-.35),africa=(a,"Here's Africa"),france=(a,"Here's France"),all=(a,"And here's everyone"),alone=(a,"France alone"))),
dict(st=st_fold,name="Folding paper",ask="Folded 42 times: how high does it get?",opts=("above Mount Everest","above the Moon","above the Sun"),ans=1,take="The last fold adds as much as all the others together.",take_at="And the last fold",
 ev=dict(sheet=(q,"is a tenth"),fold=(q,"You fold it"),how=(q,"How high"),every=(a,"Every fold"),seven=(a,"After seven"),t24=(a,"After twenty-four"),t30=(a,"After thirty"),last=(a,"And the last fold"),**{"try":(a,"Just don't")},record=(a,"The world record"))),
dict(st=st_order,name="The deck of cards",ask="Has anyone ever held this exact order?",opts=("sure, many times","once or twice","almost certainly never"),ans=2,take="There are more orders than atoms on Earth.",take_at="That's more than all",
 ev=dict(deck=(q,"You give a deck"),anyone=(q,"Has anyone"),first=(a,"For the first card"),next=(a,"For the next"),then=(a,"Then fifty"),mult=(a,"Multiply them"),atoms=(a,"That's more than all"),every=(a,"If everyone alive"),so=(a,"So after your"))),
dict(st=st_glass,name="A glass of water",ask="Which number is bigger?",opts=("glasses in all oceans","molecules in one glass","about the same"),ans=1,take="More molecules in a glass than glasses in the sea.",take_at="About fifteen hundred",
 ev=dict(glass=(q,"You have one"),which=(q,"Which number"),times=(a,"There are fifteen"),pour=(a,"So pour"),mixed=(a,"and wait until"),fill=(a,"Then fill it"),about=(a,"About fifteen hundred"))),
]
def icon(c,i,t):
    if i==0: clock(c,0,-8,84,(t*40)%60)
    elif i==1: [man(c,-60+j*60,70 if j!=1 else 74,1.15 if j!=1 else 1.45,SLATE if j!=1 else YEL) for j in(0,2,1)]
    elif i==2: globe(c,-70,-8,58,t+8); moon(c,96,-34,16)
    elif i==3: jar(c,-52,76,104,132,.5,1,t)
    elif i==4: [man(c,-110+j%6*44,30+j//6*58,.78,CC5[(j*5+j//6)%6]) for j in range(12)]
    elif i==5: sheets(c,0,72,150,9,1,130)
    elif i==6: [(c.save(),c.translate(-56+j*56,-6+10*abs(j-1)),c.rotate(-16+j*16),pcard(c,0,0,140,(1,24,37)[j]),c.restore()) for j in range(3)]
    else: tumbler(c,0,78,116,152,.72); [h2o(c,-24+j%2*46,-6+j//2*44,.6,1,20*math.sin(t+j)) for j in range(4)]
class Q3(Quiz):
    HEAD="8 numbers your brain can't handle"; icon=staticmethod(icon)
    ROWS=(("0–3","your brain works like everybody else's","Zero to three",DIM),("4–6","that's really good","Four to six",TEAL),("7–8","are you sure you're human?","Seven or eight",YEL))
def thumb(c):
    backdrop(c,2,1280,720); clock(c,1035,330,196,10.5); text(c,"1 million seconds",54,140,80,FG,1,900,"l"); text(c,"= 12 days",54,275,136,TEAL,1,900,"l"); text(c,"1 billion seconds",54,470,90,FG,1,900,"l"); text(c,"= ?",54,660,210,YEL,1,900,"l")
E=Q3(D,QS)
if __name__=="__main__": E.cli(thumb)
