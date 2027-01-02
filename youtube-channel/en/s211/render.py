"""Which of six glasses gets full first? Corks in two pipes, and a way out that is too high."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S211(Real):
    LAND=((.10,140.,.45),)
    BEATS=dict(which=("q","Which of"),two=("a","Number two"),no=("a","No!"),blk=("a","This pipe"),one_=("a","And number one"),runs=("a","Its water"),three=("w","On to"),five=("w","Down to"),no2=("w","No, blocked"),four_=("w","So four"),up_=("x","And its"),higher=("x","higher"),full=("x","So number four"),dry=("x","And six"))
    HOLD={"q":3.05,"a":.05,"w":.05,"x":1.6}; SUBT="full"; SUBD=.45
    DISP=[("Number two?","Number 2?"),("number one?","number 1?"),("number three!","number 3!"),("five?","5?"),("four gets","4 gets"),("number four","number 4"),("six stays","6 stays"),("six glasses","6 glasses")]
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.45); A=s.an; L_,R_=A("l"),A("r"); k=(R_[0]-L_[0])/256
        for n in range(1,7):
            x,y=A(f"n{n}"); g=pop(t,.05+.09*n,.3); hot=(n==4 and t>s.full+.2); dead=(n==2 and t>s.no+.15) or (n==5 and t>s.no2+.15) or (n==6 and t>s.dry+.2) or (n==1 and t>s.runs+1.2)
            if g>0: g*=1-sm(y,1290,90) if t>s.two-.4 and t<s.dry+.6 else 1
            if g>.25: c.save(); c.translate(x,y); z=g*k*(1.25+.10*math.sin(7*(t-s.full)) if hot else 1); c.scale(z,z); text(c,str(n),0,36,104,YEL if hot else "#FFFFFF",.62 if dead else 1,900,"c",out=13); c.restore()
        a=e(t,-1,.25)*(1-sm(t,s.two-.35,.2)); s.title(c,["Which glass gets","*full first?*"],200,108,a,1+.05*pop(t,s.which,.3)); s.timer(c,t,372)
        def one(L,b,en,size=100): g=pop(t,b,.3)*(1-sm(t,en-.14,.14)); s.title(c,L,250,size,min(1,g),max(.01,g))
        one(["Glass 2? *Blocked!*"],s.no-.05,s.one_); one(["Glass 1? *Runs off!*"],s.runs-.05,s.three); one(["On to *glass 3*"],s.three,s.five); one(["Glass 5? *Blocked!*"],s.no2-.05,s.four_); one(["*Glass 4* gets it all"],s.four_,s.up_); one(["Its way out: *too high!*"],s.up_+.15,s.full); one(["*Glass 4* is first!"],s.full+.05,s.dry,112); one(["Glass 6 stays *dry*"],s.dry,1e9,106)
        for n,b,en in(("k1",s.no,s.runs),("k2",s.no2,s.up_)): x,y=A(n); g=pop(t,b,.25)*(1-sm(t,en-.1,.2)); g>0 and s.markp(c,False,x,y,min(1,g),17,46*k*g)
        a=e(t,s.up_+.25,.3)*(1-sm(t,s.dry-.25,.2))
        if a>0:
            (x0,y0),(x1,y1)=A("rim4"),A("b4"); u=e(t,s.up_+.25,.5); p=skia.Paint(Color4f=C4("#FF2E4D",a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=10,StrokeCap=skia.Paint.kRound_Cap,PathEffect=skia.DashPathEffect.Make([22,20],0)); c.drawLine(x0,y0,x0+(x1-x0)*u,y0,p); x,y=A("top4"); s.tagp(c,"too high",x-10,y-78*k,54*k,"#FF2E4D",pop(t,s.higher-.05,.3)*(1-sm(t,s.dry-.25,.2)),"#FFFFFF")
        x,y=A("six"); s.tagp(c,"dry!",x,y-150*k,58*k,YEL,pop(t,s.dry+.35,.3))
    def sounds(s):
        T0=s.go-.05; TA=s.no-.80; TB=s.runs+1.55; TC=TB+.65; TE=s.four_-.20; TF=TE+.72; TG=s.full+.30; o=[(.05+.09*n,"mar",note(2+2*n),.30,(-.1,.0,-.5,.4,.0,.4,-.5)[n]) for n in range(1,7)]
        o+=[(.35+.80*i+.34+.45,"mar",note(9+(i%2)*2),.34,0) for i in range(int((T0-.9)/.80))]; o+=[(T0-.3,"clack",700.,.4,0)]+[(T0+.25+.055*i,"soft",note(4+(i*7)%9),.13,.3*math.sin(i)) for i in range(int((s.full+.6-T0)/.055))]      # the running water: a soft patter
        o+=[(TA+.10*i,"mar",note(8-i%5),.20,-.3) for i in range(7)]+[(s.no,"wood",140.,.8,-.3),(s.no+.08,"wood",105.,.6,-.3)]+[(s.no+.3+i*.32,"mar",note(1+i),.20,0) for i in range(int((TB-s.no-.3)/.32))]
        o+=[(TB+.09*i,"mar",note(9-i),.24,.2) for i in range(7)]+[(s.three+.5+.14*i,"mar",note(7-i%6),.20,.3) for i in range(9) if s.three+.5+.14*i<s.no2]+[(s.no2,"wood",140.,.8,.3),(s.no2+.08,"wood",105.,.6,.3)]
        o+=[(TE+.08*i,"mar",note(9-i),.24,.1) for i in range(7)]+[(TF+.2+i*.24,"mar",note(1+i),.22+.008*i,0) for i in range(int((TG-TF-.2)/.24))]+[(TG+.10*i,"bell",note(9+2*i),.34,0) for i in range(4)]+[(s.dry+.35,"wood",320.,.45,-.3)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(.10,"whoosh"),(s.full+.28,"ding")]
if __name__=="__main__": S211(D).cli()
