"""How can the outer wheel turn faster when one engine drives both? The differential."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import random
DARK="#0B142B"; GR="#46D58C"; RD="#FF4D5E"; BL="#4DB0FF"; OR="#FF8A3D"
class S252(Real):
    BEATS=dict(eng=("q","One engine"),cur=("q","But in a curve"),otr=("q","the outer one"),how=("q","How can"),a_=("a","With four"),mid=("a","in the middle"),stg=("w","Drive straight"),two=("w","these two"),cry=("w","They just carry"),inn=("w","In a curve"),slo=("w","slows down"),rol=("w","Now the little"),han=("w","and hand"),los=("w","What one wheel"),get=("w","the other one gets"),ice=("x","That's also"),spi=("x","one wheel spins"),oni=("x","on ice"),sit=("x","while the other"))
    HOLD={"q":1.62,"a":1.0,"w":1.05,"x":2.3}; SUBT="a_"; SUBD=.3; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.55); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); T=s.total; CX=s.ice-.34
        s.title(c,["How can the outer","wheel go *faster?*"],196,112,e(t,1.36,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.25)*off(s.stg-.34); s.title(c,["*4 little gears*","do the trick!"],176,112,min(1,g),.8+.2*g)
        s.title(c,["Straight: these two","*don't spin*"],196,108,e(t,s.stg,.2)*off(s.cry-.14)); s.title(c,["They just *carry*","both wheels along"],196,110,e(t,s.cry,.2)*off(s.inn-.16)); s.title(c,["In a *curve* …"],236,118,e(t,s.inn,.2)*off(s.slo-.62)); s.title(c,["… the inner wheel","*slows down*"],196,112,e(t,s.slo-.45,.2)*off(s.rol-.20)); s.title(c,["Now the little gears","*roll around it*"],196,106,e(t,s.rol,.2)*off(s.han-.14)); s.title(c,["… and hand the","*speed over*"],196,114,e(t,s.han,.2)*off(s.los-.22)); s.title(c,["What one wheel *loses,*","the other one *gets!*"],196,106,e(t,s.los,.2)*off(CX-.12))
        s.title(c,["One wheel on *ice?*"],236,112,e(t,s.ice-.12,.2)*off(s.spi-.10)); g=pop(t,s.spi,.25)*off(s.sit-.14); s.title(c,["It spins","*like crazy!*"],196,120,min(1,g),.8+.2*g); s.title(c,["The other one","*just sits there*"],196,114,e(t,s.sit,.2))
        # the question: outer and inner wheel
        al=e(t,s.otr-.15,.2)*off(s.how-.05,.15)
        if al>0:
            x,y=A("L"); k=12*math.sin(t*8); s.arrow(c,x-20,y+150,x-20,y-170-k,GR,al,20); s.tagp(c,"faster!",x+38,y+214,60,GR,al,DARK); x,y=A("R"); s.arrow(c,x+20,y+150,x+20,y+10-k*.4,OR,al,20)
        g=pop(t,s.how+.55,.2)*off(s.a_-.04,.05)
        if g>0: x,y=A("case"); text(c,"?",x-18,y+95+7*math.sin(t*5),280,YEL,min(1,g),800,"c",out=14)
        # one to four
        for i,(n,tt) in enumerate((("p0",.55),("p1",.70),("sl",.85),("sr",1.0))):
            g=pop(t,s.a_+tt,.2)*off(s.stg-.5,.12)
            if g>0: x,y=A(n); text(c,str(i+1),x,y+30,92*min(1.15,.6+.4*g),"#FFFFFF",min(1,g),800,"c",out=12)
        # the speeds: always sixty together
        def sp(l,r,al,cl=BL,cr=OR,z=84):
            for n,v,co in(("L0",l,cl),("R0",r,cr)):
                x,y=A(n); x=max(150,min(s.W-150,x)); s.tagp(c,v,x,y+36,z,co,al,DARK if co in(GR,BL,OR) else "#FFFFFF")
        sp("30","30",e(t,s.stg+.15,.2)*off(s.inn+.15,.15)); sp("40","20",e(t,s.slo-.25,.2)*off(s.rol-.35,.12)); al=e(t,s.los-.05,.2)*off(CX-.12); sp("40","20",al)
        if t>=CX:
            sp("0","60",e(t,s.spi-.02,.2)*off(T-2.5,.2))
        g=pop(t,s.get+.55,.25)*off(CX-.12)
        if g>0: s.tagp(c,"40 + 20 = 60",*s.upr(540,1388),68,"#FFFFFF",min(1,g),DARK)
        al=e(t,s.stg+.45,.2)*off(s.inn-.2,.12)
        if al>0: x,y=A("case"); s.tagp(c,"30 + 30 = 60",*s.upr(540,1388),68,"#FFFFFF",al*e(t,s.cry+.7,.2),DARK)
        g=pop(t,s.sit+.75,.25)*off(T-2.5,.2)
        if g>0: s.tagp(c,"0 + 60 = 60",*s.upr(540,1388),68,"#FFFFFF",min(1,g),DARK)
    def sounds(s):
        rg=random.Random(7); CX=s.ice-.34; o=[]
        def hum(a,b,d,v,f=86.):
            x=a
            while x<b: o.append((x,"wood",f+14*rg.random(),v,rg.uniform(-.2,.2))); x+=d
        hum(.1,s.how,.13,.15); hum(s.how,s.a_,.17,.10); hum(s.a_,s.ice-1.1,.17,.09); hum(CX+.3,s.total-.3,.10,.10,110.)
        o+=[(s.cur,"soft",note(4),.3,0),(s.otr,"mar",note(8),.34,-.3),(s.otr+.14,"mar",note(10),.3,-.3),(s.cd,"bell",note(3),.2,0),(s.how+.55,"mar",note(7),.3,0),(s.a_,"bell",note(9),.34,0)]+[(s.a_+q,"mar",note(5+2*i),.36,-.2+.13*i) for i,q in enumerate((.55,.70,.85,1.0))]
        x=s.a_+.3
        while x<s.ice-1.2: o.append((x,"tick",1000.+120*rg.random(),.10,0)); x+=.13
        x=s.rol
        while x<s.los-.3: o.append((x,"clack",1500.+200*rg.random(),.16,0)); x+=.23
        o+=[(s.stg+.17,"mar",note(6),.34,-.4),(s.stg+.27,"mar",note(6),.34,.4),(s.slo-.25,"mar",note(8),.36,-.4),(s.slo-.13,"mar",note(3),.36,.4),(s.los,"soft",note(3),.42,.4),(s.get,"bell",note(10),.34,-.4),(s.get+.55,"bell",note(13),.34,0)]
        x=s.spi-.05
        while x<s.total-.25: o.append((x,"tick",2300.+700*rg.random(),.13,.4)); x+=.035
        return o+[(s.ice,"soft",note(3),.4,0),(s.spi,"mar",note(12),.36,.4),(s.spi+.1,"mar",note(14),.34,.4),(s.sit,"soft",note(2),.5,-.4),(s.sit+.75,"bell",note(13),.34,0),(s.sit+.9,"bell",note(15),.26,.2)]
    def __init__(s,d): super().__init__(d); s.UI+=[(.02,"whoosh"),(s.how-.08,"whoosh"),(s.a_-.08,"whoosh"),(s.stg-.42,"whoosh"),(s.rol-.25,"whoosh"),(s.los-.38,"whoosh"),(s.ice-.34,"whoosh")]
if __name__=="__main__": S252(D).cli()
