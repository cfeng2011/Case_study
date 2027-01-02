"""How a vending machine spots a fake coin: a magnet that quarters don't stick to"""
import sys,os,random; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
DARK="#0B142B"; GR="#35E08A"; RD="#FF4D5E"
class S274(Real):
    BEATS=dict(wit=("q","With a"),but=("q","But quarters"),sti=("q","stick"),sow=("q","So what"),oa=("q","A, nothing"),ob=("q","B, speed"),oc=("q","or C"),a_=("a","C!"),slo=("a","slows"),w0=("w","The magnet"),cur=("w","tiny currents"),bra=("w","and they"),rea=("w","So a real"),rig=("w","just the right"),jmp=("w","and jumps"),slt=("w","slot"),pla=("w","Plastic"),tfa=("w","Too far"),alu=("w","Aluminum"),tmu=("w","too much"),tsh=("w","Too short"),ste=("w","And steel"),stu=("w","Stuck"),nev=("x","So it"),jus=("x","It just"),jum=("x","jump"))
    HOLD={"q":1.62,"a":.40,"w":.60,"x":2.5}; SUBT="a_"; SUBD=.05; BY=1640; DISP=()
    def opt(s,c,q,w,x,y,g,dim):
        if g<=0 or dim<=0: return
        x,y=s.upr(x,y); f=52; W_=tw(w,f,800)+124; x+=W_/2; k=.7+.3*g; c.save(); c.translate(x,y); c.scale(k,k); a=min(1,g)*dim; rr(c,-W_/2-6,-54,W_+12,108,54,DARK,a); rr(c,-W_/2,-48,W_,96,48,"#FFFFFF",a); rr(c,-W_/2+6,-42,84,84,42,YEL,a); text(c,q,-W_/2+48,21,58,DARK,a,900,"c",out=0); text(c,w,-W_/2+102,18,f,DARK,a,800,"l",out=0); c.restore()
    def arc(s,c,x,y,r,a0,a1,col,w,a=1.):
        """a round arrow"""
        if a<=0: return
        A=np.radians(np.linspace(a0,a1,40)); P_=np.stack([x+r*np.cos(A),y+r*np.sin(A)],1); u=P_[-1]-P_[-3]; u/=np.linalg.norm(u); n=np.array([-u[1],u[0]]); h=w*2.0; e_=P_[-1]
        for cc,ww,aa in((DARK,w+12,.85*a),(col,w,a)):
            p=skia.Path(); p.moveTo(*map(float,P_[0])); [p.lineTo(*map(float,q)) for q in P_[1:]]; p.moveTo(*map(float,e_-u*h+n*h*.8)); p.lineTo(*map(float,e_+u*w*.3)); p.lineTo(*map(float,e_-u*h-n*h*.8)); q=P(cc,aa,ww); q.setStrokeCap(skia.Paint.kRound_Cap); q.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p,q)
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.46); A=s._A; off=lambda a,d=.15:1-sm(t,a,d); T=lambda l,y,z,a,b,d=.15:s.title(c,l,y,z,e(t,a,.2)*off(b-.16,d))
        def B(l,y,z,a,b): g=pop(t,a,.25)*off(b-.16); s.title(c,l,y,z,min(1,g),.8+.2*g)
        T(["Real or *fake?*"],240,140,1.42,s.wit-.02); B(["With a *magnet!*"],240,128,s.wit,s.but); T(["Quarters *don't*","*stick* to magnets!"],190,112,s.but,s.sow); s.title(c,["So what does","the *magnet* do?"],190,118,e(t,s.sow,.2)*off(s.go-.13,.11)); s.timer(c,t,392)
        for i,(q,w,T0) in enumerate((("A","nothing",s.oa),("B","speeds them up",s.ob),("C","slows them down",s.oc))): s.opt(c,q,w,60,1140+122*i,pop(t,T0,.25),off(s.a_-.14,.07))
        B(["*C:* it *slows* them!"],240,112,s.a_,s.w0); T(["It makes *currents*","*swirl* in the coin …"],190,106,s.w0+.05,s.bra); B(["… and they","*brake* it!"],190,122,s.bra+.05,s.rea+.05); T(["A *real* quarter gets","*just the right* speed …"],190,98,s.rea+.10,s.jmp); B(["… and *jumps*","into the *slot!*"],190,122,s.jmp,s.pla)
        T(["*Plastic?*","No brakes at all!"],190,104,s.pla,s.tfa); B(["*Too far!*"],250,170,s.tfa,s.alu); T(["*Aluminum?*","Brakes *too much!*"],190,104,s.alu,s.tsh); B(["*Too short!*"],250,160,s.tsh,s.ste); T(["And *steel?*"],245,150,s.ste,s.stu); B(["*Stuck!*"],250,180,s.stu,s.nev)
        T(["It *never looks*","at your coin …"],190,118,s.nev,s.jus); g=pop(t,s.jus,.25); s.title(c,["… it just lets","it *jump!*"],190,122,min(1,g),.8+.2*g)
        if "f" in A and 1.42<t<s.wit-.5: g=pop(t,1.45,.25)*off(s.wit-.62,.1); x,y=A["r"]; s.tagp(c,"real",x-20,y-60,58,GR,g,DARK); x,y=A["f"]; s.tagp(c,"fake",x+20,y-60,58,RD,pop(t,1.60,.25)*off(s.wit-.62,.1),"#FFFFFF")
        if "c" not in A: return
        x,y=A["c"]; r=abs(A["ce"][0]-x)
        if s.w0<t<s.rea+.6:
            g=sm(t,s.cur-.15,.3)*off(s.rea+.25,.3); w=.10*r
            for i in range(2): s.arc(c,x,y,r*.80,t*210+180*i,t*210+180*i+lerp_(20,128,g),YEL,w,g)
            g=pop(t,s.bra+.25,.25)*off(s.rea+.05)
            if g>0: q=8*math.sin(t*16); s.arrow(c,x-r*1.15+q,y,x-r*1.15-r*.72*g+q,y,RD,min(1,g),22)
        if s.a_+.5<t<s.w0-.05: g=pop(t,s.slo+.1,.25)*off(s.w0-.2); q=8*math.sin(t*16); s.arrow(c,x-r*1.15+q,y,x-r*1.15-r*.72*g+q,y,RD,min(1,g),22)
        if s.rig<t<s.jmp+.1: s.tagp(c,"just right!",x+r+185,y-30,56,GR,pop(t,s.rig+.2,.25)*off(s.jmp-.05,.12),DARK)
        for n,a,b,col,fg in(("plastic",s.pla+.35,s.tfa+.30,"#FF7FC0",DARK),("aluminum",s.alu+.1,s.tsh+.35,"#CFE6FF",DARK),("steel",s.ste+.3,s.stu+.1,"#9AA8C2",DARK)):
            if a<t<b: s.tagp(c,n,max(130,x),y-r-46,50,col,pop(t,a,.2)*off(b-.15,.12),fg)
        for k,ok,a in(("bq",1,s.slt),("bp",0,s.tfa+.14),("ba",0,s.tsh+.16)):
            g=pop(t,a,.25)
            if g>0: u,v=A[k]; s.markp(c,bool(ok),u,v,min(1,g),11,20*g)
    def sounds(s):
        R=random.Random(7); o=[(.30*i+.02,"wood",340.+60*(i%2),.24,.4*(-1)**i) for i in range(6)]+[(s.wit-.50,"soft",note(9),.3,.3),(s.wit-.14,"tick",1500.,.4,.3),(s.wit-.10,"bell",note(18),.16,.3),(s.wit+.17,"clack",300.,.5,0.)]
        o+=[(s.but+.34,"clack",520.,.28,-.2),(s.but+.66,"wood",260.,.3,-.2),(s.sti+.14,"clack",520.,.28,-.2),(s.sti+.44,"wood",240.,.3,-.2)]+[(s.sow+.06+.06*i,"tick",700.-12*i,.10,-.3) for i in range(11)]
        o+=[(s.a_+.02+.07*i,"bell",note(n),.28,0.) for i,n in enumerate((4,7,11))]+[(s.a_+.25+.05*i,"tick",760.,.12,-.3) for i in range(12)]+[(s.slo+.1,"mar",note(4),.3,0.),(s.slo+.28,"mar",note(1),.3,0.)]+[(s.cur+.13*i,"soft",note(12+(i*5)%7),.12,.3*(-1)**i) for i in range(15)]+[(s.bra+.3,"mar",note(2),.3,0.),(s.bra+.5,"mar",note(-1),.32,0.)]
        J=(s.jmp+.22,s.tfa-.36,s.tsh-.34); o+=[(s.rig+.2,"bell",note(11),.2,0.),(J[0],"soft",note(12),.25,0.),(J[0]+.5,"wood",300.,.45,.2),(J[0]+.55,"bell",note(16),.32,.2),(J[0]+.67,"bell",note(19),.32,.2),(J[0]+.79,"bell",note(23),.30,.2)]
        o+=[(J[1]-.85+.045*i,"tick",900.+14*i,.11,-.3) for i in range(19)]+[(J[1],"soft",note(14),.25,0.),(J[1]+.5,"wood",420.,.5,.4),(J[1]+.64,"mar",note(1),.3,.4),(J[1]+.78,"mar",note(-2),.3,.4)]+[(J[2]-1.35+.045*i+.0016*i*i,"tick",820.-10*i,.11,-.3) for i in range(20)]+[(J[2],"soft",note(8),.25,0.),(J[2]+.5,"wood",260.,.5,0.),(J[2]+.64,"mar",note(1),.3,0.),(J[2]+.78,"mar",note(-2),.3,0.)]
        o+=[(s.stu-.55+.045*i,"tick",760.+12*i,.12,-.3) for i in range(11)]+[(s.stu-.03,"clack",240.,.8,-.1),(s.stu+.02,"thud",80.,.6,-.1)]+[(s.nev+.05,"soft",note(4),.25,0.),(s.jum-.20,"soft",note(9),.3,.3),(s.jum+.18,"tick",1500.,.4,.3),(s.jum+.22,"bell",note(16),.25,.3),(s.jum+.84,"thud",150.,.6,0.),(s.jum+1.14,"wood",200.,.35,0.),(s.jum+.9,"bell",note(19),.26,0.),(s.jum+1.02,"bell",note(23),.26,0.)]
        return o
    def __init__(s,d):
        super().__init__(d); s.UI+=[(s.wit-.42,"whoosh"),(s.a_-.05,"whoosh"),(s.rea-.05,"whoosh"),(s.nev-.08,"whoosh")]
lerp_=lambda a,b,u:a+(b-a)*u
if __name__=="__main__": S274(D).cli()
