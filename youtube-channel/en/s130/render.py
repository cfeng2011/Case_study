"""Everyone on Earth jumps at the same time"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
class S130(Real):
    FY=0; SUBT="its_c"; SUBD=1.0; HOLD={"a":1.55,"b":.55,"c":.35,"d":1.0,"e":1.5}
    BEATS=dict(how=("q","How far"),opta=("q","A,"),optb=("q","B,"),optc=("q","or C"),three=("a","Three"),two=("a","two"),one_=("a","one"),jump=("a","jump"),hello=("b","Hello"),noth=("b","Nothing"),earth_=("c","The Earth"),so_=("d","So it"),its_c=("d","It's C"),back_=("e","And when"))
    def draw(s,c,t):
        s.shade(c,0,460,.42); s.shade(c,1920,1330,.40)
        g=1-sm(t,s.how-.1,.12); s.title(c,["Everyone on Earth","*jumps at once!*"],185,118,g); g=pop(t,s.how,.25)*(1-sm(t,s.three-.15,.12)); s.title(c,["How far does","*the Earth move?*"],185,122,min(1,g),max(.01,g)); s.timer(c,t,372)
        for w,x,b in(("A: 1 meter",188,s.opta),("B: 1 mm",505,s.optb),("C: < 1 atom",840,s.optc)): s.tagp(c,w,x,488,54,"#FFFFFF",pop(t,b,.25)*(1-sm(t,s.three-.15,.12)))
        L_=s.jump+.72
        for L,b,z,sz,y in((["*3*"],s.three,s.two,300,300),(["*2*"],s.two,s.one_,300,300),(["*1*"],s.one_,s.jump,300,300),(["*JUMP!*"],s.jump,L_+.5,230,270),(["Hello?"],s.hello,s.noth,150,240),(["*Nothing.*"],s.noth,s.earth_-.2,170,250),(["The Earth is heavier:"],s.earth_,s.so_-.05,98,185),(["The Earth moves"],s.so_,s.its_c,112,185),(["It's *C!*"],s.its_c,s.back_-.1,200,255),(["When we land, it","comes *right back!*"],s.back_,1e9,106,180)): g=pop(t,b,.18 if sz>=300 else .25)*(1-sm(t,z-.1,.09)); s.title(c,L,y,sz,min(1,g),max(.01,g))
        # 12,000,000,000,000 grows by three zeros at a time
        if s.earth_<=t<s.so_: n=min(4,int((t-s.earth_-.35)/.30)) if t>s.earth_+.35 else -1; g=pop(t,s.earth_+.35+.30*max(0,n),.14)*(1-sm(t,s.so_-.15,.1)); n>=0 and s.title(c,["*12"+",000"*n+"×*"],305,88 if n>=3 else 110,min(1,g)*(1-sm(t,s.so_-.15,.1)),.85+.15*min(1.1,g))
        if s.so_<=t<s.its_c: n=int(min(1,max(0,(t-s.so_-.2)/.9))*len("0.000000000000025")); s.title(c,["*"+"0.000000000000025"[:max(1,n)]+" m*"],305,84,e(t,s.so_+.15,.15))
        g=e(t,s.so_+1.25,.25)*(1-sm(t,s.its_c+.75,.15))
        if g>0: text(c,"one atom: 0.0000000001 m",540,415,58,"#CFE3FF",g,800,"c",out=8)
    def sounds(s):
        T=s.jump+.10; L=T+.62; o=[(b+.34,"soft",note(n),.30,p) for b,n,p in((.10,2,-.3),(.55,5,.2),(1.0,7,-.1),(1.45,9,.3))]; rg=np.random.default_rng(5)
        o+=[(b,"clack",f,.5,0.) for b,f in((s.three,392.),(s.two,392.),(s.one_,392.),(T,784.))]+[(L,"thud",62.,1.,0.),(L+.02,"thud",95.,.8,0.)]+[(L+float(rg.uniform(0,.10)),"wood",float(rg.uniform(140,260)),.22,float(rg.uniform(-.6,.6))) for _ in range(16)]
        for k in range(3): o+=[(L+.62+.42*k+.055*j,"tick",3400.,.16,.5) for j in range(4)]      # crickets
        o+=[(s.earth_+.35+.30*k,"mar",note(2+2*k),.26,-.2+.1*k) for k in range(5)]+[(s.so_+.25+.065*k,"tick",900.,.10,0.) for k in range(14)]+[(s.its_c+.05+.08*i,"bell",note(n),.28,-.3+.15*i) for i,n in enumerate((7,9,11,14,16))]
        return o+[(s.its_c+.05+.40*k+.34,"soft",note(2+k),.22,.2*(-1)**k) for k in range(4)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.how-.1,"whoosh"),(s.jump+.08,"whoosh")]
if __name__=="__main__": S130(D).cli()
