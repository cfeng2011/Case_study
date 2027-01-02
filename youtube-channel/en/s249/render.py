"""How do the balls get inside a ball bearing?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import random
DARK="#0B142B"; GR="#46D58C"; RD="#FF4D5E"
class S249(Real):
    BEATS=dict(bigg=("q","bigger than"),gapq=("q","the gap"),howd=("q","So how"),a_=("a","You push"),sid=("a","to one side"),now=("w","Now there's"),ing=("w","In go"),unt=("w","until no more"),spr=("w","Then you spread"),jmp=("w","the ring jumps"),cag=("w","A cage"),why=("x","And that's why"),sev=("x","Only seven"))
    HOLD={"q":1.62,"a":1.0,"w":1.05,"x":2.1}; SUBT="a_"; SUBD=.3; DISP=()
    def span(s,c,a,b,y,col,al,w=13):
        """a double arrow between two points at the height y"""
        xm=(a+b)/2
        for x in(a,b): s.arrow(c,xm,y,x,y,col,al,w)
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); T=s.total; TIN=[s.ing+.02+.27*i for i in range(7)]; T8=max(TIN[-1]+.42,s.unt+.10)
        s.title(c,["How did the balls","*get in there?*"],196,112,e(t,1.36,.2)*off(s.go-.02)); s.timer(c,t,372)
        al=e(t,1.45,.2)*off(s.howd-.15,.15)
        if al>0:
            x0,_=A("g0"); x1,y1=A("g1"); u0,v0=A("t0"); u1,_=A("t1"); s.span(c,x0,x1,y1+58,RD,al); s.tagp(c,"gap",(x0+x1)/2,y1+150,62,RD,al,"#FFFFFF"); s.span(c,u0,u1,v0-10,DARK,al*0); s.tagp(c,"ball",u1+120,v0+6,62,YEL,al,DARK)
        g=pop(t,s.a_,.25)*off(s.now-.18); s.title(c,["Push the ring","*to one side!*"],176,112,min(1,g),.8+.2*g)
        s.title(c,["Now there's","*enough room*"],196,118,e(t,s.now,.2)*off(s.ing-.14)); s.title(c,["One by *one* …"],236,124,e(t,s.ing,.2)*off(T8-.02)); g=pop(t,T8+.12,.22)*off(s.spr-.12); s.title(c,["*No more* fit!"],236,124,min(1,g),.8+.2*g)
        s.title(c,["Now *spread*","them out"],196,118,e(t,s.spr,.2)*off(s.jmp-.10)); s.title(c,["The ring jumps","*to the middle*"],196,112,e(t,s.jmp+.02,.2)*off(s.cag-.14)); s.title(c,["A *cage* keeps","them apart"],196,118,e(t,s.cag,.2)*off(s.why-.14)); s.title(c,["It's never *full!*"],236,120,e(t,s.why,.2)*off(s.sev-.14)); g=pop(t,s.sev,.25); s.title(c,["Only *7 balls*","fit in!"],196,122,min(1,g),.8+.2*g)
        al=e(t,s.now+.25,.25)*off(s.ing-.30,.15)
        if al>0: _,a=A("w0"); x,b=A("w1"); ym=(a+b)/2; [s.arrow(c,x,ym,x,y,GR,al,15) for y in(a,b)]
        # numbers
        SLOT=[-3,3,-2,2,-1,1,0]
        for i in range(7):
            x,y=A("b%d"%(SLOT[i]+3)); g=pop(t,TIN[i]+.20,.2)*off(s.spr-.1)
            if g>0: text(c,str(i+1),x,y+22,62*min(1.15,.6+.4*g),"#FFFFFF",min(1,g),800,"c",out=10)
        al=e(t,s.spr+.15,.2)*off(s.jmp+.10,.12)
        if al>0:
            x,y=A("front"); k=26*math.sin((t-s.spr)*9); (x0,y0),(x1,y1)=A("ly"),A("ry"); s.arrow(c,x-70,y+118,x0-k,y0+96,YEL,al,15); s.arrow(c,x+70,y+118,x1+k,y1+96,YEL,al,15)
        g=pop(t,s.why+.75,.25)*off(s.total-2.5,.2)
        if g>0: x,y=A("emp"); s.tagp(c,"empty!",x,y-58,66,RD,min(1,g),"#FFFFFF")
        for j in range(7):
            x,y=A("b%d"%j); g=pop(t,s.sev+.20+.075*j,.2)
            if g>0: text(c,str(j+1),x,y+22,66*min(1.15,.6+.4*g),YEL,min(1,g),800,"c",out=10)
    def sounds(s):
        rg=random.Random(7); TIN=[s.ing+.02+.27*i for i in range(7)]; T8=max(TIN[-1]+.42,s.unt+.10); me=lambda T,v=.5,p=0.: [(T,"clack",rg.uniform(1500,1900),v,p),(T+.005,"bell",rg.uniform(1900,2300),.05*v,p)]
        o=me(.14,.8,.4)+me(.33,.45,.4)+me(.42,.25,.4)+[(1.45+i*.70,"tick",900.,.35,.4) for i in range(2)]+[(1.5+i*.12,"clack",1300.+80*rg.random(),.16,.4) for i in range(8)]+[(s.cd,"bell",note(3),.2,0)]
        o+=[(s.a_,"bell",note(9),.34,0),(s.sid+.20,"thud",95.,.8,0),(s.sid+.20,"clack",620.,.9,0),(s.sid+.26,"clack",700.,.35,0),(s.now+.15,"bell",note(7),.28,0),(s.now+.27,"bell",note(9),.24,0)]
        for i,x in enumerate(TIN): o+=me(x+.20,.75,.0)+me(x+.40,.35,-.3 if i%2==0 else .3)+[(x+.21,"mar",note(2+i),.32,0)]
        o+=me(T8+.22,.9,0)+me(T8+.22+.62,.6,.3)+[(T8+.24,"soft",note(2),.4,0),(T8+.42,"soft",note(1),.4,0)]
        o+=[(s.jmp-.12+.07*i,"tick",1200.+60*i,.3,(-.4,.4)[i%2]) for i in range(13)]+[(s.jmp+.15,"clack",560.,1.,0),(s.jmp+.15,"thud",88.,.8,0),(s.jmp+.22,"clack",640.,.4,0),(s.jmp+.35,"bell",note(11),.34,0)]
        o+=[(s.cag+.32,"clack",980.,.8,0),(s.cag+.33,"thud",140.,.5,0),(s.cag+.50,"clack",1100.,.3,0)]+[(x,"tick",rg.uniform(1700,2400),.05+.04*min(1,(x-s.cag-.8)/1.5),0) for x in np.arange(s.cag+.8,s.total-.5,.055)]
        return o+[(s.why,"bell",note(6),.26,0)]+[(s.sev+.20+.075*i,"mar",note(3+i),.32,-.3+.1*i) for i in range(7)]+[(s.sev+.85,"bell",note(13),.38,0),(s.sev+.98,"bell",note(15),.28,.2)]
    def __init__(s,d): super().__init__(d); s.UI+=[(.02,"whoosh"),(s.a_-.05,"whoosh"),(s.sid-.25,"whoosh"),(s.now-.7,"whoosh"),(s.jmp-.10,"whoosh"),(s.cag-.02,"whoosh"),(s.why-.28,"whoosh")]
if __name__=="__main__": S249(D).cli()
