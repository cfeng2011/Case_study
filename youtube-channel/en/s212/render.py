"""A paper roll that is half as wide: how much paper is left?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S212(Real):
    LAND=((.10,140.,.45),)
    BEATS=dict(widh=("q","half as wide"),how=("q","How much"),half_=("a","Half of it"),no=("a","No!"),only=("a","Only sixteen"),outer=("w","The outer"),one=("w","One turn"),long_=("w","as long as"),sheets=("x","So if"),thirty=("x","this one"),looks=("x","It looks"),empty=("x","but it's"))
    HOLD={"q":3.05,"a":.35,"w":.35,"x":1.6}; SUBT="only"; SUBD=.9
    DISP=[("sixteen percent","16 percent"),("One turn","1 turn"),("three turns","3 turns"),("two hundred sheets","200 sheets"),("thirty-one","31")]
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.45); A=s.an; k=(A("r")[0]-A("l")[0])/256
        a=e(t,-1,.25)*(1-sm(t,s.half_-.2,.2)); s.title(c,["Half as wide:","*how much paper is left?*"],196,84,a,1+.05*pop(t,s.how,.3)); s.timer(c,t,346)
        # how wide
        for nm,lab,b in(("B","new",.25),("S","half as wide",s.widh)):
            g=e(t,b,.3)*(1-sm(t,s.half_-.25,.2))
            if g>0:
                (xl,_),(xr,_),(_,yt)=A(nm+"l"),A(nm+"r"),A(nm+"t"); y=yt-28; x0=(xl+xr)/2; q=(xr-xl)/2*g; p=skia.Paint(Color4f=C4("#FFFFFF",g),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=9,StrokeCap=skia.Paint.kRound_Cap); o=skia.Paint(Color4f=C4("#0B142B",g),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=19,StrokeCap=skia.Paint.kRound_Cap)
                for pp in(o,p): c.drawLine(x0-q,y,x0+q,y,pp); [c.drawLine(x0+d*q,y,x0+d*(q-18),y+f*16,pp) for d in(-1,1) for f in(-1,1)]
                s.tagp(c,lab,x0,y-52 if nm=="S" else yt+80,46 if nm=="S" else 54,"#2F6BFF" if nm=="B" else YEL,pop(t,b+.1,.3)*(1-sm(t,s.half_-.25,.2)),"#FFFFFF" if nm=="B" else BG)
        for i,(lab,x) in enumerate((("50%",300),("25%",540),("16%",780))):
            g=pop(t,s.how+.5+.22*i,.3)*(1-sm(t,s.half_-.25,.2)); g>0 and s.tagp(c,lab+"?",x,1034,60,"#FFFFFF",g)
        g=pop(t,s.half_+.05,.25)*(1-sm(t,s.no+.45,.15)); x,y=A("S"); g>0 and s.tagp(c,"50%?",x,y+4,62*k,"#FFFFFF",g); q=pop(t,s.no,.22)*(1-sm(t,s.no+.45,.15)); q>0 and s.markp(c,False,x+70*k,y-46*k,min(1,q),15,40*k*q)
        g=pop(t,s.only+.15,.3)*(1-sm(t,s.outer-.35,.2)); g>0 and s.tagp(c,"16%",x,y+4,(84+5*math.sin(8*t)*(t<s.only+1.2))*k,YEL,g)
        def one(L,b,en,y=250,size=100): g=pop(t,b,.3)*(1-sm(t,en-.14,.14)); s.title(c,L,y,size,min(1,g),max(.01,g))
        one(["Half of it? *No!*"],s.no-.05,s.only+.05); one(["Only *16%* is left!"],s.only+.05,s.outer-.2,250,108); one(["Outer turns are *longer*"],s.outer-.05,s.one,250,92); one(["1 turn outside =","*3 turns* inside"],s.one+.1,s.sheets-.05,200,96); one(["New roll: *200 sheets*"],s.sheets+.3,s.thirty); one(["This one: *just 31!*"],s.thirty,s.looks,250,106); one(["Looks half full,","but *nearly empty!*"],s.looks,1e9,200,100)
        # turns inside, counted in the hole
        GA,GB=s.one+.12,s.one+2.62
        if GA<t<s.sheets-.15:
            u=3*min(1,(t-GA)/(GB-GA)); n=max(1,min(3,int(u+1e-6)+(1 if u<3 else 0))); x,y=A("H"); q=1+.35*max(0,1-abs((u%1)/.16-.5)*2)*(u<3) if u>0 else 1; text(c,str(n),x,y+34*k,92*k*q,"#9CC0FF",1,900,"c",out=12)
        for nm,lab,b in(("B","200 sheets",s.sheets+1.1),("S","31 sheets",s.thirty+.5)):
            g=pop(t,b,.3)*(1-sm(t,s.looks+.1,.2)); x,y=A(nm); g>0 and s.tagp(c,lab,x,y+4,(58 if nm=="B" else 44)*k,"#FFFFFF" if nm=="B" else YEL,g)
    def sounds(s):
        GA,GB=s.one+.12,s.one+2.62; UA,UB=s.looks+.55,s.empty+.55; o=[(.05,"wood",300.,.4,-.3),(.25,"mar",note(3),.35,-.3),(s.widh+.1,"mar",note(6),.35,.3)]+[(s.how+.5+.22*i,"mar",note(4+2*i),.35,(-.3,0,.3)[i]) for i in range(3)]
        o+=[(s.no,"wood",140.,.8,.3),(s.no+.09,"wood",105.,.6,.3)]+[(s.only+.15+.09*i,"bell",note(8+2*i),.34,.2) for i in range(3)]
        o+=[(GA+(GB-GA)*i/12,"mar",note(3+i%4*2),.26,-.2) for i in range(12)]+[(GA+(GB-GA)*i/3,"bell",note(7+2*i),.30,-.2) for i in range(1,4)]+[(s.sheets+1.1,"mar",note(9),.4,-.3),(s.thirty+.5,"mar",note(2),.4,.3)]
        o+=[(UA+.045*i,"soft",180.+6*i,.34,.3) for i in range(int((UB-UA)/.045))]+[(UB+.35+.14*i,"wood",330.-50*i,.34,.3) for i in range(3)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.only+.12,"ding"),(s.looks+.55,"whoosh")]
if __name__=="__main__": S212(D).cli()
