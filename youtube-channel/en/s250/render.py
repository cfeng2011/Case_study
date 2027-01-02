"""Why are manhole covers round and not square?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import random
DARK="#0B142B"; GR="#46D58C"; RD="#FF4D5E"
class S250(Real):
    BEATS=dict(nots=("q","and not square"),a_=("a","Because"),fal=("a","can fall"),sta=("w","Stand it up"),trn=("w","turn it a little"),drp=("w","it drops"),cor=("w","from corner"),rou=("w","A round cover"),how=("w","However you"),wid=("w","always too wide"),eas=("w","And it's easy"),rol=("w","You just roll"),one=("x","But one other"),fat=("x","this fat triangle"))
    HOLD={"q":1.62,"a":.95,"w":1.0,"x":2.9}; SUBT="a_"; SUBD=.3; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); T=s.total
        s.title(c,["Why *round* …","and not *square?*"],196,118,e(t,1.36,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.25)*off(s.sta-.55); s.title(c,["A square one","can *fall in!*"],176,112,min(1,g),.8+.2*g)
        s.title(c,["Stand it up …"],236,118,e(t,s.sta,.2)*off(s.trn-.08)); s.title(c,["… *turn* it …"],236,118,e(t,s.trn+.04,.2)*off(s.drp-.10)); s.title(c,["… and down","*it goes!*"],196,118,e(t,s.drp,.2)*off(s.cor-.14)); s.title(c,["Corner to corner:","*more room!*"],196,110,e(t,s.cor,.2)*off(s.rou-.16))
        s.title(c,["Round?","*Can't do that!*"],196,118,e(t,s.rou,.2)*off(s.how-.14)); s.title(c,["Turn it","*any way* you like"],196,112,e(t,s.how,.2)*off(s.wid-.10)); g=pop(t,s.wid,.25)*off(s.eas-.14); s.title(c,["Always","*too wide!*"],196,124,min(1,g),.8+.2*g); s.title(c,["Easy to move:","*just roll it!*"],196,116,e(t,s.eas,.2)*off(s.one-.25))
        s.title(c,["1 other shape","*never* falls in"],196,112,e(t,s.one+.15,.2)*off(s.fat-.10)); g=pop(t,s.fat,.25); s.title(c,["This *fat*","*triangle!*"],196,124,min(1,g),.8+.2*g)
        # the side and the diagonal of the square hole
        al=e(t,s.cor-.10,.2)*off(s.rou-.75,.12)
        if al>0:
            (x0,y0),(x1,y1)=A("e0"),A("e1"); s.arrow(c,(x0+x1)/2,y0+34,x0,y0+34,"#FFFFFF",al,11); s.arrow(c,(x0+x1)/2,y0+34,x1,y1+34,"#FFFFFF",al,11); s.tagp(c,"24 in",(x0+x1)/2,y0+104,60,"#FFFFFF",al,DARK)
            (x0,y0),(x1,y1)=A("d0"),A("d1"); xm,ym=(x0+x1)/2,(y0+y1)/2; s.arrow(c,xm,ym,x0,y0,GR,al,16); s.arrow(c,xm,ym,x1,y1,GR,al,16); s.tagp(c,"34 in",x1+20,y1-66,70,GR,al,DARK)
        al=e(t,s.wid-.05,.2)*off(s.eas-.22,.12)
        if al>0: (x0,y0),(x1,y1)=A("r0"),A("r1"); xm,ym=(x0+x1)/2,(y0+y1)/2; s.arrow(c,xm,ym,x0,y0,RD,al,16); s.arrow(c,xm,ym,x1,y1,RD,al,16); s.tagp(c,"too wide",xm,ym-86,66,RD,al,"#FFFFFF")
        g=pop(t,s.fat+.62,.25)*off(T-2.5,.2)
        if g>0: (x0,y0),(x1,y1)=A("t0"),A("t1"); xm,ym=(x0+x1)/2,(y0+y1)/2; al=min(1,g); s.arrow(c,xm,ym,x0,y0,RD,al,16); s.arrow(c,xm,ym,x1,y1,RD,al,16); s.tagp(c,"same width every way",540,ym+150,56,YEL,al,DARK)
    def sounds(s):
        rg=random.Random(7); ir=lambda T,v=.9,p=0.: [(T,"clack",410.,v,p),(T,"thud",92.,.8*v,p),(T+.01,"bell",520.,.10*v,p),(T+.01,"bell",835.,.06*v,p)]; spl=lambda T: [(T,"thud",70.,.9,-.3)]+[(T+.02+.03*i,"tick",rg.uniform(700,2200),.30*math.exp(-i*.12),-.3) for i in range(18)]
        o=ir(.17,.5,-.3)+ir(.05,.5,.3)+[(1.3+.50*i,"soft",note(3),.25,-.4) for i in range(3)]+[(s.cd,"bell",note(3),.2,0),(s.a_-.12,"soft",note(6),.4,-.3),(s.a_-.06,"clack",360.,.6,-.3),(s.a_+.72,"bell",note(8),.28,-.3)]+spl(s.a_+1.22)
        o+=[(s.sta+.02,"clack",360.,.6,-.2),(s.trn+.15,"mar",note(4),.3,-.2),(s.trn+.45,"mar",note(6),.3,-.2),(s.drp+.2,"mar",note(7),.3,-.2),(s.drp+.7,"mar",note(5),.3,-.2),(s.drp+1.2,"mar",note(3),.3,-.2),(s.cor,"bell",note(8),.30,-.2),(s.cor+.14,"bell",note(10),.24,-.2)]+spl(s.rou-.64)
        o+=[(s.rou-.5,"soft",note(6),.4,.3),(s.rou+.06,"clack",360.,.6,.2)]+ir(s.rou+.98,1.,.2)+ir(s.rou+1.18,.4,.2)+[(s.how+.1*i,"tick",500.+40*rg.random(),.28,.2) for i in range(13)]+[(s.wid,"soft",note(3),.5,.2),(s.wid+.16,"soft",note(1),.5,.2)]+ir(s.eas+.55,.7,.2)+[(x,"wood",120.+30*rg.random(),.20,.2-.5*(x-s.rol)) for x in np.arange(s.rol+.05,s.rol+1.35,.075)]
        return o+[(s.one+.1,"bell",note(5),.28,0),(s.one+1.17,"clack",360.,.6,0)]+ir(s.fat+.54,1.,0)+ir(s.fat+.74,.4,0)+[(s.fat,"bell",note(9),.3,0),(s.fat+.64,"bell",note(13),.36,0),(s.fat+.77,"bell",note(15),.26,.2)]
    def __init__(s,d): super().__init__(d); s.UI+=[(.02,"whoosh"),(s.a_-.05,"whoosh"),(s.sta-.55,"whoosh"),(s.drp,"whoosh"),(s.rou+.70,"whoosh"),(s.rol,"whoosh"),(s.one-.15,"whoosh")]
if __name__=="__main__": S250(D).cli()
