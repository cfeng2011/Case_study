"""A leaking bottle is dropped: does it still leak while it falls?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S197(Real):
    SUBT="stops"; SUBD=.45; BY=408; FY=0; HOLD={"a":1.75,"w":.70,"x":1.6}
    BEATS=dict(shoots=("q","shoots"),drop=("q","Now I"),what=("q","What does"),while_=("q","while the"),stops=("a","It stops"),drop_=("a","Not one"),water=("w","Water only"),above=("w","because the water"),presses=("w","presses down"),free=("w","But in"),every=("w","everything"),nothing=("w","So nothing"),astro=("x","Astronauts"),station=("x","Their whole"),around=("x","all the way"))
    def draw(s,c,t):
        s.shade(c,0,430,.60); s.shade(c,1920,1330,.45); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["Drop the bottle: does","it *still* leak?"],185,106,-1,s.go-.05); s.timer(c,t,372)
        T(["It *stops!*"],205,150,s.stops-.05,s.drop_-.1,1); L_=s.go+3.35; T(["Not *one* drop","comes out!"],185,118,s.drop_,L_-.08); T(["... until it *lands!*"],205,116,L_+.06,s.water-.4)
        T(["The water above","*presses* down"],185,112,s.water-.1,s.free-.42); T(["In *free fall*, everything","falls equally fast"],185,94,s.free-.15,s.nothing-.12); T(["*Nothing* presses","on anything"],185,116,s.nothing,s.astro-.4)
        T(["Astronauts float for","the *same* reason"],185,104,s.astro-.1,s.station-.35); T(["Their station *falls*","around the Earth"],185,106,s.station,s.total+1)
        # the water above presses
        k=e(t,s.above,.3)*(1-sm(t,s.free-.42,.12))
        if k>0:
            (x,y0),(_,y1)=A("bt"),A("bb"); u=(t*1.3)%1
            for d in(-1,0,1): q=y0+22+10*math.sin(7*t); s.arrow(c,x+d*105,q,x+d*105,q+(y1-y0-60)*k,YEL,k,24)
        # the scale
        if s.free-.30<=t<s.astro-.28:
            x,y=A("disp"); r=s.free-.30+.55; v=110*(1-sm(t,r-.02,.35)); col="#7CFFB0" if v>0 else YEL; text(c,f"{v:.0f} lb",x,y+20,56,col); k=pop(t,s.nothing-.02,.3)*(1-sm(t,s.astro-.4,.1))
            if k>0: w=205*(1+.03*math.sin(8*t)); q=skia.Paint(Color4f=C4(YEL,min(1,k)),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=10); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-w/2-8,y-62,w+16,112),30,30),q)
            k=e(t,r+.25,.3)*(1-sm(t,s.nothing-.15,.2))
            if k>0:
                for key in("sb","sf"): x,y=A(key); q=18*math.sin(6*t); d=-1 if key=="sb" else 1; s.arrow(c,x+d*175,y-120+q,x+d*175,y+110*k+q,YEL,k,24)
        k=e(t,s.station+.2,.3)
        if k>0 and t>=s.station-.25:
            (x,y),(gx,gy)=A("st"),A("gl"); d=math.hypot(gx-x,gy-y)+1e-6; ux,uy=(gx-x)/d,(gy-y)/d; L=min(150,max(0,d-120))
            if L>60: s.arrow(c,x+ux*62,y+uy*62,x+ux*(62+L*k),y+uy*(62+L*k),YEL,k,20)
    def sounds(s):
        rng=np.random.default_rng(6); o=[(.14,"wood",900.,.9,0.),(.15,"wood",700.,.6,.2)]; n=lambda a,b,v: [(a+.045*j,"soft",float(rng.uniform(2200,4600)),v*float(rng.uniform(.6,1.2)),(-.4,.4)[j%2]) for j in range(max(0,int((b-a)/.045)))]
        o+=n(.2,s.go+.1,.05)+[(s.go,"clack",800.,.5,0.)]; L=s.go+3.35; o+=[(L,"thud",110.,.9,0.),(L+.05,"mar",note(1),.5,0.),(L+.45,"mar",note(4),.4,0.)]+n(L+.05,L+.60,.10)
        o+=n(s.water-.28,s.free-.3,.035)+[(s.above+.1,"mar",note(3),.4,0.),(s.presses,"mar",note(2),.4,0.),(s.free+.25,"clack",700.,.8,0.),(s.nothing,"bell",note(9),.35,.3),(s.station+.2,"mar",note(8),.35,0.),(s.around,"bell",note(11),.3,0.)]; return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.go+.02,"whoosh"),(s.stops-.05,"ding"),(s.water-.28,"whoosh"),(s.free-.30,"whoosh"),(s.free+.30,"whoosh"),(s.astro-.28,"whoosh"),(s.station-.25,"whoosh")]
if __name__=="__main__": S197(D).cli()
