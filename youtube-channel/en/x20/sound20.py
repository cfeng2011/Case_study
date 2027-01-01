"""x20, sound: the alarm and the light going out, a searching spot, frames that come off the wall, a brush, a turning card, a typewriter, letters cut from newspapers, steps and doors; every room has the music of the country whose flag is the fake (noir20.py), everywhere else a detective's jazz trio plays"""
from scenes20c import *
import ast,noir20 as NP,words
from scipy.signal import butter,sosfilt
HX=os.path.dirname(os.path.abspath(__file__)); SR_=48000
bpf=lambda y,a,b: sosfilt(butter(2,(a/(SR_/2),b/(SR_/2)),"band",output="sos"),y)
def _take(f,names,more={}):
    f=open(os.path.join(HX,"..",f)).read(); ns=dict(np=np,math=math,SR_=SR_,PI=PI,butter=butter,sosfilt=sosfilt,bpf=bpf,**more); ns["bandp"]=lambda x,a,b: bpf(x,a,b); ns["VOW"]={"yeah":((560,.9),(1750,.7),(2500,.35)),"ooh":((340,1.),(820,.45),(2300,.08)),"aww":((620,1.),(980,.6),(2400,.15))}
    for n in ast.parse(f).body:
        if isinstance(n,ast.FunctionDef) and n.name in names: exec(compile(ast.Module([n],[]),"old","exec"),ns)
    return [ns[n] for n in names]
res,boing_,squeak_,burp_,honk_=_take("x07/sound7.py",["res","boing_","squeak_","burp_","horn_"]); whoosh_,=_take("x09/sound9.py",["whoosh_"]); crowd_,thump_=_take("x12/sound12.py",["crowd_","thump_"]); crunch_,=_take("x07/sound7.py",["crunch_"],dict(res=res)); tt_,stamp_,clink_=_take("x14/sound14.py",["tt_","stamp_","clink_"],dict(res=res)); splash_,gulp_,shimmer_=_take("x17/sound17.py",["splash_","gulp_","shimmer_"],dict(tt_=tt_))
def env(u,d,a=.01,r=.05): return np.minimum(1,u/a)*np.minimum(1,np.maximum(0,d-u)/r)
def nz(n,s=0): return np.random.default_rng(s).normal(size=n)
nom_,bonk_,slide_,zip_,drip_,wind_,scratch_,cricket_,sub_=_take("x18/sound18.py",["nom_","bonk_","slide_","zip_","drip_","wind_","scratch_","cricket_","sub_"],dict(tt_=tt_,env=env,nz=nz))
# --- the noises of the museum -------------------------------------------------------------------------------------------------------
def gong_(f=1174.7,d=1.5): u=tt_(d); return (sum(a*np.sin(math.tau*f*r*u+r)*np.exp(-u/t) for r,a,t in((1,1.,.50),(1.19,.45,.34),(2.0,.60,.26),(2.74,.45,.14),(3.76,.28,.08),(5.4,.18,.04)))*np.minimum(1,u/.001)*.4).astype(np.float32)
def switch_(): u=tt_(.34); return (bpf(nz(len(u),3),900,6000)*(np.exp(-u/.005)+.6*np.where(u>.035,np.exp(-np.maximum(0,u-.035)/.006),0))*1.2+np.sin(math.tau*(64*u+40*.05*(1-np.exp(-u/.05))))*np.exp(-u/.09)*.9).astype(np.float32)
def alarm_(d=1.5): u=tt_(d); f=np.where((u*9./math.tau*2)%2<1,930.,700.); f=np.convolve(np.pad(f,(240,240),"edge"),np.ones(481)/481,"valid")[:len(u)]; p=math.tau*np.cumsum(f)/SR_; return (bpf(sum(np.sin(k*p)/k for k in(1,2,3,5)),400,3400)*env(u,d,.03,.4)*.6).astype(np.float32)
def wail_(d=1.6): u=tt_(d); f=620+330*np.sin(math.tau*.9*u-PI/2); p=math.tau*np.cumsum(f)/SR_; return ((np.sin(p)+.4*np.sin(2*p)+.2*np.sin(3*p))*env(u,d,.05,.3)*.6).astype(np.float32)
def creak_(d=.62,s=0): u=tt_(d); f=78*(1+1.1*np.sin(PI*u/d)**2)*(1+.10*np.sin(math.tau*3.1*u+s)); p=np.cumsum(f)/SR_; y=np.exp(-(p%1)*7)*np.sin(math.tau*(p%1)*3.2); return (sum(bpf(y,c*.9,c*1.1)*g for c,g in((620,1.),(1180,.9),(2050,.6),(3100,.3)))*np.sin(PI*u/d)**.7*2.2).astype(np.float32)
def step_(j=0): u=tt_(.09); return (np.sin(math.tau*(150+12*(j%3))*u)*np.exp(-u/.016)*.8+bpf(nz(len(u),50+j),500,3600)*np.exp(-u/.008)*.9).astype(np.float32)
def type_(j=0): u=tt_(.07); n=nz(len(u),70+j); return (bpf(n,1600,7800)*(np.exp(-u/.003)+.35*np.where(u>.022,np.exp(-np.maximum(0,u-.022)/.004),0))*1.3+np.sin(math.tau*(410+25*(j%5))*u)*np.exp(-u/.009)*.35).astype(np.float32)
def paper_(d=.5,s=0): u=tt_(d); rg=np.random.default_rng(90+s); g=np.convolve((rg.random(len(u))<.0022).astype(float)*rg.uniform(.3,1.,len(u)),np.exp(-np.arange(900)/220.),"same"); return (bpf(nz(len(u),91+s),1500,9500)*(np.minimum(1.5,g)+.18)*np.sin(PI*u/d)**.6).astype(np.float32)
def snip_(j=0): u=tt_(.08); return (bpf(nz(len(u),130+j),2600,9800)*np.sin(PI*np.minimum(1,u/.045))**2*.9+np.sin(math.tau*(2300+170*(j%4))*u)*np.exp(-u/.010)*.16+np.sin(math.tau*(300+23*(j%6))*u)*np.exp(-u/.014)*.5).astype(np.float32)
def stroke_(j=0,d=.19): u=tt_(d); w=u/d; return (bpf(nz(len(u),150+j),900+500*(j%2),5200)*np.sin(PI*w)**.8*(.7+.3*np.sin(math.tau*38*u))).astype(np.float32)
def flip_(d=.56): u=tt_(d); v=np.abs(np.sin(PI*2*u/d)); return (bpf(nz(len(u),9),500,4200)*v**2*np.sin(PI*u/d)**.5).astype(np.float32)
def squawk_(k=0):
    d=.34; u=tt_(d); f=(1050+180*k)*(1+.55*np.sin(PI*np.minimum(1,u/.11))-.30*u/d); p=math.tau*np.cumsum(f)/SR_; y=sum(np.sin(j*p+j)/j**.6 for j in range(1,8))*(1+.8*np.sin(math.tau*92*u)); return (bpf(y,800,7000)*env(u,d,.012,.09)*.33).astype(np.float32)
