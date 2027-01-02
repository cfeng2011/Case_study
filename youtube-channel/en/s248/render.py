"""A piece of paper is folded in half 42 times: how tall does it get?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
from fold import nf
import random
DARK="#0B142B"; GR="#46D58C"; T1=[-.05,.66,1.20,1.68,2.08,2.42,2.72,2.98,3.22,3.44,3.64,3.82,3.99,4.15,4.30]
class S248(Real):
    BEATS=dict(half=("q","in half"),times=("q","forty-two times"),howt=("q","How tall"),a_=("a","It goes"),pas=("a","past the Moon"),dbl=("w","Every fold"),sev=("w","Seven folds"),fin=("w","as thick"),fou=("w","Fourteen"),you=("w","as tall as you"),twe=("w","Twenty-four"),mil=("w","a whole mile"),thi=("w","Thirty"),spa=("w","you're in space"),fort=("w","And forty-two"),moo=("w","past the Moon"),prob=("x","Just one"),strp=("x","You'd need"),gal=("x","as long as"))
    HOLD={"q":1.62,"a":1.05,"w":1.05,"x":2.0}; SUBT="a_"; SUBD=.45; DISP=()
    def n(s,t): return nf(t,dict(sev=s.sev,fou=s.fou,twe=s.twe,thi=s.thi,fort=s.fort,moo=s.moo))
    def draw(s,c,t):
        s.shade(c,0,430,.45); s.shade(c,1920,1330,.40); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); CL=s.sev-.50; T=s.total
        s.title(c,["How *tall*","does it get?"],196,122,e(t,s.howt,.2)*off(s.go-.02)); s.timer(c,t,372)
        # how often so far: a number that jumps with every fold
        k=sum(x<=t for x in T1)
        if 1.36<t<s.howt-.02: g=1+.22*max(0.,1-(t-T1[k-1])/.22); s.title(c,["Fold *%d*"%k],236,128,e(t,1.36,.2)*off(s.howt-.16),g)
        for i,(q,x,y,col) in enumerate((("a house?",250,1210,"#FFFFFF"),("a skyscraper?",806,930,"#FFFFFF"),("Mount Everest?",270,640,"#FFFFFF"))):
            g=pop(t,s.howt+.55+.42*i,.3)*off(s.a_-.12,.1)
            if g>0: s.tagp(c,q,*s.upr(x,y),(58,58,52)[i],col,min(1,g),DARK)
        g=pop(t,s.pas-.05,.25)*off(s.dbl-.2); s.title(c,["Past","*the Moon!*"],168,112,min(1,g),.8+.2*g)
        s.title(c,["Every fold","*doubles* it"],168,112,e(t,s.dbl,.2)*off(CL-.10,.1))
        for i,T_ in enumerate((s.dbl-.02,s.dbl+.40,s.dbl+.76)):
            g=pop(t,T_+.24,.2)*off((s.dbl+.50,s.dbl+.88,CL-.04)[i],.08)
            if g>0: x,y=A("pile"); s.tagp(c,"%d sheets"%(2**(i+1)),540,y-170,74,YEL,min(1,g),DARK)
        n=s.n(t); m=int(n+1e-6)
        if CL<=t<s.prob-.14:
            TX=[(s.sev,s.fou,"","as thick as *your finger*"),(s.fou,s.twe,"","as tall as *you*"),(s.twe,s.thi,"","*1 whole mile!*"),(s.thi,s.fort,"","you're *in space!*"),(s.fort,s.prob,"","*past the Moon!*")]
            al=e(t,CL+.02,.12)*off(s.prob-.30); s.title(c,["*%d* folds"%m],176,132,al,1.)
            for a,b,_,q in TX: s.title(c,[q],322,98,e(t,a+.55 if a>s.sev else a+.35,.2)*off(b-.46,.1) if b<s.prob else e(t,s.moo,.2)*off(s.prob-.30))
        for a,b,q in((s.sev,s.fou,"½ inch"),(s.fou,s.twe,"5 ft 4 in"),(s.twe,s.thi,"1 mile"),(s.thi,s.fort,"67 miles"),(s.moo,s.prob,"273,000 miles")):
            g=pop(t,a+(.35 if a!=s.moo else .25),.25)*off(b-.44 if b<s.prob else b-.30,.12)
            if g>0: x,y=A("topr"); w=tw(q,56); left=a==s.fou; x=A("topl")[0]-w/2-52 if left else min(x+w/2+52,1040-w/2); s.tagp(c,q,x,y+46,56,YEL,min(1,g),DARK)
        g=pop(t,s.fou+.55,.25)*off(s.twe-.44,.1)
        if g>0 and "blue" in s._A: x,y=A("blue"); s.tagp(c,"you",x,y-40,70,"#FFFFFF",min(1,g),DARK)
        g=pop(t,s.twe+.70,.25)*off(s.thi-.44,.1)
        if g>0 and "sky" in s._A: x,y=A("sky"); s.tagp(c,"tallest building",max(x-40,230),y-46,46,"#FFFFFF",min(1,g),DARK)
        g=pop(t,s.moo+.20,.25)*off(s.prob-.30,.12)
        if g>0 and "moon2" in s._A: x,y=A("moon2"); s.tagp(c,"Moon",x-10,y+88,54,"#FFFFFF",min(1,g),DARK)
        # the strip
        s.title(c,["Just *1 problem* …"],236,112,e(t,s.prob,.2)*off(s.strp-.12)); s.title(c,["You'd need a","strip of paper …"],196,108,e(t,s.strp,.2)*off(s.gal+.10)); g=pop(t,s.gal+.28,.25); s.title(c,["… as long as","*our galaxy!*"],196,118,min(1,g),.8+.2*g)
        g=pop(t,s.gal+.95,.3)*off(T-2.5,.2)
        if g>0:
            x0,y0=A("s0"); x1,y1=A("s1"); al=min(1,g); xm=(x0+x1)/2
            for d in(-1,1): s.arrow(c,xm,y0-118,xm+d*(x1-x0)*.5*min(1,g)-d*16,y0-118,YEL,al,13)
            s.tagp(c,"100,000 light-years",xm,y0-118,60,YEL,al,DARK)
    def sounds(s):
        rg=random.Random(5); o=[]; fo=lambda T,k,v=1.: [(T+.02,"tick",rg.uniform(1500,2300),.22*v,-.1),(T+.10,"tick",rg.uniform(1200,1900),.18*v,.1),(T+.28,"thud",190.+6*k,.45*v,0),(T+.29,"clack",900.+40*k,.20*v,0)]
        for k,T in enumerate(T1[1:10]): o+=fo(T,k)+[(T+.10,"mar",note(1+k),.26,0)]
        o+=[(s.howt+.55+.42*i,"mar",note(4+2*i),.30,(-.4,.4,-.4)[i]) for i in range(3)]+[(s.cd,"bell",note(3),.2,0)]
        o+=[(s.a_-.02+.05*i,"mar",note(1+i),.20+.01*i,0) for i in range(11)]+[(s.pas+.05,"bell",note(11),.42,0),(s.pas+.17,"bell",note(13),.34,.2),(s.pas+.14,"soft",note(6),.3,-.4)]
        for k,T in enumerate((s.dbl-.02,s.dbl+.40,s.dbl+.76)): o+=fo(T,3*k)+[(T+.26,"mar",note(3+3*k),.34,0)]
        k0=int(s.n(s.sev-.5)+1e-6); t=s.sev-.5
        while t<s.moo+.2:      # one note for every fold while the tower shoots up
            k=int(s.n(t)+1e-6)
            if k>k0: k0=k; o.append((t,"mar",note(1+int((k-4)*.36)),.24,.3*math.sin(k)))
            t+=1/240
        return o+[(s.sev+.30,"bell",note(4),.26,.2),(s.fou+.46,"bell",note(6),.28,.2),(s.twe+.52,"bell",note(8),.30,-.2),(s.thi+.46,"bell",note(10),.32,0),(s.moo+.08,"bell",note(13),.40,0),(s.moo+.20,"bell",note(15),.28,.2),(s.prob,"soft",note(2),.34,0),(s.prob+.18,"soft",note(1),.34,0)]+[(x,"tick",rg.uniform(500,800),.10+.05*rg.random(),-.6+1.2*(x-s.strp-.1)/max(.1,s.gal+.85-s.strp)) for x in np.arange(s.strp+.12,s.gal+.92,.045)]+[(s.strp-.24,"thud",120.,.6,-.6),(s.gal+.98,"bell",note(12),.38,.4),(s.gal+1.12,"bell",note(14),.30,.4)]
    def __init__(s,d): super().__init__(d); s.UI+=[(.03,"whoosh"),(s.howt-.35,"whoosh"),(s.a_-.05,"whoosh"),(s.dbl-.16,"whoosh"),(s.sev-.50,"whoosh"),(s.fou-.38,"whoosh"),(s.twe-.38,"whoosh"),(s.thi-.38,"whoosh"),(s.fort-.10,"whoosh"),(s.prob-.16,"whoosh")]
if __name__=="__main__": S248(D).cli()
