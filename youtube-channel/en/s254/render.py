"""Grooves or smooth: which tire grips better on a dry road?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import random
DARK="#0B142B"; RD="#FF4D5E"; YL="#FFC93C"; GR="#46D58C"; WB="#CFF1FF"
class S254(Real):
    BEATS=dict(dry=("q","A dry road"),whi=("q","Which tire"),gro=("q","the one with"),smo=("q","or the smooth"),a_=("a","The smooth one"),gno=("w","Grooves don't"),gap=("w","They're gaps"),tou=("w","The smooth tire"),rac=("w","That's why race"),why=("w","So why does"),rai=("w","For the rain"),wat=("w","The water has"),wit=("w","Without grooves"),boa=("w","like a boat"),stx=("x","So when it starts"),sho=("x","every race car"))
    HOLD={"q":1.62,"a":1.75,"w":.9,"x":2.4}; SUBT="a_"; SUBD=-.05; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); T=s.total; C2,C3,C4,C5=s.gno-.14,s.rac-.14,s.why-.14,s.stx-.14
        s.title(c,["Dry road: which","*grips better?*"],196,112,e(t,1.36,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.25)*off(C2-.06); s.title(c,["The *smooth* one!"],236,112,min(1,g),.8+.2*g)
        if t<C2:
            g=pop(t,s.gro+.25,.25)*off(s.a_-.05); x,y=A("a") if "a" in s._A else (0,0)
            if g>0: s.tagp(c,"grooves",x,y+150,64,"#FFFFFF",min(1,g),DARK)
            g=pop(t,s.smo+.25,.25)*off(s.a_-.05)
            if g>0: x,y=A("b"); s.tagp(c,"smooth",x,y+150,64,"#FFFFFF",min(1,g),DARK)
            g=pop(t,s.a_+1.55,.25)
            if g>0: x,y=A("bt"); s.markp(c,True,x+20,y-60,min(1,g),22,62)
        s.title(c,["Grooves don't","*hold the road*"],196,112,e(t,s.gno,.2)*off(s.gap-.14)); g=pop(t,s.gap,.25)*off(s.tou-.14); s.title(c,["They're *gaps!*"],236,126,min(1,g),.8+.2*g); s.title(c,["Smooth: touches","*everywhere!*"],196,112,e(t,s.tou,.2)*off(C3-.06))
        if C2<=t<C3:
            g=pop(t,s.gap+.05,.25)
            if g>0: x,y=A("am"); s.tagp(c,"gaps",x,y,66,RD,min(1,g),"#FFFFFF")
            g=pop(t,s.tou+.35,.25)
            if g>0: x,y=A("bm"); s.tagp(c,"full contact",x,y,62,GR,min(1,g),DARK)
        s.title(c,["That's why","*race cars* use it"],196,112,e(t,s.rac,.2)*off(C4-.06)); s.title(c,["So why does *your*","car have grooves?"],196,104,e(t,s.why,.2)*off(s.rai-.14)); g=pop(t,s.rai,.25)*off(s.wat-.14); s.title(c,["For the *rain!*"],236,128,min(1,g),.8+.2*g); s.title(c,["The water needs","*a way out*"],196,112,e(t,s.wat,.2)*off(s.wit-.14)); s.title(c,["Smooth tire:","*no way out*"],196,118,e(t,s.wit,.2)*off(s.boa-.14)); g=pop(t,s.boa,.25)*off(C5-.06); s.title(c,["Like *a boat!*"],236,130,min(1,g),.8+.2*g)
        if C4<=t<C5:
            g=e(t,s.why+.15,.25); x,y=A("l0"); s.tagp(c,"grooves",x-60,y,54,"#FFFFFF",g,DARK); x,y=A("l1"); s.tagp(c,"smooth",x-50,y,54,"#FFFFFF",g,DARK)
            u=sm(t,s.wat+.2,.45)
            if u>0: x,y=A("u0"); s.arrow(c,x-330,y+62,x-330+520*u,y+62,WB,u,16); g=pop(t,s.wat+.75,.25); s.markp(c,True,x+290,y+56,min(1,g),15,34)
            g=pop(t,s.wit+.7,.25)
            if g>0: x,y=A("u1"); s.tagp(c,"floating!",x+330,y+20,62,RD,min(1,g),"#FFFFFF")
            g=pop(t,s.boa+.25,.25)
            if g>0: s.tagp(c,"worn-out tires do it, too!",540,1640,56,YL,min(1,g),DARK)
        s.title(c,["It starts","*to rain …*"],196,118,e(t,s.stx,.2)*off(s.sho-.14)); g=pop(t,s.sho+.85,.25); s.title(c,["*New shoes,*","please!"],196,124,min(1,g),.8+.2*g)
        g=pop(t,s.sho+1.45,.25)*off(T-2.5,.2)
        if g>0 and "w" in s._A and t<s.sho+1.75: x,y=A("w"); s.tagp(c,"rain tires",x-40,y+150,60,WB,min(1,g),DARK)
    def sounds(s):
        rg=random.Random(6); C2,C3,C4,C5=s.gno-.14,s.rac-.14,s.why-.14,s.stx-.14; TS=s.a_+1.12; o=[(.48,"thud",88.,.9,-.3),(.61,"thud",80.,.9,.3),(.86,"thud",96.,.4,-.3),(.99,"thud",90.,.4,.3)]+[(s.whi+.2,"soft",note(4),.36,-.3),(s.whi+.45,"soft",note(6),.36,.3),(s.gro+.25,"mar",note(5),.36,-.3),(s.smo+.25,"mar",note(8),.36,.3),(s.cd,"bell",note(3),.2,0)]
        o+=[(s.a_-.05+1.3*i/20,"wood",70+5*i,.26,0) for i in range(20)]+[(s.a_+1.55,"bell",note(11),.34,.3)]
        x=TS
        while x<TS+1.2: o.append((x,"tick",1900+900*rg.random(),.20,-.3)); x+=.02
        o+=[(TS+1.25,"thud",62.,1.1,-.3),(TS+1.28,"wood",120.,.7,-.3)]
        o+=[(C2+.05+.075*i,"wood",130+(26 if i%2 else 0),.17,-.35) for i in range(int((s.tou+1.8-C2)/.075))]+[(s.gap+.05,"mar",note(2),.42,-.3),(s.tou+.35,"bell",note(10),.34,.3)]
        x=C3
        while x<C4: o.append((x,"wood",150+40*math.sin(6*(x-C3))+10*rg.random(),.24,.3*math.sin(2*(x-C3)))); x+=.045
        x=s.rai-.1
        while x<s.total-.3:
            if x<C5 or x>s.stx-.1: o.append((x,"tick",2500+2600*rg.random(),.045+.05*rg.random(),rg.uniform(-.8,.8)))
            x+=.035
        o+=[(s.wat+.1+.06*i,"soft",420+240*rg.random(),.16,.1) for i in range(int((s.wit-s.wat)/.06))]+[(s.wat+.75,"bell",note(9),.3,0),(s.wit+.1,"soft",note(3),.4,0),(s.wit+.7,"mar",note(1),.42,0),(s.wit+.84,"mar",note(0),.38,0)]+[(s.wit+.9+.31*i,"soft",170+40*(i%2),.34,0) for i in range(7)]
        T0=s.stx+.55; T1=s.sho+.15; T2=s.sho+1.30; o+=[(T0+.06*i,"clack",500+90*i,.3,0) for i in range(5)]+[(T0+.30+.06*i,"tick",2100+200*i,.34,-.4+.25*i) for i in range(4)]+[(T0+.9,"thud",95.,.6,0)]+[(T1+.62+.06*i,"clack",760+60*i,.4,-.4+.25*i) for i in range(4)]+[(T2+.22,"thud",70.,1.,0)]
        x=T2+.35
        while x<s.total-.6: o.append((x,"wood",105+46*(x-T2),.24,.2)); x+=.05
        return o+[(s.sho+.85,"bell",note(11),.34,0),(s.sho+1.0,"bell",note(13),.26,.2)]
    def __init__(s,d): super().__init__(d); s.UI+=[(.02,"whoosh"),(s.gno-.14,"whoosh"),(s.rac-.14,"whoosh"),(s.why-.14,"whoosh"),(s.stx-.14,"whoosh")]
if __name__=="__main__": S254(D).cli()
