"""Six glasses, one may be touched."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S101(Real):
    SUBT="done"
    ENV={"DNP":"ACCURATE"}
    BEATS=dict(three_=("q","Three full"),empt=("q","three empty"),alter=("q","Make them"),fe=("q","full, empty, full"),only=("q","But you may"),take=("a","Take the"),into=("a","and pour it"),back=("w","Put it"),done=("w","and that"),count=("w","Full, empty"))
    HOLD={"a":1.1,"w":1.6}; THINK=2.6
    def icon(s,c,x,y,full,a,k=1.):
        """a small glass"""
        if a<=0: return
        c.save(); c.translate(x,y); c.scale(k,k); q=skia.Path(); q.moveTo(-30,-44); q.lineTo(-24,44); q.lineTo(24,44); q.lineTo(30,-44); P_=lambda col,al: skia.Paint(AntiAlias=True,Color=skia.Color(*col,int(255*al*a)))
        c.drawPath(q,P_((255,255,255),.22))
        if full: f=skia.Path(); f.moveTo(-28,-24); f.lineTo(-24,44); f.lineTo(24,44); f.lineTo(28,-24); f.close(); c.drawPath(f,P_((255,146,20),1.))
        p=P_((255,255,255),1.); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(8); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(q,p); c.restore()
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.take-.1,.2)); s.title(c,["Make them alternate.","Touch only *1 glass!*"],175,98,a); s.timer(c,t,500)
        ia=a if t<s.take else e(t,s.count-.1,.2)
        for i in range(6): g=pop(t,(s.fe-.15+.30*i) if t<s.take else s.count+.05+.46*i,.28)*(1 if t>s.take else 1-sm(t,s.take-.1,.2)); s.icon(c,540+(i-2.5)*104,392,i%2==0,min(1,g),max(.01,g))
        for i in range(6): x,y=A(f"g{i}"); s.tagp(c,f"{i+1}",x,y+34,50,"#FFFFFF",pop(t,.25+.07*i,.25)*(1-sm(t,s.count+2.9,.2)))
        g=pop(t,s.take+.02,.3)*(1-sm(t,s.back-.1,.2)); s.title(c,["Number *2*"]+(["into number *5*"] if t>s.into else []),185,118,min(1,g),max(.01,g))
        g=pop(t,s.done,.3)*(1-sm(t,99,.2)); s.title(c,["*Only 1 glass!*"],205,128,min(1,g),max(.01,g))
    def sounds(s):
        o=[(.10+.13*i,"clack",1350.+60*i,.34,-.5+.2*i) for i in range(6)]+[(.10+.13*i,"wood",300.+20*i,.30,-.5+.2*i) for i in range(6)]+[(s.three_+.1+.12*i,"mar",note(8),.3,-.5+.2*i) for i in range(3)]+[(s.empt+.05+.12*i,"mar",note(3),.3,.1+.2*i) for i in range(3)]+[(s.fe-.15+.30*i,"mar",note((8,3)[i%2]),.34,-.5+.2*i) for i in range(6)]
        o+=[(s.take+.3,"clack",1500.,.4,-.3)]+[(s.into+.15+.055*j,"clack",620.+14*j+60*(j%3),.13,.3) for j in range(26)]+[(s.back+.78,"clack",1500.,.5,-.3),(s.back+.79,"wood",260.,.4,-.3)]
        return o+[(s.count+.05+.46*i+.30,"mar",note((9,4)[i%2]),.42,-.5+.2*i) for i in range(6)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.take+.25,"whoosh"),(s.back-.2,"whoosh"),(s.done+.02,"ding")]
if __name__=="__main__": S101(D).cli()
