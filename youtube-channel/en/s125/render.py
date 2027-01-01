"""All the water on Earth in one ball"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
class S125(Real):
    SUBT="just"; SUBD=1.0; BY=434; FY=0; HOLD={"a":.9,"b":.5,"w":1.3}
    BEATS=dict(how=("q","How big"),abc=("q","A,"),oceans=("a","All the oceans"),ice=("a","all the ice"),rivers=("a","all the rivers"),and_a=("b","it's A"),just=("b","Just"),if_=("w","If Earth"),thin=("w","thinner"))
    def draw(s,c,t):
        s.shade(c,0,430,.40); s.shade(c,1920,1330,.40); A=s.an
        s.title(c,["All the water on Earth","in *one ball*"],185,112,1-sm(t,s.how-.12,.12)); g=pop(t,s.how,.25)*(1-sm(t,s.oceans-.25,.15)); s.title(c,["*How big* is it?","A, B, or C?"],185,128,min(1,g),max(.01,g)); s.timer(c,t,372)
        ring=lambda x,y,r,col,a,w: c.drawCircle(x,y,r,skia.Paint(Color4f=C4(col,a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w))
        for i,k in enumerate("ABC"):
            (x,y),(x1,_)=A(f"b{i}"),A(f"e{i}"); r=x1-x; a=(1-sm(t,s.and_a+.35+.12*i,.2)) if i else 1-sm(t,s.and_a+.45,.2); a>0 and ring(x,y,r,"#DDF0FF",.9*a,6); g=pop(t,s.abc+.28*i,.25)*a
            if g>0: c.save(); c.translate(x,y+(r+62 if i==0 else 0)); c.scale(g,g); z=86 if i==0 else 104 if i==1 else 170; text(c,k,0,z*.35,z,"#FFFFFF",1,900,"c",out=11); c.restore()
        g=pop(t,s.and_a+.5,.3); x,y=A("b0"); u=1-sm(t,s.total-1.3,.15); a=min(1,g)*u; a>0 and ring(x,y,(A("e0")[0]-x)+22+4*math.sin(t*6),YEL,a,8); s.tagp(c,"all the water",max(170,x),y+96,38,"#FFFFFF",g*u)
        for L,b,z,sz,y in((["All the *oceans*"],s.oceans,s.ice,140,235),(["+ all the *ice*"],s.ice,s.rivers,140,235),(["+ all the *rivers*"],s.rivers,s.and_a-.1,140,235),(["It's *A!*"],s.and_a,s.just,190,250),(["*1,385 km*","(860 miles) wide"],s.just,s.if_,130,185),(["If Earth were","a *basketball* ..."],s.if_,s.thin,126,185),(["... the sea would be","*thinner than paper!*"],s.thin,s.total-1.1,104,185)): g=pop(t,b,.25)*(1-sm(t,z-.14,.12)); s.title(c,L,y,sz,min(1,g),max(.01,g))
        x,y=A("pa"); g=pop(t,s.thin+.3,.25)*(1-sm(t,s.total-1.4,.12)); s.tagp(c,"paper 0.1 mm",min(x,880),y+168,38,"#FFFFFF",g); s.tagp(c,"sea 0.07 mm",872,1408,42,"#7CC8FF",pop(t,s.thin+.6,.25)*(1-sm(t,s.total-1.4,.12)))
    def sounds(s):
        a,b=s.oceans-.1,s.and_a-.55; o=[(a+.62+(b-a)*.93*(i+.5)/30,"mar",note(1+(i*5)%9+i//5),.12+.003*i,.35*math.sin(i*2.1)) for i in range(30)]+[(.35+.25*i,"mar",note(5+2*i),.22,-.4+.4*i) for i in range(3)]+[(s.abc+.28*i,"wood",300.-45*i,.35,-.5+.5*i) for i in range(3)]
        return o+[(s.and_a+.50,"thud",140.,.6,-.5),(s.total-1.0,"thud",80.,.55,0.),(s.total-.75,"soft",note(3),.35,0.),(s.thin+.1,"soft",note(8),.3,.4)]+[(s.just+.05+.08*i,"bell",note(n),.28,-.3+.15*i) for i,n in enumerate((7,9,11,14,16))]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.oceans-.1,"whoosh"),(s.and_a+.02,"whoosh"),(s.if_-.05,"whoosh"),(s.total-1.25,"whoosh")]
if __name__=="__main__": S125(D).cli()
