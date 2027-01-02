"""The Earth as a donut: could you stand inside the hole?"""
import sys,os,random; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
DARK="#0B142B"; GR="#35E08A"
lerp=lambda a,b,u:a+(b-a)*u
class S271(Real):
    BEATS=dict(don=("q","a donut"),stp=("q","you stepped"),oa=("q","A, fall"),ob=("q","B, float"),oc=("q","or C"),a_=("a","C!"),jus=("a","You'd just"),grd=("w","The ground"),clo=("w","closest"),har=("w","hardest"),now=("w","Now look"),six=("w","Sixteen"),opp=("w","other people"),ups=("w","upside"),thr=("w","And their"),pul=("w","pulls, too"),wei=("w","So you'd"),les=("w","less than"),moo=("x","And a little"),bob_=("x","bob up"),rig=("x","right through"))
    HOLD={"q":1.62,"a":.35,"w":.45,"x":2.5}; SUBT="a_"; SUBD=.05; DISP=()
    def opt(s,c,q,w,x,y,g,ok,dim):
        if g<=0 or dim<=0: return
        x,y=s.upr(x,y); f=58; W_=tw(w,f,800)+124; x+=W_/2; k=.7+.3*g+.07*ok; c.save(); c.translate(x,y); c.scale(k,k); a=min(1,g)*dim; rr(c,-W_/2-6,-52,W_+12,104,52,DARK,a); rr(c,-W_/2,-46,W_,92,46,GR if ok else "#FFFFFF",a); rr(c,-W_/2+6,-40,80,80,40,DARK if ok else YEL,a); text(c,q,-W_/2+46,21,58,"#FFFFFF" if ok else DARK,a,900,"c",out=0); text(c,w,-W_/2+102,21,f,DARK,a,800,"l",out=0); c.restore()
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.46); A=s._A; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["Step into","*the hole* …"],190,120,e(t,1.36,.2)*off(s.oa-.14)); s.title(c,["What *happens?*"],236,124,e(t,s.oa,.2)*off(s.go-.13,.11)); s.timer(c,t,372)
        for i,(q,w,T0) in enumerate((("A","fall through",s.oa),("B","float",s.ob),("C","just stand",s.oc))): s.opt(c,q,w,96,1168+112*i,pop(t,T0,.25),0,off(s.a_-.14,.07))
        g=pop(t,s.a_,.25)*off(s.grd-.16); s.title(c,["*C:* just *stand!*"],240,132,min(1,g),.8+.2*g)
        s.title(c,["The *closest* ground","pulls *the hardest*"],190,108,e(t,s.grd,.2)*off(s.now-.16)); g=pop(t,s.now,.25)*off(s.six-.14); s.title(c,["Look *up!*"],240,140,min(1,g),.8+.2*g)
        s.title(c,["*1,600 miles* up:","people upside down!"],190,104,e(t,s.six,.2)*off(s.thr-.16)); s.title(c,["Their side","*pulls, too*"],190,116,e(t,s.thr,.2)*off(s.wei-.16)); g=pop(t,s.wei,.25)*off(s.moo-.16); s.title(c,["You'd weigh less","than *a third!*"],190,112,min(1,g),.85+.15*g)
        s.title(c,["A little *moon* could","bob *through the hole!*"],190,100,e(t,s.moo+.1,.2))
        # the two pulls
        if s.grd<t<s.moo-.2:
            fx,fy=A["feet"]; hx,hy=A["head"]; g=e(t,s.clo-.35,.35)*off(s.now-.1) if t<s.now+.3 else e(t,s.thr+.25,.3)*off(s.moo-.4)
            if g>0: p=1+.06*math.sin(t*9); s.arrow(c,fx,fy+30,fx,fy+30+lerp(10,190,g)*p,"#FFFFFF",min(1,g*2),30)
            g=pop(t,s.har-.1,.25)*off(s.now-.1); s.tagp(c,"strong pull",*s.upr(540,1650),64,YEL,g,DARK)
            g=e(t,s.pul-.15,.3)*off(s.wei-.1)
            if g>0: s.arrow(c,hx,hy-14,hx,hy-14-lerp(10,112,g)*(1+.06*math.sin(t*9)),"#FFFFFF",min(1,g*2),15)
            g=pop(t,s.pul+.05,.25)*off(s.wei-.1); s.tagp(c,"weak pull",hx+200,hy-60,50,"#FFFFFF",g,DARK)
            g=pop(t,s.les+.1,.25)*off(s.moo-.35); s.tagp(c,"150 lb feels like 45",*s.upr(540,1650),62,YEL,g,DARK)
    def sounds(s):
        o=[(.34,"bell",note(0),.25,0.),(1.06,"thud",70.,.55,0.),(1.06,"mar",note(7),.35,0.)]
        o+=[(s.stp+.45,"soft",note(2),.3,.3),(s.oa+.02,"tick",900.,.4,-.3),(s.ob,"tick",1000.,.4,0.),(s.oc,"tick",1100.,.4,.3),(s.oc+.24,"wood",220.,.4,.3),(s.a_+.25,"wood",200.,.5,.3)]
        o+=[(s.a_+.02+.07*i,"bell",note(n),.30,0.) for i,n in enumerate((4,7,11))]+[(s.clo-.3+.11*i,"wood",150.-8*i,.30,0.) for i in range(3)]+[(s.opp+.1+.16*i,"mar",note(4+2*i),.28,(-.4,0.,.4)[i]) for i in range(3)]+[(s.ups+.16*i,"mar",note(9-2*i),.26,(-.4,0.,.4)[i]) for i in range(3)]
        o+=[(s.pul+.1,"soft",note(3),.3,0.),(s.wei+.05,"soft",note(5),.35,0.),(s.wei+1.35,"wood",170.,.5,0.),(s.les+.1,"bell",note(9),.28,0.)]
        k=s.bob_+.05
        for i in range(-2,8):
            z=k+.625+1.25*i
            if s.moo<z<s.total-.1: o.append((z,"bell",note(12 if i%2==0 else 7),.24,0.))
            z=k+1.25*i
            if s.moo<z<s.total-.1: o.append((z,"soft",note(2 if i%2==0 else 0),.2,0.))
        return o
    def __init__(s,d):
        super().__init__(d); s.UI+=[(.32,"whoosh"),(s.stp-.10,"whoosh"),(s.jus-.02,"whoosh"),(s.wei,"ding"),(s.moo-.12,"whoosh")]
if __name__=="__main__": S271(D).cli()
