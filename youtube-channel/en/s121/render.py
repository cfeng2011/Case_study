"""0, 50, 90, 100, 110 percent bouncy"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
import bounce as K
T0=.55
def km(n):
    h=K.height(n)
    if h<1000: return f"{h:.0f} m"
    h/=1000; k=10**max(0,len(str(int(h)))-3); return f"{h:.1f} km" if h<10 else f"{int(h/k)*k:,} km"
class S121(Real):
    SUB="More like this?"
    THINK=.05; SUBT="moon"; SUBD=.9; BY=420; FOLLOW=""; HOLD={"q":.15,"b":.2,"c":.9,"d":2.3}
    BEATS=dict(z0=("b","Zero"),z50=("b","Fifty"),z90=("b","Ninety"),z100=("b","One"),but=("c","But"),ten=("c","Ten"),after=("d","After"),moon=("d","the Moon"))
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.45); A=s.an; t1=K.landings(1.1,T0)[K.FF][0]; tb=s.moon+.02; out=1-sm(t,t1+.05,.2)
        s.title(c,["What if a ball","bounces *110%?*"],185,130,1-sm(t,s.z0-.2,.2))
        for i,(k,w,b) in enumerate((("0%","splat",s.z0),("50%","tired",s.z50),("90%","almost",s.z90),("100%","forever",s.z100),("110%","???",s.but))):
            x,y=A(f"p{i}"); g=out; s.tagp(c,k,x,y+54,46,YEL if b<=t<(s.z50,s.z90,s.z100,s.but,1e9)[i] else "#FFFFFF",g); g=pop(t,b+(.25 if i<4 else 0),.25)*out; g>0 and (c.save(),c.translate(x,y+128),c.scale(g,g),text(c,w,0,0,44,YEL,1,900,"c",out=9),c.restore())
        g=pop(t,t1+.15,.3)*(1-sm(t,tb-.05,.1))
        if g>0:
            n=int(min(200,max(9,A("cnt")[2] if len(A("cnt"))>2 else s.n_(t)))); c.save(); c.translate(540,215); c.scale(g,g); rr(c,-400,-130,800,260,54,"#0B1226",.84); text(c,"bounce",-352,-22,66,"#A9BEE8",1,800,"l"); text(c,f"{n}",352,-14,104,YEL,1,900,"r"); text(c,"height",-352,92,66,"#A9BEE8",1,800,"l"); text(c,km(n),352,96,84 if n<165 else 70,"#FFFFFF",1,900,"r"); c.restore()
        g=pop(t,tb,.25); s.title(c,["Bounce 200:","*the Moon!*"],185,140,min(1,g),max(.01,g))
    def n_(s,t):
        """number of the bounce during the climb, same formula as in scene.py"""
        t1,tb=K.landings(1.1,T0)[K.FF][0],s.moon+.02; u=max(0,min(1,(t-t1)/(tb-t1))); return 10+(61*(u*1.15-.15*u**4)-8)/.28+.01
    def sounds(s):
        t1,tb=K.landings(1.1,T0)[K.FF][0],s.moon+.02; o=[(T0+K.FALL,"thud",110.,.6,-.5),(T0+K.FALL+.03,"soft",note(1),.6,-.5),(T0+K.FALL+.22,"soft",note(3),.3,-.5)]
        for i,e in enumerate(K.EE):
            if i: o+=[(a,"mar",note((0,2,5,7,11)[i]),max(.06,.42*math.sqrt(h/K.H0/e)),-.6+.3*i) for a,h in K.landings(e,T0) if a<(t1+.01 if i==4 else t1+.3) and h>.03]
        for n in range(20,200,10):
            a,b=t1,tb
            for _ in range(30): m=(a+b)/2; a,b=(m,b) if s.n_(m)<n else (a,m)
            o.append((a,"tick",500.*1.055**(n/10),.35,.2*(-1)**(n//10)))
        return o+[(t1,"soft",note(12),.4,0.),(tb,"wood",260.,.8,0.),(tb+.015,"thud",120.,.6,0.)]+[(tb+.12+.09*k,"bell",note(n),.30,.1*k-.2) for k,n in enumerate((7,9,11,14,16))]
    def __init__(s,d): super().__init__(d); s.UI+=[(K.landings(1.1,T0)[K.FF][0]+.05,"whoosh")]
if __name__=="__main__": S121(D).cli()
