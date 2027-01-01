"""A pizza cut off centre: taking turns is fair (pizza theorem)."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
R=1.86; P0=(.27,.90); A0=math.radians(11)
def rho(f): b=P0[0]*np.cos(f)+P0[1]*np.sin(f); return -b+np.sqrt(b*b+R*R-P0[0]**2-P0[1]**2)
def share(i): f=np.linspace(A0+i*math.pi/4,A0+(i+1)*math.pi/4,4001); y=rho(f)**2/2; return float(((y[1:]+y[:-1])/2*np.diff(f)).sum())/(math.pi*R*R)
class S90(Real):
    SUBT="yes"
    CUT=(("works","end"),)
    BEATS=dict(cut=("q","Somebody cut"),eight=("q","Eight slices"),two=("q","Can two people"),yes=("a","Yes"),turns=("a","Just take"),you=("a","One for you"),around=("a","all the way"),same=("w","And you both"),cheese=("w","The same amount"),crust=("w","and even"),works=("x","It works"),equal=("x","as long as"))
    HOLD={"a":1.75,"w":1.6,"x":1.5}; DISP=[("Eight slices","8 slices"),("Can two people","Can 2 people")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; W=[s.you-.10+.33*i+.62 for i in range(8)]
        a=e(t,-1,.25)*(1-sm(t,s.yes-.1,.2)); s.title(c,["Cut way off center.","*Still fair for 2?*"],190,106,a); s.timer(c,t,372)
        a=e(t,s.turns,.25)*(1-sm(t,W[7]-.05,.2)); s.title(c,["Just *take turns!*"],205,118,a)
        g=pop(t,W[7]+.45,.35)*(1-sm(t,s.crust-.1,.2)); s.title(c,["*Exactly the same!*"],205,116,min(1,g),max(.01,g))
        g=pop(t,s.crust+.35,.35)*(1-sm(t,s.works-.1,.2)); s.title(c,["*Same crust, too!*"],205,116,min(1,g),max(.01,g))
        for j in(0,1):
            v=sum(share(i) for i in range(j,8,2) if t>W[i]); x,y=A(f"p{j}"); done=t>W[7]+.45; s.tagp(c,f"{100*v:.0f}%" if done or v==0 else f"{100*v:.1f}%",x,y,70 if done else 56,(YEL if done else "#FFFFFF"),pop(t,W[j]-.1,.3)*(1+.18*(pop(t,W[7]+.45,.3)-1 if done else 0)))
        a=e(t,s.works,.25); s.title(c,["Any crossing point,","*equal angles*"],180,104,a)
    def sounds(s):
        o=[]
        for j in range(4): o+=[(.12+.42*j+.36*k/5,"clack",1050.+80*(k%3),.34,-.2+.1*k) for k in range(6)]+[(.12+.42*j+.36,"wood",165.+10*j,.45,0.)]
        o+=[(s.eight+.41+.085*i,"wood",200.+22*i,.32,-.3+.08*i) for i in range(8)]
        for i in range(8): q=s.you-.10+.33*i; o+=[(q+.62,"thud",105.+9*(i%2),.5,(-.5,.5)[i%2]),(q+.64,"mar",note(4+i),.34,(-.5,.5)[i%2])]
        return o+[(s.crust+.0+.05*i,"mar",note(7+i),.24,-.4+.1*i) for i in range(8)]+[(s.works+.1,"mar",note(6),.4,0.),(s.equal+.1,"mar",note(9),.4,0.)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.turns-.45,"whoosh"),(s.you-.10+.33*7+1.07,"ding"),(s.crust+.35,"ding")]
if __name__=="__main__": S90(D).cli()
