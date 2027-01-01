"""A cross-shaped board and a square hole in the roof."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import numpy as np
class S80(Real):
    BY=455; SUBT="perfect"
    CUT=(("both","little"),)
    BEATS=dict(raining=("q","It's raining"),hole=("q","The hole"),only=("q","but the only"),board=("q","is a cross"),fix=("q","Can you fix"),cut1=("a","Cut from"),cut2=("a","right across"),four=("a","Four pieces"),push=("a","Now push"),perfect=("w","A perfect"),both=("w","Both cuts"),exact=("w","and exactly"),little=("x","Five little"),big=("x","one big"),dry=("x","And everybody"))
    HOLD={"a":.75,"w":.35,"x":1.75}; DISP=[("two straight cuts","2 straight cuts"),("Four pieces","4 pieces"),("Five little squares","5 little squares"),("one big square","1 big square")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        x,y=A("hole"); s.tagp(c,"square",x,y,62,"#FFFFFF",pop(t,s.hole+.45,.3)*(1-sm(t,s.fix-.05,.2)))
        x,y=A("cross"); s.tagp(c,"cross",x,y,62,"#FFFFFF",pop(t,s.board+.2,.3)*(1-sm(t,s.fix-.05,.2)))
        a=e(t,-1,.25)*(1-sm(t,s.cut1-.1,.2)); s.title(c,["Can you fix it with","just *2 cuts?*"],190,100,a); s.timer(c,t,372)
        for k,ti in((1,s.cut1+.2),(2,s.cut2+.25)): g=pop(t,ti,.25)*(1-sm(t,ti+.80,.15)); s.title(c,[f"cut *{k}*"],200,118,min(1,g),max(.01,g))
        g=pop(t,s.four+.1,.3)*(1-sm(t,s.push+.1,.2)); s.title(c,["*4* pieces"],200,118,min(1,g),max(.01,g))
        g=pop(t,s.perfect+.05,.35)*(1-sm(t,s.both-.05,.2)); s.title(c,["A perfect","*square!*"],190,124,min(1,g),max(.01,g))
        a=e(t,s.both,.25)*(1-sm(t,s.exact-.05,.2)); s.title(c,["Cut 1 = *cut 2*"],200,112,a); a=e(t,s.exact+.1,.25)*(1-sm(t,s.little-.1,.2)); s.title(c,["Length of a cut","= *side of the square*"],190,96,a)
        a=e(t,s.little,.25)*(1-sm(t,s.dry-.05,.2)); s.title(c,["*5* little squares","= *1* big square"],190,104,a)
        g=pop(t,s.dry+.15,.3); s.title(c,["*Fixed!*"],200,128,min(1,g),max(.01,g)); x,y=A("pink"); s.tagp(c,"almost!",min(x,930),y-75,54,YEL,pop(t,s.dry+1.05,.3))
    def bed(s,n):
        r=np.random.default_rng(3); w=r.normal(size=(n,2)).astype(np.float32); k=np.ones(5)/5; lo=np.stack([np.convolve(w[:,i],k,"same") for i in(0,1)],1); hi=lo-np.stack([np.convolve(lo[:,i],np.ones(60)/60,"same") for i in(0,1)],1); u=np.arange(n)/SR; lid=np.clip((u-s.dry-.15)/.25,0,1)[:,None]; o=hi*.055*(1-.35*lid)
        for _ in range(int(n/SR*38)):      # single drops
            i=int(r.random()*(n-900)); f=1500+3000*r.random(); q=np.arange(700)/SR; g=(np.sin(2*np.pi*f*q)*np.exp(-q*260)*.05*r.random()).astype(np.float32); p=r.random(); o[i:i+700,0]+=g*(1-p); o[i:i+700,1]+=g*p
        z=min(n,int(2.6*SR)); q=np.arange(z)/SR; th=np.convolve(r.normal(size=z),np.ones(420)/420,"same")*np.exp(-q*1.5)*np.minimum(1,q/.05); o[:z]+=(th*3.4)[:,None]; return o.astype(np.float32)
    def sounds(s):
        o=[]
        for a,d in((s.cut1-.05,1.15),(s.cut2+.10,1.10)): o+=[(a+.121*i,"clack",420.+60*(i%2),.42,-.2+.05*i) for i in range(int(d/.121)+1)]
        o+=[(s.push+1.62+.03*i,"wood",[220.,260.,300.,340.][i],.6,-.3+.2*i) for i in range(4)]+[(s.both+.05,"mar",note(7),.4,-.3),(s.both+.30,"mar",note(9),.4,.3),(s.exact+.70,"bell",note(12),.35,0.)]
        return o+[(s.little+.12*i,"mar",note(5+i),.36,-.4+.2*i) for i in range(5)]+[(s.dry+.17,"wood",120.,1.,0.),(s.dry+.19,"wood",170.,.8,0.),(s.dry+1.05,"mar",note(3),.4,.5),(s.dry+1.2,"mar",note(1),.4,.5)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.push-.05,"whoosh"),(s.push+.9,"whoosh"),(s.perfect+.05,"ding"),(s.big-.35,"whoosh"),(s.dry+.2,"ding")]
if __name__=="__main__": S80(D).cli()
