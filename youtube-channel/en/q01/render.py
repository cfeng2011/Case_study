import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D]
from qlib import *
q,a="q","a"
QS=[
dict(st=st_rope,name="The rope",ask="How big is the gap?",opts=("too small to see","about 16 centimeters","about 1 meter"),ans=1,take="The gap is the same for any ball, big or small.",take_at="Add one meter",
 ev=dict(add=(q,"You add just"),lift=(q,"lift it"),how=(q,"How big"),cat=(a,"A cat"),why=(a,"Here's why"),form=(a,"The length"),plus=(a,"So when you add"),by=(a,"one meter divided"),six=(a,"That's sixteen"),ball=(a,"Try it"),ballm=(a,"Add one meter"),same=(a,"exactly the same"))),
dict(st=st_potato,name="The potatoes",ask="What do they weigh now?",opts=("99 kilos","98 kilos","50 kilos"),ans=2,take="The dry kilo never changes. Only its share does.",take_at="But now it has",
 ev=dict(w99=(q,"They're ninety-nine"),sun=(q,"You leave them"),to98=(q,"ninety-eight percent water"),how=(q,"How much"),look=(a,"Look at the part"),dry=(a,"The sun can't"),fifty=(a,"two percent of fifty"),half=(a,"half the pile"))),
dict(st=st_speed,name="The drive",ask="How fast must you drive back?",opts=("90 miles an hour","120 miles an hour","it can't be done"),ans=2,take="The slow half used up all the time.",take_at="You've got zero",
 ev=dict(go=(q,"You drive"),back=(q,"How fast"),avg=(q,"to average sixty"),say=(a,"Say the town"),sixty=(a,"There and back"),hour=(a,"the whole trip has"),took=(a,"But driving there"),zero=(a,"You've got zero"),thou=(a,"Even if you"),fifty8=(a,"your average"))),
dict(st=st_hospital,name="The hospitals",ask="Who counts more days with over 60% boys?",opts=("the big hospital","the small hospital","about the same"),ans=1,take="In a 1972 study, 56% of the students said C.",take_at="In a study",
 ev=dict(big=(q,"A big hospital"),small=(q,"A small one"),sim=(a,"In a typical"),swing=(a,"Small groups"),close=(a,"Big groups"),study=(a,"In a study"))),
dict(st=st_plane,name="The lost ticket",ask="Does the last person get their own seat?",opts=("1% chance","10% chance","50% chance"),ans=2,take="Only two seats can be left at the end.",take_at="Their own, or",
 ev=dict(first=(q,"The first one"),rest=(q,"Everyone after"),last=(q,"What are the odds"),sim=(a,"I boarded"),trick=(a,"Here's the trick"),two=(a,"only two seats"),any=(a,"Any other empty"),pick=(a,"And whenever"),so=(a,"So it's fifty"))),
dict(st=st_money,name="The dollar room",ask="Who has the money after a day?",opts=("everyone, about equal","a few are rich","one person has it all"),ans=1,take="No skill, no cheating. Just luck.",take_at="Nobody was smarter",
 ev=dict(each=(q,"A hundred people"),sec=(q,"Every second"),day=(q,"What does the room"),luck=(a,"Everyone starts",.7),after=(a,"After a day"),poor=(a,"The poorest"),ways=(a,"There are just"))),
dict(st=st_monty,name="The clumsy host",ask="Should you switch to door 2?",opts=("yes, switch","no, stay","makes no difference"),ans=2,take="It matters what the host knew.",take_at="What changed",
 ev=dict(doors=(q,"Three doors"),hide=(q,"One hides"),pick=(q,"You pick"),trip=(q,"Then the host"),open=(q,"and it swings"),sw=(q,"Should you"),know=(a,"If you know the"),host=(a,"the host knows"),goat2=(a,"shows you a goat"),clue=(a,"That's a clue"),fell=(a,"But this host"),could=(a,"It could have"),games=(a,"In three hundred"),third=(a,"a third of them"),rest=(a,"In the rest"),look=(a,"The doors look"))),
dict(st=st_dice,name="The dice",ask="All rolls were even. How many rolls?",opts=("6 on average","3 on average","1.5 on average"),ans=2,take="Long games hit an odd number and get thrown out.",take_at="So the games that",
 ev=dict(roll=(q,"You roll a die"),back=(q,"every single roll"),how=(q,"On average"),gut=(a,"Your gut"),chance=(a,"one chance"),three=(a,"Three rolls"),play=(a,"But play it"),surv=(a,"So the games"),two=(a,"Two out of three"),avg=(a,"averaged one"))),
]
def icon(c,i,t):
    if i==0: globe(c,0,-8,72,t+8); ropec(c,0,-8,92,1,9)
    elif i==1: [potato(c,x,y,.95,k) for k,(x,y) in enumerate(((-42,30),(44,32),(0,-26)))]
    elif i==2: car(c,0,40,1.15,RED)
    elif i==3: rr(c,-78,-52,156,120,10,"#3A4F86"); rr(c,-24,-92,48,48,10,BLUE); text(c,"H",0,-54,38,FG,1,900); [c.drawCircle(-52+j%4*35,-18+j//4*40,11,P(TEAL if j%3 else YEL)) for j in range(8)]
    elif i==4: [rr(c,-84+j%4*44,-70+j//4*50,34,38,8,YEL if j==11 else TEAL if j%5 else "#5870AD") for j in range(12)]
    elif i==5: [dollar(c,-52+j*52,18-26*(j%2)+8*math.sin(t*4+j),32) for j in range(3)]
    elif i==6: c.save(); c.scale(.42,.42); [gdoor(c,-370+j*255,-190,j+1,0) for j in range(3)]; c.restore()
    else: die(c,-40,14,86,6,1,-10); die(c,56,-14,72,2,1,14)
class Q1(Quiz):
    def intro(s,c,t):
        u=t-s.t0["intro"]; L=s.al["intro"][1][-1]; z=1+.05*max(0,min(1,u/L)); c.save(); c.translate(960,540); c.scale(z,z); c.translate(-960,-540)
        text(c,"8 easy questions",960,150,112,FG,1,900); text(c,"Pick A, B or C. Keep score.",960,232,58,YEL,e(u,s.at("intro","pick an answer")-.2),800)
        for i in range(8):
            x,y=300+(i%4)*440,415+(i//4)*310; g=pop(t,-.3 if i==0 else .05+i*.24)
            if g>0: c.save(); c.translate(x,y); c.scale(g,g); rr(c,-190,-130,380,260,26,"#1A2850"); rr(c,-190,-130,380,260,26,"#4A60A0",.9,3); icon(c,i,t); text(c,str(i+1),-160,-86,42,YEL,1,900); c.restore()
        c.restore()
    def score(s,c,u):
        k="end"; text(c,"How did your gut do?",960,190,100,FG,e(u,0),900)
        for j,(n,x,ph,col) in enumerate((("0–3","perfectly normal","Zero to three",DIM),("4–6","seriously impressive","Four to six",TEAL),("7–8","have you seen these before?","Seven or eight",YEL))):
            g=e(u,s.at(k,ph)); y=300+j*165; rr(c,300,y,1320,135,26,"#1A2850",g); text(c,n,430,y+92,84,col,g,900); text(c,x,590,y+88,60,FG,g,800,"l")
        text(c,"Your score? Tell me in the comments.",960,880,64,YEL,e(u,s.at(k,"Tell me")),900)
def thumb(c):
    backdrop(c,2,1280,720); globe(c,985,385,205,14); ropec(c,985,385,268,1,20); arrow(c,985,176,985,130,YEL,1,10,20,True); text(c,"+1 meter",48,215,146,YEL,1,900,"l"); text(c,"of rope.",48,345,120,FG,1,900,"l"); text(c,"How high?",48,600,122,FG,1,900,"l")
E=Q1(D,QS)
if __name__=="__main__": E.cli(thumb)