def moo_(d=1.25): u=tt_(d); f=np.interp(u/d,(0,.18,.7,1),(118,150,146,104))*(1+.012*np.sin(math.tau*6*u)); p=math.tau*np.cumsum(f)/SR_; o=np.sin(PI*np.minimum(1,u/d*1.15))**.8; y=sum(np.sin(k*p+k*.4)*sum(g/(1+((k*146-c)/w)**2) for c,g,w in((300,1.,90),(700,.8*1,160),(2300,.10,300))) for k in range(1,22)); return (y*o*.8).astype(np.float32)
def cowbell_(): u=tt_(.5); return ((np.sin(math.tau*587*u)+.8*np.sin(math.tau*845*u)+.3*np.sin(math.tau*1690*u))*np.exp(-u/.11)*np.minimum(1,u/.001)*.5).astype(np.float32)
def rewind_(d=.5): u=tt_(d); f=(1500+900*np.sin(math.tau*13*u))*(1+.5*u/d); p=math.tau*np.cumsum(f)/SR_; return ((np.sin(p)*.45+bpf(nz(len(u),12),1200,6500)*.35)*(.6+.4*np.sign(np.sin(math.tau*24*u)))*env(u,d,.02,.06)*.7).astype(np.float32)
def blink_(): u=tt_(.10); f=np.where(u<.05,1250.,1900.); p=math.tau*np.cumsum(f)/SR_; return (np.sin(p)*env(u,.10,.004,.03)*.7).astype(np.float32)
def growl_(d=.9): u=tt_(d); f=70*(1+.3*np.sin(math.tau*2.3*u)); p=math.tau*np.cumsum(f)/SR_; return (bpf(sum(np.sin(k*p+k)/k**.5 for k in range(1,14)),90,900)*(.6+.4*np.sin(math.tau*17*u))*np.sin(PI*u/d)*.5).astype(np.float32)
CK=T_["CLOCK"]; KEY={1:(7,11,2),2:(9,0,4),3:(0,4,7),4:(2,9,4),5:(2,6,9),6:(7,11,2),7:(0,4,7),8:(3,7,10),9:(9,0,4)}
def place(t):
    """the room whose music plays at second t, 0 = the jazz trio"""
    for n in range(1,10):
        a=st(f"r{n}")[0]
        if a<=t<CK[f"r{n}"][1]: return n
    return 0
def note(t,m):
    """the note of the harmony that is closest to m"""
    n=place(t); return NP.hz(min((NP.near(c,m) for c in (KEY[n] if n else (2,5,9,0))),key=lambda z:abs(z-m)))
