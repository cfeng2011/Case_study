"""Heat a steel ring until it glows: does the hole get smaller or bigger?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S196(Real):
    SUBT="bigger"; SUBD=.45; BY=408; FY=0; HOLD={"a":.75,"w":.70,"x":1.6}
    BEATS=dict(fit=("q","doesn't"),heat=("q","Now heat"),glows=("q","glows"),does=("q","Does the"),small=("q","smaller"),big=("q","or bigger"),bigger=("a","Bigger"),falls=("a","And the ball"),makes=("w","Heat makes"),zoom=("w","like zooming"),hole=("w","the hole"),when=("w","And when"),jar=("x","So if"),hold=("x","hold the lid"),under=("x","under"))
    def draw(s,c,t):
        if s.makes-.28<=t<s.jar-.28: s.phone(c,t)
        else: s.shade(c,0,430,.60); s.shade(c,1920,1330,.45)
        A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["Heat the ring: does the","hole get *smaller* or *bigger?*"],185,92,-1,s.go-.05); s.timer(c,t,372)
        T(["*Bigger!*"],205,160,s.bigger-.05,s.falls-.1,1); T(["The ball falls","*right through*"],185,116,s.falls,s.makes-.4)
        T(["Hot metal grows,","like a *zoomed* photo"],185,104,s.makes-.1,s.when-.15); T(["Zoom in, and the","*hole* grows, too"],185,112,s.when,s.jar-.4)
        T(["Jar won't open?"],205,118,s.jar-.1,s.hold-.15); T(["*Hot water* on","the lid!"],185,124,s.hold,s.total+1)
        g=1-sm(t,s.go-.12,.14); x,y=A("c")
        for b,z,col,inn in((s.small,s.big-.12,"#8FD0FF",1),(s.big,1e9,YEL,0)):
            k=e(t,b,.2)*g*(1-sm(t,z,.12))
            if k>0:
                for d in(-1,1):
                    r=abs(A("rt")[0]-x); a0,a1=(r+215,r+45) if inn else (r+45,r+215); q=a0+(a1-a0)*min(1,k); s.arrow(c,x+d*a0,y-5,x+d*q,y-5,col,k,26)
    def phone(s,c,t):
        """the picture of the scene becomes a photo on a phone; two fingers zoom in"""
        W_=s.W>1080; cx,cy,w,h=(1230,545,560,960) if W_ else (540,912,570,940); g=pop(t,s.makes-.28,.35); o=skia.Rect.MakeLTRB(-2000,-2000,4000,4000); c.save(); c.translate(cx,cy); c.scale(max(.05,g),max(.05,g)); c.translate(-cx,-cy)
        scr=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx-w/2,cy-h/2,w,h),52,52); p=skia.Path(); p.addRect(o); p.addRRect(scr); p.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(p,P("#101B3A")); q=skia.Paint(Color4f=C4("#05070D",1),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=34); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx-w/2-14,cy-h/2-14,w+28,h+28),66,66),q); q=skia.Paint(Color4f=C4("#8FA0C8",1),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=5); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx-w/2-32,cy-h/2-32,w+64,h+64),82,82),q); rr(c,cx-70,cy-h/2+20,140,30,15,"#05070D")
        for a,b,k0,k1 in((s.zoom-.25,s.zoom+1.0,60,150),(s.hole-.35,s.hole+1.1,70,190)):
            k=e(t,a,.2)*(1-sm(t,b,.2)); z=k0+(k1-k0)*sm(t,a+.15,b-a-.25)
            if k>0:
                for d in(-1,1): c.drawCircle(cx+d*z,cy+d*z*1.35,46,P("#FFFFFF",.55*k)); c.drawCircle(cx+d*z,cy+d*z*1.35,46,P("#FFFFFF",.9*k,6))
        c.restore(); k=e(t,s.hole-.05,.3)*(1-sm(t,s.jar-.42,.12))
        if k>0: x,y=s.an("m"); r=abs(s.an("ir")[0]-x); [s.arrow(c,x,y,x+d*(r-16)*k,y,YEL,k,22) for d in(-1,1)]
    def sounds(s):
        H=.42; o=[(H,"clack",1500.,.8,0.),(H+.27,"clack",1700.,.4,0.),(s.heat-.55,"clack",900.,.4,0.),(s.small,"mar",note(5),.4,-.3),(s.big,"mar",note(8),.4,.3)]
        rng=np.random.default_rng(4); o+=[(s.heat+.05+.04*j,"soft",float(rng.uniform(300,900)),.05,(-.3,.3)[j%2]) for j in range(int((s.go-.3-s.heat)/.04))]
        o+=[(s.go+.05,"clack",1000.,.5,0.),(s.go+.56,"thud",140.,.8,0.)]+[(s.go+.60+.03*j,"soft",float(rng.uniform(1400,3000)),.14*math.exp(-j/9),0.) for j in range(22)]
        o+=[(s.zoom+.1,"mar",note(6),.4,0.),(s.hole,"mar",note(9),.4,0.)]
        o+=[(s.jar+.35+.045*j,"soft",float(rng.uniform(1800,3400)),.045,-.1) for j in range(int((s.under+.35-s.jar-.1)/.045))]+[(s.under+.62,"clack",700.,.8,0.),(s.under+.66,"bell",note(11),.35,0.),(s.under+1.95,"clack",1100.,.4,.3)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(.12,"whoosh"),(s.heat-.35,"whoosh"),(s.go+.06,"whoosh"),(s.bigger-.05,"ding"),(s.makes-.28,"whoosh"),(s.jar-.28,"whoosh")]
if __name__=="__main__": S196(D).cli()
