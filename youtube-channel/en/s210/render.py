"""The peel of an orange in one strip, rolled out flat: a double spiral."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import peel,numpy as np
_q=peel.spiral(6.5,.055); _q["kg"]=-_q["kg"]; _P,_=peel.frames(_q,0*_q["s"]); _a=min((np.ptp(_P[:,:2]@np.array([math.cos(a),math.sin(a)])),a) for a in np.linspace(0,math.pi,181))[1]; _X,_Y=_P[:,0]*math.cos(-_a)-_P[:,1]*math.sin(-_a),_P[:,0]*math.sin(-_a)+_P[:,1]*math.cos(-_a); _X-=(_X.max()+_X.min())/2; _Y-=(_Y.max()+_Y.min())/2
def shape(k):
    """the three answers as lines, about 270 high"""
    if k==1: z=268/np.ptp(_Y); return [(x*z,-y*z) for x,y in zip(_X,_Y)]
    if k==0: return [((8+13.5*a/math.tau*1.55)*math.cos(a)*1.72,(8+13.5*a/math.tau*1.55)*math.sin(a)*1.72) for a in np.linspace(0,math.tau*2.55,160)]
    return [(14*math.sin(y/46),y) for y in np.linspace(-130,130,60)]
class S210(Real):
    LAND=((.30,105.,.5),)
    BEATS=dict(strip_=("q","one long strip"),round_=("q","round and"),lay=("q","Now lay"),which=("q","Which shape"),isb=("a","It is"),dbl=("a","the double"),top_=("w","At the top"),left_=("w","to the left"),mid_=("w","Around the"),bot_=("w","And at the"),eng=("x","Engineers"),roads=("x","roads and"),tryit=("x","Try it"))
    HOLD={"a":1.25,"w":.25,"x":1.7}; SUBT="dbl"; SUBD=.75; CARDS=((195,490,785),1235,1.)
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.lay-.05,.2)); s.title(c,["Peel it in","*one long strip*"],200,108,a,1+.05*pop(t,s.strip_,.3))
        a=e(t,s.lay,.25)*(1-sm(t,s.isb-.35,.2)); s.title(c,["Lay it flat:","*which shape?*"],200,112,a,1+.05*pop(t,s.which,.3)); s.timer(c,t,372)
        for k in range(3):
            g=pop(t,s.which+.15+.22*k,.35)*(1-sm(t,s.isb-.30+(0 if k!=1 else .25),.18))
            if g<=0: continue
            c.save(); c.translate(s.CARDS[0][k],s.CARDS[1]); c.scale(g*s.CARDS[2],g*s.CARDS[2]); rr(c,-128+6,-178+10,256,356,34,"#000000",.35); rr(c,-128,-178,256,356,34,"#FFFFFF"); c.save(); c.translate(0,18); pa=skia.Path(); L=shape(k); pa.moveTo(*L[0]); [pa.lineTo(*q) for q in L[1:]]
            for w,col in((21,"#B85400"),(14,"#FF8A1E")): p=skia.Paint(Color4f=C4(col,1.),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join); c.drawPath(pa,p)
            c.restore(); c.drawCircle(-92,-146,40,P("#0B142B")); text(c,"ABC"[k],-92,-126,56,YEL,1,900,"c"); c.restore()
        g=pop(t,s.isb,.35)*(1-sm(t,s.top_-.12,.2)); s.title(c,["*B:* a double spiral!"],250,96,min(1,g),max(.01,g))
        for b,en_,q in((s.top_,s.mid_,"Top: curls *left*"),(s.mid_,s.bot_,"Middle: *straight*"),(s.bot_,s.eng,"Bottom: curls *right*")): g=pop(t,b,.3)*(1-sm(t,en_-.12,.15)); s.title(c,[q],250,98,min(1,g),max(.01,g))
        g=e(t,s.eng,.25)*(1-sm(t,s.tryit-.1,.15)); s.title(c,["Same curve: *roads*","and *roller coasters*"],200,98,g)
        g=e(t,s.tryit,.25); s.title(c,["Try it with your","*next orange!*"],200,108,g)
    def sounds(s):
        go=s.isb-.30; n=26; o=[(.95+(s.lay-.15-.95)*i/n,"clack",1500.+20*(i%5),.13,0) for i in range(n)]+[(s.which+.15+.22*k,"mar",note(4+2*k),.34,-.4+.4*k) for k in range(3)]
        o+=[(go-.10,"wood",150.,.5,0)]+[(go+.1+.085*i,"mar",note(3+i%8),.26,-.4+.05*i) for i in range(17)]+[(s.dbl+.1*i,"bell",note(6+2*i),.28,0) for i in range(3)]
        o+=[(s.top_+.1*i,"soft",note(3+i),.24,-.3) for i in range(8)]+[(s.mid_+.1*i,"soft",note(6),.24,0) for i in range(8)]+[(s.bot_+.1*i,"soft",note(10-i),.24,.3) for i in range(8)]
        o+=[(s.eng,"wood",200.,.45,0),(s.tryit+.27,"wood",140.,.55,-.4)]+[(s.tryit+.45+.1*i,"bell",note(7+2*i),.24,0) for i in range(3)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(.6,"whoosh"),(s.isb-.9,"whoosh"),(s.isb-.2,"whoosh"),(s.dbl,"ding"),(s.eng-.1,"whoosh")]
if __name__=="__main__": S210(D).cli()
