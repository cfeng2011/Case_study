"""Can you draw a wire with a pencil?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"; CY="#8DEBFA"
class S246(Real):
    BEATS=dict(drw=("q","Can you just"),a_=("a","Yes"),lead_=("w","The lead"),isnt=("w","isn't lead"),grap=("w","It's graphite"),cond=("w","graphite conducts"),thic=("w","So a thick"),wire=("w","works like a wire"),long_=("x","Make the line"),dimm=("x","and the light"),eras=("x","And if you"),dead=("x","Lights out"))
    HOLD={"q":1.62,"a":1.1,"w":.9,"x":2.1}; SUBT="a_"; SUBD=.1; DISP=()
    def lit(s,t):
        b=s.b; on=b["a_"]+.10; off=b["dead"]-.14; d=max(.5,b["dimm"]-b["long_"]+.35); return 0. if t<on or t>off else (1+.5*math.exp(-9*(t-on)))*(1-.74*sm(t,b["long_"]-.05,d))
    def draw(s,c,t):
        L=s.lit(t); x,y=s.an("lamp")
        if L>0:
            r=430*(.6+.4*min(1.2,L)); c.save(); p=skia.Paint(BlendMode=skia.BlendMode.kPlus); p.setShader(skia.GradientShader.MakeRadial((x,y),r,[C4("#FFC94A",.34*min(1.25,L)),C4("#FFB02E",.16*min(1.25,L)),C4("#FFB83A",0)],[0,.35,1.])); c.drawCircle(x,y,r,p); c.restore()
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["Draw a *wire*","with a *pencil?*"],196,118,e(t,1.36,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_+.05,.25)*off(s.lead_-.2); s.title(c,["*Yes! Light on!*"],236,120,min(1,g),.8+.2*g)
        s.title(c,["Pencil *lead* …"],236,118,e(t,s.lead_,.2)*off(s.isnt-.05)); s.title(c,["… isn't lead!"],236,118,e(t,s.isnt,.2)*off(s.grap-.06)); g=pop(t,s.grap,.25)*off(s.cond-.06); s.title(c,["It's *graphite!*"],236,118,min(1,g),.8+.2*g); s.title(c,["Graphite","*conducts!*"],196,120,e(t,s.cond,.2)*off(s.thic-.06)); s.title(c,["A thick line","= *a wire!*"],196,120,e(t,s.thic,.2)*off(s.long_-.1))
        s.title(c,["Longer line:","*dimmer light*"],196,116,e(t,s.long_,.2)*off(s.eras-.06)); s.title(c,["Erase a piece …"],236,112,e(t,s.eras,.2)*off(s.dead-.06)); g=pop(t,s.dead,.25); s.title(c,["*Lights out!*"],236,128,min(1,g),.8+.2*g)
        g=pop(t,s.cd-.5,.3)*off(s.a_-.05)
        if g>0: x,y=A("gapp"); s.tagp(c,"?",x+10,y-10,92*(1+.06*math.sin(t*6)),YEL,min(1,g),DARK)
        g=pop(t,s.lead_+.2,.3)*off(s.cond-.05)
        if g>0:
            x,y=A("tip"); w="lead" if t<s.grap else "graphite"; s.arrow(c,x+30,y+175,x+6,y+28,"#FFFFFF",min(1,g),15); s.tagp(c,w,x+40,y+225,64,"#FFFFFF",min(1,g),DARK)
            k=pop(t,s.isnt-.02,.2)*off(s.grap-.06); k>0 and s.markp(c,False,x+40,y+225,min(1,k),20,70)
        g=e(t,s.a_+.5,.3)*off(s.total-2.6,.2); text(c,"Only with a small battery, never with a wall socket!",540,1418,35,"#FFFFFF",.92*g,700,"c",out=6)
    def sounds(s):
        rg=random.Random(5); scr=lambda a,b,v=.17:[(x,"tick",rg.uniform(1200,2100),v*(.6+.4*rg.random()),.3*math.sin(x*2)) for x in np.arange(a,b,.07)]; on=s.a_+.10; off=s.dead-.14
        o=scr(.15,s.cd-.25)+[(s.drw,"bell",note(5),.2,0)]+scr(s.a_-.28,s.a_+.06,.2)+[(on,"clack",1200.,.7,.4),(on+.02,"bell",note(9),.4,.3),(on+.12,"bell",note(12),.36,.3),(on+.24,"bell",note(14),.34,.3),(on+.46,"wood",150.,.35,0),(on+.86,"wood",150.,.35,0)]
        o+=[(s.lead_,"soft",note(4),.3,0),(s.isnt,"wood",180.,.6,0),(s.grap,"bell",note(8),.3,0)]+[(s.cond+.11*i,"mar",note([4,6,8,11][i%4]),.15,-.4+.08*(i%10)) for i in range(int((s.long_-s.cond-.3)/.11))]+[(s.thic,"bell",note(7),.24,0)]+[(s.long_+.12*i,"soft",note(10-i),.28,0) for i in range(9)]
        return o+scr(s.eras+.0,off+.1,.24)+[(off,"clack",500.,1.,.3),(off+.02,"thud",80.,.9,0),(s.dead+.25,"soft",note(-2),.5,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.lead_-.35,"whoosh"),(s.thic-.3,"whoosh"),(s.eras-.5,"whoosh")]
import random
if __name__=="__main__": S246(D).cli()
