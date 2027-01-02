"""Ten pounds on both sides of a scale: does it show 0, 10 or 20?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S198(Real):
    SUBT="ten_"; SUBD=.55; BY=408; FY=0; HOLD={"a":1.35,"w":.75,"x":1.7}
    BEATS=dict(lef=("q","Ten pounds pull on the left"),rig=("q","Ten pounds pull on the right"),what=("q","What does"),zero=("q","Zero"),ten=("q","ten, or"),twenty=("q","twenty"),ten_=("a","Ten"),wall=("w","Just hang"),shows=("w","Now it shows"),but=("w","But the wall"),same=("w","So the wall"),horses=("x","And that"),eight=("x","than eight"),tree=("x","and a tree"))
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.45); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["10 lb left, 10 lb right:","what does the *scale* show?"],185,90,-1,s.go-.05); s.timer(c,t,372)
        T(["*10!*"],205,190,s.ten_-.05,s.wall-.4,1); T(["With a *wall*, it","shows *10*, of course"],185,104,s.wall-.05,s.but-.15); T(["The wall pulls","*back* with 10 lb"],185,112,s.but,s.same-.15); T(["The wall does the","*same job*"],185,112,s.same,s.horses-.4)
        T(["16 horses pull no","harder than ..."],185,106,s.horses-.1,s.eight-.1); T(["... than *8 horses*","and a *tree!*"],185,118,s.eight-.02,s.total+1)
        if t<s.horses-.28:
            x,y=A("dial"); u=(t-s.go)/.28; g=min(1,pop(t,.75,.3)) if t<s.go else 1-u
            if g>0: s.tagp(c,"?",x,y+2+(40*max(0,u) if u>0 else 0),236,YEL,g*(1+.03*math.sin(5*t)))
            x,y=A("below"); g2=1-sm(t,s.go-.1,.15)
            for b,w,col,d in((s.zero,"0","#8FD0FF",-1),(s.ten,"10","#FFFFFF",0),(s.twenty,"20","#FF9AC1",1)):
                g=min(1.15,pop(t,b-.04,.28))*g2
                if g>0: s.tagp(c,w,x+d*235,y+75,92,col,g)
        # the pulls
        k=e(t,s.lef+.1,.3)*(1-sm(t,s.go-.15,.15)); k2=e(t,s.rig+.1,.3)*(1-sm(t,s.go-.15,.15)); q=10*math.sin(6*t)
        for kk,key in((k,"wl"),(k2,"wr")):
            if kk>0: x,y=A(key); s.arrow(c,x,y+38+q,x,y+38+q+105*kk,YEL,kk,24)
        k=e(t,s.but+.2,.3)*(1-sm(t,s.same-.1,.15))
        if k>0: x,y=A("r"); s.arrow(c,x-40,y-62,x-40+165*k+q,y-62,YEL,k,26); x,y=A("l"); s.arrow(c,x+40,y-62,x+40-165*k-q,y-62,YEL,k,26)
    def sounds(s):
        o=[(.38,"thud",150.,.8,-.4),(.40,"clack",500.,.5,-.4),(.63,"thud",150.,.8,.4),(.65,"clack",520.,.5,.4),(s.zero,"mar",note(4),.4,-.3),(s.ten,"mar",note(6),.4,0.),(s.twenty,"mar",note(8),.4,.3),(s.go+.02,"clack",900.,.6,0.)]
        o+=[(s.go+.08+.055*i,"tick",900.+30*i,.35,0.) for i in range(14)]+[(s.ten_+.05,"bell",note(11),.35,0.),(s.wall+.05,"thud",95.,1.,.5),(s.wall+.10,"clack",300.,.5,.4),(s.but+.25,"wood",240.,.6,.4),(s.same+.15,"clack",520.,.6,.4),(s.same+.5,"bell",note(9),.3,0.)]
        rng=np.random.default_rng(5); o+=[(s.horses-.2+.115*i,"wood",float(rng.uniform(300,520)),.16,(-.5,.5)[i%2]) for i in range(int((s.total-s.horses-.4)/.115))]+[(s.eight,"mar",note(6),.5,-.3),(s.tree,"thud",120.,.9,.4),(s.tree+.02,"mar",note(9),.5,.3)]; return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.ten_-.05,"ding"),(s.wall-.25,"whoosh"),(s.same-.15,"whoosh"),(s.horses-.28,"whoosh")]
if __name__=="__main__": S198(D).cli()
