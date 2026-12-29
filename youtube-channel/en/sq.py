"""竖版问答短视频：把 stages.py 的画面放进 1080×1920。每支一个文件夹 en/sNN（script.json、meta.json、render.py 只有一行）。
段落固定 hook（提问，后接 3-2-1 倒数）→ answer → why → end。三个选项在问句说到 opt_at 时弹出。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from stages import *; from stages2 import *; from stages3 import *; from stages4 import *; from stages5 import *; from vlib import *   # 顺序不能反：竖版的 W、H 要覆盖横版的
h,a,w,z="hook","answer","why","end"; HERE=os.path.dirname(os.path.abspath(__file__))
S=dict(
s05=dict(st=st_rope,ask="Add 1 meter of rope.\nHow high does it lift?",opts=("under 1 mm","16 cm","1 meter"),ans=1,big="16 cm",sub="that's 6 inches",
 ev=dict(add=(h,"Now add"),lift=(h,"If you lift"),how=(h,"how high"),cat=(a,"High enough"),why=(w,"The length"),form=(w,"two pi times"),plus=(w,"So one extra"),by=(w,"one meter divided"),six=(w,"That's sixteen"),ball=(z,"Try it"),ballm=(z,"Add one meter"),same=(z,"exactly the same"))),
s06=dict(st=st_potato,ask="99% water. Then 98%.\nWhat do they weigh now?",opts=("99 kg","98 kg","50 kg"),ans=2,big="50 kg",sub="from 100 kg",
 ev=dict(w99=(h,"ninety-nine percent"),sun=(h,"They dry"),to98=(h,"ninety-eight percent"),how=(h,"What do"),look=(w,"The dry part"),dry=(w,"Now it has"),fifty=(w,"two percent of fifty"),half=(z,"half the pile"))),
s07=dict(st=st_speed,ask="30 mph there. How fast\nback to average 60?",opts=("90 mph","120 mph","impossible"),ans=2,big="Impossible",sub="at any speed",
 ev=dict(go=(h,"You drive"),back=(h,"How fast"),avg=(h,"to average"),say=(w,"Say"),sixty=(w,"That's sixty"),hour=(w,"the whole trip has"),took=(w,"But the way"),zero=(w,"Nothing is left"),thou=(z,"Even at"),fifty8=(z,"your average"))),
s08=dict(st=st_hospital,ask="Who gets more days with\nover 60% boys?",opts=("big one","small one","same"),ans=1,big="The small one",sub="more than twice as often",
 ev=dict(big=(h,"A big hospital"),small=(h,"A small one"),sim=(a,"About fifty-five"),swing=(w,"Small groups"),close=(w,"Big groups"),study=(z,"In nineteen"))),
s09=dict(st=st_plane,ask="Does the last person\nget their own seat?",opts=("1%","10%","50%"),ans=2,big="50%",sub="a coin flip",
 ev=dict(first=(h,"The first one"),rest=(h,"Everyone else"),last=(h,"What are the odds"),sim=(a,"I ran"),trick=(w,"When the last"),two=(w,"only two seats"),any=(w,"Any other"),pick=(z,"And every"),so=(z,"So it's fifty"))),
s10=dict(st=st_money,ask="Who has the money\nafter a day?",opts=("all equal","a few rich","one has all"),ans=1,big="A few are rich",sub="and nobody cheated",
 ev=dict(each=(h,"A hundred people"),sec=(h,"Every second"),day=(h,"Who has"),luck=(a,"Everyone starts",.5),after=(w,"After a day"),poor=(w,"The poorest"))),
s11=dict(st=st_monty,ask="The host tripped.\nDo you switch?",opts=("switch","stay","no difference"),ans=2,big="No difference",sub="it's 50 / 50",
 ev=dict(doors=(h,"Three doors"),hide=(h,"One car"),pick=(h,"You pick"),trip=(h,"Then the host"),open=(h,"and you see"),sw=(h,"Do you"),know=(w,"In the famous"),host=(w,"the host knows"),goat2=(w,"shows you a goat"),clue=(w,"That's a clue"),fell=(w,"But this host"),could=(w,"It could have"),games=(z,"In three hundred"),third=(z,"a third"),rest=(z,"In the rest"),look=(z,"half the time"))),
s12=dict(st=st_dice,ask="All rolls were even.\nHow many rolls?",opts=("6","3","1.5"),ans=2,big="1.5 rolls",sub="on average, not 3",
 ev=dict(roll=(h,"You roll"),back=(h,"every single roll"),how=(h,"On average"),gut=(w,"Your gut"),chance=(w,"one chance in"),three=(w,"Three rolls"),play=(w,"But play"),surv=(z,"So the games"),two=(z,"Two out of three"),avg=(z,"very first"))),
# —— 第二期：8 个赌局 ——
s13=dict(quiz=2,st=st_cards,ask="You see red. How often\nis the other side red?",opts=("1 in 2","2 in 3","3 in 4"),ans=1,big="2 out of 3",sub="not half",
 ev=dict(rr=(h,"One is red"),bb=(h,"one is blue"),rb=(h,"and one is half"),pull=(h,"I put one"),table=(h,"on the table"),see=(h,"and you see"),feel=(w,"It feels like"),dont=(w,"But don't"),sides=(w,"Count the red"),three=(w,"There are three"),two3=(z,"Two of the three"),so=(z,"belong"),mil=(z,"A million"))),
s14=dict(quiz=2,st=st_run,ask="100 coin flips. How often\ndo you get 6 in a row?",opts=("5%","30%","80%"),ans=2,big="80%",sub="4 out of 5 tries",
 ev=dict(flip=(h,"You flip"),six=(h,"six times"),look=(a,"here's one"),look2=(a,"here's another"),rare=(w,"With only six"),odds=(w,"One chance"),hundred=(w,"But in a"),prof=(z,"A math professor"),coin=(z,"Students who"),made=(z,"made up"),none=(z,"avoided long"),fake=(z,"And that gave"))),
s15=dict(quiz=2,st=st_names,ask="1,000 people draw names.\nDoes somebody get their own?",opts=("over 99%","still 63%","under 1%"),ans=1,big="Still 63%",sub="nothing changes",
 ev=dict(put=(h,"Ten people"),draw=(h,"and everyone"),win=(h,"There's a sixty"),thou=(h,"What if"),less=(w,"With a thousand"),more=(w,"But there are"),cancel=(w,"The two cancel"),nobody=(z,"At an office"))),
s16=dict(quiz=2,st=st_efron,ask="You pick a die, then I pick.\nWho has the edge?",opts=("1st to pick","2nd to pick","it's even"),ans=1,big="The 2nd to pick",sub="every single time",
 ev=dict(pre=(h,"Bill Gates says",-1),show=(h,"Four strange"),pick=(h,"You pick one"),then=(h,"Then I pick"),roll=(h,"We both roll"),high=(h,"and the higher"),who=(h,"Who has"),beat=(w,"Red beats",-.2),r=(w,"Red beats"),b=(w,"Blue beats"),g=(w,"Green beats"),y=(w,"And yellow"),best=(w,"Whichever one"),gates=(z,"So what did"),look=(z,"He looked"),told=(z,"and told Buffett"))),
s17=dict(quiz=2,st=st_petersburg,ask="Average prize: infinite.\nHow often do you profit?",opts=("1 in 2","1 in 4","1 in 16"),ans=2,big="1 in 16",sub="for a $25 ticket",
 ev=dict(flip=(h,"I flip a coin"),one=(h,"One flip"),two=(h,"Two flips"),three=(h,"Three flips"),dbl=(h,"It keeps"),ticket=(h,"A ticket"),paper=(h,"and the average"),how=(h,"How often"),profit=(w,"To make a profit"),four=(w,"four tails"),where=(w,"So where does"),line=(w,"Every line"),never=(w,"and the table"),rich=(z,"But nobody"),million=(z,"pay you a million"),stops=(z,"a million",.5),worth=(z,"your ticket"),paid=(z,"about twenty",.9))),
s18=dict(quiz=2,st=st_sixeight,ask="Two 7s, or a 6 and an 8:\nwhich comes first?",opts=("two 7s","6 and 8","it's even"),ans=1,big="6 and 8",sub="55% of the time",
 ev=dict(roll=(h,"We keep"),you=(h,"You're waiting"),me=(h,"I'm waiting"),seven=(h,"And seven"),start=(w,"So for a good"),six=(w,"and you only"),games=(z,"That's a bigger"),edge=(z,"That's a bigger"),roul=(z,"than a casino"))),
s19=dict(quiz=2,st=st_penney,ask="You: HHH. Me: THH.\nHow often do I win?",opts=("1 in 2","2 in 3","7 in 8"),ans=2,big="7 out of 8",sub="not 50 / 50",
 ev=dict(you=(h,"You win when"),me=(h,"I win when"),only=(w,"You can only"),eight=(w,"are all heads"),tails=(w,"If they're not"),right=(w,"right before"),l1=(w,"Tails, heads, heads"),l2=(w,"heads, heads. I'm"),l3=(w,"heads. I'm done"),done=(w,"one flip before"),every=(z,"And whatever"))),
s20=dict(quiz=2,st=st_deck,ask="Say NOW before a red card.\nHow often can you win?",opts=("50%","60%","70%"),ans=0,big="50%",sub="whatever you do",
 ev=dict(turn=(h,"I turn over"),now=(h,"say, now"),red=(h,"If the next"),wait=(w,"When you say"),neat=(w,"When you say"),next=(w,"the next card is"),last=(w,"as the very last"),really=(w,"So you're"),fixed=(w,"and that one"),ten=(z,"I tried ten"),fair=(z,"came out at",.6))),
# —— 第三期：8 个大脑处理不了的数字 ——
s21=dict(quiz=3,st=st_billion,ask="1 million seconds = 12 days.\n1 billion seconds = ?",opts=("3 years","32 years","300 years"),ans=1,big="32 years",sub="a thousand times more",
 ev=dict(mil=(h,"A million seconds"),days=(h,"about twelve"),how=(h,"So how long"),sound=(w,"A billion sounds"),thou=(w,"But it's a thousand"),turn=(w,"So twelve days"),tril=(z,"And a trillion"),yrs=(z,"That's more than"),paint=(z,"Back then"),rhyme=(z,"Back then",99),**{"not":(z,"Back then",99)})),
s22=dict(quiz=3,st=st_ask,ask="How many yes-or-no questions\nto find anyone on Earth?",opts=("33","1,000","1 million"),ans=0,big="33 questions",sub="for 8.3 billion people",
 ev=dict(think=(h,"Think of any"),yesno=(h,"I can only"),how=(h,"How many do"),list=(w,"Put everyone"),half=(w,"Is your person"),out=(w,"Yes or no, half"),same=(w,"Then I ask"),ten=(z,"After ten"),twenty=(z,"After twenty"),thirty3=(z,"And after thirty"),cuts=(z,"And after thirty",99))),
s23=dict(quiz=3,st=st_moon,ask="Earth is a basketball.\nHow far is the Moon?",opts=("half a meter","2 meters","7 meters"),ans=2,big="7 meters",sub="that's 23 feet",
 ev=dict(shrink=(h,"Shrink the Earth"),moon=(h,"and the Moon"),far=(h,"How far"),thirty=(a,"That's thirty"),most=(w,"In most pictures"),real=(w,"This is what"),gap=(z,"And when the Moon"),me=(z,"Mercury"),ve=(z,"Venus"),ma=(z,"Mars"),ju=(z,"Jupiter"),sa=(z,"Saturn"),ur=(z,"Uranus"),ne=(z,"Neptune"),fit=(z,"Neptune",.55))),
s24=dict(quiz=3,st=st_jar,ask="The jar is full at 12:00.\nWhen was it half full?",opts=("11:30","11:45","11:59"),ans=2,big="11:59",sub="one minute before full",
 ev=dict(bact=(h,"The bacteria"),noon=(h,"At noon"),half=(h,"When was it"),dbl=(w,"If they double"),back=(w,"And at eleven"),five5=(w,"the jar was only"),still=(w,"It still looked"),trouble=(z,"That's the trouble"),long=(z,"For a long time"),then=(z,"And then everything"))),
s25=dict(quiz=3,st=st_crowd,ask="Everyone on Earth, side by side.\nHow much space is that?",opts=("one big city","all of France","all of Africa"),ans=0,big="One big city",sub="for 8.3 billion people",
 ev=dict(stand=(h,"Everyone on Earth"),square=(h,"Each person"),space=(h,"How much space"),four=(w,"Four people"),fourm=(w,"So four million"),eight=(w,"And eight point"),tokyo=(w,"Tokyo is",-.35),africa=(z,"Here's Africa"),france=(z,"Here's France"),all=(z,"And here's everyone"),alone=(z,"And here's everyone",99))),
s26=dict(quiz=3,st=st_fold,ask="Fold paper 42 times.\nHow high does it get?",opts=("Mt. Everest","the Moon","the Sun"),ans=1,big="Past the Moon",sub="439,805 km",
 ev=dict(sheet=(h,"is a tenth"),fold=(h,"You fold it"),how=(h,"How high"),every=(w,"Every fold"),seven=(w,"After seven"),t24=(w,"After twenty-four"),t30=(w,"After thirty"),last=(z,"And the last fold"),**{"try":(z,"Just don't")},record=(z,"The world record"))),
s27=dict(quiz=3,st=st_order,ask="Has anyone ever held\nthis exact order?",opts=("many times","once or twice","never"),ans=2,big="Almost certainly never",sub="too many ways to shuffle",
 ev=dict(deck=(h,"You give a deck"),anyone=(h,"Has anyone"),first=(w,"For the first card"),next=(w,"For the next"),then=(w,"Then fifty"),mult=(w,"Multiply them"),atoms=(w,"That's more than all"),every=(z,"So after your",99),so=(z,"So after your"))),
s28=dict(quiz=3,st=st_glass,ask="More molecules in a glass, or\nmore glasses in the oceans?",opts=("molecules","glasses","about even"),ans=0,big="The molecules",sub="1,500 times more",
 ev=dict(glass=(h,"You have one"),which=(h,"What's more"),times=(a,"There are fifteen"),pour=(w,"So pour"),mixed=(w,"and wait until"),fill=(w,"Then fill it"),about=(z,"About fifteen hundred"))),
# —— 第四期：统计怎么骗你（用不到的段落：起止两个时刻设成一样，画面里就跳过） ——
s29=dict(quiz=4,st=st_legs,ask="How many people have more\nlegs than average?",opts=("about half","almost all","almost none"),ans=1,big="Almost everybody",sub="the average is a bit below 2",
 ev=dict(how=(h,"How many people"),three=(w,"Practically nobody"),some=(w,"But some people"),avg=(w,"So the average"),you=(w,"And if you have"),one=(z,"When a billionaire"),bar=(z,"When a billionaire"),ten=(z,"the average guest"),cent=(z,"And nobody else"))),
s30=dict(quiz=4,st=st_half,ask="Down 50%, then up 50%.\nWhere are you now?",opts=("25% down","even","25% up"),ans=0,big="25% down",sub="$100 turns into $75",
 ev=dict(fall=(h,"A stock falls"),rise=(h,"Then it goes up"),where=(h,"Where are you"),start=(w,"You start with"),lose=(w,"and you lose half"),fifty=(w,"That leaves"),win=(w,"Now you win"),of=(w,"But that's fifty"),t25=(w,"Twenty-five dollars"),so=(w,"So you end"),same=(z,"To get all"),back=(z,"To get all"),ask=(z,"So whenever"),what=(z,"Percent of what"))),
s31=dict(quiz=4,st=st_bomber,ask="Hardly any holes in the engines.\nWhere do you add armor?",opts=("on the holes","everywhere","the engines"),ans=2,big="On the engines",sub="planes hit there didn't come home",
 ev=dict(home=(h,"The bombers come"),wings=(h,"full of holes"),body=(h,"full of holes",.3),tail=(h,"full of holes",.6),eng=(h,"But there are hardly"),armor=(h,"Where do you add"),avoid=(w,"Bullets don't"),but=(w,"But the planes"),miss=(w,"So they're missing"),hole=(w,"So they're missing",99),wald=(z,"And you see it"),every=(z,"And you see it"),drop=(z,"A dropout"),book=(z,"and you read"),others=(z,"The others"))),
s32=dict(quiz=4,st=st_stones,ask="Blue does better twice.\nWho does better overall?",opts=("Yellow","Blue","a tie"),ans=0,big="Yellow",sub="real numbers, from 1986",
 ev=dict(two=(h,"Two treatments"),small=(h,"Blue does better"),large=(h,"Blue also"),all=(h,"Which one does"),which=(h,"Which one does",.3),s=(w,"Small stones"),s1=(w,"against eighty-seven",.7),l=(w,"Large stones"),l1=(w,"against sixty-nine",.7),t=(w,"All together"),t1=(w,"against eighty-three",.7),how=(z,"Most of the hard"),hard=(z,"Most of the hard",.1),easy=(z,"and most of the easy"),so=(z,"So yellow didn't"),name=(z,"It had an easier",99))),
s33=dict(quiz=4,st=st_pills,ask="20 sugar pills. How likely is it\nthat one looks like it works?",opts=("5%","64%","100%"),ans=1,big="64%",sub="at least one false alarm",
 ev=dict(test=(h,"You test twenty"),sugar=(h,"In truth"),false=(h,"But every test"),how=(h,"How likely"),safe=(w,"Twenty tests"),now=(w,"Twenty tests"),t36=(w,"And that only"),so=(w,"So most of"),lucky=(w,"some pill gets"),head=(z,"That's the one"),other=(z,"And nobody"))),
s34=dict(quiz=4,st=st_praise,ask="They do better after yelling.\nWhat does that prove?",opts=("yell more","never praise","nothing"),ans=2,big="Nothing at all",sub="next time, the luck is different",
 ev=dict(praise=(h,"After praise"),yell=(h,"After yelling"),prove=(h,"What does that prove"),perfect=(w,"A perfect flight"),gone=(w,"And next time"),terrible=(w,"A terrible flight"),too=(w,"And that goes"),dice=(z,"Watch it with"),best=(z,"We praise"),worst=(z,"and we yell"),again=(z,"Then everyone"),bw=(z,"The best got"),wb=(z,"The worst got"),word=(z,"The worst got",99))),
s35=dict(quiz=4,st=st_votes,ask="20 purple votes, 30 yellow votes.\nHow many of 5 can purple win?",opts=("2","3","4"),ans=1,big="3 out of 5",sub="with only 40% of the votes",
 ev=dict(thirty=(h,"Thirty are"),twenty=(h,"twenty are"),split=(h,"You split"),how=(h,"How many districts"),rows=(w,"Cut the map"),r2=(w,"and purple wins two"),cols=(w,"Cut it into columns"),c0=(w,"and purple wins none"),watch=(w,"But now watch"),pack=(w,"We pack"),lose=(w,"with yellow voters"),winn=(w,"And purple wins"),nobody=(z,"Nobody changed"),lines=(z,"Only the lines"),gerry=(z,"Only the lines",99),shape=(z,"Only the lines",99),name=(z,"Only the lines",99))),
s36=dict(quiz=4,st=st_friends,ask="How many people have fewer\nfriends than their friends?",opts=("50%","70%","93%"),ans=2,big="93%",sub="of 721 million Facebook users",
 ev=dict(count=(h,"Count your"),then=(h,"Then count"),fb=(h,"On Facebook"),res=(a,"Ninety-three",.7),sounds=(w,"Think about who",99),who=(w,"Think about who"),thou=(w,"Someone with a thousand"),three=(w,"Someone with three"),every=(w,"So every list"),yours=(w,"So every list",1.1),no=(z,"So no"),just=(z,"It's just math"))),
)
S.update(
# —— 第五期：8 场比赛（win=第一名从起跑到过线的秒数，和长片一样） ——
s37=dict(quiz=5,win=3.0,st=st_tracks,ask="Same start, same finish.\nWhich ball wins?",opts=("straight","curve","drop"),ans=1,big="The curve",sub="the shortest way comes in last",
 ev=dict(three=(h,"Three balls",-1),same=(h,"The same start"),fin=(h,"the same finish"),last=(w,"And the straight line"),steep=(w,"The curve starts steep"),dives=(w,"It even dives"),newton=(z,"Isaac Newton"),wheel=(z,"It's this one"))),
s38=dict(quiz=5,win=3.03,st=st_drop,ask="One drops, one is shot sideways.\nWhich one lands first?",opts=("dropped","shot","a tie"),ans=2,big="It's a tie",sub="both land at the same moment",
 ev=dict(two=(h,"One ball",-1),drops=(h,"One ball"),shot=(h,"The other one"),side=(w,"Moving sideways"),stop=(w,"Stop the race"),air=(w,"At least without"),faster=(z,"Now shoot"),enough=(z,"The ground curves"),never=(z,"So it keeps"),sat=(z,"That's a satellite"))),
s39=dict(quiz=5,win=4.13,st=st_walkway,ask="Late, and your shoe is open.\nWhere do you stop?",opts=("before it","on it","same"),ans=1,big="On the walkway",sub="you're 4 seconds faster",
 ev=dict(two=(h,"You're late",-1),shoe=(h,"and you have to tie"),red=(h,"before the moving"),blue=(h,"or on it"),who=(h,"Or doesn't"),both=(w,"You stand still"),moves=(w,"But on the walkway"),none=(w,"In front of it"),run=(z,"And if you can"),floor=(z,"Then run on"),more=(z,"Then run on",1.1),rest=(z,"Rest where"))),
s40=dict(quiz=5,win=3.3,st=st_wind,ask="A round trip, with or without wind.\nWho's home first?",opts=("wind","no wind","a tie"),ans=1,big="The one without wind",sub="40 minutes earlier",
 ev=dict(two=(h,"Two planes",-1),still=(h,"One has no wind"),wind=(h,"The other has wind"),front=(h,"and then from"),who=(h,"Who's home"),clock=(w,"The wind helps",-.3),forty=(w,"The wind helps"),hurts=(w,"And then it hurts"),longer=(w,"So it's against"),never=(z,"And if the wind"))),
s41=dict(quiz=5,win=3.0,st=st_roll,ask="Same weight, same size.\nWhich one is down first?",opts=("ring","ball","a tie"),ans=1,big="The ball",sub="every ball beats every ring",
 ev=dict(ball=(h,"A solid ball",-1),ring=(h,"A solid ball",-.9),same=(h,"The same weight"),out=(w,"The ring has"),spin=(w,"So more of its"),fwd=(w,"and less into"),strange=(z,"And size"),marble=(z,"A marble"),both=(z,"And both of them"))),
s42=dict(quiz=5,win=3.0,st=st_bowl,ask="One starts high, one starts low.\nWhich one is down first?",opts=("high one","low one","a tie"),ans=2,big="It's a tie",sub="from any height",
 ev=dict(bowl=(h,"Two balls",-1),rim=(h,"Two balls",-.8),low=(h,"Two balls",-.6),far=(w,"The high one"),steep=(w,"But it starts"),cancel=(w,"And the two"),any=(z,"It works from"),only=(z,"But only in"))),
s43=dict(quiz=5,win=4.4,st=st_guard,ask="You run twice as fast as you swim.\nWhich way is the fastest?",opts=("straight","short swim","between"),ans=2,big="In between",sub="run farther, swim less",
 ev=dict(help=(h,"Someone needs",-1),three=(h,"Someone needs",-.9),twice=(h,"You run twice"),swim=(w,"Going straight"),run=(w,"The shortest swim"),bend=(w,"The fastest way"),prof=(z,"A math professor"),throws=(z,"thirty-five"),almost=(z,"And Elvis"))),
s44=dict(quiz=5,win=4.7,st=st_board,ask="Back to front, or at random?\nWhich plane boards faster?",opts=("in order","random","a tie"),ans=1,big="Random",sub="by more than a minute",
 ev=dict(two=(h,"Two planes",-1),perfect=(h,"One boards"),random=(h,"The other one"),same=(w,"In perfect order"),bag=(w,"One person"),spread=(w,"At random, many"),once=(w,"At random, many",.7),phys=(z,"A physicist"),six=(z,"Perfect order took"),less=(z,"Random took"),faster=(z,"And window"),wnd=(z,"window seats first"),mid=(z,"window seats first",.5),aisle=(z,"window seats first",1.0))),
)
QUIZ={1:"8 easy questions",2:"8 bets, only 1 is fair",3:"8 numbers vs. your brain",4:"8 ways statistics lie",5:"8 races, 1 winner each"}   # 结尾指向哪一期长片
DISP=[("a hundred times","100 times"),("a hundred flips","100 flips"),("ninety-five","95"),("thirty-two","32"),("sixty-three percent","63%"),("eighty percent","80%"),("fifty-five percent","55%"),("twenty-five dollars","$25"),("twenty-one dollars","$21"),("two dollars","$2"),("four dollars","$4"),("eight dollars","$8"),("a million draws","1,000,000 draws"),("pay you a million","pay you $1,000,000"),("one meter","1 meter"),("sixteen","16"),("ninety-nine percent","99%"),("ninety-eight percent","98%"),("one percent","1%"),("two percent","2%"),("sixty percent","60%"),("fifty percent","50%"),("fifteen percent","15%"),("a hundred kilos","100 kilos"),("a hundred people","100 people"),("a hundred seats","100 seats"),("a hundred dollars","$100"),("a hundred thousand","100,000"),("three hundred thousand","300,000"),("a thousand","1,000"),("one dollar","$1"),
 ("thirty","30"),("sixty","60"),("forty-five","45"),("fifty-five","55"),("fifty-eight","58"),("twenty-five","25"),("fifteen","15"),("nineteen seventy-two","1972"),("fifty-fifty","50/50"),("fifty","50"),("ten people","10 people"),("one and a half","1.5"),("one kilo","1 kilo"),("two pi","2π")]
DISP3=[("twelve days","12 days"),("twelve thousand days","12,000 days"),("thirty-one thousand years","31,000 years"),("thirty-three","33"),("After ten questions","After 10 questions"),("After twenty,","After 20,"),("eight billion","8 billion"),("eight million","8 million"),("eight thousand","8,000"),("Seven meters","7 meters"),("eleven fifty-nine","11:59"),("eleven fifty-five","11:55"),("three percent","3%"),("Four people","4 people"),("four million","4 million"),("eight point three billion","8.3 billion"),("two thousand","2,000"),("forty-two times","42 times"),("seven folds","7 folds"),("twenty-four","24"),("record is twelve","record is 12"),("fifty-two","52"),("fifty-one","51"),("sixty-eight digits","68 digits"),("fifteen hundred","1,500")]   # 只给第三期用，免得改动以前的字幕
DISP4=[("ten million dollars","$10 million"),("fifty percent of fifty","50% of 50"),("a hundred percent","100%"),("twenty-five percent","25%"),("Twenty-five dollars","$25"),("seventy-five","75"),("Ninety-three percent","93%"),("eighty-seven","87%"),("Seventy-three","73%"),("sixty-nine","69%"),("seventy-eight","78%"),("eighty-three","83%"),("twenty smart pills","20 smart pills"),("a five percent","a 5%"),("Sixty-four percent","64%"),("Twenty tests","20 tests"),("thirty-six percent","36%"),("nineteen","19"),("ten best","10 best"),("ten worst","10 worst"),("Fifty voters","50 voters"),("twenty are","20 are"),("five districts of ten","5 districts of 10"),("Three out of five","3 out of 5"),("a thousand friends","1,000 friends"),("a thousand lists","1,000 lists")]   # 只给第四期用
DISP5=[("seventy-two","72"),("four in the morning","4 in the morning"),("ten seconds","10 seconds"),("forty minutes","40 minutes"),("two hours","2 hours"),("three times","3 times"),("thirty-five times","35 times"),("six minutes","6 minutes"),("less than five","less than 5")]   # 只给第五期用
class QShort(Short):
    def __init__(s,ep):
        d=f"{HERE}/{ep}"; q=s.q=S[ep]; super().__init__(d,DISP+{3:DISP3,4:DISP4,5:DISP5}.get(q.get("quiz"),[]),extra=q.get("win",0)); T=s.T={n:s.t0[v[0]]+s.at(v[0],v[1])+(v[2] if len(v)>2 else 0) for n,v in q["ev"].items()}
        T["q"]=-.6; T["ans"]=s.t0[a]+.02; T["end"]=s.total+9; T["cd"]=s.t0[h]+s.cd; x=s.txt[h]; k=max(x.rfind(". ")+2,0); o=min(s.t0[h]+s.al[h][0][k]+.5,T["cd"]-1.6); T["opt"]=[o+i*.22 for i in range(3)]
        if "win" in q: T["w"]=q["win"]; T["go"]=T["cd"]+3*CD+.04; T["ans"]=T["go"]+q["win"]; s.SFX+=[(T["go"],"go"),(T["go"],f"roll{q['win']}")]   # 比赛：数完三下起跑，过线时揭晓
        s.SFX+=[(t,"pop") for t in T["opt"]]+[(T["ans"],"ding")]+[(s.t0[k]-.1,"whoosh") for k in (w,z)]
    def frame(s,c,t):
        q,T=s.q,s.T; r=T["ans"]; c.clear(skia.Color(0x10,0x18,0x2B)) if s.plain else backdrop(c,t,W,H); c.save(); c.translate(0,70); text(c,"Gut vs Math",CX,195,34,DIM,.85,700)
        L=q["ask"].split("\n"); g=1-sm(t,r-.05,.18); sz=min(fit(x,88,900,980) for x in L)
        if g>0: [text(c,x,CX,300+i*98,sz,YEL if i else FG,g,900) for i,x in enumerate(L)]
        if t>=r: big(c,q["big"],CX,340,146,TEAL,t,r,900,940); text(c,q["sub"],CX,420,54,FG,e(t,r+.35),800)
        c.save(); c.translate(22,462); c.scale(.82,.82); q.get("quiz",1)>=3 and c.clipRect(skia.Rect.MakeLTRB(-27,-60,1290,752)); q["st"](c,t,T); c.restore()
        gone=1-sm(t,r+1.5,.3)
        if gone>0:   # 选项卡片
            for i,o in enumerate(q["opts"]):
                k=pop(t,T["opt"][i]); ok=i==q["ans"]; al=gone*(1 if ok else 1-.75*sm(t,r,.25)); hot=ok and t>=r
                if k<=0: continue
                x=40+i*302; j=1+.08*max(0,math.sin((t-r)*9))*math.exp(-(t-r)*3) if hot else 1; c.save(); c.translate(x+143,1170); c.scale(k*j,k*j); rr(c,-143,-66,286,132,24,TEAL if hot else "#22335E",al); hot or rr(c,-143,-66,286,132,24,"#5870AD",al,4)
                f=fit(o,60,900,258); text(c,o,0,20+f*.34,f,BG if hot else FG,al,900); c.drawCircle(0,-66,31,P(BG if hot else YEL,al)); text(c,"ABC"[i],0,-51,42,TEAL if hot else BG,al,900); c.restore()
        countdown(c,t,T["cd"],490,1345,84); g=T.get("go",1e9); big(c,"GO!",490,1385,170,"#57C785",t,g) if g<=t<g+.9 else None
        v=e(t,s.t0[z]+.3,.4)
        if v>0: logo(c,150,1155,.5,v); text(c,QUIZ[q.get("quiz",1)],225,1150,62,FG,v,900,"l"); text(c,"Full quiz on the channel",227,1212,44,YEL,v,800,"l")
        for u,b,g in s.caps:
            if u<=t<b:
                sp=font(76,900).measureText(" "); ws=[font(76,900).measureText(x) for _,x in g]; tw=sum(ws)+sp*(len(g)-1); X=490-tw/2 if tw<860 else CX-tw/2
                for i,(p,x) in enumerate(g): on=t>=p and (i+1==len(g) or t<g[i+1][0]); text(c,x,X,1345,76,YEL if on else FG,1,900,"l"); X+=ws[i]+sp
                break
        c.restore()
def run(f): QShort(os.path.basename(os.path.dirname(os.path.abspath(f)))).cli({})
