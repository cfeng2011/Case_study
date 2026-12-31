"""12 infinity questions, each one stranger than the last; the final one has no answer. A guess before every answer."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../sim")
from show import *; from endless_more import *
NAMES=("hotel","bounce","snow","stack","rope","horn","line","nines","shuffle","vase","army","lamp")
class Q07(Quiz):
    FROM="Twelve questions"
    WALL=[lambda r,c,t:r.draw(c,r.T.q+.3+t*.38),lambda r,c,t:r.draw(c,r.T.q+.2+t*.85),lambda r,c,t:r.draw(c,r.T.at("q","Put a smaller",-.3)+t*.75),lambda r,c,t:r.draw(c,r.T.q+.2+t*.7),lambda r,c,t:r.draw(c,r.T.at("q","But every")+t*.6),lambda r,c,t:r.draw(c,r.T.q+.2+t*.55),
          lambda r,c,t:r.draw(c,r.sq+.1+t*.35),lambda r,c,t:r.draw(c,r.T.q+t*.6),lambda r,c,t:r.draw(c,r.T.q+t),lambda r,c,t:r.draw(c,r.T.q+t),lambda r,c,t:r.draw(c,r.T.q+t),lambda r,c,t:r.draw(c,r.T.q+t)]
    def tease(s,c,t):
        T=s.R[7].T; i=s.t0["intro"]; u=t-i; k=s.at("intro","Is that")+1.4; c.save(); c.clipRect(skia.Rect.MakeWH(1080,1080)); s.R[7].draw(c,min(T.ans-.3,T.q+u if u<min(k,T.cd-T.q-.4) else T.cd-.35+(u-min(k,T.cd-T.q-.4))*.95)); s.right(c); c.restore(); q=i+s.at("intro","Is that")-.1; q2=i+s.at("intro","or is it")-.1; h=i+s.at("intro","question eight")-.1
        text(c,"0.999…",1500,330,170,FG,e(t,.12,.35)); text(c,"a tiny bit less",1500,480,84,FG,e(t,q,.3)); text(c,"than 1?",1500,575,84,FG,e(t,q+.15,.3)); text(c,"or exactly 1?",1500,700,92,YEL,e(t,q2,.3)); g=pop(t,h,.35)
        if g>0: c.save(); c.translate(1500,820); c.scale(g,g); rr(c,-215,-46,430,92,46,TEAL); text(c,"Question 8",0,18,52,BG); c.restore()
    def intro(s,c,t):
        super().intro(c,t); a=e(t,s.t0["intro"]+s.at("intro","and the final")-.05,.3)*(1-sm(t,s.first-.25,.25))
        if a>0: x,y,w,z=s.cell(11); rr(c,x-6,y-6,w+12,z+12,28,RED,a*(.75+.25*math.sin(t*7)),12); label(c,"no answer",x+w/2,y+z-26,56,RED,a)
    def extra_sound(s):
        i=s.t0["intro"]; w=s.w0; k=i+s.at("intro","Is that")+1.4; n=len(s.R); return [(q,"mar",note(5+2*j),.5,0) for j,q in enumerate((i+.3,i+.6,i+.9,i+1.2))]+[(k+j*.12,"mar",note(4+(j*7)%15),.28,math.sin(j*1.7)*.7) for j in range(int((w-k)/.12))]+[(w+.07*j,"mar",note(4+j),.5,(j%4-1.5)/2) for j in range(n)]+[(i+s.at("intro","and the final"),"thud",55.,.6,0)]+[(s.t0["end"]-.1+.07*j,"mar",note(4+j),.5,(j%4-1.5)/2) for j in range(n)]
def thumb(c):
    back(c,1280,720); Y0,Y1=470,690; X=lambda k:1190-1290*10**(-.14-k)      # nines closing in on the 1
    for k in range(6): a,b=max(-10,X(k-1)),X(k); c.drawRect(skia.Rect.MakeLTRB(a,Y0,b,Y1),P(PAL[k%6])); z=min(200,(b-a)*.72); z>8 and text(c,"9",(a+b)/2,(Y0+Y1)/2+z*.35,z,BG)
    c.drawLine(1190,Y0-34,1190,Y1+34,P("#FFFFFF",1,12)); text(c,"0.999…",44,330,192,FG,1,800,"l",12); text(c,"= 1 ?",1236,330,232,YEL,1,800,"r",12)
if __name__=="__main__": Q07(D,[ALL[k]() for k in NAMES]).cli(thumb)
