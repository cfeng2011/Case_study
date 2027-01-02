"""A bottle with three holes: which jet lands the farthest?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S193(Real):
    SUBT="mid"; SUBD=.45; BY=394; FY=0; HOLD={"a":.60,"w":.70,"x":1.5}
    BEATS=dict(holes3=("q","three holes"),pull=("q","Pull out"),which=("q","Which jet"),mid=("a","The middle"),same=("a","the other"),spot=("a","exactly"),fast=("w","The bottom"),ground=("w","but it hits"),time=("w","The top"),slow=("w","but it's slow"),midd=("w","The one"),both=("w","enough"),books=("x","Many"),wrong=("x","wrong"),shower=("x","So try"))
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.50); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["3 holes: which jet","lands *farthest?*"],185,112,-1,s.go-.05); s.timer(c,t,372)
        T(["*The middle one!*"],205,116,s.mid-.05,s.same-.15,1); T(["The other two:","*same spot!*"],185,112,s.same,s.fast-.35)
        T(["Bottom: *fast,*","but a short fall"],185,110,s.fast-.1,s.time-.15); T(["Top: a long fall,","but *slow*"],185,110,s.time,s.midd-.15); T(["Middle: enough","of *both!*"],185,112,s.midd,s.books-.2)
        T(["Many school books","draw it *wrong*"],185,108,s.books-.1,s.shower-.15); T(["Try it in","the *shower!*"],185,120,s.shower,s.total+1)
        g=1-sm(t,s.go-.10,.12)
        for i,(q,col) in enumerate((("top?","#FF8A8E"),("middle?",YEL),("bottom?","#8FC0FF"))): x,y=A(f"h{i}"); s.tagp(c,q,x+210,y-4,54,col,pop(t,s.which+.16*i,.25)*g)
        k=1-sm(t,s.fast-.35,.15)
        x,y=A("win"); s.tagp(c,"middle",x-20,y-62,46,YEL,pop(t,s.mid+.1,.25)*k); x,y=A("tie"); s.tagp(c,"top + bottom",x-235,y+20,46,"#FFFFFF",pop(t,s.spot-.2,.25)*k)
        for i,a,b,q,z in((2,s.fast+.2,s.ground,"fast",s.time),(0,s.time+.2,s.slow,"slow",s.midd)):
            x,y=A(f"m{i}"); u,v=A(f"l{i}"); f=1-sm(t,z-.35,.15)
            if i==2: s.tagp(c,"very fast",x+30,y-85,50,YEL,pop(t,a,.25)*f); s.tagp(c,"lands soon",u+15,v-165,46,"#FFFFFF",pop(t,b,.25)*f)
            else: s.tagp(c,"more time",u+25,(y+v)/2-100,46,"#FFFFFF",pop(t,a,.25)*f); s.tagp(c,"slow",x+10,y-110,50,YEL,pop(t,b,.25)*f)
        s.page(c,t)
    def page(s,c,t):
        """a school book with the usual wrong drawing"""
        g=pop(t,s.books+.05,.35)*(1-sm(t,s.shower-.12,.15))
        if g<=0: return
        c.save(); c.translate(*((540,960) if s.W<1900 else (1180,560))); c.scale(g,g); c.rotate(-3); P_=lambda col,w=0: P(col,1,w) if w else P(col)
        rr(c,-420,-330,840,660,26,"#1B3E8F"); rr(c,-400,-314,400,628,14,"#FFFDF4"); rr(c,0,-314,400,628,14,"#FFFDF4"); [rr(c,-365,-270+44*i,(330,300,322,250)[i%4],15,7,"#C9CBD6") for i in range(13)]; c.drawLine(0,-314,0,314,P("#D8D3C0",1,5))
        rr(c,48,-250,92,440,10,"#8FD0FF"); c.drawLine(30,192,380,192,P("#3B4052",1,8))
        for h,L,col in((-150,95,"#3B7DFF"),(-20,165,"#3B7DFF"),(110,225,"#3B7DFF")):
            p=skia.Path(); p.moveTo(140,h); n=24; [p.lineTo(140+L*(k/n),h+(190-h)*(k/n)**2) for k in range(1,n+1)]; c.drawPath(p,P(col,1,10))
        w=s.wrong; s.markp(c,False,215,-10,min(1,pop(t,w,.25)),30,150*max(.01,pop(t,w,.25))); c.restore()
    def sounds(s):
        o=[(.05+.1*i,"wood",500.+60*i,.4,-.2) for i in range(3)]+[(s.pull+.1*i,"wood",640.+50*i,.25,-.2) for i in range(5)]+[(s.which+.16*i,"mar",note(8-2*i),.32,.1) for i in range(3)]
        o+=[(s.go+.06+.03*i,"wood",900.-150*i,.8,-.3) for i in range(3)]+[(s.mid+.1,"bell",note(9),.35,.4),(s.mid+.25,"bell",note(11),.3,.4),(s.same,"mar",note(6),.35,.3),(s.same+.12,"mar",note(6),.35,.3)]
        for a in(s.fast-.35,s.fast-.29,s.time-.30,s.midd-.30): o.append((a+.12,"wood",420.,.7,-.3))
        for a in(s.time-.12,s.midd-.12,s.books-.45,s.books-.42): o.append((a,"wood",860.,.6,-.3))
        o+=[(s.wrong,"wood",200.,.8,0.),(s.wrong+.09,"wood",170.,.7,0.)]
        rng=np.random.default_rng(5); o+=[(s.go+.55+.055*j,"soft",float(rng.uniform(1700,3200)),.035,float(rng.uniform(.1,.6))) for j in range(int((s.total-.4-s.go-.55)/.055))]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.go+.05,"whoosh"),(s.mid-.05,"ding"),(s.books-.05,"whoosh")]
if __name__=="__main__": S193(D).cli()
