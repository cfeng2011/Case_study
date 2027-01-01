"""Newton's cannon: throw a ball around the Earth"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
class S126(Real):
    THINK=.05; FY=0; SUBT="ninety"; SUBD=2.5; HOLD={"q":.75,"a":.55,"b":.35,"c":1.15,"d":.45,"e":1.5}
    BEATS=dict(back=("q","back"),t6=("a","Six thousand"),t12=("a","Twelve"),t16=("a","Sixteen"),t17=("b","But at"),falling=("b","it keeps"),missing=("b","and keeps"),ninety=("c","Ninety"),thats=("d","That's"),station=("d","space station"),t25=("e","And twenty"),bye=("e","Bye"))
    def draw(s,c,t):
        s.shade(c,0,430,.40); s.shade(c,1920,1330,.40); A=s.an; bk=s.ninety+1.28
        s.title(c,["How fast to hit","*yourself in the back?*"],185,116,1-sm(t,s.t6-.17,.12))
        for L,b,z,sz,y in((["*6,000 mph*","(9,700 km/h)"],s.t6,s.t12,132,185),(["*12,000 mph*","(19,300 km/h)"],s.t12,s.t16,132,185),(["*16,500 mph*","(26,600 km/h)"],s.t16,s.t17,132,185),(["*17,000 mph*","(27,400 km/h)"],s.t17+.25,s.falling,132,185),(["It keeps *falling*"],s.falling,s.missing,132,235),(["... and *missing!*"],s.missing,s.ninety,132,235),(["*90 minutes* later ..."],s.ninety,bk,124,235),(["*OUCH!*"],bk,bk+1.05,210,255),(["That's how the","*Space Station* stays up"],s.thats-.1,s.t25,104,185),(["*25,000 mph*","(40,200 km/h)"],s.t25,s.bye,132,185),(["*Bye-bye, ball!*"],s.bye,1e9,144,235)): g=pop(t,b,.22)*(1-sm(t,z-.13,.11)); s.title(c,L,y,sz,min(1,g),max(.01,g))
        for i,(k,b,d,z) in enumerate((("840 km",s.t6+.12,.75,s.t12-.1),("2,200 km",s.t12+.12,.95,s.t16-.1),("8,500 km",s.t16+.12,1.55,s.ninety-.2))): x,y=A(f"l{i}"); g=pop(t,b+d+.05,.25)*(1-sm(t,z,.12)); w=tw(k,46)+44; s.tagp(c,k,min(x+(165 if i==0 else 120),1066-w/2),y-(20 if i==0 else 30),46,"#FFFFFF",g)
        a=s.t17+.55; u=(t-a)/(bk-a); g=pop(t,a,.25)*(1-sm(t,bk+.25,.15)); s.tagp(c,f"{round(90*min(1,max(0,u)))} min",540,372,54,YEL if u>=1 else "#FFFFFF",g)
    def sounds(s):
        bk=s.ninety+1.28; a=s.t17+.55; o=[]
        for h in(s.back+.12,bk): o+=[(h,"clack",700.,.75,-.1),(h+.01,"thud",150.,.7,0.),(h+.10,"bell",note(12),.25,.2),(h+.20,"bell",note(14),.2,-.2)]
        for i,(b,d) in enumerate(((s.t6+.12,.75),(s.t12+.12,.95),(s.t16+.12,1.55))): o+=[(b+d,"thud",110.-12*i,.6,.1+.25*i),(b+d+.02,"soft",note(2),.3,.1+.25*i)]
        o+=[(a+(bk-a)*(i+.5)/14,"mar",note(1+i),.20,.6*math.sin((i+.5)/14*math.tau)) for i in range(14)]
        return o+[(s.thats+.1+.09*i,"bell",note(n),.24,-.3+.2*i) for i,n in enumerate((5,7,9,12))]+[(s.bye+.1+.16*i,"mar",note(n),.28,.1+.15*i) for i,n in enumerate((12,9,7,5,2))]
    def __init__(s,d): super().__init__(d); s.UI+=[(.28,"whoosh")]+[(b,"whoosh") for b in(s.t6+.08,s.t12+.08,s.t16+.08,s.t17+.50,s.t25+.10)]
if __name__=="__main__": S126(D).cli()
