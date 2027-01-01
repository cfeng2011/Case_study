"""Gears and a crossed belt: does Yellow stay dry?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
def turnarrow(c,x,y,r,a0,sw,col,a=1.,w=17):
    """a round arrow around x,y from the angle a0 (degrees, 0 right, clockwise on the screen) over sw degrees"""
    if a<=0 or abs(sw)<4: return
    for cc,ww,aa in(("#05080F",w+15,.8*a),(col,w,a)):
        p=skia.Path(); p.addArc(skia.Rect.MakeXYWH(x-r,y-r,2*r,2*r),a0,sw); e_=math.radians(a0+sw); s=1 if sw>0 else -1; tx,ty=-math.sin(e_)*s,math.cos(e_)*s; X,Y=x+r*math.cos(e_),y+r*math.sin(e_); h=w*2.3
        for q in(-.62,.62): b=math.atan2(ty,tx)+math.pi+q; p.moveTo(X+tx*w*.6,Y+ty*w*.6); p.lineTo(X+tx*w*.6+h*math.cos(b),Y+ty*w*.6+h*math.sin(b))
        c.drawPath(p,skia.Paint(Color4f=C4(cc,aa),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=ww,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
class S113(Real):
    SUBT="turn"; SUBD=3.1; HOLD={"a":3.9,"w":.55,"x":1.9}
    BEATS=dict(will=("q","Will"),up_=("q","up"),down_=("q","down"),turn=("a","Let's"),every=("w","Every"),c1=("w","clockwise"),c2=("w","counterclockwise"),c3=("w","counterclockwise, clockwise",),belt_=("w","The crossed"),last=("w","So the last"),out=("w","rope out"),sorry=("x","Sorry"))
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; c3=s.c3+.95
        a=e(t,-1,.25)*(1-sm(t,s.go-.1,.2)); s.title(c,["Turn it *clockwise:*","does Yellow stay dry?"],185,104,a); s.timer(c,t,372)
        x,y=A("g0"); a=e(t,.25,.3)*(1-sm(t,s.turn+2.9,.2)); turnarrow(c,x,y,168,-60,125*min(1,max(0,(t-.25)/.5)),YEL,a,19)
        for k,b,X,Y in(("up: dry",s.up_,235,1040),("down: wet",s.down_,255,1180)): g=pop(t,b,.25)*(1-sm(t,s.go-.05,.15)); s.tagp(c,k,X,Y,52,"#FFFFFF",g)
        g=pop(t,s.turn+2.35,.25)*(1-sm(t,s.every-.45,.15)); s.title(c,["*Splash!*"],215,165,min(1,g),max(.01,g))
        g=pop(t,s.every,.3)*(1-sm(t,s.belt_-.1,.15)); s.title(c,["Neighbors turn in","*opposite* directions"],185,104,min(1,g),max(.01,g))
        for k,b,sg,r,a0 in(("g0",s.c1,1,150,-60),("g1",s.c2,-1,178,-120),("g2",c3,1,150,-60)): x,y=A(k); a=e(t,b,.2)*(1-sm(t,s.sorry-.1,.2)); turnarrow(c,x,y,r,a0,sg*110*min(1,max(0,(t-b)/.35)),YEL if sg>0 else "#FFFFFF",a,18)
        g=pop(t,s.belt_,.3)*(1-sm(t,s.last-.1,.15)); s.title(c,["A *crossed belt*","flips it, too"],185,112,min(1,g),max(.01,g))
        x,y=A("bx"); a=e(t,s.belt_+.1,.25)*(1-sm(t,s.last+.2,.2)); s.arrow(c,x+235,y+60,x+70,y+12,YEL,a,20)
        x,y=A("dr"); a=e(t,s.last,.2)*(1-sm(t,s.sorry-.1,.2)); turnarrow(c,x,y,118,-60,-110*min(1,max(0,(t-s.last)/.35)),"#FFFFFF",a,18)
        g=pop(t,s.last,.3)*(1-sm(t,s.sorry-.1,.15)); s.title(c,["The rope goes *down*"],205,112,min(1,g),max(.01,g))
        g=pop(t,s.sorry,.3); s.title(c,["Sorry, *Yellow!*"],215,135,min(1,g),max(.01,g))
    def wets(s):
        p=s.out+"/wet.json"; return json.load(open(p)) if os.path.exists(p) else [s.turn+2.0,s.b["out"]+.3]
    def sounds(s):
        o=[(s.up_,"mar",note(10),.38,-.3),(s.down_,"mar",note(4),.38,-.3)]+[(s.turn+.35+.13*i+.0006*i*i,"clack",620.+60*(i%2),.24,-.2) for i in range(20)]
        for w in s.wets(): o+=[(w,"thud",90.,.8,0.),(w+.01,"soft",note(1),.8,0.),(w+.08,"soft",note(5),.6,.1),(w+.17,"soft",note(3),.5,-.1),(w+.30,"soft",note(7),.35,.1),(w+.45,"mar",note(12),.2,0.)]
        o+=[(b,"mar",note(k),.34,p) for b,k,p in((s.c1,9,-.4),(s.c2,6,0.),(s.c3+.95,9,.4),(s.belt_+.1,12,.3),(s.last,6,.1))]+[(s.every+.3+.34*i,"clack",560.+50*(i%2),.12,-.2) for i in range(int((s.last-s.every)/.34))]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.every-.5,"whoosh")]
if __name__=="__main__": S113(D).cli()
