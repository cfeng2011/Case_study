"""One side of the pencil tip stays wood: the sharpener's fault or the pencil's?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import random
class S233(Real):
    BEATS=dict(sh2=("q","and sharpen"),one_=("q","But one side"),whos=("q","Whose fault"),shpn=("q","The sharpener's"),orpn=("q","or the pencil's"),a_=("a","Check the other"),dotx=("a","The dot is"),itsp=("a","It's the pencil's"),cone=("w","A sharpener always"),midl=("w","right around"),here=("w","But here"),othr=("w","So on the other"),allw=("w","almost all the"),befo=("x","So before"),chek=("x","check the dot"),andi=("x","And if it's"),blam=("x","Then blame"))
    HOLD={"q":1.62,"a":.9,"w":.9,"x":1.7}; SUBT="itsp"; SUBD=.25; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["One side stays","*wood!*"],196,116,e(t,max(1.36,s.one_),.2)*off(s.whos-.08)); s.title(c,["Whose *fault* is it?"],236,108,e(t,s.whos,.25)*off(s.go-.02)); s.timer(c,t,372)
        s.title(c,["Check the","*other end* …"],196,116,e(t,s.a_,.25)*off(s.dotx-.06)); s.title(c,["Dot: *off center!*"],236,112,e(t,s.dotx,.2)*off(s.itsp-.06)); g=pop(t,s.itsp,.3)*off(s.cone-.12); s.title(c,["The *pencil's* fault!"],236,100,min(1,g),.8+.2*g)
        s.title(c,["Always a *cone* …"],236,112,e(t,s.cone,.25)*off(s.midl-.06)); s.title(c,["… around","the *middle*"],196,116,e(t,s.midl,.2)*off(s.here-.1)); s.title(c,["But the lead","is *off center*"],196,112,e(t,s.here,.25)*off(s.othr-.08)); s.title(c,["Here, the *wood*","goes up to the tip"],196,104,e(t,s.othr,.25)*off(s.befo-.1))
        s.title(c,["Before you buy:","check the *dot!*"],196,112,e(t,s.befo,.25)*off(s.andi-.08)); s.title(c,["In the *middle?*"],236,124,e(t,s.andi,.2)*off(s.blam-.05)); g=pop(t,s.blam,.3); s.title(c,["Blame the","*sharpener!*"],196,124,min(1,g),.8+.2*g)
        g=e(t,s.one_+.35,.25)*off(s.whos-.15)+e(t,s.allw-.35,.25)*off(s.befo-.15)
        if g>0: x,y=A("wl"); q=8*math.sin(t*9); s.arrow(c,x-300+q,y-90,x-30+q,y-6,YEL,min(1,g),21)
        g=pop(t,s.othr+.35,.3)*off(s.befo-.15)
        if g>0: x,y=A("wood"); s.tagp(c,"wood",x-210,y+150,64,"#FFFFFF",min(1,g),"#0B142B"); x,y=A("leadr"); s.tagp(c,"lead",x+215,y+40,64,"#FFFFFF",min(1,g),"#0B142B")
        for k,T,lt,dx,dy in(("shp",s.shpn,"A",0,-330),("pen",s.orpn,"B",0,-20)):
            g=pop(t,T,.3)*off(s.a_-.05)
            if g>0: x,y=A(k); s.tagp(c,lt,x+dx,y+dy,104,YEL,min(1,g),"#0B142B")
        for i in range(3):
            g=pop(t,s.chek+.28+.2*i,.3)
            if g>0: x,y=A("e%d"%i); s.markp(c,i==1,x,y-205,min(1,g))
        s.chips(c,t,0,.62); s.chips(c,t,s.sh2+.18,s.one_-.32); s.chips(c,t,s.cone+.40,s.here-.35)
    def chips(s,c,t,a,b):
        if not a<=t<=b+.6: return
        x0,y0=s.an("tip"); rg=random.Random(int(a*100)); n=int((b-a)*34)
        for i in range(n):
            T=a+(b-a)*i/n; u=(t-T)/.58; vx,vy,z,f=rg.uniform(-430,430),rg.uniform(60,360),rg.random(),rg.random()
            if 0<=u<1: X=x0+vx*.30+vx*u; Y=y0+70+230*f-vy*u+1100*u*u; c.save(); c.translate(X,Y); c.rotate(z*360+u*600); rr(c,-17,-5,34,10,4,("#F3C58F","#14B8A6","#E0A262")[i%3],1-u**3); c.restore()
    def sounds(s):
        rg=random.Random(3); gr=lambda a,b,v=.30:[(T,"tick",rg.uniform(900,1700),v,(-.25,.25)[i%2]) for i,T in enumerate(np.arange(a,b,.062))]
        o=gr(.02,.68)+[(.74,"clack",900.,.5,0)]+gr(s.sh2+.14,s.one_-.30)+[(s.one_+.35,"mar",note(3),.32,-.1),(s.one_+.50,"mar",note(1),.32,-.1),(s.shpn-.22,"thud",105.,.8,-.4),(s.shpn+.02,"mar",note(6),.3,-.3),(s.orpn+.02,"mar",note(8),.3,.3)]
        o+=[(s.a_+.55,"wood",210.,.7,0),(s.dotx+.05,"mar",note(4),.34,0),(s.dotx+.2,"mar",note(2),.34,0),(s.itsp+.05,"mar",note(7),.36,0),(s.itsp+.18,"mar",note(9),.36,0),(s.itsp+.31,"bell",note(12),.36,0)]+gr(s.cone+.35,s.here-.35,.26)+[(s.midl,"bell",note(9),.26,0),(s.here+.35,"mar",note(5),.32,0),(s.othr+.4,"mar",note(7),.3,-.2),(s.othr+.55,"mar",note(9),.3,.2)]
        for i in range(3): o+=[(s.befo-.05+.17*i+.32,"wood",190.+30*i,.7,(-.4,0,.4)[i]),(s.chek+.28+.2*i,"mar",note((3,10,3)[i]),.34,(-.4,0,.4)[i])]
        return o+[(s.andi+.05,"bell",note(10),.3,0),(s.blam+.17,"thud",95.,.9,0),(s.blam+.2,"wood",170.,.7,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.one_-.25,"whoosh"),(s.a_,"whoosh"),(s.cone-.3,"whoosh"),(s.here-.3,"whoosh"),(s.othr-.25,"whoosh"),(s.befo-.3,"whoosh")]
if __name__=="__main__": S233(D).cli()
