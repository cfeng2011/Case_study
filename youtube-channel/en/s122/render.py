"""How many balloons to fly?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
NB=6000; STEPS=(0,10,100,1000,4000,6000); KEYS=("b10","b100","b1k","b4k","b6k"); GREEN="#6DFFB0"
class S122(Real):
    THINK=.05; SUBT="b6k"; SUBD=1.7; HOLD={"q":.15,"a":.70,"b":.70,"c":.85,"d":1.0,"e":1.7,"w":.25,"x":1.1}
    BEATS=dict(b10=("a","Ten"),b100=("b","A hundred"),b1k=("c","A thousand"),b4k=("d","Four"),b6k=("e","Six"),one_=("w","One party"),sixty=("w","So for"),down=("x","But how"))
    def count(s,t):
        """same formula as in scene.py"""
        n=0.
        for a,b,k in zip(STEPS,STEPS[1:],KEYS): u=sm(t,s.b[k]-.05,.35+.18*math.log10(b)); n=n if u==0 else (a**(1/3)+(b**(1/3)-a**(1/3))*u)**3
        return int(round(n))
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.40); A=s.an; cut=s.b10-.28
        if t<cut: s.title(c,["How many balloons","*to make you fly?*"],185,124); return
        x,y=A("disp"); u=(A("dw")[0]-x)/1.07; n=s.count(t); text(c,f"{max(0,60-n*.01):.1f} kg",x,y+.175*u,.50*u,GREEN if n<NB else YEL,1,800,"c")
        for k,b,n_ in zip(KEYS,STEPS[1:],[s.b[k] for k in KEYS[1:]]+[s.one_]): g=pop(t,s.b[k],.25)*(1-sm(t,n_-.15,.12)); s.title(c,[f"*{b:,}* balloons"+("!" if k=="b6k" else "?")],225,132,min(1,g),max(.01,g))
        g=pop(t,s.one_,.3)*(1-sm(t,s.sixty-.1,.15)); s.title(c,["One balloon lifts","*10 grams*"],185,124,min(1,g),max(.01,g))
        g=pop(t,s.sixty,.3)*(1-sm(t,s.down-.15,.15)); s.title(c,["60 kg (132 lb)","= *6,000 balloons*"],185,118,min(1,g),max(.01,g))
        g=pop(t,s.down,.3); s.title(c,["But how do you","*get down?*"],185,132,min(1,g),max(.01,g))
    def sounds(s):
        o=[]; rg=np.random.default_rng(3)
        for j,(k,b) in enumerate(zip(KEYS,STEPS[1:])):
            d=.35+.18*math.log10(b); m=(8,14,20,24,22)[j]; o+=[(s.b[k]+d*i/m,"soft",note(int(2+j+10*i/m+rg.integers(0,2))),.20+.10*rg.random(),float(rg.uniform(-.5,.5))) for i in range(m)]
            if j<4: o+=[(s.b[k]+d+.08,"wood",240.,.4,0.),(s.b[k]+d+.24,"wood",190.,.4,0.)]
        t=s.b6k+1.0; return o+[(t+.10*i,"bell",note(n),.30,-.3+.12*i) for i,n in enumerate((5,7,9,11,13,16))]+[(s.one_+.02,"mar",note(7),.3,0.),(s.sixty+.02,"mar",note(9),.3,0.),(s.down+1.15,"mar",note(3),.4,0.),(s.down+1.35,"mar",note(1),.4,0.)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.b10-.33,"whoosh"),(s.b6k+.95,"whoosh")]
if __name__=="__main__": S122(D).cli()
