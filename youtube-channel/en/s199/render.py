"""A train goes forward: which part of it always moves backward?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S199(Real):
    SUBT="bottom"; SUBD=.35; BY=408; FY=0; HOLD={"a":.95,"w":.85,"x":1.5}
    BEATS=dict(going=("q","going forward"),back=("q","moving backward"),which=("q","Which part"),bottom=("a","The very"),where=("w","Where a wheel"),still=("w","stands still"),edge=("w","But a train"),hangs=("w","hangs down"),down=("w","And down"),swings=("w","it swings"),even=("x","So even"),little=("x","a little"),wrong=("x","going the wrong"))
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.40); A=s.an; RD="#FF3B4E"
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["Which part of this train","always moves *backward?*"],185,92,-1,s.go-.05); s.timer(c,t,372)
        T(["The *bottom*","of its wheels!"],185,124,s.bottom-.05,s.where-.4,1); T(["On the rail, a wheel","*stands still* ..."],185,106,s.where-.1,s.edge-.15); T(["... but its edge hangs","*below* the rail"],185,104,s.edge,s.down-.15); T(["Down there, it","swings *backward!*"],185,110,s.down,s.even-.4)
        T(["A bit of every train","goes the *wrong way!*"],185,104,s.even-.1,s.total+1)
        if t<s.go:
            x,y=A("front"); k=e(t,s.going-.05,.3)*(1-sm(t,s.back-.1,.2)); q=12*math.sin(7*t); X,Y=(650,620) if s.W<1081 else (1560,190)
            if k>0: s.arrow(c,X+q-(X>700)*125,Y,X+q+(250-(X>700)*125)*k,Y,"#7CFFB0",k,34)
            k=e(t,s.back-.05,.3)*(1-sm(t,s.go-.15,.15))
            if k>0: s.arrow(c,X-q+(X>700)*125,Y,X-q-(250-(X>700)*125)*k,Y,RD,k,34); s.tagp(c,"?",X+122+(X>700)*85,Y+2,66,YEL,min(1,pop(t,s.which,.3))*(1-sm(t,s.go-.15,.15)))
        if s.go<=t<s.where-.28:
            k=e(t,s.go+.75,.3)
            for key in("b0","b1","b2"): x,y=A(key); q=8*math.sin(8*t); s.arrow(c,x+62-q,y+34,x+62-q-130*k,y+34,RD,k,22)
        if s.where-.28<=t<s.even-.28:
            k=e(t,s.still-.05,.25)*(1-sm(t,s.edge-.1,.2))
            if k>0: x,y=A("n"); r=52+8*math.sin(9*t); c.drawCircle(x,y,r*min(1,k)+4,P(YEL,k,10))
            k=e(t,s.edge+.25,.3)*(1-sm(t,s.even-.45,.15))
            if k>0:
                (x0,y),(x1,_)=A("rl"),A("rr"); q=skia.Paint(Color4f=C4("#FFFFFF",.95*k),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=7,PathEffect=skia.DashPathEffect.Make([26,18],0)); c.drawLine(x0,y,x0+(x1-x0)*k,y,q)
                k2=k*(1-sm(t,s.down-.2,.2)); text(c,"(edge drawn extra big)",540,1408,44,"#FFFFFF",a=.95*k2) if k2>0 else None
            k=e(t,s.down-.10+.72+.25,.3)*(1-sm(t,s.even-.45,.15))
            if k>0: x,y=A("lp"); q=8*math.sin(8*t); s.arrow(c,x+120-q,y+98,x+120-q-250*k,y+98,RD,k,30)
        if t>=s.even-.28:
            k=e(t,s.little,.3)
            if k>0:
                for key in("b0","b1","b2","b3","b4"): x,y=A(key); q=7*math.sin(9*t); s.arrow(c,x+48-q,y+36,x+48-q-105*k,y+36,RD,k,18)
    def sounds(s):
        rng=np.random.default_rng(9); o=[(.10,"bell",note(9),.5,0.),(.30,"bell",note(9),.35,0.)]; ride=lambda a,b,d,v: [(a+d*i,"wood",(190.,150.)[i%2],v,(-.2,.2)[i%2]) for i in range(int((b-a)/d))]+[(a+d*i+.07,"soft",float(rng.uniform(1500,2600)),v*.45,.1) for i in range(int((b-a)/d))]
        o+=ride(.35,s.go,.26,.22)+ride(s.go,s.where-.3,.26,.16)+ride(s.even-.25,s.total-.35,.145,.20)+[(s.going,"mar",note(7),.35,.3),(s.back,"mar",note(3),.4,-.3),(s.still+.15,"clack",1300.,.5,0.),(s.hangs,"mar",note(4),.4,0.),(s.down-.75,"tick",900.,.5,-.3),(s.down-.60,"tick",800.,.5,-.3),(s.down-.45,"tick",700.,.5,-.3),(s.down+.90,"bell",note(10),.35,0.),(s.little,"mar",note(3),.45,-.2),(s.even,"bell",note(9),.5,0.),(s.even+.2,"bell",note(9),.35,0.)]; return o
    def __init__(s,d): super().__init__(d); s.UI+=[(.02,"whoosh"),(s.go+.05,"whoosh"),(s.bottom-.05,"ding"),(s.where-.28,"whoosh"),(s.edge,"whoosh"),(s.even-.28,"whoosh")]
if __name__=="__main__": S199(D).cli()
