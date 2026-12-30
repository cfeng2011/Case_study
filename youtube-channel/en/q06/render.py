"""Can physics unscramble the Mona Lisa? Eight simulations, a guess before each one."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../sim")
from show import *; from rounds import *
NAMES=("fill","ellipse","heart","clack","flies","sand","pend","mona")
class Q06(Quiz):
    HEAD=("Can physics put","her back together?"); FROM="Eight simulations"
    WALL=[lambda r,c,t:r.sim.draw(c,6.3+t*.62),lambda r,c,t:r.sim.draw(c,.3+t*.9),lambda r,c,t:r.sim.draw(c,0,m=2+t*.55),lambda r,c,t:r.sim.draw(c,1.4+t*.8),lambda r,c,t:r.sim.draw(c,15.1+t),lambda r,c,t:r.sim.draw(c,2.2+t*.6),lambda r,c,t:r.sim.draw(c,6.6+t*.8),lambda r,c,t:r.sim.draw(c,max(0,6.4-t*.9)%8,run=0)]
    def tease(s,c,t):
        m=s.R[7].sim; b=s.t0["intro"]+s.at("intro","bouncing")+.1; c.save(); c.clipRect(skia.Rect.MakeWH(1080,1080)); m.draw(c,max(0,min(8,(t-b)*1.25)),run=0); s.right(c); c.restore(); q=s.t0["intro"]+s.at("intro","Can physics")-.1; h=s.t0["intro"]+s.at("intro","round eight")-.1
        i=s.t0["intro"]; o=1-sm(t,q-.2,.2); text(c,"The Mona Lisa",1500,480,92,FG,e(t,.15,.35)*o); text(c,"in 4,704 balls",1500,590,92,YEL,e(t,i+s.at("intro","made of")-.1,.35)*o)
        text(c,"Can physics",1500,400,92,FG,e(t,q,.3)); text(c,"put her back",1500,506,92,FG,e(t,q+.15,.3)); text(c,"together?",1500,612,92,YEL,e(t,q+.3,.3)); g=pop(t,h,.35)
        if g>0: c.save(); c.translate(1500,740); c.scale(g,g); rr(c,-170,-46,340,92,46,TEAL); text(c,"Round 8",0,18,52,BG); c.restore()
    def extra_sound(s):
        i=s.t0["intro"]; b=i+s.at("intro","bouncing")+.1; w=s.w0; f=s.first; return [(b+j*.05,"mar",note(4+(j*7)%15),.28,math.sin(j*1.7)*.7) for j in range(int((w-b)/.05))]+[(w+.07*j,"mar",note(5+j),.55,(j%4-1.5)/2) for j in range(8)]+[(s.t0["end"]-.1+.07*j,"mar",note(5+j),.55,(j%4-1.5)/2) for j in range(8)]
def thumb(c):
    """she dissolves from left to right: every column of balls is shown a little later in the scramble"""
    m=Mona(); A=m.d["A"]; x0=A[0,:,0]; u=np.clip((x0-560)/300,0,1); f=(150*u**1.7).astype(int); X=A[f,np.arange(len(f))]; back(c,1280,720); c.save(); c.translate(-352,-150); c.scale(1.27,1.27); balls(c,X,m.SIG/2*1.12,m.col,shine=False); c.restore()
    p=skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([(500,0),(760,0)],[C4("#070B16",0),C4("#070B16",.62)])); c.drawRect(skia.Rect.MakeLTRB(500,0,1280,720),p)
    text(c,"CAN SHE",925,300,132,FG,out=14); text(c,"COME",925,432,132,FG,out=14); text(c,"BACK?",925,572,150,YEL,out=14)
if __name__=="__main__": Q06(D,[ALL[k]() for k in NAMES]).cli(thumb)
