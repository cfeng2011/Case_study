"""Half as high is one eighth of the drink."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S82(Real):
    SUBT="c8"
    ENV={"DNP":"ACCURATE"}
    CUT=(("w1","so"),)
    BEATS=dict(this=("q","This glass"),half=("q","to half"),many=("q","How many"),two=("a","Two?"),mc=("a","Not even"),c1=("a","One."),c2=("a","Two."),c3=("a","Three."),c4=("a","Four."),c5=("a","Five."),c6=("a","Six."),c7=("a","Seven."),c8=("a","Eight!"),w1=("w","Halfway up"),bhigh=("w","half as high"),bwide=("w","half as wide"),bdeep=("w","and half as deep"),mult=("w","And half of"),eighth=("w","is one eighth"),so=("x","So even"),eighty=("x","at eighty"),missing=("x","half of your"))
    HOLD={"a":1.0,"w":.45,"x":1.9}; DISP=[("Two? Let's","2? Let's"),("One. Two.","1. 2."),("Three.","3."),("Four.","4."),("Five.","5."),("Six.","6."),("Seven.","7."),("Eight!","8!"),("one eighth","1/8"),("eighty percent","80%")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; Cc=[getattr(s,f"c{i}") for i in range(1,9)]
        x,y=A("Ah"); a=pop(t,s.half+.15,.3)*(1-sm(t,s.two-.1,.2)); s.tagp(c,"½ height",x+40,y+150,60,"#FFFFFF",a)
        x,y=A("B"); a=pop(t,s.many+.9,.3)*(1-sm(t,s.two-.1,.2)); s.tagp(c,"?",x,y-40,96,YEL,a)
        a=e(t,-1,.25)*(1-sm(t,s.two-.1,.2)); s.title(c,["How many","fill *1 glass?*"],190,112,a); s.timer(c,t,372)
        n=sum(t>=q for q in Cc)
        if n and t<s.w1: q=Cc[n-1]; z=1+.35*math.exp(-9*(t-q)); a=1-sm(t,s.w1-.2,.2); s.title(c,[f"*{n}*" if n<8 else "*8 glasses!*"],255 if n<8 else 230,190 if n<8 else 150,a,z)
        x,y=A("lv"); lab=["","50%","63%","72%","79%","85%","91%","96%","full!"][min(8,sum(t>=q+.34 for q in Cc))]; lab and s.tagp(c,lab,min(x+95,985),y,50,"#FFFFFF",(1-sm(t,s.w1-.2,.2)))
        # why: half high, half wide, half deep
        x0,y0=A("t0"); x1,y1=A("t1"); xh,yh=A("wl"); xr,yr=A("wr"); xb,yb=A("h0")
        a=e(t,s.bhigh,.2)*(1-sm(t,s.eighty-.4,.2))
        if a>0: X=xh-46; s.arrow(c,X,(yb+yh)/2,X,yh,YEL,a,11); s.arrow(c,X,(yb+yh)/2,X,yb,YEL,a,11); s.tagp(c,"½",X-62,(yb+yh)/2,58,YEL,a)
        a=e(t,s.bwide,.2)*(1-sm(t,s.eighty-.4,.2))
        if a>0: Y=yh-34; s.arrow(c,540,Y,xh,Y,YEL,a,11); s.arrow(c,540,Y,xr,Y,YEL,a,11); s.tagp(c,"½",xr+70,Y,58,YEL,a)
        a=e(t,s.bdeep,.2)*(1-sm(t,s.eighty-.4,.2)); a>0 and s.tagp(c,"½ deep",xr+130,(yb+yh)/2+20,50,YEL,a)
        a=e(t,s.w1+.1,.2)*(1-sm(t,s.eighty-.35,.2)); k=(t>=s.bhigh)+(t>=s.bwide)+(t>=s.bdeep); L=" × ".join(["½"]*k) if k else ""; g=e(t,s.eighth,.2); L and s.title(c,[L+(" = *1/8*" if g>0 else "")],215,140,a)
        a=e(t,s.eighty,.25); s.title(c,["Filled to *80%*"]+(["= *half* the drink!"] if t>s.missing else []),190,112,a)
    def sounds(s):
        o=[]
        for i in range(1,9):
            q=getattr(s,f"c{i}"); o+=[(q,"mar",note(3+i),.5,.2)]+[(q-.02+.045*j,"soft",note(2+i+j%4),.22,.25) for j in range(8)]
        return o+[(s.c8+.40,"bell",note(14),.45,.2),(s.bhigh,"mar",note(7),.4,-.2),(s.bwide,"mar",note(9),.4,.2),(s.bdeep,"mar",note(11),.4,.3),(s.eighth,"bell",note(12),.35,0.)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.two-.1,"whoosh"),(s.c8+.36,"ding"),(s.w1-.2,"whoosh"),(s.missing+.05,"boom")]
if __name__=="__main__": S82(D).cli()
