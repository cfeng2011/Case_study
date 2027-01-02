"""Two square blankets, two straight cuts, one big square blanket."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S70(Real):
    CUT=(("b33","share"),)
    BEATS=dict(two=("q","Two square"),onebig=("q","one big square"),cover=("q","Can you"),cuts=("q","two straight"),side=("a","Put them"),width=("a","Take the"),mark=("a","mark it"),c1=("a","Now cut"),cor1=("a","this corner"),c2=("a","And from"),cor2=("a","that corner"),sw1=("a","Swing"),sw2=("a","And this one"),one=("w","One big"),b33=("w","Three by three"),b44=("w","four by four"),b55=("w","five by five"),any=("x","And it works"),pyth=("x","That's Pyth"),share=("x","Now they"))
    HOLD={"a":.35,"w":.1,"x":1.7}; DISP=[("two straight cuts","2 straight cuts"),("three by three","3 × 3"),("four by four","4 × 4"),("five by five","5 × 5")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.side-.05,.2)); s.title(c,["Cover the bed with","just *2 straight cuts?*"],205,98,a,1+.03*pop(t,s.cuts,.3),950); s.timer(c,t,372)
        x,y=A("bar"); s.tagp(c,"3",x,y+74,72,YEL,pop(t,s.width+.2,.3)*(1-sm(t,s.cor1-.1,.2)))
        for k,(ti,p,en,dx,dy) in enumerate(((s.cor1,"c1",s.cor2-.5,130,-105),(s.cor2,"c2",s.sw1-.2,-120,-105))): x,y=A(p); s.tagp(c,f"cut {k+1}",x+dx,y+dy,70,YEL,pop(t,ti+.25,.3)*(1-sm(t,en,.2)))
        a=pop(t,s.one+.35,.35)*(1-sm(t,s.b33-.1,.2)); s.title(c,["*One big square!*"],250,124,min(1,a),max(.01,a))
        off=1-sm(t,s.any-.05,.25); L=[("9",s.b33,"#FF8A6B"),(" + 16",s.b44,"#7FB4FF"),(" = 25",s.b55,YEL)]; K_=[(q,e(t,ti,.25)*off,col) for q,ti,col in L]; w=sum(tw(q,140)*k for q,k,_ in K_); X=540-w/2
        for q,k,col in K_: k>0 and text(c,q,X,250,140,col,k,800,"l",out=12); X+=tw(q,140)*k
        a=e(t,s.any,.3)*(1-sm(t,s.share-.1,.2)); s.title(c,["*a² + b² = c²*"],250,140,a)
    def sounds(s):
        o=[(s.two+.0,"mar",note(8),.4,-.3),(s.two+.18,"mar",note(10),.4,.3),(s.mark+.02,"bell",note(12),.35,0),(s.one+.40,"thud",52.,1.,0),(s.one+.42,"soft",note(5),.4,0),(s.share+.80,"thud",80.,.8,-.4)]+[(s.mark-.6+.07*i,"mar",note(12-i),.35,.5-.12*i) for i in range(8)]
        for a in(s.cor1,s.cor2):
            for i in range(5): o+=[(a-.26+.17*i,"clack",2600.,.55,-.4 if a==s.cor1 else .4),(a-.18+.17*i,"clack",1900.,.7,-.4 if a==s.cor1 else .4)]
        for a in(s.sw1,s.sw2): o+=[(a+.08*i,"mar",note(4+i),.42,-.4+.1*i) for i in range(9)]+[(a+.78,"thud",85.,.7,0)]
        o+=[(s.b33+.03*i,"mar",note(4+i),.22,-.4) for i in range(9)]+[(s.b44+.03*i,"mar",note(4+i),.22,.4) for i in range(16)]+[(s.b55+.09*i,"bell",note(10+2*i),.32,0) for i in range(3)]+[(s.pyth+.1+.09*i,"bell",note(12+i),.25,0) for i in range(3)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.side-.1,"whoosh"),(s.sw1-.1,"whoosh"),(s.sw2-.1,"whoosh"),(s.one-.5,"whoosh"),(s.one+.45,"ding"),(s.share+.62,"whoosh")]
if __name__=="__main__": S70(D).cli()
