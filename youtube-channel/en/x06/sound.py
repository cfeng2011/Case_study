"""x06, sound: every bite plays a note out of the chord of the moment (the more it eats, the deeper), big bites crunch; music in 1.8-second bars that gets denser the fewer are left"""
import numpy as np,math,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/../b3")
from stage import *
import tune
BAR=words.BAR; SR_=48000; KEYS={"open":0,"i1":0,"w1":0,"i2":2,"w2":2,"i3":-3,"w3":0,"i4":3,"w4":3,"i5":5,"w5":5,"end":0}; KT=sorted((TS[k],v) for k,v in KEYS.items() if k in TS)
def key(t): return [v for a,v in KT if a<=t+.05][-1]
def note(t,m):
    C=[q+key(t)+12*o for q in tune.CH[int(t/BAR)%4][:5] for o in(-2,-1,0,1,2,3)]; q=min(C,key=lambda z:abs(z-m)); return 440*2**((q-69)/12)
def size_(mb): return min(1.,max(0.,(math.log10(max(mb,1e-6))+5)/5))
GOK={1:"a3",2:"c6",3:"e4",4:"g5",5:"i6"}
class Sound:
    def sounds(s):
        E=[]; add=lambda *v: E.append(v); rg=np.random.default_rng(6)
        def run_(t,d,m0,m1,g=.3,n=None,kind="mar"): n=n or max(3,int(d*14)); [add(t+d*i/n,kind,note(t,m0+(m1-m0)*i/max(1,n-1)),g*(.65+.35*i/n),0.) for i in range(n)]
        for n,B in s.B.items():
            for e in B.ev:
                if not B.a<=e.f<B.z: continue
                u=size_(e.mb); x=e.p[0]/900; p=max(-.8,min(.8,x))
                if e.kind==0:
                    add(e.f,"mar",note(e.f,90-38*u),.13+.42*u,p); add(e.f+.01,"clack",1500-900*u,.10+.35*u,p)
                    if e.mb>.02: add(e.f+.02,"thud",95-45*u,.30+.7*u,p*.5); add(e.f+.16,"wood",420-180*u,.20+.25*u,p)
                    if e.mb>.07: run_(e.f+.22,.45,62,86,.26)
                elif e.kind==1: add(e.f,"thud",60.,.3+.7*u,0.); [add(e.f+.03*i,"soft",1800*.86**i,.24*(.4+u),0.) for i in range(16)]
            for j,w in enumerate(("Three","Two","One")): t=W(GOK[n],w); add(t,"wood",440.,.55,0.); add(t,"tick",1400.,.5,0.)
            t=W(GOK[n],"Eat"); [add(t,"bell",note(t,m),.34,q) for m,q in((60,-.3),(72,.3),(79,0))]; add(t,"thud",48.,1.,0.)
            t=TS[f"w{n}"]+.32; [add(t+.11*i,"bell",note(t,m),.36,(-.4,.4)[i%2]) for i,m in enumerate((67,72,76,79,84))]; [add(t+.6+.05*i,"mar",note(t,84+(i*5)%14),.16,(i%5)/2.5-1) for i in range(22)]
        # the sizes change before rounds 2 to 5
        for k,ph,up in(("c1","heavier",1),("e1","same",1),("g1","earns",1),("i1","Vatican City",1)): t=W(k,ph)-.3; run_(t,1.0,58,88,.24,22)
        t=TS["i1"]+.05; [add(t+.9*i/48,"mar",note(t,70+(i*7)%22),.17,(i%9)/4.5-1) for i in range(48)]; t=W("a1","flipping"); [(add(t+.22*i,"tick",2100.,.35,0.),add(t+.22*i+.26,"bell",note(t,79+(i%2)*3),.16,0.)) for i in range(8)]
        # opening
        e=W("o1","eats",.18); add(e,"thud",52.,1.,0.); add(e,"clack",700.,.5,0.); add(e+.15,"wood",300.,.4,0.); add(.02,"thud",60.,.7,0.); add(W("o1","planets",-1.15),"bell",note(1.,76),.35,0.)
        for q in s.cl[2:]: add(q.b-.10,"clack",800.,.4,0.); add(q.b-.10,"thud",70.,.7,0.)
        t=s.t_pick; [add(t+.55*i/40,"tick",900+35*i,.20,(i%10)/5-1) for i in range(40)]; a,b=Z_("o2"),AT["o3"]; [add(a+(b-a)*i/5,"tick",1500.,.5,0.) for i in range(5)]; t=W("o3","Italy"); add(t,"bell",note(t,79),.3,-.4); t=W("o4","I play"); [add(t+1.5*i/34,"tick",1000+26*i,.17,0.) for i in range(34)]
        # the button and the black hole
        h=s.hole[0]; add(h+.02,"clack",1900.,.9,0.); add(h+.09,"clack",1300.,.7,0.); [add(h+.15+.4*i/16,"soft",300*1.16**i,.25,0.) for i in range(16)]; add(h+.57,"thud",38.,1.,0.); add(h+.62,"thud",30.,1.,0.); a,b=Z_("f11"),AT["f12"]; [add(a+(b-a)*i/4,"tick",1500.,.5,0.) for i in range(4)]; t=W("f12","Nothing"); [add(t+.1*i,"bell",note(t,74+4*i),.3,0.) for i in range(4)]; a,b=Z_("b19"),AT["b20"]; [add(a+(b-a)*i/4,"tick",1500.,.5,0.) for i in range(4)]
        for q in s.duo.score[1:]: t=q[0]+.05; [add(t+.09*i,"bell",note(t,76+5*i),.34,.5) for i in range(3)]
        # the sun gets Vatican City
        t=s.B[5].ev[-1].f; add(t,"thud",34.,1.,0.); [add(t+.02+.9*i/30,"soft",2200*.91**i,.30,0.) for i in range(30)]
        # how our planets were made
        B=s.birth; add(B.t0,"soft",220.,.3,0.); [add(float(v),"mar",note(float(v),64+int(q*26)),.16,(i%9)/4.5-1) for i,(v,q) in enumerate(zip(np.sort(B.mte),np.linspace(0,1,len(B.mte))))]; [add(float(v)+.02,"wood",300.+10*i,.12,0.) for i,v in enumerate(np.sort(B.mte)) if i%3==0]; [add(B.t2-.1+.10*i,"bell",note(B.t2,67+3*i),.24,(i-3.5)/4) for i in range(8)]; add(B.t4,"thud",40.,1.,0.); add(B.t4+.03,"clack",500.,.5,0.); [add(B.t4+.04+.05*i,"soft",900*.9**i,.22,(i%5)/2.5-1) for i in range(16)]; add(B.t5,"bell",note(B.t5,79),.34,.3); add(B.t5+.12,"bell",note(B.t5,86),.3,.3)
        # ending
        if "k1" in AT:
            add(TS["end"]+.05,"clack",1200.,.6,0.); t=W("k2","I played"); [add(t+1.2*((i*37)%90)/90,"tick",700+18*((i*13)%60),.14,(i%9)/4.5-1) for i in range(90)]; t=W("k2","Italy"); [add(t+.10*i,"bell",note(t,72+3*i),.22,0.) for i in range(6)]; t=W("k4","make anybody",-.1); add(t,"thud",50.,.9,0.); add(W("k4","how many",-.05),"bell",note(t,76),.4,0.)
            for j,ph in enumerate(("Number five","Number four","Number three","Number two","And the champion")): t=W("k5",ph); run_(t+.1,.7,60+3*j,80+3*j,.24)
            t=W("k5","And the champion"); [add(t+.5+.1*i,"bell",note(t,72+4*i),.36,0.) for i in range(5)]; add(AT["k7"],"bell",note(t,79),.35,0.); t=W("k9","Here's",-.25); [add(t+.9*i/60,"tick",800+22*i,.17,(i%10)/5-1) for i in range(60)]
        return E
    def track(s,out):
        s.UI=[(TS[k]-.12,"whoosh") for k in("i1","i2","i3","i4","i5","end") if k in TS]+[(x,"whoosh") for x in(W("o1","And one",-.25),s.t_pick-.1,s.t_duo-.1)]
        if "k1" in AT: s.UI+=[(W("k2","I played",-.2),"whoosh"),(AT["k4"]-.25,"whoosh"),(AT["k5"]-.3,"whoosh"),(W("k9","Here's",-.4),"whoosh")]
        return super().track(out)
    def crunch(s,n):
        """bites that sound like a bite: three bursts of noise and a low gulp"""
        x=np.zeros((n+SR_,2),np.float32); rg=np.random.default_rng(2); K={}
        def one(u):
            k=int(u*10)
            if k not in K:
                L=int(.42*SR_); t=np.arange(L)/SR_; w=rg.normal(size=L); w=np.convolve(w,np.ones(4+k)/(4+k),"same"); w=np.diff(w,prepend=0)*(2.2+k*.28); e=sum(np.where(t>=a,np.exp(-(t-a)/d),0)*g for a,d,g in((0,.018,1.),(.055,.022,.8),(.115,.03,.55))); f=190-9*k; y=w*e*.55+np.sin(math.tau*np.cumsum(f*np.exp(-t/.10)+42)/SR_)*np.exp(-t/.11)*(.35+.05*k); K[k]=y.astype(np.float32)
            return K[k]
        for n_,B in s.B.items():
            for e in B.ev:
                if e.kind==0 and e.mb>.004 and B.a<=e.f<B.z: u=size_(e.mb); y=one(u)*(.07+.46*u*u); i=int(e.f*SR_); p=max(-.6,min(.6,e.p[0]/1100)); i+len(y)<len(x) and x.__setitem__(slice(i,i+len(y)),x[i:i+len(y)]+np.stack([y*(1-p)*.7,y*(1+p)*.7],1))
        for t in [W("o1","eats",.18)]+[q.b-.10 for q in s.cl[2:]]: y=one(.95)*.28; i=int(t*SR_); x[i:i+len(y)]+=y[:,None]
        return x[:n]
    def bed(s,n):
        lay={k:[] for k in("kick","hat","fast","bass","pad","pluck")}
        def at(t,**k): [lay[q].append((t,v)) for q,v in k.items()]
        at(0,kick=.9,hat=.5,fast=.5,bass=.9,pad=.5,pluck=.9); at(s.t_pick,kick=.5,fast=0.,hat=.3); at(s.t_duo,kick=.35,bass=.6,pluck=.6); hits=[(.02,.7),(W("o1","eats",.18),.8)]
        for i,B in s.B.items():
            a=TS[f"i{i}"]; go=W(GOK[i],"Eat"); th=W(GOK[i],"Three"); at(a,kick=.35,hat=.2,fast=0.,bass=.6,pad=.9,pluck=.7); at(th-.05,kick=0.,hat=0.,bass=.15,pluck=.15,pad=.4); hits.append((go,.9)); at(go,kick=.95,hat=.6,fast=.35,bass=1.,pad=.3,pluck=.85)
            lf=lambda q: next((e.f for e in B.ev if e.left<=q),B.b)
            at(lf(60),fast=.6,hat=.8); at(lf(20),fast=.85); at(lf(5),pad=.8,fast=1.); end=B.ev[-1].f; at(end-.02,kick=0.,hat=0.,fast=0.,bass=.2,pluck=.2,pad=.9); hits.append((end,1.1)); w=TS[f"w{i}"]; at(w+.3,kick=.8,hat=.6,bass=.9,pluck=1.,pad=.8,fast=.5)
        quiet=lambda a,b,lv: [lay[q].append((a,v)) for q,v in lv.items()]
        for a,b in((AT["b7"],Z_("b7")),(AT["b19"],AT["b21"]),(AT["h7"],s.birth.end),(AT["j19"],s.B[5].ev[-1].f-.1)): at(a,kick=.35,fast=.2,hat=.3); at(b,kick=.95,fast=.7,hat=.7)
        h=s.hole[0]; at(h,kick=0.,hat=0.,fast=0.,bass=0.,pluck=.0,pad=1.2); at(AT["f9"]+.3,bass=.5,pluck=.35); at(W("f12","Nothing"),kick=.9,hat=.6,bass=1.,pluck=.8,fast=.4,pad=.5); hits.append((h+.57,1.3)); hits.append((s.B[5].ev[-1].f,1.3))
        rise=[(B.ev[-1].f-2.2,B.ev[-1].f-.03,.45) for B in s.B.values()]; drone=[(0,0.),(h+.4,0.),(h+.6,.9),(W("f12","C!"),.5),(W("f12","Nothing"),0.)]
        if "k1" in AT: e=TS["end"]; at(e,kick=0.,hat=0.,fast=0.,bass=.2,pluck=.15,pad=.9); at(W("k2","I played"),pluck=.5,bass=.5); at(AT["k4"],kick=.3,pad=1.,pluck=.5); at(AT["k5"],kick=.9,hat=.7,bass=1.,pluck=.9,fast=.6,pad=.5); at(AT["k6"],kick=.5,fast=0.); at(AT["k9"],kick=.8,fast=.5,pluck=1.); hits.append((W("k5","And the champion",.4),.9))
        for k in("kick","hat","fast","bass","pad","pluck"): z=sorted(lay[k]); lay[k]=[p for i,(a,q) in enumerate(z) for p in ([(a-.001,z[i-1][1])] if i else [])+[(a,q)]]
        L=dict(lay,rise=rise,drone=drone); x=tune.tune(s.total,BAR,L,hits,key=key)[:n]; x=np.pad(x,((0,n-len(x)),(0,0))); g=.060/max(1e-6,float(np.sqrt((x**2).mean()))); return np.tanh(x*g*2.6)/2.6+s.crunch(n)
