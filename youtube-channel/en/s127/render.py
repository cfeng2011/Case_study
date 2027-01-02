"""Jump into a hole through the Earth"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
import tunnel
T_,Z_,V_=tunnel.fall(True)
class S127(Real):
    FY=40; CAPY=1575; PANEL=(540,215,1.); SUBT="its_c"; SUBD=.9; HOLD={"a":.45,"b":.75,"c":.95,"d":1.5}
    BEATS=dict(opta=("q","A,"),optb=("q","B,"),optc=("q","or C"),fall=("a","You fall"),center=("a","Twenty-two"),later=("b","Thirty-eight"),hi=("b","hi!"),back_=("b","And then"),its_c=("c","It's C"),ever=("c","forever"),air=("d","But with"),its_a=("d","Then it's"))
    def fallen(s,t):
        """minutes since the jump and speed in mph (same timing as in scene.py)"""
        t0=s.fall+.05; t1=s.hi-.02; t2=t1+2.7; p=0. if t<t0 else (t-t0)/(t1-t0) if t<t1 else 1+(t-t1)/(t2-t1) if t<t2 else 2+(t-t2)/1.55; k=p%2; u=k if k<=1 else 2-k; f=u*(len(T_)-1); j=min(int(f),len(T_)-2); q=f-j; m=T_[j]*(1-q)+T_[j+1]*q; return (int(p//2)*2*T_[-1]+(m if k<=1 else 2*T_[-1]-m))/60,(V_[j]*(1-q)+V_[j+1]*q)/.44704
    def draw(s,c,t):
        s.shade(c,0,430,.40); s.shade(c,1920,1330,.40); A=s.an
        s.title(c,["Jump into a hole","*through the Earth!*"],185,122,1-sm(t,s.opta-.2,.12)); g=pop(t,s.opta-.08,.25)*(1-sm(t,s.fall-.5,.15)); s.title(c,["What happens?","*no air* in the hole"],185,112,min(1,g),max(.01,g)); s.timer(c,t,372)
        for k,w,b,an,dy in(("A","stuck",s.opta,"mid",0),("B","out",s.optb,"bot",84),("C","back",s.optc,"top",-150)): x,y=A(an); g=pop(t,b,.25)*(1-sm(t,s.fall-.62,.15)); s.tagp(c,f"{k}: {w}",540,y+dy,62,"#FFFFFF" if k!="A" else "#FFFFFF",g)
        g=pop(t,s.fall-.1,.3)*(1-sm(t,s.its_c-.2,.12))
        if g>0: m,v=s.fallen(t); m=38 if s.hi-.3<t<s.hi+.6 else m; c.save(); c.translate(*s.PANEL[:2]); c.scale(g*s.PANEL[2],g*s.PANEL[2]); rr(c,-430,-130,860,260,54,"#0B1226",.84); text(c,"time",-382,-22,66,"#A9BEE8",1,800,"l"); text(c,f"{m:.0f} min",382,-14,96,YEL if abs(t-s.hi)<.5 else "#FFFFFF",1,900,"r"); text(c,"speed",-382,92,66,"#A9BEE8",1,800,"l"); text(c,f"{round(v/100)*100:,} mph",382,94,78,YEL if v>21500 else "#FFFFFF",1,900,"r"); c.restore()
        x,y=A("pk"); s.tagp(c,"Hi!",x-95,y-62,60,"#FF9CC8",pop(t,s.hi-.02,.22)*(1-sm(t,s.hi+1.15,.15)))
        for L,b,z,sz,y in((["It's *C!*"],s.its_c,s.its_c+1.0,200,250),(["Up and down,","*forever!*"],s.its_c+1.05,s.air,106,180),(["But with *air*","in the hole?"],s.air,s.its_a,106,180),(["Then it's *A!*"],s.its_a,1e9,176,250)): g=pop(t,b,.25)*(1-sm(t,z-.13,.11)); s.title(c,L,y,sz,min(1,g),max(.01,g))
        x,y=A("ye"); s.tagp(c,"A: stuck",540,y+128,56,YEL,pop(t,s.its_a+.25,.25))
    def sounds(s):
        t0=s.fall+.05; t1=s.hi-.02; t2=t1+2.7; o=[(.12+.07*i,"soft",620.*2**(-i/8),.20,0.) for i in range(15)]+[(t0-.02,"soft",note(2),.4,0.),(t1,"bell",note(9),.4,0.),(t1+.14,"bell",note(12),.35,0.),(t2,"wood",320.,.45,0.),(t2+.02,"mar",note(7),.35,0.)]
        for a,b,n,k in((t0,t1,26,.13),(t1+.25,t2,13,.13)):
            for i in range(n): u=(i+.5)/n; w=math.sin(u*math.pi); o.append((a+(b-a)*u,"mar",note(1+round(13*w)),k*(.5+.7*w),.25*math.sin(i*1.9)))
        i=1
        while t2+1.55*i<s.air: o+=[(t2+1.55*i,"wood",260. if i%2 else 340.,.4,0.)]; i+=1
        return o+[(s.opta,"wood",300.,.35,0.),(s.optb,"wood",250.,.35,0.),(s.optc,"wood",350.,.35,0.),(s.its_a+.1,"thud",120.,.5,0.),(s.its_a+.25,"soft",note(3),.4,0.)]+[(s.its_c+.05+.08*i,"bell",note(n),.26,-.3+.15*i) for i,n in enumerate((7,9,11,14,16))]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.fall-.55,"whoosh"),(s.hi+.1,"whoosh"),(s.air-.1,"whoosh")]
if __name__=="__main__": S127(D).cli()
