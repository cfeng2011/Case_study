"""A pen that is full and does not write: air sits at the ball"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"; RD="#FF4D5E"; YL="#FFC93C"; GR="#35E08A"; BL="#5C8BFF"; SK="#BFEBFF"
class S264(Real):
    BEATS=dict(ful=("q","still full of"),won=("q","but it just"),wal=("q","All it did"),wha=("q","What killed"),a_=("a","Air!"),tin=("a","A tiny"),dwn=("w","Ink only"),tup=("w","the tip points"),snk=("w","so the ink sinks"),bal=("w","Now the ball"),noa=("w","And air doesn't"),spc=("x","A space pen"),gas_=("x","gas pushes"),ups=("x","Even upside"))
    HOLD={"q":1.62,"a":.9,"w":.75,"x":2.3}; SUBT="a_"; SUBD=-.06; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); T=s.total; W1,W2,C3,C4,C5=s.wal-.14,s.wha-.14,s.a_-.12,s.dwn-.14,s.spc-.14
        if t<W1:
            g=pop(t,s.ful+.02,.25)*off(W1-.1,.1)
            if g>0: x,y=A("lvl"); s.arrow(c,x-250,y+10,x-95,y+10,BL,min(1,g),18); s.tagp(c,"full!",x-330,y+6,66,BL,g,"#FFFFFF")
        s.title(c,["Still full …","*won't write!*"],190,118,e(t,1.36,.2)*off(W1-.05)); s.title(c,["It wrote on","*a wall!*"],190,124,e(t,s.wal,.2)*off(W2-.02)); s.title(c,["What *killed* it?"],236,122,e(t,s.wha,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.25)*off(s.tin-.10,.12); s.title(c,["*Air!*"],240,190,min(1,g),.8+.2*g); s.title(c,["One *tiny bubble*"],236,112,e(t,s.tin,.2)*off(C4-.04))
        s.title(c,["Ink flows","*down*"],190,128,e(t,s.dwn,.2)*off(s.tup-.50)); s.title(c,["On a wall the tip","points *up*"],190,108,e(t,s.tup-.34,.2)*off(s.snk-.13)); s.title(c,["The ink","*sinks back*"],190,124,e(t,s.snk,.2)*off(s.bal-.14)); g=pop(t,s.bal,.25)*off(s.noa-.14); s.title(c,["The ball pulls in","*air!*"],190,116,min(1,g),.8+.2*g); s.title(c,["Air doesn't","*write*"],190,124,e(t,s.noa,.2)*off(C5-.04))
        if C4<=t<C5:
            (x0,y0),(x1,y1)=A("ik4"),A("ik5"); d=math.hypot(x1-x0,y1-y0)+1e-6; ux,uy=(x1-x0)/d,(y1-y0)/d; q=14*math.sin(t*8)
            g=e(t,s.dwn+.1,.2)*off(s.tup-.55,.1)
            if g>0: s.arrow(c,x1-ux*q,y1-uy*q,x0-ux*q,y0-uy*q,"#FFFFFF",g,30)
            g=e(t,s.snk,.2)*off(s.bal-.1)
            if g>0: s.arrow(c,x0+ux*q,y0+uy*q,x1+ux*q,y1+uy*q,"#FFFFFF",g,30)
            g=pop(t,s.bal+.1,.25)*off(C5-.1)
            if g>0: x,y=A("gapm"); s.tagp(c,"air",x-120,y-300,84,SK,g,DARK); s.arrow(c,x-95,y-235,x-28,y-118,SK,min(1,g),18)
        s.title(c,["A *space pen*","can do it"],190,122,e(t,s.spc,.2)*off(s.gas_-.14)); s.title(c,["Gas pushes the","ink *to the tip*"],190,116,e(t,s.gas_,.2)*off(s.ups-.13)); g=pop(t,s.ups,.25); s.title(c,["Even","*upside down!*"],190,128,min(1,g),.8+.2*g)
        if t>=C5:
            g=pop(t,s.gas_,.25)*off(T-2.5,.2)
            if g>0: x,y=A("gas"); s.tagp(c,"gas",x-250,y,66,YL,g,DARK); q=12*math.sin(t*8); [s.arrow(c,x+d,y+70-q,x+d,y-70-q,YL,min(1,g),24) for d in(-52,52)]
            g=pop(t,s.spc+.35,.25)*off(T-2.5,.2)
            if g>0: x,y=A("ink5"); s.tagp(c,"ink",x-250,y,66,BL,g,"#FFFFFF")
    def sounds(s):
        W1,W2=s.wal-.14,s.wha-.14; o=[]; x=.05
        while x<W1-.1: o.append((x,"tick",620+90*((int(x*10))%3),.20,.1)); x+=.24
        o+=[(s.ful+.02,"bell",note(9),.28,-.2),(s.won+.02,"wood",150.,.4,0),(s.won+.16,"wood",130.,.4,0)]; x=W1+.1
        while x<W2-.1: o.append((x,"tick",900+90*((int(x*10))%3),.18,-.1)); x+=.20
        o+=[(W2+.30,"thud",100.,.9,0),(W2+.31,"clack",360.,.4,0),(W2+.46,"thud",130.,.4,0),(s.cd+.45,"wood",150.,.35,0),(s.cd+1.3,"wood",140.,.35,0),(s.a_,"bell",note(9),.36,0),(s.a_+.14,"bell",note(13),.28,-.2),(s.tin,"mar",note(12),.34,.1),(s.tin+.14,"mar",note(15),.32,.1)]
        o+=[(s.dwn,"mar",note(8),.34,0),(s.dwn+.14,"mar",note(5),.34,0),(s.tup,"mar",note(5),.34,0),(s.tup+.14,"mar",note(9),.34,0),(s.snk,"soft",note(6),.3,-.2),(s.snk+.2,"soft",note(4),.3,-.2),(s.snk+.4,"soft",note(2),.3,-.3)]+[(s.bal+.05+.16*i,"tick",1500+110*(i%5),.2,.3) for i in range(9)]+[(s.bal+.3,"bell",note(13),.26,.1),(s.noa,"wood",150.,.4,0),(s.noa+.15,"wood",130.,.4,0)]
        return o+[(s.spc,"bell",note(8),.30,0),(s.spc+.14,"bell",note(12),.26,0),(s.gas_,"mar",note(5),.34,-.1),(s.gas_+.12,"mar",note(8),.34,0),(s.gas_+.24,"mar",note(12),.34,.1),(s.ups,"bell",note(11),.34,0),(s.ups+.14,"bell",note(14),.28,.2)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.wal-.14,"whoosh"),(s.wha-.14,"whoosh"),(s.a_-.12,"whoosh"),(s.dwn-.14,"whoosh"),(s.tup-.4,"whoosh"),(s.spc-.14,"whoosh")]
if __name__=="__main__": S264(D).cli()
