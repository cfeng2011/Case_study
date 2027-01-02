"""A boat of one ton and one bucket of water: can it float?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S200(Real):
    SUBT="yes"; SUBD=.9; BY=408; FY=0; HOLD={"a":1.5,"w":.85,"x":1.5}
    BEATS=dict(ton=("q","one ton"),can=("q","Can it"),buck=("q","one bucket"),yes=("a","Yes"),feel=("w","A boat can't"),only=("w","It only"),touch=("w","the water that"),build=("w","So build"),fits=("w","fits the"),thin=("w","Then a layer"),dime=("w","a dime"),lift=("w","is enough"),giant=("x","With a dock"),ship=("x","even a giant"),trucks=("x","on a few"))
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.42); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["Can a *1-ton* boat float","on *one* bucket of water?"],185,90,-1,s.go-.05); s.timer(c,t,372)
        T(["*Yes!*"],205,170,s.yes-.05,s.feel-.4,1); T(["A boat can't feel how","*much* water there is"],185,98,s.feel-.1,s.only-.12); T(["It only feels the","water that *touches* it"],185,98,s.only,s.build-.15); T(["So build a dock that","*fits perfectly*"],185,106,s.build,s.thin-.15); T(["A layer *thinner than","a dime* lifts 1 ton"],185,100,s.thin,s.giant-.4) if False else T(["A layer thinner than","a *dime* is enough"],185,104,s.thin,s.giant-.4)
        T(["A *giant ship* on a few","trucks of water"],185,98,s.ship-.05,s.total+1)
        if t<s.go:
            x,y=A("bu"); k=pop(t,s.buck-.05,.3)*(1-sm(t,s.go-.15,.15))
            if k>0: q=skia.Paint(Color4f=C4(YEL,min(1,k)),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=12); c.drawOval(skia.Rect.MakeXYWH(x-150*k,y-125*k,300*k,250*k),q)
            k=pop(t,s.ton-.05,.3)*(1-sm(t,s.go-.15,.15))
            if k>0: s.tagp(c,"1 ton",540,640,84,YEL,k)
        k=e(t,s.touch-.1,.3)*(1-sm(t,s.thin-.25,.15))
        if k>0:
            for i in range(7):
                (x0,y0),(x1,y1)=A("n%d"%i),A("h%d"%i); q=.10*math.sin(7*t); ux,uy=x1-x0,y1-y0; d=math.hypot(ux,uy); s.arrow(c,x0+ux*(.12+q*.6),y0+uy*(.12+q*.6),x0+ux*(.12+q*.6+(.78)*k),y0+uy*(.12+q*.6+.78*k),YEL,k,20)
    def sounds(s):
        rng=np.random.default_rng(8); o=[(.34,"thud",95.,1.,0.),(.35,"wood",260.,.8,0.),(.36,"clack",900.,.5,0.)]+[(.38+.03*j,"soft",float(rng.uniform(1600,3400)),.13*math.exp(-j/9),0.) for j in range(20)]+[(s.ton,"mar",note(2),.45,0.),(s.buck,"mar",note(7),.4,0.)]
        o+=[(s.go+.55+.045*j,"soft",float(rng.uniform(1500,3600)),.07,-.2) for j in range(30)]+[(s.go+1.95,"bell",note(9),.35,0.),(s.go+2.1,"bell",note(11),.3,0.)]; o+=[(s.touch+.09*i,"mar",note(3+i),.28,(-.3,.3)[i%2]) for i in range(7)]
        o+=[(s.build+.15+.16*i,"wood",200.-6*i,.35,0.) for i in range(11)]+[(s.thin+.18,"clack",1900.,.5,.3),(s.thin+1.3,"tick",1800.,.5,.3),(s.lift,"bell",note(10),.3,0.)]+[(s.trucks-.15+.18*i+.7,"thud",140.,.5,(-.4,0.,.4)[i]) for i in range(3)]; return o
    def __init__(s,d): super().__init__(d); s.UI+=[(.03,"whoosh"),(s.go+.02,"whoosh"),(s.yes-.05,"ding"),(s.feel-.28,"whoosh"),(s.build,"whoosh"),(s.thin-.2,"whoosh"),(s.giant-.28,"whoosh"),(s.trucks-.1,"whoosh")]
if __name__=="__main__": S200(D).cli()
