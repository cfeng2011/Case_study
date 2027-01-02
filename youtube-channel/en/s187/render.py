"""A tennis ball on a basketball: dropped together, the tennis ball goes up more than three times as high as it fell."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
# own calculation: basketball m=0.60 kg comes back from the floor with 77 % of its speed (FIBA: dropped from 1.80 m, it must come back to 1.035-1.085 m), tennis ball 0.058 kg, the hit between the balls keeps 75 % (tennis ball: 135-147 cm after 254 cm) -> height 3.3 x
def times(m1=.60,m2=.058,e1=.77,e2=.75): V=(m1*e1-m2)/(m1+m2); return (V+e2*m1/(m1+m2)*(1+e1))**2
class S187(Real):
    SUBT="four"; SUBD=.9; HOLD={"a":1.5,"w":.5,"x":1.5}; FY=0
    BEATS=dict(drop=("q","Drop both"),how=("q","How high"),way=("a","Way up"),four=("a","three times"),why=("w","The basketball"),floor=("w","the floor"),up=("w","comes back"),still=("w","The tennis"),down=("w","way down"),crash=("w","Crash"),gives=("w","gives its"),perfect=("x","Perfect"),nine=("x","nine times"),three=("x","a stack"),forty=("x","Forty"))
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; tc=s.go+.06
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["Drop *both* together:","*how high* does it fly?"],185,104,-1,s.go-.05); s.timer(c,t,372)
        T(["More than *3x*","as high as it fell!"],185,120,s.four-.1,s.why-.4,1)
        T(["The basketball","comes back *up*"],185,108,s.why,s.still-.12); T(["The tennis ball still","comes *down*"],185,104,s.still,s.crash-.20); T(["*CRASH!*"],205,170,s.crash,s.gives-.45,1); T(["The big one gives","*its energy* away"],185,108,s.gives-.3,s.perfect-.3)
        T(["Perfect balls: *9x!*"],205,120,s.perfect-.1,s.three-.35); T(["*3 balls?*"],205,140,s.three-.2,s.forty-.1); T(["3 balls: *49x!*"],205,136,s.forty,s.total+1,1)
        # how far it fell, and the same length again and again on the way up
        def bar(k,g,col):
            x,y=A("m%d"%k); _,y1=A("m%d"%(k+1)); X=x+self_w
            if g>0: rr(c,X-9,y1+4,18,y-y1-8,9,"#05080F",.55*min(1,g)); rr(c,X-6,y1+7,12,y-y1-14,6,col,min(1,g)); s.tagp(c,f"{k+1}x",X+78,(y+y1)/2,50,col,g)
        self_w=215
        for k in range(3):
            H=2.; G_=13.2/.81; v0=math.sqrt(2*G_*6.6); u=tc+.07+(v0-math.sqrt(max(0,v0*v0-2*G_*H*(k+1)*.985)))/G_; bar(k,pop(t,u,.22)*(1-sm(t,s.why-.42,.15)),YEL if k<2 else "#35D07F")
        a=e(t,s.how-.05,.2)*(1-sm(t,tc,.1))
        if a>0: x,y=A("z0"); _,y1=A("s"); X=x+185; p=P("#FFFFFF",.9*a,6); p.setPathEffect(skia.DashPathEffect.Make([18,15],0)); c.drawLine(x-150,y1,X+70,y1,p); s.arrow(c,X,y1+8,X,y-10,"#FFFFFF",a,15); s.tagp(c,"1x",X+80,(y+y1)/2,50,"#FFFFFF",a)
        bx,by=A("b"); tx,ty=A("t")
        a=e(t,s.up-.1,.2)*(1-sm(t,s.crash-.02,.06)); s.arrow(c,bx,by+70,bx,by+70-170*min(1,max(.05,(t-s.up+.1)/.4)),YEL,a,22)
        a=e(t,s.still+.1,.2)*(1-sm(t,s.crash-.02,.06)); s.arrow(c,tx+105,ty-95,tx+105,ty-95+150*min(1,max(.05,(t-s.still-.1)/.4)),"#FFFFFF",a,22)
        for k in range(9): u=s.nine-.12-.22+.05+.085*k; x,y=A("m%d"%(k)) ; _,y1=A("m%d"%min(9,k+1)); g=pop(t,u,.2)*(1-sm(t,s.three-.4,.12)); g>0 and (rr(c,x+150,y1+3,14,y-y1-6,7,YEL if k<8 else "#35D07F",min(1,g)),s.tagp(c,f"{k+1}x",x+215,(y+y1)/2,34,YEL if k<8 else "#35D07F",g))
    def sounds(s):
        tc=s.go+.06; o=[(.10,"thud",150.,.6,0.),(.46,"clack",620.,.4,0.),(s.drop-.08,"soft",500.,.2,-.2),(tc,"thud",95.,.95,0.),(tc+.05,"clack",700.,.6,0.)]
        H=2.; G_=13.2/.81; v0=math.sqrt(2*G_*6.6); o+=[(tc+.07+(v0-math.sqrt(max(0,v0*v0-2*G_*H*(k+1)*.985)))/G_,"mar",note((3,5,8)[k]),.5,0.) for k in range(3)]+[(tc+.60,"thud",130.,.35,0.)]
        o+=[(s.why-.35+.04*j,"soft",900.*2**(-j/7),.12,0.) for j in range(10)]+[(s.floor+.02,"thud",80.,.9,0.),(s.crash,"thud",120.,.9,0.),(s.crash+.01,"clack",900.,.7,0.)]
        return o+[(s.nine-.34,"thud",95.,.9,0.)]+[(s.nine-.29+.085*k,"mar",note(3+k),.38,0.) for k in range(9)]+[(s.forty-.16,"thud",80.,1.,0.)]+[(s.forty-.14+.03*k,"soft",300.*2**(k/6),.22,0.) for k in range(16)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.go+.10,"whoosh"),(s.four-.1,"ding"),(s.crash+.03,"whoosh"),(s.nine-.28,"whoosh"),(s.forty-.10,"whoosh")]
if __name__=="__main__": print("height",round(times(),2)) if len(sys.argv)<2 else S187(D).cli()
