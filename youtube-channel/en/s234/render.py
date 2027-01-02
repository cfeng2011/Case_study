"""Gas and brake pressed at the same time: which one wins?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"
class S234(Real):
    BEATS=dict(brk=("q","Now press the brake"),whic=("q","Which one"),a_=("a","The brake"),stop=("a","The car stops"),thnk=("w","Think about"),engi=("w","Your engine"),brks=("w","Your brakes"),ridd=("w","to get rid"),test=("w","In a real test"),flor=("w","with the gas pedal"),sixt=("w","needed just"),ftmo=("w","sixteen feet"),lent=("w","That's one car"),soif=("x","So if"),hard=("x","brake hard"),neut=("x","and shift"))
    HOLD={"q":1.62,"a":.85,"w":.9,"x":1.9}; SUBT="a_"; SUBD=.35; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.55); s.shade(c,1920,1330,.50); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); main=not(s.test-.20<=t<s.soif-.22)
        s.title(c,["Gas: *all the way!*"],236,112,e(t,1.36,.2)*off(s.brk-.05)); s.title(c,["Brake, too:","*just as hard!*"],196,112,e(t,s.brk,.2)*off(s.whic-.08)); s.title(c,["Which one *wins?*"],236,116,e(t,s.whic,.25)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.3)*off(s.thnk-.1); s.title(c,["The *brake!*"],236,136,min(1,g),.8+.2*g)
        s.title(c,["0 to 60:","*8 seconds*"],196,116,e(t,s.engi,.25)*off(s.brks-.08)); s.title(c,["60 to 0:","*just 3!*"],196,120,e(t,s.brks,.25)*off(s.test-.22)); s.title(c,["Test: gas pedal","*on the floor*"],196,108,e(t,s.test,.25)*off(s.sixt-.08)); s.title(c,["Just *16 feet*","more!"],196,120,e(t,s.sixt,.25)*off(s.lent-.06)); g=pop(t,s.lent,.3)*off(s.soif-.2); s.title(c,["= *1 car* length!"],236,112,min(1,g),.8+.2*g)
        s.title(c,["Gas pedal *stuck?*"],236,108,e(t,s.soif,.25)*off(s.hard-.06)); s.title(c,["*Brake hard!*"],236,128,e(t,s.hard,.2)*off(s.neut-.06)); g=pop(t,s.neut,.3); s.title(c,["… and shift","to *neutral!*"],196,116,min(1,g),.8+.2*g)
        if main:
            sp=s.spd(t); x0,y0=A("car"); rg=np.random.default_rng(7)
            if sp>.35:
                for i in range(13): L=rg.uniform(120,330)*sp; ph=(rg.random()+t*rg.uniform(2.6,3.6))%1; yy=y0-230+460*rg.random(); xx=x0+40-ph*(x0+420); c.drawLine(xx,yy,xx-L,yy,P("#FFFFFF",.55*(sp-.35)/.65*math.sin(math.pi*ph),rg.uniform(4,8)))
            for k,tx,col in(("brk","BRAKE","#FF8A93"),("gas","GAS","#8BEFB0")): x,y=A(k); s.tagp(c,tx,x,y+26,58,col,1.,DARK)
            g=pop(t,s.soif+.9,.3)
            if g>0: x,y=A("pg"); s.tagp(c,"STUCK!",x+20,y-34,66,"#FF4D5E",min(1,g),"#FFFFFF")
        g=e(t,s.engi-.05,.25)*off(s.test-.25,.1)
        if g>0:
            T0,T1=s.engi+.05,s.brks+.02; U0,U1=s.brks+.15,s.ridd+.55; v=60*min(1,max(0,(t-T0)/(T1-T0))) if t<U0 else 60*max(0,1-(t-U0)/(U1-U0)); w=8.*min(1,max(0,(t-T0)/(T1-T0))) if t<s.brks-.02 else 3.*min(1,max(0,(t-U0)/(U1-U0))); s.dial(c,*s.upr(322,560),132,v/80,"%d"%round(v),"mph",g,YEL); s.dial(c,*s.upr(758,560),132,(w%10)/10,"%.1f"%w,"seconds",g,"#7FC4FF",True)
        if not main:
            a=e(t,s.test+.15,.25)*off(s.soif-.25); text(c,"Test from 70 mph: Car and Driver",*s.upr(540,1420),38,"#FFFFFF",.85*a,600,"c")
            for k,T,tx,dx,col in(("lb",s.flor+.95,"normal",-176,"#7FC4FF"),("lr",s.flor+1.40,"gas down",176,"#FF8A93")):
                g=pop(t,T,.3)
                if g>0: x,y=A(k); s.tagp(c,tx,x+(dx*.2),y-52,50,col,min(1,g),DARK)
            g=pop(t,s.ftmo-.05,.3)
            if g>0:
                x,y0=A("m0"); _,y1=A("m1"); p=P(YEL,min(1,g),9); c.drawLine(x,y0,x,y1,p); [c.drawLine(x-24,y,x+24,y,p) for y in(y0,y1)]; s.tagp(c,"16 ft",x,(y0+y1)/2,64,YEL,min(1,g),DARK)
        g=pop(t,s.neut-.05,.3)
        if g>0:
            for i,l in enumerate("PRND"):
                n=(l=="D" and t<s.neut+.35) or (l=="N" and t>=s.neut+.35); x,y=s.upr(540,480); x+=(i-1.5)*128; rr(c,x-56,y,112,112,26,YEL if n else "#22304F",min(1,g)); text(c,l,x,y+82,74,DARK if n else "#8FA0C4",min(1,g),800,"c")
    def spd(s,t):
        if t<s.brk+.3: return sm(t,.05,.9)
        if t<s.a_: return 1-.95*sm(t,s.brk+.3,.25)
        if t<s.engi: return max(0.,1-(t-s.a_)/.7)*.9 if t>s.a_ else 0
        if t<s.brks+.15: return min(1.,(t-s.engi)/(s.brks-s.engi))
        if t<s.test: return max(0.,1-(t-s.brks-.15)/(s.ridd+.4-s.brks))
        if t<s.hard+.2: return .85
        return max(0.,.85-(t-s.hard-.2)/1.)
    def dial(s,c,x,y,r,u,num,unit,a,col,clock=False):
        c.drawCircle(x,y,r,P("#0B142B",.80*a)); c.drawCircle(x,y,r-5,P("#FFFFFF",.9*a,7)); lo,hi=(-90,270) if clock else (-220,40); u=max(0.,min(1.,u))
        for i in range(0 if clock else 0,10 if clock else 9): b=math.radians(lo+(hi-lo)*i/(10 if clock else 8)); c.drawLine(x+(r-30)*math.cos(b),y+(r-30)*math.sin(b),x+(r-15)*math.cos(b),y+(r-15)*math.sin(b),P("#FFFFFF",.8*a,5))
        b=math.radians(lo+(hi-lo)*u); c.drawLine(x,y-8,x+(r-38)*math.cos(b),y-8+(r-38)*math.sin(b),P(col,a,10)); c.drawCircle(x,y-8,11,P(col,a)); rr(c,x-82,y+34,164,62,18,"#0B142B",.85*a); text(c,num,x,y+82,56,col,a,800,"c"); text(c,unit,x,y+r+42,38,"#FFFFFF",a,700,"c")
    def sounds(s):
        en=lambda a,b,f0=70,f1=150,v=.22:[(x,"wood",f0+(f1-f0)*(x-a)/(b-a),v,0) for x in np.arange(a,b,.055)]; sk=lambda a:[(a+.045*i,"tick",1900-45*i,.34,0) for i in range(18)]
        o=[(.06,"thud",110.,.8,.3)]+en(.1,s.brk+.25)+[(s.brk+.24,"thud",95.,.95,-.3),(s.brk+.26,"clack",500.,.6,-.3),(s.whic,"bell",note(6),.24,0)]+sk(s.a_)+[(s.a_+.95,"thud",90.,.8,0),(s.a_+.1,"mar",note(7),.36,0),(s.a_+.23,"mar",note(9),.36,0),(s.a_+.36,"bell",note(12),.36,0)]
        o+=[(s.engi-.05,"thud",110.,.7,.3)]+en(s.engi,s.brks,60,170)+[(s.brks+.10,"thud",95.,.9,-.3)]+sk(s.brks+.15)+[(s.ridd+.55,"bell",note(11),.32,0)]+en(s.test,s.flor+.3,120,90,.18)+sk(s.flor)+[(s.flor+.75,"thud",95.,.7,-.3),(s.flor+1.25,"thud",95.,.7,.3),(s.ftmo,"mar",note(9),.34,0),(s.lent+.20,"wood",190.,.8,-.3),(s.lent+.24,"bell",note(12),.32,-.2)]
        return o+en(s.soif-.1,s.hard+.15,90,150)+[(s.soif+.9,"clack",700.,.6,.3),(s.hard+.14,"thud",95.,.95,-.3)]+sk(s.hard+.2)+[(s.neut+.35,"clack",620.,.7,0),(s.neut+.40,"bell",note(12),.34,0),(s.hard+1.2,"thud",90.,.7,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.engi-.15,"whoosh"),(s.test-.25,"whoosh"),(s.soif-.25,"whoosh")]
if __name__=="__main__": S234(D).cli()
