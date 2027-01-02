"""A worn-out screw: turn harder, or use a rubber band?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"; RD="#FF4D5E"; YL="#FFC93C"; GR="#35E08A"; OR="#FF7A3D"
class S263(Real):
    BEATS=dict(wrn=("q","worn out"),slp=("q","keeps slipping"),wha=("q","What helps"),opa=("q","A, turn"),opb=("q","or B"),a_=("a","B! The"),ins=("w","The walls"),rmp=("w","little ramps"),hrd=("w","So the harder"),clm=("w","climbs out"),rub=("w","The rubber"),hld=("w","holds on"),nob=("x","No rubber"),psh=("x","Then push"),trn=("x","turn slowly"))
    HOLD={"q":1.62,"a":1.75,"w":.75,"x":2.3}; SUBT="a_"; SUBD=.02; DISP=()
    def swirl(s,c,x,y,rx,ry,a0,a1,col,w,a=1.):
        """an arrow that goes around something upright"""
        if a<=0: return
        A=np.radians(np.linspace(a0,a1,40)); P_=np.stack([x+rx*np.cos(A),y+ry*np.sin(A)],1); u=P_[-1]-P_[-3]; u/=np.linalg.norm(u); n=np.array([-u[1],u[0]]); h=w*2.4; e_=P_[-1]
        for cc,ww,aa in((DARK,w+15,.8*a),(col,w,a)):
            p=skia.Path(); p.moveTo(*map(float,P_[0])); [p.lineTo(*map(float,q)) for q in P_[1:]]; p.moveTo(*map(float,e_-u*h+n*h*.8)); p.lineTo(*map(float,e_+u*w*.3)); p.lineTo(*map(float,e_-u*h-n*h*.8)); c.drawPath(p,P(cc,aa,ww))
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.40); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); C2,C3=s.ins-.14,s.nob-.14
        s.title(c,["This screw is","*worn out!*"],190,122,e(t,1.36,.2)*off(s.wha-.14)) if s.slp>2.2 or True else None; s.title(c,["What helps?"],240,140,e(t,s.wha,.2)*off(s.opa-.13))
        g=e(t,s.opa,.2)*off(s.go-.02); s.title(c,["*A:* turn harder"],184,104,g); g=pop(t,s.opb,.25)*off(s.go-.02); s.title(c,["*B:* rubber band"],304,104,min(1,g),.8+.2*g); s.timer(c,t,372)
        if s.opa-.05<t<s.opb: x,y=A("hd"); k=(t*2.4)%1; s.swirl(c,x,y+175,205,64,200-60*k,-20-60*k+40,OR,26,e(t,s.opa,.15)*off(s.opb-.12,.1))
        g=pop(t,s.opb+.25,.25)*off(s.a_-.05)
        if g>0: x,y=A("lp"); s.tagp(c,"B",x+20,y-60,72,YL,g,DARK)
        g=pop(t,s.a_,.25)*off(C2-.05,.1); s.title(c,["*B:* rubber band!"],240,112,min(1,g),.8+.2*g)
        # cut open
        s.title(c,["The walls are","*little ramps!*"],190,118,e(t,s.ins,.2)*off(s.hrd-.14)); s.title(c,["Turning pushes it","*up and out!*"],190,110,e(t,s.hrd,.2)*off(s.rub-.14)); s.title(c,["The rubber","*fills the gaps!*"],190,118,e(t,s.rub,.2)*off(s.hld-.13)); g=pop(t,s.hld,.25)*off(C3-.05,.1); s.title(c,["… and *holds on!*"],240,118,min(1,g),.8+.2*g)
        if C2<=t<C3:
            g=e(t,s.hrd+.02,.2)*off(s.rub-.42)
            if g>0: x,y=A("blh"); q=10*math.sin(t*9); s.arrow(c,x-165+q,y,x-16+q,y,OR,g,28); s.tagp(c,"turn",x-112,y-82,54,OR,g,DARK)
            g=e(t,s.clm-.25,.2)*off(s.rub-.42)
            if g>0: x,y=A("bhr"); q=12*math.sin(t*9); s.arrow(c,x+75,y+120-q,x+75,y-110-q,GR,g,30)
            g=e(t,s.hld,.2)*off(C3-.1,.1)
            if g>0: x,y=A("bls"); k=(t*.8)%1; s.swirl(c,x,y-8,170,40,175-40*k,45-40*k,GR,17,g)
        if t>=C3:
            s.title(c,["No rubber band?"],240,108,e(t,s.nob,.2)*off(s.psh-.13)); s.title(c,["*Push* down hard,"],190,110,e(t,s.psh,.2)); g=pop(t,s.trn,.25); s.title(c,["turn *slowly!*"],190+110*1.12,110,min(1,g),.8+.2*g)
            g=e(t,s.psh+.36,.2)
            if g>0: x,y=A("rt"); q=14*math.sin(t*7); s.arrow(c,x+105,y-190+q,x+105,y+60+q,OR,g,40)
            g=e(t,s.trn,.2)
            if g>0: x,y=A("hd"); k=(t*.5)%1; s.swirl(c,x,y+215,190,58,175-40*k,45-40*k,GR,15,g)
    def sounds(s):
        import importlib; o=[]; L=[(-.34,.46,1.),(.58,.52,1.),(s.slp+.02,.50,1.),(s.slp+.98,.46,1.)]; L=[x for i,x in enumerate(L) if i==0 or x[0]>L[i-1][0]+L[i-1][1]+.36]; x=s.opa+.04
        while x<s.opb-.05: L.append((x,.20,1.35)); x+=.46
        for T,D,k in L+[(s.cd+.55,.52,1.),(s.cd+1.5,.40,1.)]: o+=[(T+D*i/3,"tick",900.+160*i,.26,0) for i in range(3) if T+D*i/3>=0]+[(T+D,"clack",1100.,.55,0),(T+D+.34,"thud",190.,.55,0),(T+D+.35,"clack",620.,.35,0)]
        o+=[(s.opa,"mar",note(6),.34,-.2),(s.opb,"mar",note(9),.34,.3),(s.opb+.38,"wood",260.,.45,.4),(s.a_,"bell",note(9),.34,0),(s.a_+.14,"bell",note(13),.28,.2),(s.a_+.42,"wood",210.,.5,0),(s.a_+.76,"thud",120.,.8,0)]; x=s.a_+1.0
        while x<s.ins-.3: o.append((x,"soft",note(3+int((x-s.a_)*4)%8),.24,0)); x+=.24
        o+=[(s.rmp,"mar",note(8),.34,-.2),(s.rmp+.12,"mar",note(12),.30,.2)]; x=s.hrd+.15
        while x<s.rub-.45: o.append((x,"tick",700+420*(x-s.hrd),.30,.1)); x+=.13
        o+=[(s.clm,"mar",note(11),.34,.2),(s.rub-.02,"thud",130.,.8,0),(s.rub,"wood",200.,.5,0),(s.hld,"bell",note(9),.34,0),(s.hld+.12,"bell",note(12),.30,.1),(s.psh+.38,"thud",95.,1.,0),(s.psh+.40,"wood",170.,.5,0),(s.trn,"mar",note(7),.34,0)]; x=s.trn+.1
        while x<s.total-.5: o.append((x,"tick",620.,.30,0)); x+=.34
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.opb-.10,"whoosh"),(s.ins-.14,"whoosh"),(s.nob-.14,"whoosh"),(s.psh-.1,"whoosh")]
if __name__=="__main__": S263(D).cli()
