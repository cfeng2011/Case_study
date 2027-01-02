"""Two paper cups on rails: fat in the middle or thin in the middle? And why trains stay on the track."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"
class S236(Real):
    BEATS=dict(fata=("q","A: fat"),thnb=("q","B: thin"),whic=("q","Which one"),a_=("a","A! B"),fall=("a","falls off"),says=("w","Say A"),fatr=("w","a fatter part"),furt=("w","so it gets"),back=("w","That steers"),bopp=("w","B does the"),moar=("w","the more it drifts"),offr=("w","off the rails"),trn=("x","Train wheels"),cone=("x","slightly cone"),curv=("x","That's how"),whee=("x","without a"))
    HOLD={"q":1.62,"a":1.55,"w":.9,"x":1.9}; SUBT="a_"; SUBD=1.0; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.42); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); p1,p2,p3=t<s.says-.18,s.says-.18<=t<s.trn-.18,t>=s.trn-.18
        s.title(c,["*A:* fat in the middle"],236,92,e(t,s.fata,.2)*off(s.thnb-.06)); s.title(c,["*B:* thin in the middle"],236,92,e(t,s.thnb,.2)*off(s.whic-.06)); s.title(c,["Which one","*stays on the rails?*"],176,104,e(t,s.whic,.25)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.3)*off(s.says-.2); s.title(c,["It's *A!*"],236,140,min(1,g),.8+.2*g)
        s.title(c,["A drifts *right …*"],236,108,e(t,s.says,.25)*off(s.fatr-.5)); s.title(c,["Right side:","*fatter part*"],196,112,e(t,s.fatr-.35,.25)*off(s.furt-.06)); s.title(c,["Gets further","*with every turn*"],196,108,e(t,s.furt,.25)*off(s.back-.06)); g=pop(t,s.back,.3)*off(s.bopp-.15); s.title(c,["Back *to the middle!*"],236,98,min(1,g),.8+.2*g)
        s.title(c,["B does the","*opposite*"],196,112,e(t,s.bopp,.25)*off(s.offr-.5)); g=pop(t,s.offr-.35,.3)*off(s.trn-.25); s.title(c,["*Off the rails!*"],236,120,min(1,g),.8+.2*g)
        s.title(c,["Train wheels:","*like A!*"],196,116,e(t,s.trn,.25)*off(s.cone-.06)); s.title(c,["Not flat, but","*cone-shaped!*"],196,116,e(t,s.cone,.25)*off(s.curv-.06)); s.title(c,["That's how it gets","*through a curve*"],196,98,e(t,s.curv,.25))
        if p1:
            for k,col in(("A","#FF8A93"),("B","#8FC4FF")):
                x,y=A(k); q=1+.35*pop(t,s.fata if k=="A" else s.thnb,.3)*off((s.fata if k=="A" else s.thnb)+.5,.3); s.tagp(c,k,x,y,70*q,col,1.,DARK)
            g=pop(t,s.a_+2.0,.3)
            if g>0: x,y=A("A"); s.markp(c,True,x+120,y-6,min(1,g))
            g=pop(t,s.a_+1.5,.3)
            if g>0: x,y=A("B"); s.markp(c,False,x-120,y-6,min(1,g))
        if p2 and t<s.back+.3:
            g=e(t,s.fatr-.05,.3)*off(s.back-.1,.3)
            if g>0: x,y=A("cR"); s.tagp(c,"fat",x+150,y-150,58,YEL,g,DARK)
            g=e(t,s.furt-.9,.3)*off(s.back-.1,.3)
            if g>0: x,y=A("cL"); s.tagp(c,"thin",x-150,y-150,58,"#7FEBFF",g,DARK)
            g=e(t,s.furt,.5)*off(s.back-.1,.3)
            if g>0:
                for a,b,col in(("cR","eR",YEL),("cL","eL","#39E0FF")): x0,y0=A(a); x1,y1=A(b); s.arrow(c,x0,y0,x0+(x1-x0)*g,y0+(y1-y0)*g,col,1.,20)
        if p3 and t<s.curv-.3:
            g=pop(t,s.trn+.3,.3)
            if g>0: x,y=A("A3"); s.tagp(c,"A",x-250,y-40,70,"#FF8A93",min(1,g),DARK)
    def sounds(s):
        R=lambda a,b,f=1000,v=.16,d=.09:[(x,"tick",f+90*(i%4),v,0) for i,x in enumerate(np.arange(a,b,d))]
        o=[(.05,"wood",320.,.5,-.3),(.16,"wood",280.,.5,.3),(s.fata+.33,"wood",330.,.6,-.3),(s.thnb+.33,"wood",290.,.6,.3),(s.whic,"bell",note(6),.24,0)]+R(s.a_+.1,s.a_+2.45,900,.2,.07)+[(s.a_+.05,"mar",note(7),.36,-.3),(s.a_+1.85,"thud",120.,.9,.3),(s.a_+2.1,"wood",190.,.6,.3),(s.a_+2.5,"wood",240.,.8,-.3),(s.a_+2.55,"bell",note(12),.34,-.3)]
        o+=R(s.says,s.bopp-.2,760,.10,.16)+[(s.fatr,"bell",note(7),.26,.3),(s.furt,"mar",note(5),.28,0),(s.back,"bell",note(11),.32,0),(s.back+.14,"mar",note(8),.28,0)]+R(s.bopp,s.offr-.2,820,.12,.13)+[(s.offr+.2,"thud",120.,.9,.3),(s.offr+.5,"wood",200.,.6,.3)]
        return o+[(s.trn,"clack",420.,.6,0),(s.cone+.4,"clack",360.,.8,0),(s.cone,"mar",note(6),.3,0)]+[(x,"wood",150.+30*(i%2),.34,0) for i,x in enumerate(np.arange(s.curv,s.total-1.2,.21))]+[(s.whee,"bell",note(12),.32,.1),(s.whee+.3,"bell",note(9),.28,.1)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.says-.25,"whoosh"),(s.trn-.25,"whoosh")]
if __name__=="__main__": S236(D).cli()
