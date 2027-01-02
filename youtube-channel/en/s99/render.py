"""17 blocks in the smallest box anybody has found."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
P=json.load(open(D+"/p17.json")); M_=P["messy"]
class S99(Real):
    SUBT="looks"
    CUT=(("why","end"),)
    BEATS=dict(sev=("q","Seventeen"),neat=("q","In neat rows"),smaller=("q","Do they fit"),yes=("a","Yes!"),looks=("a","But it looks"),only=("w","only four point"),since=("w","And since"),beat=("w","Can you"),why=("x","Why so"),row5=("x","no row of"),four4=("x","And four rows"),last=("x","So the last"))
    HOLD={"a":1.5,"w":1.7,"x":1.6}; DISP=[("Seventeen blocks.","17 blocks."),("four point six eight wide","4.68 wide"),("five blocks wide","5 blocks wide"),("only sixteen","only 16")]
    def ruler(s,c,a,x0,x1,y,txt,col=YEL):
        if a<=0: return
        P_=skia.Paint(AntiAlias=True,Color=skia.Color(255,212,59,int(255*a)),Style=skia.Paint.kStroke_Style,StrokeWidth=9,StrokeCap=skia.Paint.kRound_Cap); c.drawLine(x0,y,x1,y,P_); [c.drawLine(x,y-22,x,y+22,P_) for x in(x0,x1)]; s.tagp(c,txt,(x0+x1)/2,y,62,col,a)
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.yes-.1,.2)); s.title(c,["17 blocks fit in here.","*Smaller box?*"],185,104,a); s.timer(c,t,372)
        xl,yl=A("wl"); xr,yr=A("wr"); xb,yb=A("bot"); w=5-(5-P["side"])*sm(t,s.yes+.62,.42) if t>s.yes else 5
        s.ruler(c,pop(t,s.neat+1.0,.3)*(1-sm(t,s.why-.2,.15)),xl,xr,(yl+yr)/2-6,"5" if w>4.995 else f"{w:.2f}")
        g=pop(t,s.looks,.3)*(1-sm(t,s.only-.35,.2)); s.title(c,["Yes! But it looks","*terrible*"],185,112,min(1,g),max(.01,g))
        a=e(t,s.only-.2,.25)*(1-sm(t,s.beat-.1,.2)); s.title(c,["Only *4.68* wide"]+(["best known since *1998*"] if t>s.since else []),185,98,a)
        g=pop(t,s.beat,.3)*(1-sm(t,s.why-.1,.2)); s.title(c,["Can *you* beat it?"],205,124,min(1,g),max(.01,g))
        a=e(t,s.why,.2)*(1-sm(t,s.row5-.1,.15)); s.title(c,["Why so *messy?*"],205,120,a)
        a=e(t,s.row5,.25)*(1-sm(t,s.last-.1,.2)); s.title(c,["No row of *5*"]+(["4 × 4 = only *16*"] if t>s.four4 else []),185,110,a)
        a=e(t,s.last,.25); s.title(c,["*Number 17*","has to squeeze in"],185,110,a)
    LAND=((0.29,190.,.22),(0.33,208.,.22),(0.37,226.,.22),(0.41,199.,.22),(0.45,217.,.22),(0.49,190.,.22),(0.53,208.,.22),(0.57,226.,.22),(0.61,199.,.22))
    def sounds(s):
        import numpy as np
        R_=np.argsort(np.hypot(*np.array(M_)[:,:2].T)*-1+.3*(np.abs(np.array(M_)[:,2])>5)); o=[(s.smaller+.43+.55*k,"thud",110.,.55,0.) for k in(0,1)]+[(s.smaller+.45+.55*k,"wood",210.,.45,0.) for k in(0,1)]
        o+=[(s.yes+.06+.03*i,"soft",note(3+i%9),.20,-.4+.05*i) for i in range(17)]+[(s.yes+1.02,"wood",130.,.7,0.)]+[(s.yes+1.28+.085*k,"clack",360.+34*(k%6),.40,M_[i][0]/5) for k,i in enumerate(R_)]+[(s.yes+1.28+.085*k,"mar",note(2+k%10),.26,M_[i][0]/5) for k,i in enumerate(R_)]
        return o+[(s.only+.1,"mar",note(8),.4,0.),(s.since+.05,"mar",note(6),.4,0.)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.yes+.05,"whoosh"),(s.beat+.02,"ding")]
if __name__=="__main__": S99(D).cli()