class Sound:
    VG={}
    def sounds(s):
        E=[]; add=lambda *v: E.append(v); fx=lambda t,y,g,p=0.: s.fx.append((t,y,g,p)); TH=thump_(); ST_=stamp_(); SW_=switch_(); SUB=sub_(); YE=[crowd_(1.9+.5*j,"yeah",28+8*j,j+1) for j in range(2)]; OH=crowd_(1.2,"ooh",24,7); CLI=clink_()
        def bells(t,M=(72,76,79),g=.3,d=.08): [add(t+d*i,"bell",note(t,m),g,(-.3,.3)[i%2]) for i,m in enumerate(M)]
        buzz=lambda t,g=.45: (add(t,"wood",196.,g,0.),add(t+.09,"wood",147.,g,0.)); thud=lambda t,g=1.,f=46.: add(t,"thud",f,g,0.); popw=lambda t,k=0,g=.34,p=0.: add(t,"wood",392.*2**(k/12),g,p)
        def typed(t,tx,step,g=.085,p=-.5): [fx(t+step*i,type_(i*7+len(tx)),g*(1. if q!=" " else .5),p) for i,q in enumerate(tx)]
        # ------------------------------------------------ the clock of every room: a tick a second, louder at the end, then the gong
        for n in range(1,10):
            a,b=CK[f"r{n}"]; N=int(round(b-a)); bells(a-.33,(79,84),.22,.06)
            for i in range(N): z=N-i; hot=z<=5; add(a+i,"tick",1500. if i%2==0 else 1180.,(.30 if not hot else .46+.07*(5-z)) if n<9 or hot else .20,.55); hot and add(a+i,"wood",660.+55*(5-z),.20+.05*(5-z),.5); hot and z<=3 and add(a+i+.5,"tick",1000.,.26,.5)
            fx(b-.01,gong_(),.30,.1); fx(b+.13,gong_(),.22,.1)
        # ------------------------------------------------ into the next room
        for n in range(2,10):
            a=st(f"r{n}")[0]; [(fx(a+.06+.2417*j,step_(j),.13*(1+.1*j),-.15),fx(a+.17+.2417*j,step_(j+5),.11*(1+.1*j),.15)) for j in range(4)]; fx(a+.78,creak_(.62,n),.085,.1); fx(a+1.05,whoosh_(1.0,220.,1700.,n),.16); fx(a+2.0,shimmer_(.7),.05); t0=W({2:"c1",3:"d1",4:"e1",5:"g1",6:"h1",7:"i1",8:"k1",9:"l1"}[n],"Room" if n<9 else "The last",-.05); popw(t0,n,.42,0.); popw(t0+.25,n+5,.32,0.)
            n not in(2,5) and typed(a+.16,NM20[n-1],.045)
        # ------------------------------------------------ the light goes out, the spot finds the fake, the frame comes off the wall
        TF={}
        def rev(n,stmp,tfix,treal,d0=0.,two=False):
            a,b=st(f"fix{n}"); fx(a-.02,SW_,.46); thud(a,1.,42.); fx(a+.05,alarm_(1.35),.060,.2); [fx(a+.10+.17*j,whoosh_(.24,500.,1500.,j+n),.12,(-.6,.6,-.3)[j]) for j in range(3)]; x=hang(n)[FAKE[n]][0]/960-1; fx(a+.50,SW_,.22,x); q=a+.62+d0; fx(q,CLI,.14,x*.6); fx(q+.02,whoosh_(.55,260.,1300.,n+20),.20,x*.3)
            fx(stmp+.09,ST_,.50,.15); thud(stmp+.11,1.2,44.); add(stmp+.11,"wood",170.,.30,.2); fx(tfix,zip_(n%3),.06,-.5); popw(tfix+.05,-3,.30,-.5)
            fx(treal,shimmer_(1.1),.13,.1); bells(treal,(67,72,76,79,84),.28,.055); e=b-.85; fx(e,whoosh_(.55,400.,2200.,n+30),.12,.3); fx(FIXE[n],type_(3),.16,.6); add(FIXE[n]+.01,"bell",note(b,79),.24,.6); add(FIXE[n]+.10,"bell",note(b,86),.20,.6); TF[n]=(stmp,treal)
        def acc(ta,tb,x=0.,good=True): popw(ta,-5,.40,x); popw(ta+.07,-1,.34,x); good and (bells(tb,(76,81,84),.26,.06),)
        # 1
        fx(-.02,SW_,.30); t=W("a1","Which",-.06); bells(t,(74,79,83),.28,.07); popw(t,3)
        t0=W("a3","green",-.05); t1=Z_("a3")+.05; rev(1,W("a2","Mexico",.30),t0-.35,t1+.10); [fx(t0-.05+.2094*j,stroke_(j),.24,(-.35,.05)[j%2]) for j in range(int((t1-t0)/.2094)+1)]; fx(t1+.02,whoosh_(.3,500.,200.,3),.07); fx(AT["a2"]-.05,OH,.05)
        # last night
        a,b=st("crime"); tn=W("b1","Last night",-.12); tr=W("b1","Nine rooms",-.10); tf=W("b1","in every room",-.05); fx(a,alarm_(max(.5,tn-a-.05)),.055,.2); fx(a-.05,whoosh_(.5,1500.,300.,8),.12); popw(W("b1","not the only",-.05),0,.5); thud(W("b1","not the only",-.05),.8); fx(tn,SW_,.42); thud(tn,1.,40.); fx(tn,wind_(tr-tn+.5,2,180.,620.),.055); L=tr-tn
        k=math.ceil(tn*11/PI)
        while k*PI/11<tr: q=(k*PI/11-tn)/L*3; i=int(q); v=q-i; fx(k*PI/11,step_(k),.13*math.sin(PI*min(1,max(0,v)))**.5,(2*v-1)*(1 if i%2==0 else -1)*.8); k+=1
        fx(tr-.03,SW_,.36); [add(tr+.10*j,"mar",note(tr,62+2*j),.34,j/4.5-.9) for j in range(9)]; [(add(tf+.07*j,"wood",300*2**(j/7),.34,j/4.5-.9),fx(tf+.07*j,SW_,.05,j/4.5-.9)) for j in range(9)]; popw(W("b1","one flag is a fake",-.05),-7,.5); thud(W("b1","one flag is a fake",-.05),.9)
        # the note
        a=st("note")[0]; fx(a+.02,paper_(.6,1),.28); fx(a+.05,whoosh_(.55,1400.,350.,4),.14); t0=AT["b3"]-.12; L=[q for ln in("THE FAKES","WILL TELL YOU","WHO I AM") for q in ln if q!=" "]; [fx(t0+.05*j,snip_(j),.20,(j%9)/4.5-.9) for j in range(len(L))]; fx(AT["b3"]-.45,whoosh_(.5,300.,900.,6),.10,.6)
        # the three
        for k,w,d,p in(("b4","Gut",-.15,-.5),("b6","Bob",-.12,0.),("b8","And me",-.15,.5)): t=W(k,w,d); fx(t,SW_,.48,p); thud(t,.9,48.); add(t+.05,"bell",note(t,69),.22,p)
        t=W("b8","one of us",-.08); [(popw(t+.12*i,(-5,-2,2)[i],.42,(-.5,0.,.5)[i]),) for i in range(3)]; t=W("b8","Find all",-.05); fx(t,whoosh_(.4,300.,1200.,5),.12); [add(t+.10+.075*i,"mar",note(t,65+2*i),.30,i/4-1) for i in range(9)]; t=W("b8","you will know",-.05); thud(t,1.,46.); bells(t,(69,74,77,81),.28,.06)
        for w,m in(("Guess",62),("Then",69)): t=W("b9",w,-.08); thud(t,1.1,46.); fx(t,TH,.4); bells(t,(m,m+5,m+9),.28,.05)
        # 2 the suns
        acc(W("c2","Uruguay",-.05),W("c3","real",-.05),-.3); ts=W("c4","Argentina",.05); tz=W("c4","Its sun",-.25); tr=W("c5","real flag",-.25); tl=W("c5","looks at you",-.05); tg=W("c6","math teacher",-.1); rev(2,ts,tr,tr+.62); fx(tz,slide_(300.,900.,.65,3.),.05); fx(tz+.75,cricket_(1.1),.06,.3); fx(tr,slide_(500.,1400.,.5,9.),.045); [fx(q-.03,blink_(),.16,(-.1,.1)[i%2]) for i,q in enumerate((tl+.15,tl+.55,tl+1.2,tg+.9))]; popw(tg,7,.4); fx(tg+.02,CLI,.10); fx(Z_("c6")-.25,slide_(900.,380.,.55,3.),.04)
        # 3 the diagonals
        ta=W("d2","Brunei",-.05); tu=W("d2","Everybody",-.05); acc(ta,W("d3","real",-.05)); fx(tu,slide_(330.,990.,.42),.06,-.3); fx(tu+1.1,slide_(990.,330.,.42),.07,.1); ts=W("d4","Trinidad",.25); tr=W("d4","go down",-.25); rev(3,ts,tr,tr+.62); fx(ts+.45,slide_(330.,880.,.45),.06); fx(tr,flip_(.58),.32); fx(tr+.65,slide_(880.,330.,.45),.06); buzz(W("d5","the real one",-.05),.30)
        # 4 the stars
        ta=W("e2","Forty-eight",-.05); popw(ta-.02,-5,.3); [(add(t,"mar",note(t,69+3*i),.36,-.1),popw(t,3*i,.34)) for i,t in enumerate((ta,W("e2","forty-nine",-.05),W("e2","fifty",-.05)))]; bells(W("e2","real",-.05),(76,81,84),.28,.06)
        ts=W("e3","Honduras",.05); tc=W("e3","Six",-.05); t6=AT["e5"]-.05; tg=AT["e6"]+.55; rev(4,ts,tg+.2,tg+1.02); [(add(tc+.11*i,"mar",note(tc,69+2*i),.34,(i%3-1)*.3),popw(tc+.11*i,2*i,.28,(i%3-1)*.3)) for i in range(6)]
        for i,w in enumerate(("Guatemala","El Salvador","Honduras","Nicaragua","Costa Rica")): t=W("e4",w,-.08); popw(t,i*2,.32,i/2-1); fx(t+.03,slide_(420.+60*i,1000.+120*i,.32,0.),.035,i/2-1); add(t+.35,"bell",note(t,74+2*i),.24,i/4-.5)
        fx(t6+.05,boing_(.5),.10,.1); buzz(t6+.35,.3); fx(tg-.60,whoosh_(.4,300.,900.,7),.12,.5); fx(tg,slide_(1300.,420.,.42,0.),.08,.3); fx(tg+.42,gulp_(1.),.50,.5); fx(tg+.42,nom_(230.),.3,.5); fx(tg+1.25,burp_(72.,.50),.22,.5)
        # the list
        a=st("list")[0]; fx(a-.05,paper_(.5,2),.20); [(typed(W("f1",q,-.10),q,.035,.15,-.2),fx(W("f1",q,.15),ST_,.16,.5),popw(W("f1",q,.15),i*2,.3,.5)) for i,q in enumerate(("Mexico","Argentina","Trinidad and Tobago","Honduras"))]; tj=W("f1","What do they",-.18); fx(tj,jumpy_(),.12,-.2); fx(tj,whoosh_(.34,300.,1500.,9),.16,-.4); thud(tj+.42,1.1,44.); fx(tj+.42,TH,.5); fx(tj+.44,squeak_(.16,700.),.05); t=W("f2","Next",-.05); popw(t,0,.5); thud(t,.9)
        # 5 the crosses
        tq=W("g3","a square",-.05); acc(W("g2","Switzerland",-.05),W("g3","real",-.05),.2); fx(W("g2","cut off",-.05),snip_(1),.24,.1); fx(W("g2","cut off",.18),snip_(2),.24,.3); [add(tq+.09*i,"bell",note(tq,84),.20,(-.2,.4)[i]) for i in(0,1)]; ts=W("g4","Denmark",.05); tl=W("g4","further",-.15); rev(5,ts,tl-.05,tl+.85); popw(W("g4","The cross",-.1),-5,.34); fx(tl,slide_(760.,420.,.75,0.),.055); fx(tl,whoosh_(.75,700.,350.,5),.12,-.2); t=W("g5","oldest",-.05); bells(t,(69,74,77),.28,.07); tn=W("g5","its neighbors",-.1); [add(tn+.25+.22*i,"mar",note(tn,67+3*i),.36,i/1.5-1) for i in range(4)]; t=W("g6","Call",-.05); fx(t,wail_(st("fix5")[1]-t+.15),.085,.2)
        # 6 the stripes
        ta=W("h2","Romania",-.05); tb=W("h3","both",-.05); acc(ta,tb,-.2); add(ta+.9,"mar",note(ta,76),.34,-.4); add(ta+1.12,"mar",note(ta,76),.34,.4); ts=W("h5","Ireland",.05); tr=W("h5","Green",-.1); ti=W("h5","Like this",-.05); rev(6,ts,tr,tr+.64); fx(tr,flip_(.60),.32); fx(ti+.33,whoosh_(.3,400.,1300.,12),.10,.6); popw(ti+.35,2,.36,.6); bells(ti+.75,(74,74),.28,.14)
        # 7 the zoo
        tm=W("i2","Who puts",-.15); acc(W("i2","Andorra",-.05),W("i3","does",-.1),-.3); fx(tm,slide_(420.,1050.,.30,0.),.045,-.3); fx(tm+.30,cowbell_(),.11,-.3); fx(Z_("i3")+.12,moo_(),.13,-.3); fx(Z_("i3")+1.25,cowbell_(),.06,-.4)
        ts=W("i4","Dominica",.05); tz=W("i4","The parrot",-.25); tp=W("i5","Purple",-.15); rev(7,ts,tp-.1,tp+1.25); fx(tz,slide_(300.,900.,.65,3.),.05); fx(tz+.72,squawk_(0),.10); [fx(tp-.02+.2244*j,stroke_(j+9),.24,(-.15,.15)[j%2]) for j in range(6)]; fx(tp+1.42,squawk_(1),.15,.1); fx(tp+1.78,squawk_(2),.13,-.1); fx(Z_("i6")-.35,slide_(900.,380.,.55,3.),.04); buzz(AT["i6"]-.05,.3)
        # who did it?
        a=st("vote")[0]; fx(a,SW_,.40); thud(a,1.,44.); [(popw(W("j1",w,-.06),2*i,.46,(i-1)*.5),fx(W("j1",w,-.08),SW_,.30,(i-1)*.5),add(W("j1",w,-.04),"bell",note(a,69+5*i),.30,(i-1)*.5)) for i,w in enumerate(("A:","B:","Or C"))]
        for sc,q0,q1 in T_["ASK"]: bells(q0-.33,(74,79),.24,.06); [(add(q0+i,"wood",660.,.50,0.),add(q0+i,"tick",1500.,.45,0.),add(q0+i+.5,"tick",1000.,.22,0.)) for i in range(int(round(q1-q0)))]; fx(q1,gong_(),.24); fx(q1+.02,SW_,.3)
        t=W("j2","It was Bob",-.05); thud(t,.9); popw(t,-5,.44,.5); popw(W("j2","Bob eats",-.05),0,.36,.5); buzz(AT["j4"]-.06,.26)
        # 8 Europe
        acc(W("k2","Cyprus",-.05),W("k3","Cyprus",-.05),.3); t=W("k4","A hint",-.1); bells(t,(75,79),.26,.08); t=W("k4","Two of these",-.05); [add(t+.16*i,"bell",note(t,82),.32,(-.5,.5)[i]) for i in(0,1)]
        ti=W("k5","Iceland",-.05); tf=W("k5","But one",-.45)-st("fix8")[0]-.62; tc=W("k6","a red cross",-.15); rev(8,ti+.1,tc-.15,tc+.95,tf); popw(st("fix8")[0]+.62+tf+.45,2,.34,.6); fx(tc,slide_(360.,1100.,.45,5.),.05); fx(tc+.45,slide_(1100.,520.,.45,5.),.05); fx(tc,whoosh_(.9,500.,1500.,15),.14)
        # 9 the world
        acc(W("l2","Nepal",-.05),W("l3","real",-.05),.1); t=W("l4","it's red",-.1); fx(t-.2,whoosh_(.6,1800.,300.,16),.16); popw(t,0,.44); t=W("l5","listen",-.1); bells(t,(76,81,84),.28,.10)
        ts=W("l7","Türkiye",.05); tr=W("l7","open",-.15); rev(9,ts,tr-.05,tr+1.05); fx(tr,slide_(360.,1000.,1.0,2.),.055); fx(tr+.05,shimmer_(1.0),.09); t=W("l8","Turkish",-.05); thud(t,.9)
        # the answer
        a=st("board")[0]; fx(a-.05,paper_(.5,3),.20); popw(W("m1","who did it",-.05),0,.3); fx(AT["m2"]-.6,whoosh_(.5,300.,900.,17),.12,.6); a=st("read")[0]; D_=(62,65,69,72,74,77,81,84,86)
        for i in range(9): t=a+.25+.30*i; add(t,"bell",NP.hz(D_[i]),.42,(i%3-1)*.3); add(t,"mar",NP.hz(D_[i]-12),.44,0.); thud(t,.45+.07*i,60.-2*i); fx(t,type_(i),.20,-.4)
        tf=a+.25+2.7+.25; fx(tf,whoosh_(1.1,200.,1900.,18),.30); [fx(tf+.045*i,snip_(i),.12,(i%5)/2.5-1) for i in range(9)]; tb=tf+1.05; fx(tb,SUB,.60); thud(tb,1.5,40.); fx(tb,TH,.8); fx(tb+.02,ST_,.30); fx(AT["m3"]-.05,OH,.10)
        a=st("guilty")[0]; fx(a-.02,SW_,.5); fx(a+.45,YE[1],.20); fx(a+.45,shimmer_(1.1),.10); bells(a+.45,(69,74,77,81,86),.30,.06); buzz(AT["m5"]-.05,.34); t6=W("m6","I said",-.05); fx(t6-.12,rewind_(.42),.16); tk=W("m6","one of us",.3); popw(tk,7,.5,.3); bells(tk,(77,81,86),.34,.06); t7=AT["m7"]-.10; fx(t7-.1,whoosh_(.35,1200.,300.,19),.10)
        for w,m in(("guess first",62),("then check",69)): t=W("m7",w,-.05); thud(t,1.1,46.); fx(t,TH,.4); bells(t,(m,m+5,m+9),.28,.05)
        a=st("music")[0]; fx(a-.02,whoosh_(.5,1300.,300.,20),.14); bells(W("m8","The music",-.15),(69,74,77,81),.28,.07); [popw(snip0()+SNIP*(n-1)-.04,n,.30,((n-1)%3-1)*.6) for n in range(1,10)]; fx(AT["m9"]-.05,OH,.08); fx(AT["m10"]-.4,whoosh_(.4,300.,800.,21),.09,.5)
        # the tenth flag
        tc=W("n1","Case closed",-.05); fx(tc+.09,ST_,.60); thud(tc+.11,1.4,42.); fx(tc+.10,YE[0],.20); fx(tc,shimmer_(1.1),.10); bells(tc+.12,(69,74,77,81,86),.30,.055); fx(AT["n2"]-.55,whoosh_(.5,300.,900.,22),.12,.6); fx(AT["n3"]-.34,scratch_(),.26); t=AT["n3"]+.75; fx(t,whoosh_(1.4,180.,700.,23),.16); fx(t+1.5,cricket_(.9),.05,.4)
        t=W("n4","It's not a fake",-.05); popw(t,5,.5); bells(t,(74,79,83),.26,.06); ty=W("n4","It was the real",-.1); thud(ty,1.,44.); bells(W("n4","exactly",-.05),(69,74,77),.26,.08); t=W("n5","So, what",-.1); fx(t,whoosh_(1.2,200.,900.,24),.12); popw(t+.1,0,.5); bells(t+.1,(74,77,81),.28,.09); bells(W("n5","Tell us",-.05),(77,81),.24,.07)
        t=AT["n6"]-.45; fx(t,whoosh_(.45,300.,1000.,25),.14,.6); te=W("n6","Or I eat",.1); fx(te,CLI,.20,.3); fx(te+.16,CLI,.16,.7); fx(te+.95,growl_(.8),.24,.5); fx(st("bye")[1]-.62,crunch_(1.,np.random.default_rng(4)),.40,.4); fx(st("bye")[1]-.62,nom_(170.),.34,.4)
        return E
    def track(s,out):
        s.fx=[]; s.UI=[]; s.VG={k:g for k,g in json.load(open(HX+"/gain.json")).items()} if os.path.exists(HX+"/gain.json") else {}; return super().track(out)
    def noises(s,n):
        x=np.zeros((n+14*SR_,2),np.float32)
        for t,y,g,p in s.fx:
            i=int(t*SR_); y=y[-i:] if i<0 else y; i=max(0,i); m=min(len(y),len(x)-i)
            if m>0: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-p)/2)*1.414*.62; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+p)/2)*1.414*.62
        return x[:n]
    def tunes(s):
        """(start, events, length, loudness, [(second of the film, share)…]) of everything that is not the trio"""
        O=[]; c=lambda n: CK[f"r{n}"]; A=lambda n: st(f"r{n}")[0]; E,L=NP.hat(c(1)[1]/50.); e=c(1)[1]/50.; intro=[z for h in range(4) for z in (([(h*e,"pizz",(43 if h==0 else 38,.3),.105,0.),(h*e,"k",(),.040,0.)] if h in(0,3) else [(h*e+.006*i,"gtr",(m,.1),.030,(-.3,0.,.3)[i]) for i,m in enumerate((62,67,71))]))]
        O.append((0.,intro+[(t+4*e,*z) for t,*z in E],c(1)[1],1.,[(0.,.95),(Z_("a1"),.95),(Z_("a1")+.15,1.15),(c(1)[1]+.25,1.15)]))
        for n in range(2,10):
            a=A(n); E,L=NP.prom(n); O.append((a,E,L,.95,[(a,1.)])); t0=a+2.0; T=c(n)[1]-t0
            if n==6: k=round((t0-.05+2*PI/6.1/3)/(PI/6.1)); q=PI/6.1/3; t0=k*PI/6.1-2*q; E,L=NP.jig(q)
            else: E,L={2:lambda: NP.tango(T/(4*7+2.6)),3:lambda: NP.calypso(T/31.),4:lambda: NP.punta(T),5:lambda: NP.dannebrog(T/31.4),7:lambda: NP.jing(T/31.6),8:lambda: NP.island(T/31.),9:lambda: NP.march(T)}[n]()
            E=[z for z in E if t0+z[0]<c(n)[1]-.04]; G=[(t0,.95),(c(n)[0]-.1,.95),(c(n)[0]+.3,1.10),(c(n)[1],1.10)]
            if n==6: G=[(t0,.95),(AT["h4"]-1.4,1.05),(AT["h4"]-1.0,1.45),(c(n)[1],1.45)]
            if n==9: G=[(t0,.80),(c(n)[0]+.3,.90),(W("l5","listen",-.2),1.0),(W("l5","listen",.2),1.35),(c(n)[1],1.45)]
            O.append((t0,E,T+.9,1.,G))
        a=AT["l8"]-.05; b=st("fix9")[1]; E,_=NP.march(.30*81,1.); O.append((a,NP.cut(E,0.,b-a),b-a,1.,[(a,.9),(Z_("l8"),.9),(Z_("l8")+.1,1.2)]))
        for n,E in NP.snips(SNIP).items(): a=snip0()+(n-1)*SNIP; O.append((a,E,SNIP,1.15,[(a-.01,0.),(a,1.),(a+SNIP-.06,1.),(a+SNIP+.02,0.)]))
        for n in range(1,10): a=s.STMP[n]+.02; O.append((a-.32,NP.sting(n%2),1.6,.80,[(a-.32,1.)]))
        tb=st("read")[0]+.25+2.7+.25+1.05; O.append((tb-.32,NP.sting(1),2.,1.35,[(tb-.32,1.)])); return O
    def bed(s,n):
        X=np.zeros((n,2),np.float32); tk=lambda V,m,i0: np.interp((np.arange(m)+i0)/SR_,[a for a,_ in V],[v for _,v in V]).astype(np.float32)[:,None]
        s.STMP={1:W("a2","Mexico",.30),2:W("c4","Argentina",.05),3:W("d4","Trinidad",.25),4:W("e3","Honduras",.05),5:W("g4","Denmark",.05),6:W("h5","Ireland",.05),7:W("i4","Dominica",.05),8:W("k5","Iceland",.05),9:W("l7","Türkiye",.05)}
        for a,E,L,g,V in s.tunes():
            y=NP.render(L+1.2,[(E,[(0.,1.)])]); q=np.array([(y[i:i+4800]**2).mean() for i in range(0,int(L*SR_),4800)]); r=math.sqrt(float(np.sort(q)[len(q)//3:].mean())); i=int(round(a*SR_)); y=y[-i:] if i<0 else y; i=max(0,i); m=min(len(y),n-i); m>0 and X.__setitem__(slice(i,i+m),X[i:i+m]+y[:m]*(.072*g/r)*tk(V,m,i))
        # the trio plays the whole time, we only hear it outside of the rooms
        M=[(0.,0.)]; at=lambda t,v: M.append((t,v)); LO,MID,HI=.62,.90,1.10; off=lambda t,d=.05: (at(t-d,M[-1][1]),at(t,0.)); on=lambda t,v,d=.06: (at(t-d,M[-1][1]),at(t,v))
        for i in range(1,10):
            a,b=st(f"fix{i}"); on(s.STMP[i]+.45,LO,.35)
            if i==9: off(AT["l8"]-.10,.2)
            nx={1:None,4:None,7:None,9:None}.get(i,0); nx==0 and off(b-.02,.05)
            if i==1:
                on(st("crime")[0]+.02,MID); tn=W("b1","Last night",-.12); off(tn,.05); on(W("b1","Nine rooms",-.10),MID); off(AT["b3"]-.35,.3); on(st("trio")[0]+.1,LO+.1); on(W("b8","Find all",-.05),MID); on(st("title")[0],HI); off(Z_("b9")+.42,.06)
            elif i==4: q=AT["e5"]-.1; off(q,.05); on(AT["e6"]+.9,LO); on(st("list")[0],MID); off(st("s5")[0] if False else st("r5")[0]-.02,.05)
            elif i==7: q=AT["i6"]-.1; off(q,.05); on(st("vote")[0]+.02,LO+.12); off(st("r8")[0]-.02,.05)
        on(st("board")[0]+.02,MID); off(AT["m2"]-.15,.2); on(AT["m4"]-.2,MID); off(st("music")[0]-.02,.05); on(st("music")[0]+.02,LO); off(Z_("m8")+.05,.15); on(AT["m9"]+.35,LO,.3); on(st("closed")[0]+.02,MID); off(AT["n2"]-.10,.25); on(AT["n4"]-.1,LO); on(st("bye")[0],MID); off(st("bye")[1]-.75,.08)
        E,_=NP.noir(s.total-.5); g0,g1=st("guilty"); k0=int(math.floor(g0*2))/2.; B=[]; 
        for a,b,v in((AT["m4"]-.2,g1-.05,1.),(st("closed")[0],AT["n2"]-.3,1.),(st("title")[0],Z_("b9")+.4,.9)):
            z=math.floor(a*2)/2.; H,_=NP.brass(b-z,.50,int(z/2)%4); B+=[(z+t,i,ar,g*v,p) for t,i,ar,g,p in H if z+t>=a-.02]
        y=NP.render(s.total,[(E,M),(B,[(0.,1.)])])[:n]; q=np.array([(y[i:i+4800]**2).mean() for i in range(0,n,4800)]); r=math.sqrt(float(np.sort(q[q>1e-7])[len(q[q>1e-7])//3:].mean())); X[:len(y)]+=y*(.052/r)
        e=st("bye")[1]; F=[(0.,"bass",(38,1.3),.14,0.),(0.,"vib",(74,1.4),.07,.2),(0.,"vib",(77,1.4),.05,.3),(0.,"vib",(81,1.4),.05,.1),(0.,"piano",(62,.8),.05,-.2),(0.,"piano",(69,.8),.05,.2),(0.,"ride",(1,),.03,.3),(0.,"k",(),.06,0.)]; a=e-1.25; y=NP.render(1.3,[(F,[(0.,1.)])]); i=int(a*SR_); m=min(len(y),n-i); X[i:i+m]+=y[:m]*.5; f=int(.25*SR_); X[-f:]*=np.linspace(1,0,f,dtype=np.float32)[:,None]
        rg=np.random.default_rng(1); air=np.stack([np.tile(bpf(rg.normal(size=12*SR_),90,480),n//(12*SR_)+1)[:n] for _ in(0,1)],1); u=np.arange(n)/SR_; air=(air*(.0052+.0016*np.sin(math.tau*.07*u))[:,None]*np.minimum(1,np.minimum(u/.3,(s.total-u)/.4)).clip(0)[:,None]).astype(np.float32)      # a big empty building at night: never complete silence
        return np.tanh(X*2.2)/2.2+air+s.noises(n)
    def extra_sound(s): return s.sounds()
def jumpy_(): u=tt_(.24); f=260*3.0**(u/.24); p=np.cumsum(f)/SR_; return ((np.where(p%1<.25,1,-1)*.25+np.sin(math.tau*p)*.45)*env(u,.24,.005,.06)).astype(np.float32)
