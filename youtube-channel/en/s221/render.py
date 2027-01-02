"""Two cuts through a bagel, crossed like an X: how many linked rings?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S221(Real):
    LAND=((.30,110.,.55),)
    BEATS=dict(one=("q","One cut"),linked=("q","two linked"),so=("q","So what"),two=("q","two cuts"),knives=("a","Two knives"),around=("a","They go around"),turn_=("a","and they turn"),pull=("a","Now pull"),four=("w","Four rings"),chain=("w","And it's not"),every=("w","Every ring"),three_=("w","all the other"),cut1=("x","One cut"),cut2=("x","Two cuts"),ask=("x","So what"))
    HOLD={"q":1.75,"a":1.0,"w":.45,"x":1.2}; SUBT="four"; SUBD=.35; COL=("#FFE14A","#FF8CC6","#7FD3FF","#8BEA8B")
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        g=e(t,-1,.25)*(1-sm(t,s.so-.12,.15)); s.title(c,["*1 cut:*","2 linked rings!"],196,112,g,1+.05*pop(t,s.linked,.3))
        g=e(t,s.so,.25)*(1-sm(t,s.go-.02,.15)); s.title(c,["What do you get","with *2 cuts?*"],196,112,g,1+.05*pop(t,s.two,.3)); s.timer(c,t,372)
        g=e(t,s.go+.03,.25)*(1-sm(t,s.around-.05,.15)); s.title(c,["2 knives,","like an *X*"],196,112,g); g=e(t,s.around,.25)*(1-sm(t,s.pull+.05,.15)); s.title(c,["Once around,","*1 full turn*"],196,112,g)
        g=pop(t,s.pull+.55,.35)*(1-sm(t,s.chain-.1,.2)); s.title(c,["*4 rings!*"],250,140,min(1,g),max(.01,g))
        g=e(t,s.chain,.25)*(1-sm(t,s.cut1-.1,.2)); s.title(c,["Each ring goes through","*all 3 others!*"],196,104,g,1+.05*pop(t,s.three_,.3))
        for i,(a,b) in enumerate(((s.cut1,"1 cut: *2 rings*"),(s.cut2,"2 cuts: *4 rings*"),(s.ask,"3 cuts: *?*"))):
            g=pop(t,a,.3)
            if g>0: s.title(c,[b],150+112*i,92,min(1,g),max(.01,g))
        for i in range(4):
            a=s.pull+.70+.17*i; g=pop(t,a,.25)*(1-sm(t,s.cut1-.25,.2)); T=s.every-.05+.52*i; hot=math.sin(math.pi*min(1,max(0,(t-T)/.5)))
            if g>0: x,y=A(f"n{i}"); s.num(c,min(max(x,70),1010),y,str(i+1),g*(1+.3*hot),s.COL[i])
    def num(s,c,x,y,n,g,col):
        c.save(); c.translate(x,y); c.scale(g,g); a=min(1,g); c.drawCircle(0,0,44,P("#0B142B",a)); c.drawCircle(0,0,37,P(col,a)); text(c,n,0,18,52,"#0B142B",a,800,"c"); c.restore()
    def sounds(s):
        K0=s.around-.10; K1=max(K0+1.8,s.pull-.12); n=16; o=[(s.linked+.1*i,"bell",note(8+2*i),.24,-.2+.2*i) for i in range(3)]+[(s.so+.05+.06*i,"soft",note(9-i),.30,0) for i in range(6)]+[(s.so+.45,"wood",170.,.6,0),(s.two-.05,"clack",1400.,.4,-.2),(s.two+.05,"clack",1600.,.4,.2)]
        o+=[(s.knives+.80,"wood",180.,.5,-.2),(s.knives+.88,"wood",200.,.5,.2)]+[(K0+(K1-K0)*(i+.5)/n,"clack",1250. if i%2 else 1500.,.34,.6*math.sin(math.tau*i/n)) for i in range(n)]+[(K0+(K1-K0)*i/8,"mar",note(3+i),.28,.6*math.sin(math.tau*i/8)) for i in range(8)]
        o+=[(s.pull+.10*i,"soft",note(4+i),.32,0) for i in range(8)]+[(s.pull+.70+.17*i,"bell",note(6+2*i),.30,-.3+.2*i) for i in range(4)]+[(s.every-.05+.52*i,"wood",150.+15*i,.6,-.3+.2*i) for i in range(4)]+[(s.every+.52*i,"mar",note(4+2*i),.28,-.3+.2*i) for i in range(4)]
        return o+[(s.cut1+.05,"mar",note(5),.32,0),(s.cut2+.05,"mar",note(7),.32,0),(s.ask+.05,"mar",note(9),.32,0),(s.ask+.15,"mar",note(11),.32,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.so-.12,"whoosh"),(s.knives+.5,"whoosh"),(s.pull,"whoosh"),(s.pull+.6,"ding"),(s.cut1-.2,"whoosh")]
if __name__=="__main__": S221(D).cli()
