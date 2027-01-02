"""How many turns around a pole until a mouse can hold a car?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
MU=.25; CAR=1200.; need=lambda n: CAR/math.exp(MU*math.pi*(2*n+1))      # kilograms that hold the car: half a turn over the pole and n full turns
assert 4.7<math.exp(MU*math.tau)<5.0 and need(2)<25 and need(1)>100 and need(4)<1.2 and need(3)>4.5 and need(7)<.010 and need(6)>.040      # one person, a cat of 4 kg, a mouse of 20 g
class S194(Real):
    SUBT="seven1"; SUBD=.55; BY=408; FY=0; HOLD={"a":.95,"w":.75,"x":1.6}
    BEATS=dict(how=("q","How many"),until=("q","until"),seven1=("a","seven"),every=("w","Every"),five=("w","about five"),stronger=("w","as strong"),two=("w","After two"),person=("w","one person"),four=("w","After four"),seven2=("w","And after seven"),mouse=("w","a mouse"),ship=("x","That's how"),whole=("x","a whole"),few=("x","a few"),enough=("x","are enough"))
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.45); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["How many *turns* until a","mouse can hold a car?"],185,104,-1,s.go-.05); s.timer(c,t,372)
        T(["*Only 7!*"],205,160,s.seven1-.05,s.every-.15,1); T(["Each turn: about","*5 times* stronger"],185,112,s.every,s.two-.15)
        T(["2 turns:","*one person*"],185,120,s.two,s.four-.15); T(["4 turns:","*a cat*"],185,120,s.four,s.seven2-.15); T(["7 turns:","*a mouse!*"],185,120,s.seven2,s.ship-.45)
        T(["One sailor holds","*a whole ship*"],185,112,s.ship,s.few-.15); T(["A few turns","are *enough!*"],185,116,s.few,s.total+1)
        a=e(t,.02,.2)*(1-sm(t,s.ship-.45,.12))
        if t<s.ship-.33:
            x,y=A("car"); s.tagp(c,"2,600 lb",x,min(y+62,1415),52,"#FFFFFF",a if t>.25 else 1.)
            if s.until<t<s.go+.1: x,y=A("beam"); s.tagp(c,"? turns",x,y-62,60,YEL,pop(t,s.how+.05,.25)*(1-sm(t,s.go-.1,.15)))
            if s.how<=t<=s.until: x,y=A("beam"); s.tagp(c,"? turns",x,y-62,60,YEL,pop(t,s.how+.05,.25))
            for i in range(7):
                g=pop(t,s.go+.10+.12*i,.2)*(1-sm(t,s.every-.25,.15))
                if g>0: x,y=A(f"c{i}"); s.tagp(c,str(i+1),x,y+205,46,YEL,g)
            x,y=A("beam"); s.tagp(c,"1 turn",x,y-62,56,YEL,pop(t,s.stronger-.25,.25)*(1-sm(t,s.two-.25,.12)))
            x,y=A("sw")
            for q,b,z in(("550 lb? No: 250",1e9,0),("needs 250 lb",s.stronger-.15,s.two-.25),("needs 52 lb",s.two+.25,s.four-.25),("needs 2 lb",s.four+.25,s.seven2-.25),("needs 0.3 oz",s.seven2+.35,s.ship-.45)): s.tagp(c,q,x-30,y+66,48,"#7CF29A",pop(t,b,.25)*(1-sm(t,z,.12)))
    def sounds(s):
        o=[(.22,"wood",300.,.5,.3),(.22+.51,"thud",120.,.9,-.3),(.66,"clack",1200.,.6,.4),(s.how,"wood",520.,.4,0.)]
        o+=[(s.go+.10+.12*i,"mar",note(3+i),.45,-.4+.13*i) for i in range(7)]+[(s.seven1,"bell",note(11),.35,0.),(s.go+1.1,"bell",2400.,.2,.4),(s.go+1.22,"bell",2700.,.2,.4)]
        o+=[(s.stronger-.25,"mar",note(4),.4,0.)]+[(s.two-.1+.14*i,"mar",note(4+i),.4,0.) for i in range(2)]+[(s.four-.1+.12*i,"mar",note(4+i),.4,0.) for i in range(4)]+[(s.seven2-.1+.09*i,"mar",note(4+i),.4,0.) for i in range(7)]
        o+=[(s.ship+.3,"wood",260.,.5,-.1),(s.ship+1.0,"wood",230.,.4,-.1),(s.enough,"mar",note(8),.45,-.2),(s.enough+.14,"mar",note(10),.45,-.2)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(.18,"whoosh"),(s.how-.25,"whoosh"),(s.go+.04,"whoosh"),(s.seven1-.05,"ding"),(s.ship-.32,"whoosh")]
if __name__=="__main__": S194(D).cli()
