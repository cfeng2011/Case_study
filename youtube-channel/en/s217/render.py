"""Which of three ropes makes a knot when you pull both ends?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
FR=(.112,.214,.418,.574,.781,.882)      # where the ball passes the crossings of B (measured in the simulation)
class S217(Real):
    LAND=((.10,140.,.45),)
    BEATS=dict(which=("q","Which of"),pick=("q","Pick"),wild=("a","C looks"),cfall=("a","falls"),and_a=("a","And A"),afall=("a","Falls"),its=("a","So it's"),look_=("w","But look"),almost=("w","almost"),only=("w","Only"),inb=("x","In B"),under=("x","under"),knot=("x","And that's"))
    HOLD={"q":3.05,"a":1.35,"w":.25,"x":1.75}; SUBT="knot"; SUBD=.6
    def draw(s,c,t):
        s.shade(c,0,430,.45); s.shade(c,1920,1330,.40); A=s.an; k=(A("r")[0]-A("l")[0])/330
        for i,n in enumerate("ABC"):
            x,y=A("n"+n); win=n=="B" and t>s.its+1.; lose=(n=="C" and t>s.cfall+1.1) or (n=="A" and s.afall+.7<t<s.look_-.1); g=pop(t,.08+.12*i,.3)*(1-sm(t,s.look_-.2,.25) if n=="C" else 1)
            if g>.2: c.save(); c.translate(x,y); z=g*k*(1.2+.06*math.sin(7*t) if win and t<s.look_ else 1); c.scale(z,z); text(c,n,0,40,122,YEL if win else "#FFFFFF",.55 if lose else 1,900,"c",out=14); c.restore()
        a=e(t,-1,.25)*(1-sm(t,s.wild-.35,.2)); s.title(c,["Pull both ends: which one","*makes a knot?*"],200,98,a,1+.05*pop(t,s.which,.3)); s.timer(c,t,372)
        def one(L,b,en,y=250,size=100): g=pop(t,b,.3)*(1-sm(t,en-.14,.14)); s.title(c,L,y,size,min(1,g),max(.01,g))
        one(["C looks the *wildest...*"],s.wild,s.cfall+.15); one(["C? It *falls apart!*"],s.cfall+.25,s.and_a); one(["A? *Falls apart,* too"],s.afall,s.its); one(["*B* makes a knot!"],s.its+.55,s.look_-.05,250,112); one(["A and B: *almost the same*"],s.almost-.2,s.only,250,86); one(["Only *this crossing*","is different"],s.only+.2,s.inb-.05,200,98); one(["Under, over, under, over:","*that makes a knot!*"],s.under-.1,1e9,182,94)
        for n in "AB":
            x,y=A("m"+n); g=pop(t,s.only+.25+.15*(n=="B"),.35)*(1-sm(t,s.under-.25,.2))
            if g>.05: c.drawCircle(x,y,66*k*g*(1+.05*math.sin(8*t)),skia.Paint(Color4f=C4("#101C4A",min(1,g)),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=20)); c.drawCircle(x,y,66*k*g*(1+.05*math.sin(8*t)),skia.Paint(Color4f=C4(YEL,min(1,g)),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=11))
        # the words under both ropes: B's pop up when the ball gets there
        w0,wd=s.inb+.35,max(1.,s.knot-s.inb-.55); F=FR; off=1-sm(t,s.knot+.9,.3)
        for n,W_ in(("B","uouuuo"),("A","uuuooo")):
            W_="uououo" if n=="B" else W_
            for i,q in enumerate(W_):
                x,y=A("b"+n); g=pop(t,(w0+wd*F[i]) if n=="B" else s.under-.1+.05*i,.25)*off; g>.15 and s.tagp(c,"under" if q=="u" else "over",540+(i-2.5)*152,y+14,42,"#FFFFFF" if q=="u" else YEL,g)
    def sounds(s):
        T=dict(C=s.cfall-.35,A=s.and_a+.05,B=s.its-.10); o=[(.08+.12*i,"wood",[300.,380.,460.][i],.5,0) for i in range(3)]; w0,wd=s.inb+.35,max(1.,s.knot-s.inb-.55)
        for n in "CAB": o+=[(T[n],"wood",180.,.6,0)]+[(T[n]+.1+.07*i,"soft",320.+45*i,.30,(-.3,.3)[i%2]) for i in range(18 if n!="B" else 14)]
        o+=[(T["C"]+2.0,"mar",note(3),.4,0),(T["C"]+2.15,"mar",note(1),.4,0),(s.afall+.75,"mar",note(3),.4,0),(s.afall+.9,"mar",note(1),.4,0),(T["B"]+1.45,"wood",120.,.9,0)]+[(T["B"]+1.55+.10*i,"bell",note(9+2*i),.34,0) for i in range(4)]
        o+=[(s.look_-.1+.06*i,"soft",900.-45*i,.26,0) for i in range(14)]+[(s.only+.3,"bell",note(8),.35,0)]+[(w0+wd*f,"mar",note(5+(i%2)*4),.42,0) for i,f in enumerate(FR)]+[(s.knot+.35,"wood",180.,.6,0)]+[(s.knot+.45+.07*i,"soft",320.+45*i,.30,(-.3,.3)[i%2]) for i in range(14)]+[(s.knot+1.85,"wood",120.,.8,0),(s.knot+1.95,"bell",note(13),.4,0)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.knot+.35,"whoosh"),(s.cfall-.35,"whoosh"),(s.and_a+.05,"whoosh"),(s.its-.1,"whoosh")]
if __name__=="__main__": S217(D).cli()
