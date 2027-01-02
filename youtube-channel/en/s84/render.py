"""A square cake, seven people, equal cake and equal frosting."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S84(Real):
    SUBT="equal"
    CUT=(("works","end"),)
    BEATS=dict(can=("q","Can you cut"),seven=("q","for seven"),frost=("q","and the same amount"),dont=("a","Don't measure"),meas=("a","Measure the edge"),walk_=("a","Walk once"),split=("a","and split"),cutt=("a","Now cut"),some=("w","Some pieces"),dont2=("w","and some"),equal=("w","But they"),height=("w","Same height"),same=("w","same length"),so=("w","So, same"),works=("x","It works"),five=("x","five"),nine=("x","nine"),tw=("x","twenty-three"),just=("x","Just split"))
    HOLD={"a":1.35,"w":.35,"x":1.5}; DISP=[("fairly for seven people","fairly for 7 people"),("into seven equal parts","into 7 equal parts"),("for five, nine, or twenty-three people","for 5, 9, or 23 people")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.dont-.1,.2)); s.title(c,["Square cake,","*7 equal pieces?*"],190,112,a); s.timer(c,t,372)
        a=e(t,s.dont+.05,.2)*(1-sm(t,s.meas-.1,.15)); s.title(c,["Equal angles? *No!*"],200,108,a)
        a=e(t,s.meas+.1,.25)*(1-sm(t,s.some-.1,.2)); s.title(c,["Measure *the edge!*"],200,108,a)
        w0,w1=s.walk_+.05,s.split+.75
        for i in range(7): x,y=A(f"m{i}"); s.tagp(c,str(i+1),x,y-6,46,"#FFFFFF",pop(t,w0+(w1-w0)*INV(i/7)+.2,.25)*(1-sm(t,s.cutt+.1,.2)))
        a=e(t,s.some,.25)*(1-sm(t,s.equal-.1,.2)); s.title(c,["Corner or no corner"],200,100,a)
        g=pop(t,s.equal+.05,.35)*(1-sm(t,s.height-.1,.2)); s.title(c,["*All 7 equal!*"],200,128,min(1,g),max(.01,g))
        a=e(t,s.height,.25)*(1-sm(t,s.works-.1,.2)); s.title(c,["*Same height*"]+(["*+ same edge*"] if t>s.same else [])+(["= same cake!"] if t>s.so else []),165,96,a)
        a=e(t,s.works,.25); s.title(c,["Works for"],180,104,a)
        for n,t0,t1 in((5,s.five-.05,s.nine-.08),(9,s.nine-.05,s.tw-.08),(23,s.tw-.05,99)): g=pop(t,t0,.25)*(1-sm(t,t1-.04,.05)); s.title(c,[f"*{n} people!*"],305,128,min(1,g),max(.01,g))
    LAND=((.35,95.,.65),(.60,130.,.25))
    def sounds(s):
        w0,w1=s.walk_+.05,s.split+.75; o=[(s.seven+.10+.08*i,"mar",note(5+i),.30,-.5+.16*i) for i in range(7)]+[(s.dont+.05+.04*i,"wood",150.+8*i,.35,0.) for i in range(7)]+[(w0+(w1-w0)*INV(i/7)+.15,"mar",note(5+i),.46,-.4+.13*i) for i in range(7)]
        o+=[(s.cutt+.30+.235*i+.10,"clack",1200.+60*(i%3),.55,-.2+.07*i) for i in range(7)]+[(s.cutt+.30+.235*i+.13,"wood",150.+14*i,.45,0.) for i in range(7)]
        o+=[(s.some+.30+.11*i,"mar",note(6),.30,-.3+.1*i) for i in(1,3,4,6)]+[(s.dont2+.10+.07*i,"mar",note(9),.30,-.3+.1*i) for i in(0,2,5)]+[(s.height+.05,"mar",note(7),.45,0.),(s.same+.05,"mar",note(9),.45,0.),(s.so+.05,"bell",note(12),.38,0.)]
        return o+[(q,"mar",note(n),.45,0.) for q,n in((s.five,6),(s.nine,8),(s.tw,11))]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.meas-.05,"whoosh"),(s.equal+.05,"ding"),(s.height-.3,"whoosh"),(s.just+.3,"ding")]
def INV(v):
    a,b=0.,1.
    for _ in range(30): m=(a+b)/2; a,b=(m,b) if m*m*(3-2*m)<v else (a,m)
    return (a+b)/2
if __name__=="__main__": S84(D).cli()
