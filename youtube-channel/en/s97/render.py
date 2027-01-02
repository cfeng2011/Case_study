"""The SAT question whose five answers were all wrong."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
ROLL=4.3; CH=("3/2","3","6","9/2","9")
class S97(Real):
    SUBT="four"
    CUT=(("why","end"),); FY=-1130
    BEATS=dict(all5=("q","All five"),big=("q","A circle rolls"),turns=("q","How many times"),watch=("a","Let's count"),four=("w","Four turns"),list_=("w","And four"),took=("w","Three hundred"),three_=("w","Three of them"),why=("x","Why four"),color=("x","Every color"),dist=("x","So that's"),going=("x","And just"))
    HOLD={"a":4.15,"w":1.5,"x":1.6}; DISP=[("Three hundred thousand","300,000")]
    def chips(s,c,t,y,a):
        if a<=0: return
        w=178; x0=540-2*w
        for i,k in enumerate(CH):
            g=pop(t,1.27+.06*i,.25); x=x0+i*w; c.save(); c.translate(x,y); c.scale(max(.01,g),max(.01,g)); rr(c,-78,-46,156,92,26,"#FFFFFF",a*.96); text(c,k,0,20,58,"#1B2C57",a,800,"c"); u=e(t,1.80+.12*i,.2)
            if u>0:
                c.save(); c.translate(66,-38); c.scale(u,u); c.drawCircle(0,0,27,skia.Paint(AntiAlias=True,Color=skia.Color(226,38,58,int(255*a)))); P_=skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255,int(255*a)),Style=skia.Paint.kStroke_Style,StrokeWidth=8,StrokeCap=skia.Paint.kRound_Cap); c.drawLine(-10,-10,10,10,P_); c.drawLine(-10,10,10,-10,P_); c.restore()
            c.restore()
    def draw(s,c,t):
        s.shade(c,0,470,.62); s.shade(c,1920,1380,.40); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.big-.15,.2)); s.title(c,["SAT question, 1982:","*All 5 answers wrong*"],165,88,a)
        a=e(t,s.big,.25)*(1-sm(t,s.watch-.1,.2)); s.title(c,["Once around the big circle:","*how many turns?*"],165,84,a)
        s.chips(c,t,372,1-sm(t,s.cd-.2,.2)); s.timer(c,t,372)
        for k in range(1,5): x,y=A(f"n{k}"); s.tagp(c,f"{k}",x,y,104 if k==4 else 84,YEL,pop(t,s.watch+.55+ROLL*k/4-.03,.28)*(1-sm(t,s.why-.2,.15)))
        g=pop(t,s.four+.02,.3)*(1-sm(t,s.took-.1,.2)); s.title(c,["*4 turns!*"]+(["Not on the list"] if t>s.list_ else []),178,112,min(1,g),max(.01,g))
        a=e(t,s.took,.25)*(1-sm(t,s.why-.15,.2)); s.title(c,["300,000 students took it"]+(["*3 proved it wrong*"] if t>s.three_ else []),165,88,a)
        a=e(t,s.why,.2)*(1-sm(t,s.color-.1,.15)); s.title(c,["Why *4?*"],205,130,a)
        a=e(t,s.color,.25)*(1-sm(t,s.going-.1,.2)); s.title(c,["Distance: *3 turns*"],190,104,a)
        for j in range(3): x,y=A(f"c{j}"); s.tagp(c,f"+1",x,y,70,("#F2404F","#FFC21F","#3FD07A")[j],pop(t,s.color+1.25+1.1*j,.28)*(1-sm(t,s.going-.1,.15)),"#FFFFFF" if j==0 else BG)
        a=e(t,s.going,.25); s.title(c,["Just going around: *1 more*"]+(["*3 + 1 = 4*"] if t>s.going+2.6 else []),180,86,a)
    def sounds(s):
        o=[(1.27+.06*i,"wood",300.+40*i,.35,-.4+.2*i) for i in range(5)]+[(1.82+.12*i,"clack",520.-40*i,.42,-.4+.2*i) for i in range(5)]; w=s.watch+.55
        o+=[(w+ROLL*j/24,"tick",190.+(j%2)*26,.20,.5*math.sin(math.tau*j/24)) for j in range(24)]+[(w+ROLL*k/4,"mar",note((5,7,9,12)[k-1]),.6,(.4,0.,-.4,0.)[k-1]) for k in range(1,5)]
        o+=[(s.three_+.1+.13*i,"mar",note(7+2*i),.36,-.4+.4*i) for i in range(3)]+[(s.color+1.25+1.1*j,"mar",note(5+2*j),.5,0.) for j in range(3)]+[(s.going+.15+.24*j,"tick",210.,.16,.5*math.sin(math.tau*j/12)) for j in range(12)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.big-.05,"whoosh"),(s.four+.02,"ding"),(s.going+3.0,"ding")]
if __name__=="__main__": S97(D).cli()
