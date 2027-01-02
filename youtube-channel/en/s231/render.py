"""How does a pool table know which ball is the white one?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S231(Real):
    BEATS=dict(only=("q","Only the white"),how_=("q","How does the"),a_=("a","The white ball"),insd=("w","Inside"),bar_=("w","And right above"),othe=("w","The other balls"),whit=("w","But the white"),pusd=("w","gets pushed"),bac_=("w","and rolls straight"),some=("x","On some tables"),magn=("x","and a magnet"))
    HOLD={"q":1.62,"a":1.0,"w":.9,"x":1.9}; SUBT="a_"; SUBD=.35; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["Every ball is","*trapped* …"],196,112,e(t,1.36,.2)*off(s.only-.05)); s.title(c,["… the *white* one","comes back!"],196,108,e(t,s.only,.2)*off(s.how_-.08)); s.title(c,["How does the","*table know?*"],196,112,e(t,s.how_,.25)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.3)*off(s.insd-.1); s.title(c,["A tiny bit *bigger!*"],236,104,min(1,g),.8+.2*g)
        s.title(c,["Inside: *1 track*"],236,112,e(t,s.insd,.25)*off(s.bar_-.1)); s.title(c,["A *bar* above it"],236,112,e(t,s.bar_,.25)*off(s.othe-.1)); s.title(c,["Other balls:","*under* it"],196,112,e(t,s.othe,.25)*off(s.whit-.1)); s.title(c,["White: *bonk!*"],236,124,e(t,s.whit+.35,.2)*off(s.pusd-.08)); s.title(c,["Pushed to","*the side* …"],196,112,e(t,s.pusd,.25)*off(s.bac_-.08)); g=pop(t,s.bac_,.3)*off(s.some-.1); s.title(c,["… and *back*","to you!"],196,116,min(1,g),.8+.2*g)
        s.title(c,["Or: *metal* inside …"],236,104,e(t,s.some,.25)*off(s.magn-.08)); g=pop(t,s.magn,.3); s.title(c,["… and a *magnet!*"],236,112,min(1,g),.8+.2*g)
        g=pop(t,s.a_+.55,.3)*off(s.insd-.25)
        if g>0: x,y=A("wt"); s.arrow(c,x-20,y-300,x-4,y-40,YEL,min(1,g),21)
        g=e(t,s.bar_+.05,.25)*off(s.othe-.05)
        if g>0: x,y=A("bar"); q=9*math.sin(t*9); s.arrow(c,x-20,y-330+q,x,y-70+q,YEL,g,21)
    def sounds(s):
        h=s.whit+.52; roll=lambda a,b,f=150:[(x,"wood",f+18*((i*7)%4),.16,0) for i,x in enumerate(np.arange(a,b,.085))]
        o=[(.02,"clack",900.,.6,-.1),(.85,"thud",120.,.6,-.5),(.92,"clack",900.,.6,.3),(1.75,"thud",120.,.6,.5),(s.only-.13,"clack",900.,.6,0),(s.only+.55,"thud",120.,.6,-.5),(s.only+1.45,"wood",210.,.6,-.4),(s.only+2.0,"wood",260.,.6,-.4)]
        o+=[(s.a_+.05,"mar",note(7),.36,0),(s.a_+.18,"mar",note(9),.36,0),(s.a_+.31,"bell",note(12),.36,0)]+roll(s.insd,s.insd+2.1)+[(s.insd+2.15,"clack",900.,.5,.5),(s.insd+3.0,"clack",900.,.5,.4),(s.bar_+.05,"mar",note(8),.34,0)]+roll(s.othe-.4,s.othe+1.6)+[(s.othe+.75,"bell",note(9),.22,0)]
        o+=roll(s.whit-.5,h)+[(h,"clack",420.,.9,0),(h+.01,"bell",note(5),.30,0),(h+.80,"thud",110.,.8,-.1),(h+.82,"wood",220.,.7,-.1)]+roll(h+1.0,h+2.3,130)+[(h+3.05,"wood",250.,.7,-.4),(h+3.07,"bell",note(11),.30,-.3)]
        return o+[(s.some+.65,"wood",200.,.6,0)]+roll(s.some+.4,s.magn+.25)+[(s.magn+.30,"mar",note(9),.34,0),(s.magn+.42,"mar",note(12),.34,0),(s.magn+1.0,"thud",110.,.8,-.1),(s.magn+2.9,"wood",250.,.6,-.4)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.a_-.05,"whoosh"),(s.insd-.3,"whoosh"),(s.bar_-.3,"whoosh"),(s.pusd+.4,"whoosh"),(s.some,"whoosh")]
if __name__=="__main__": S231(D).cli()
