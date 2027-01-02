"""Bend a dry spaghetti until it breaks: how many pieces?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S219(Real):
    LAND=((.10,140.,.40),); LEG=(330,1096,420)
    BEATS=dict(till=("q","until"),howmany=("q","How many"),two_=("q","Two"),nope=("a","Nope"),three=("a","three"),four=("a","Or four"),never=("a","But almost"),look_=("w","Look at"),once=("w","It breaks"),halves=("w","and both"),waves=("w","But that"),more=("x","And the wave"),again=("x","So it"),try_=("x","Try it"))
    HOLD={"q":2.95,"a":.55,"w":.20,"x":1.75}; SUBT="again"; SUBD=.75
    def cracks(s): return s.three-.10,s.once+.12,s.again+.24,s.try_+.45
    def draw(s,c,t):
        s.shade(c,0,430,.45); s.shade(c,1920,1330,.40); A=s.an; k=(A("r")[0]-A("l")[0])/340; T1,T2,T3,T4=s.cracks()
        a=e(t,-1,.25)*(1-sm(t,s.nope-.35,.2)); s.title(c,["Bend it until it breaks:","*how many pieces?*"],200,104,a,1+.05*pop(t,s.howmany,.3)); s.timer(c,t,372)
        def one(L,b,en,y=250,size=104): g=pop(t,b,.3)*(1-sm(t,en-.14,.14)); s.title(c,L,y,size,min(1,g),max(.01,g))
        one(["*3 pieces!*"],s.three,s.four-.05,250,134); one(["Or *4, or even more*"],s.four,s.never-.05); one(["Almost *never 2!*"],s.never,s.look_-.05,250,116); one(["*Slow motion*"],s.look_+.1,T2,250,112); one(["1st *snap!*"],T2+.05,s.waves-.05,250,120); one(["The snap sends","*a wave*"],s.waves+.1,s.more-.05,200,112); one(["The wave bends it","*43% more!*"],s.more+.1,T3,200,112); one(["It *breaks again!*"],T3+.05,1e9,250,112)
        for i in(1,2,3):      # the pieces get numbers
            for b,en in((s.three+.25+.22*i,s.look_-.2),(T3+.42+.15*i,1e9)):
                g=pop(t,b,.3)*(1-sm(t,en,.15))
                if g>.15 and not(i==2 and en>1e6 and T4-.05<t<T4+.72): x,y=A(f"p{i}"); s.tagp(c,str(i),x,y,66*k,YEL if i==2 else "#FFFFFF",g)
        for t0,q in((T1,"c1"),(T2,"c1"),(T3,"c2")):      # a star where it cracks
            u=(t-t0)/.34
            if 0<=u<1:
                x,y=A(q); v=1-(1-u)**3
                for j in range(11):
                    w=j*math.tau/11+.3; r0,r1=(40+70*v)*k,(70+(150 if j%2 else 105)*v)*k; 
                    for col,ww in(("#101C4A",20*(1-u)+4),("#FFFFFF" if j%2 else YEL,11*(1-u)+1)): c.drawLine(x+r0*math.cos(w),y+r0*math.sin(w),x+r1*math.cos(w),y+r1*math.sin(w),skia.Paint(Color4f=C4(col,min(1,2*(1-u))),AntiAlias=True,StrokeWidth=ww*k,StrokeCap=skia.Paint.kRound_Cap))
        g=pop(t,s.waves+.25,.3)*(1-sm(t,T3-.05,.08))      # where the wave is right now
        if g>.15: x,y=A("hot"); X,Y=A("hotn"); s.arrow(c,X,Y,x+(X-x)*.24,y+(Y-y)*.24,"#FFFFFF",min(1,g),13); s.tagp(c,"wave" if t<s.more+.75 else "+43%",X+30,Y-26,62,"#FF3B4E",g*(1+.10*pop(t,s.more+.75,.25)*(1-sm(t,s.more+1.1,.3))),"#FFFFFF")
        g=e(t,s.look_+.55,.3)*(1-sm(t,T3+.2,.3)); 
        if g>0:      # what the colours mean
            X,Y,w=s.LEG; P_=skia.Paint(AntiAlias=True); P_.setShader(skia.GradientShader.MakeLinear([(X,0),(X+w,0)],[C4("#FFF0A0",g),C4("#FF8A12",g),C4("#E60012",g)],[0.,.5,1.])); rr(c,X-8,Y-8,w+16,44,22,"#05080F",.75*g); c.drawRoundRect(skia.Rect.MakeXYWH(X,Y,w,28),14,14,P_); text(c,"straight",X-4,Y+78,40,"#FFFFFF",g,800,"l",out=8); text(c,"bent hard",X+w+4,Y+78,40,"#FFFFFF",g,800,"r",out=8)
    def sounds(s):
        T1,T2,T3,T4=s.cracks(); o=[]; x=.35; i=0
        while x<T1-.15: o.append((x,"tick",[620.,540.,700.][i%3],.20+.02*min(6,i/3),(-.25,.25)[i%2])); i+=1; x+=max(.10,.34-.012*i)+(.35 if s.cd-.1<x<s.go else 0)
        for a,v in((T1,1.),(T2,.8),(T3,1.)): o+=[(a,"clack",900.,.9*v,0),(a,"wood",520.,.8*v,0),(a+.03,"clack",1300.,.7*v,.2)]
        o+=[(T1+.06,"clack",1100.,.8,.2),(T1+.10,"wood",700.,.5,-.2),(T2+.02,"thud",70.,.5,0),(T3+.02,"thud",62.,.6,0)]+[(s.three+.25+.22*i,"mar",note(5+2*i),.42,0) for i in(1,2,3)]+[(T3+.42+.15*i,"mar",note(6+2*i),.40,0) for i in(1,2,3)]
        o+=[(T2+.35+.16*i,"soft",260.*1.045**i,.22,-.1+.02*i) for i in range(int((T3-T2-.4)/.16))]+[(T4+.60,"thud",120.,.5,0),(T4+.62,"mar",note(2),.45,0),(T4+.74,"bell",note(13),.35,0)]
        return o
    def __init__(s,d): super().__init__(d); T=s.cracks(); s.UI+=[(s.look_-.05,"whoosh"),(s.three+.1,"whoosh"),(T[3],"whoosh")]
if __name__=="__main__": S219(D).cli()
