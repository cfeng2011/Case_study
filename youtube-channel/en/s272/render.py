"""Water stuck in the ear: shake, jump, or more water?"""
import sys,os,random; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
DARK="#0B142B"; GR="#35E08A"
class S272(Real):
    BEATS=dict(stu=("q","stuck"),gets=("q","What's the"),oa=("q","A, shake"),ob=("q","B, jump"),oc=("q","or C"),a_=("a","C!"),mor=("a","More water"),sma=("w","A small drop"),stk=("w","sticks"),shk=("w","To shake"),ten=("w","ten G"),mot=("w","More than in"),jet=("w","jet"),add=("w","But add"),hvy=("w","too heavy"),hld=("w","hold on"),tip_=("w","Now tip"),run_=("w","runs out"),stl=("x","Ear pain"),doc=("x","Ask a doctor"),nev=("x","And never"),swa=("x","swab"))
    HOLD={"q":1.62,"a":.85,"w":.55,"x":2.2}; SUBT="a_"; SUBD=.05; BY=1640; DISP=()
    def opt(s,c,q,w,x,y,g,ok,dim):
        if g<=0 or dim<=0: return
        x,y=s.upr(x,y); f=46; W_=tw(w,f,800)+112; x+=W_/2; k=.7+.3*g+.07*ok; c.save(); c.translate(x,y); c.scale(k,k); a=min(1,g)*dim; rr(c,-W_/2-6,-50,W_+12,100,50,DARK,a); rr(c,-W_/2,-44,W_,88,44,GR if ok else "#FFFFFF",a); rr(c,-W_/2+6,-38,76,76,38,DARK if ok else YEL,a); text(c,q,-W_/2+44,20,54,"#FFFFFF" if ok else DARK,a,900,"c",out=0); text(c,w,-W_/2+92,17,f,DARK,a,800,"l",out=0); c.restore()
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.46); A=s._A; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["The *gentlest*","way *out?*"],190,120,e(t,1.42,.2)*off(s.go-.13,.11)); s.timer(c,t,392)
        for i,(q,w,T0) in enumerate((("A","shake",s.oa),("B","jump",s.ob),("C","more water",s.oc))): s.opt(c,q,w,(20,286,542)[i],1392,pop(t,T0,.25),0,off(s.a_-.14,.07))
        g=pop(t,s.a_,.25)*off(s.sma-.16); s.title(c,["*C:* more *water!*"],240,128,min(1,g),.8+.2*g)
        s.title(c,["A small drop","*sticks* to the walls"],190,112,e(t,s.sma,.2)*off(s.shk-.16)); s.title(c,["To *shake* it out of","a small ear …"],190,108,e(t,s.shk,.2)*off(s.ten-.12)); g=pop(t,s.ten,.25)*off(s.mot-.14); s.title(c,["… you'd need *10 G!*"],240,118,min(1,g),.8+.2*g)
        s.title(c,["*More* than in","a *fighter jet!*"],190,118,e(t,s.mot,.2)*off(s.add-.16)); s.title(c,["Add *more water …*"],240,118,e(t,s.add,.2)*off(s.hvy-.14)); g=pop(t,s.hvy,.25)*off(s.tip_-.16); s.title(c,["… *too heavy*","to hold on!"],190,118,min(1,g),.85+.15*g)
        s.title(c,["Tip your head …"],240,124,e(t,s.tip_,.2)*off(s.run_-.12)); g=pop(t,s.run_,.25)*off(s.stl-.16); s.title(c,["… and it *runs out!*"],240,120,min(1,g),.85+.15*g)
        s.title(c,["*Ear pain* or tubes?","*Doctor* first!"],190,108,e(t,s.stl,.2)*off(s.nev-.16)); s.title(c,["*Never* use a","cotton swab!"],190,118,e(t,s.nev,.2))
        if s.stk<t<s.shk-.1: x,y=A["drop"]; s.tagp(c,"stuck!",x-40,y+150,62,YEL,pop(t,s.stk,.25)*off(s.shk-.2),DARK)
        if s.mot<t<s.add and "jet" in A: x,y=A["jet"]; s.tagp(c,"9 G",max(150,min(930,x)),y-150,70,"#FFFFFF",pop(t,s.mot+.35,.2)*off(s.mot+1.25),DARK)
        g=pop(t,s.ten+.05,.25)*off(s.mot-.1); s.tagp(c,"10 × gravity",*s.upr(540,1388),62,YEL,g,DARK)
        g=pop(t,s.swa+.20,.25); 
        if g>0: x,y=A["swab"]; s.markp(c,False,min(x,850),y,min(1,g)*off(s.swa+1.45,.2),15,26)
    def sounds(s):
        R=random.Random(7); o=[(.05+.215*i,"soft",note(3 if i%2 else 1),.22,.3) for i in range(5)]
        o+=[(s.oa+.0+.12*i,"wood",180.+40*(i%2),.25,0.) for i in range(5)]+[(s.ob+.44,"thud",80.,.5,0.),(s.ob+.80,"thud",76.,.5,0.),(s.oc+.05,"soft",note(6),.3,.3)]+[(s.a_+.02+.07*i,"bell",note(n),.30,0.) for i,n in enumerate((4,7,11))]
        for a,b in((s.a_+.55,s.sma-.35),(s.add+.45,s.hvy+.1)): o+=[(a+k*.065+R.uniform(0,.03),"soft",note(R.choice((4,6,7,9,11,12))),.13+.08*R.random(),.3) for k in range(int((b-a)/.065))]
        o+=[(s.stk+.02,"mar",note(2),.3,.2),(s.ten+.05,"thud",66.,.6,0.)]+[(s.shk+.2+.11*i,"wood",170.+50*(i%2),.24,0.) for i in range(11)]+[(s.hvy+.02,"thud",58.,.6,.2),(s.tip_+.5,"mar",note(5),.3,.2),(s.run_+.10,"thud",70.,.5,.4)]
        o+=[(s.run_+.12+R.uniform(0,.5),"soft",note(R.choice((7,9,11,14))),.16,.3) for _ in range(12)]+[(s.run_+1.3,"thud",84.,.45,0.),(s.doc,"bell",note(7),.28,0.),(s.swa+.22,"thud",60.,.6,.3)]
        return o
    def __init__(s,d):
        super().__init__(d); s.UI+=[(s.a_-.05,"whoosh"),(s.shk-.05,"whoosh"),(s.mot+.25,"whoosh"),(s.tip_+.02,"whoosh"),(s.run_+.05,"ding"),(s.nev-.1,"whoosh")]
if __name__=="__main__": S272(D).cli()
