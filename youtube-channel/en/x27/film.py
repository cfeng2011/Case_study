"""One bagel, one cut: what comes out when the knife turns on its way around? One film, one clock."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from saga import *
import tune
T_=json.load(open(D+"/times.json")); SH={n:(a,b) for n,a,b in T_["SHOTS"]}; AT=T_["AT"]; GU=[g for g,_ in T_["GUESS"]]
def size_(s,f): return sum(tw(p,f) for p in s.split("*"))
class Bagels(Saga):
    AT=T_["AT"]; END=T_["END"]; SHOTS=T_["SHOTS"]
    BEATS=dict(cut1=("q","And now"),too=("a2","This one"),knot=("a2","It's tied"),this=("a2","And this one"),star=("a2","One cut, and"),nog=("a3","There's no"),turns=("a3","The knife just"),how=("a3","So how weird"),guess=("a3","Guess first"),
        go0=("b1","The knife goes"),half0=("b1","Two halves"),apart=("b1","and they come"),boring=("b1","Boring"),slow=("b2","But on the"),halfturn=("b2","half a turn"),many=("b2","How many"),one=("b3","Just one"),ball_=("b3","Follow the"),once=("b3","Once around"),other=("b3","and it's on"),twice=("b3","Twice around"),home=("b3","and it's back"),all1=("b3","So it's all"),
        full=("c1","This time"),now1=("c1","What do you"),two1=("c2","Two pieces"),leave=("c2","But now"),through=("c2","Each ring"),real_=("c2","And yes"),
        oneh=("d1","One and a half"),isit=("d1","So, is it"),one2=("d2","One."),look2=("d2","But look"),knot2=("d2","It's a knot"),tre=("d2","It's called"),simple=("d2","and it's the simplest"),pull=("d2","You can pull"),never=("d2","It never"),
        rule=("e1","So here's"),whole_=("e1","Whole turns"),halfm=("e1","Half a turn"),two2=("e2","Two turns"),hold2=("e2","but now they"),tah=("e2","Two and a half"),five=("e2","a star"),thh=("e3","Three and a half"),seven=("e3","seven points"),sohow=("e3","So how many"),tenh=("e3","ten and a half"),tw1=("e4","Twenty-one"),still=("e4","Still one bagel"),still2=("e4","Still one cut"),
        knives2=("f1","now two"),cross=("f1","crossed like"),fgo=("f1","They go"),manyr=("f1","How many"),four=("f2","Four"),chain=("f2","And it's not"),every=("f2","Every ring"),three=("f3","And with three"),six=("f3","Six rings"),five5=("f3","And every one"),
        blades=("g1","a knife with"),ylet=("g1","like the letter"),thirds=("g1","It only makes"),out3=("g1","What comes out"),times3=("g1","goes around three"),newl=("g2","It looks like"),watch=("g2","But watch"),again=("g3","It's the trefoil"),diff=("g3","Two totally"),same=("g3","and they hide"),
        everyk=("h1","So can you"),sailors=("h1","Here's one"),fig8=("h1","the figure eight"),which=("h1","Which cut"),none_=("h2","None"),many2=("h2","Use as many"),turn2=("h2","and turn them"),nev2=("h2","It never"),skin=("h3","All the bagel"),without=("h3","without ever"),doesnt=("h3","This one"),
        also2=("i1","This also"),y2013=("i1","In 2013"),tworings=("i1","two linked rings"),trefw=("i1","and the trefoil"),inside=("i2","And it's happening"),ringd=("i2","Most bacteria"),copy=("i2","When they copy"),linkd=("i2","And the rings"),split=("i2","So the bacterium"),sci=("i3","Its solution"),cutr=("i3","They cut"),pullo=("i3","pull the other"),glue=("i3","and glue"),anti=("i4","Some antibiotics"),jam=("i4","by jamming"),stuck=("i4","And then"),
        so1=("j1","one bagel"),onecut=("j1","one cut"),onefull=("j1","one full turn"),rings2=("j1","Two rings"),howm=("j2","How many"),tell=("j2","Tell me"),there=("j2","there's a new"))
    # ---- pieces
    def rich(s,c,L,x,y,f,a=1.,col="#FFFFFF"):
        X=x-size_(L,f)/2
        for i,p in enumerate(L.split("*")):
            if p: text(c,p,X,y,f,YEL if i%2 else col,a,800,"l",out=10); X+=tw(p,f)
    def line(s,c,t,t0,t1,L,y=985,f=78,x=960):
        """a big line at the bottom (or at y)"""
        a=sm(t,t0,.18)*(1-sm(t,t1-.18,.18)); z=.90+.10*pop(t,t0,.32)
        if a>0: f=min(f,f*1500/max(1,size_(L,f))); c.save(); c.translate(x,y); c.scale(z,z); s.rich(c,L,0,0,f,a); c.restore()
    def panel(s,c,x,w,g,label,val,col=YEL,bump=1.,dial=None,h=150):
        """a dark card at the top: a word, a number below; dial: how far the knife has turned (in turns), total"""
        if g<=.01: return
        c.save(); c.translate(x,36+h/2); c.scale(g,g); rr(c,-w/2+5,-h/2+7,w,h,36,"#000000",.28); rr(c,-w/2,-h/2,w,h,36,"#0B142B",.88); X=0
        if dial is not None:
            u,m,n=dial; cx=-w/2+78; X=62; c.drawCircle(cx,0,54,P("#22315C")); p=skia.Paint(Color=C4("#FFE14A"),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=11,StrokeCap=skia.Paint.kRound_Cap); full=int(u+1e-6); path=skia.Path(); path.addArc(skia.Rect.MakeLTRB(cx-54,-54,cx+54,54),-90,min(359.9,360*(u if full<1 else 1.))); u>.004 and c.drawPath(path,p); c.save(); c.translate(cx,0); c.rotate(360*u)
            for j in range(max(1,n//2) if n!=3 else 3): c.save(); c.rotate((360/n*j) if n!=3 else 120*j); (rr(c,-4,-42 if n!=3 else -40,8,84 if n!=3 else 40,4,"#E6ECF4"),rr(c,-8,-46,16,26,6,"#B0713A") if (j==0 or n!=3) else None); c.restore()
            c.restore()
        text(c,label,X,-30,32,"#AFC6F5",1,800,"c"); c.save(); c.translate(X,38); c.scale(bump,bump); text(c,val,0,22 if len(val)<4 else 18,78 if len(val)<4 else 62,col,1,900,"c"); c.restore(); c.restore()
    def think(s,c,t):
        """the clock while people think"""
        for g0,T in T_["GUESS"]:
            u=t-g0
            if not -.2<u<T+.05: continue
            g=pop(u,-.2,.3)*(1-sm(u,T-.12,.14)); x,y,r=1690,850,104; c.save(); c.translate(x,y); c.scale(max(.01,g),max(.01,g)); c.drawCircle(0,0,r+14,P("#050A18",.80)); c.drawCircle(0,0,r,P("#33467F",1,18)); p=skia.Path(); p.addArc(skia.Rect.MakeLTRB(-r,-r,r,r),-90,-360*(1-max(0,u)/T)); c.drawPath(p,P(YEL if u<T-1 else RED,1,18)); m=max(1,math.ceil(T-max(0,u)-1e-6)); f=max(0,u)%1; text(c,str(m),0,42,120*(1+.15*max(0,1-f*5)),"#FFFFFF",1,900,"c"); text(c,"your guess?",0,r+74,44,"#FFFFFF",1,800,"c",out=9); c.restore()
    def hud(s,c,t):
        """turns of the knife on the left, what comes out on the right. (from, to, cut from, cut to, turns, text, rays, word, answer at, number)"""
        b=s.b; E=s.E
        for a,z,k0,k1,m,txt,n,word,at,val in E:
            g=pop(t,a,.3)*(1-sm(t,z-.2,.2))
            if g<=0: continue
            u=max(0.,min(1.,(t-k0)/max(.1,k1-k0))); u=u*u*(3-2*u)*.35+u*.65; kv=1. if n<4 else n//2; s.panel(c,232,392,g,"TURNS",txt if u>.02 or t>k0 else "0","#FFFFFF",1.,(u*m,m,n)); ok=t>=at; s.panel(c,1920-190,300,g*(1+.16*ok*math.exp(-(t-at)*4)*math.cos((t-at)*13)),word,val if ok else "?",YEL if ok else "#FFFFFF")
    def setup(s):
        b=s.b; h=AT; o=h["b2"]-.45
        s.E=[(b["go0"]-.3,o,b["go0"]+.15,b["half0"]-.25,0.,"0",2,"PIECES",b["half0"],"2"),
             (b["slow"]-.5,SH["sC"][0]-.1,b["slow"]+.25,GU[0]+.6,.5,"½",2,"PIECES",b["one"]+.15,"1"),
             (b["full"]-.3,SH["sD"][0]-.1,b["full"]+.35,GU[1]+.7,1.,"1",2,"PIECES",b["two1"]+.15,"2"),
             (b["oneh"]-.15,SH["sE"][0]-.1,b["oneh"]+.3,GU[2]+.8,1.5,"1½",2,"PIECES",b["one2"]+.15,"1"),
             (b["two2"]-.25,b["tah"]-.35,b["two2"]-.15,b["two2"]+.72,2.,"2",2,"PIECES",b["two2"]+1.15,"2"),
             (b["tah"]-.15,b["thh"]-.35,b["tah"]-.05,b["five"]-.10,2.5,"2½",2,"POINTS",b["five"]+.35,"5"),
             (b["thh"]-.15,b["sohow"]-.25,b["thh"]-.05,b["seven"]-.10,3.5,"3½",2,"POINTS",b["seven"]+.35,"7"),
             (b["sohow"]-.05,SH["sF"][0]-.1,b["sohow"]+.35,GU[3]+1.6,10.5,"10½",2,"POINTS",b["tw1"]+.15,"21"),
             (b["knives2"]-.1,b["three"]-.25,b["fgo"]-.05,GU[4]+.7,1.,"1",4,"RINGS",b["four"]+.15,"4"),
             (b["three"]-.10,SH["sG"][0]-.1,b["three"]+.1,b["six"]-.1,1.,"1",6,"RINGS",b["six"]+.15,"6"),
             (b["blades"]-.1,b["newl"]-.2,b["thirds"]+.1,b["out3"]-.10,2/3,"2/3",3,"PIECES",b["out3"]+.5,"1")]
    def __init__(s,d): super().__init__(d); s.setup()
    # ---- the film
    def draw(s,c,t):
        b=s.b; h=AT; L=lambda a,z,x,**k: s.line(c,t,a,z,x,**k); d=T_["DUR"]; end=lambda k: h[k]+d[k]
        L(1.0,b["too"]-.25,"*1 cut* = 2 linked rings"); L(b["knot"]-.05,b["this"]-.1,"*1 cut* = a knot"); L(b["star"]+.35,b["nog"]-.05,"*1 cut* = a star"); L(b["nog"]+.02,b["turns"]-.05,"No glue, no trick"); L(b["turns"],b["how"]-.05,"The knife *turns* on its way around"); L(b["how"],b["guess"]-.05,"How *weird* can it get?"); L(b["guess"],SH["sA"][1]-.15,"Guess first. *Then check.*")
        L(b["go0"],b["half0"]-.1,"The knife *doesn't turn*"); L(b["half0"]+.1,b["boring"]-.05,"*2 halves*. Breakfast!"); L(b["boring"],h["b2"]-.35,"Boring."); L(b["halfturn"],b["many"]-.05,"*Half a turn*"); L(b["many"],GU[0]+4.05,"How many *pieces*?"); L(b["one"]+.15,b["ball_"]-.05,"*Just 1 piece!*",f=96); L(b["once"],b["twice"]-.1,"once around: the *other side*"); L(b["twice"],b["all1"]-.05,"twice around: *back home*"); L(b["all1"],SH["sB"][1]-.15,"1 piece, *twice as long*")
        L(b["full"],b["now1"]-.05,"*1 full turn*"); L(b["now1"],GU[1]+4.05,"What do you get *now*?"); L(b["two1"]+.15,b["leave"]-.05,"*2 pieces* again"); L(b["leave"],b["through"]-.05,"But they *can't leave!*"); L(b["through"],b["real_"]-.05,"*2 linked rings*",f=92); L(b["real_"],SH["sC"][1]-.15,"It works with a *real bagel*")
        L(b["oneh"],b["isit"]-.05,"*1½ turns*"); L(b["isit"],GU[2]+3.05,"*1* piece, or *2*?"); L(b["one2"]+.15,b["knot2"]-.05,"*1 piece* ..."); L(b["knot2"],b["tre"]-.05,"It's a *KNOT!*",f=110); L(b["tre"],b["pull"]-.05,"the *trefoil*, the simplest knot"); L(b["pull"],SH["sD"][1]-.15,"It *never* comes undone")
        L(b["whole_"],b["halfm"]-.05,"Whole turns: *2 rings*"); L(b["halfm"],h["e2"]-.1,"Half a turn more: *1 piece*"); L(b["hold2"],b["tah"]-.1,"They hold on *twice*"); L(b["five"]+.1,h["e3"]-.1,"A star with *5 points*"); L(b["seven"]+.1,b["sohow"]-.05,"*7 points*"); L(b["sohow"],GU[3]+4.05,"10½ turns: how many *points*?"); L(b["tw1"]+.15,b["still"]-.05,"*21 points!*",f=110); L(b["still"],SH["sE"][1]-.15,"1 bagel, *1 cut*")
        L(b["knives2"],b["fgo"]-.05,"*2 knives*, like an X"); L(b["fgo"],b["manyr"]-.05,"once around, *1 full turn*"); L(b["manyr"],GU[4]+4.05,"How many *rings*?"); L(b["four"]+.15,b["chain"]-.05,"*4 rings!*",f=110); L(b["chain"],b["every"]-.05,"*Not* a chain:"); L(b["every"],h["f3"]-.1,"Each one goes through *all 3 others*"); L(b["three"],b["six"]-.05,"And with *3 knives*?"); L(b["six"]+.15,b["five5"]-.05,"*6 rings!*",f=110); L(b["five5"],SH["sF"][1]-.15,"Each one through *the other 5*")
        L(b["blades"],b["thirds"]-.05,"*3 blades*, like a Y"); L(b["thirds"],b["out3"]-.05,"2 thirds of a turn"); L(b["out3"]+.3,b["newl"]-.1,"1 piece, *3 times around*"); L(b["newl"],b["watch"]-.05,"Something *new*?"); L(b["watch"],b["again"]-.1,"Now pull it into *another shape* ..."); L(b["again"],b["diff"]-.05,"The *trefoil* again!",f=100); L(b["diff"],SH["sG"][1]-.15,"2 different cuts, *1 knot*")
        L(b["everyk"],b["sailors"]-.05,"*Every* knot?"); L(b["fig8"],b["which"]-.05,"the *figure eight* knot"); L(b["which"],GU[5]+4.05,"Which cut makes *this* one?"); L(b["none_"]+.05,b["many2"]-.05,"*None* of them!",f=110); L(b["many2"],b["nev2"]-.05,"more blades, more turns ..."); L(b["nev2"],h["h3"]-.1,"It *never* comes out"); L(b["skin"],b["doesnt"]-.05,"Bagel knots fit on a *donut's skin*"); L(b["doesnt"],SH["sH"][1]-.15,"This one *doesn't*")
        L(b["also2"],b["y2013"]-.05,"*Without* a bagel ..."); L(b["y2013"],b["tworings"]-.05,"2013: knots made of *water*"); L(b["tworings"],SH["sI"][1]-.15,"linked rings  +  the *trefoil*")
        L(b["ringd"],b["copy"]-.05,"a bacterium's DNA: *1 big ring*"); L(b["copy"],b["linkd"]-.05,"copied: *2 rings*"); L(b["linkd"],b["split"]-.05,"and they're *linked!*"); L(b["split"],h["i3"]-.1,"It *can't split*"); L(b["sci"],b["cutr"]-.05,"tiny *scissors*"); L(b["cutr"],b["pullo"]-.05,"*1.* cut"); L(b["pullo"],b["glue"]-.05,"*2.* pull through"); L(b["glue"],h["i4"]-.1,"*3.* glue"); L(b["anti"],b["stuck"]-.05,"Some *antibiotics* jam the scissors"); L(b["stuck"],SH["sJ"][1]-.15,"*Stuck.*",f=100)
        L(b["so1"],b["onecut"]-.02,"1 bagel"); L(b["onecut"],b["onefull"]-.02,"1 bagel, 1 cut"); L(b["onefull"],b["rings2"]-.05,"1 bagel, 1 cut, *1 full turn*"); L(b["rings2"],h["j2"]-.1,"*2 rings*, forever together"); L(b["howm"],b["there"]-.1,"How many did *your gut* get right?"); L(b["there"],s.total+1,"A *new puzzle* every day",y=880)
        g=pop(t,b["there"]+.9,.35)
        if g>0: c.save(); c.translate(960,985); z=g*(1+.05*max(0,math.sin((t-b["there"]-1.4)*5))*(t<b["there"]+3.5)); c.scale(z,z); rr(c,-200,-54,400,108,54,"#E5122B"); text(c,"Subscribe",0,22,64,"#FFFFFF",1,800,"c"); c.restore()
        for a_,z_,L_ in((b["y2013"]+.1,SH["sI"][1]-.2,"Rings of spinning water, made visible with tiny air bubbles. Kleckner & Irvine, University of Chicago, 2013"),(b["copy"],SH["sJ"][1]-.2,"Simplified picture. The real scissors are an enzyme, topoisomerase IV.")):
            g=sm(t,a_,.3)*(1-sm(t,z_-.3,.3)); g>0 and text(c,L_,960,1052,27,"#FFFFFF",.92*g,600,"c",out=5)
        s.more(c,t); s.hud(c,t); s.think(c,t)
    def more(s,c,t):
        b=s.b
        if b["tw1"]+.1<t<SH["sE"][1]:      # the points are counted
            k=max(0,min(21,int((t-b["tw1"]-.35)/.055)))
            for j in range(k): x,y=s.an(f"p{j}"); g=pop(t,b["tw1"]+.35+.055*j,.16); c.drawCircle(x,y,21*g,P("#0B142B")); c.drawCircle(x,y,16*g,P(YEL)); text(c,str(j+1),x,y+7,20*g+.1,"#0B142B",1,900,"c")
        for k,n,a,z in(("v",5,b["five"]+.30,b["thh"]-.3),("w",7,b["seven"]+.30,b["sohow"]-.25)):
            if a-.1<t<z:
                P_=[s.an(f"{k}{j}") for j in range(n)]; cx=sum(p[0] for p in P_)/n; cy=sum(p[1] for p in P_)/n
                for j,(x,y) in enumerate(sorted(P_,key=lambda p:(math.atan2(p[0]-cx,-(p[1]-cy))+.42)%math.tau)):
                    g=pop(t,a+.11*j,.22)*(1-sm(t,z-.15,.15))
                    if g>0: c.drawCircle(x,y,40*g,P("#0B142B")); c.drawCircle(x,y,33*g,P(YEL)); text(c,str(j+1),x,y+15*g,44*g+.1,"#0B142B",1,900,"c")
        if b["doesnt"]-.05<t<SH["sH"][1]:
            for k,ok,dy in(("dn",True,300),("f9",False,300)):
                g=pop(t,b["doesnt"]+(.05 if ok else .45),.3)
                if g>0: x,y=s.an(k); s.verdict(c,x,y-dy if False else y,g,ok)
        if b["many2"]<t<b["skin"]-.4:
            for i in range(8):
                g=pop(t,b["nev2"]-.15+.07*i,.25)*(1-sm(t,b["skin"]-.55,.15))
                if g>0: x,y=s.an(f"o{i}"); s.verdict(c,x,y,g*.62,False)
        if b["four"]<t<b["three"]:
            for j,col in enumerate(("#FFE14A","#FF8CC6","#7FD3FF","#8BEA8B")):
                g=pop(t,b["four"]+.35+.17*j,.25)*(1-sm(t,b["three"]-.3,.2))
                if g>0: x,y=s.an(f"n{j}"); c.drawCircle(x,y,40*g,P("#0B142B")); c.drawCircle(x,y,33*g,P(col)); text(c,str(j+1),x,y+15*g,44*g+.1,"#0B142B",1,900,"c")
    def verdict(s,c,x,y,g,ok):
        """a green tick or a red cross in a round badge"""
        c.save(); c.translate(x,y); c.scale(max(.01,g),max(.01,g)); c.drawCircle(4,6,72,P("#000000",.25)); c.drawCircle(0,0,72,P("#16A34A" if ok else "#E5122B")); q=skia.Paint(Color=C4("#FFFFFF"),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=19,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join); p=skia.Path()
        for L in (([(-33,4),(-9,28),(34,-25)],) if ok else ([(-27,-27),(27,27)],[(27,-27),(-27,27)])): p.moveTo(*L[0]); [p.lineTo(*z) for z in L[1:]]
        c.drawPath(p,q); c.restore()
    # ---- sound
    def sounds(s):
        b=s.b; E=[]
        for a,z,k0,k1,m,txt,n,word,at,val in s.E:
            N=max(6,min(40,int((k1-k0)/.16))); E+=[(k0+(k1-k0)*(i+.5)/N,"clack",1250. if i%2 else 1500.,.30,.6*math.sin(math.tau*i/N)) for i in range(N)]+[(at+.10*i,"bell",note(7+2*i),.24,-.2+.1*i) for i in range(4)]
        for g,T in T_["GUESS"]: E+=[(g+i,"tick",1700.,.45,0) for i in range(int(T))]
        for a in(.55,b["knot"]-.1,b["star"]+.3,b["half0"]-.1,b["one"]-.05,b["two1"]-.05,b["one2"]-.05,b["tw1"]-.05,b["four"]-.05): E+=[(a+.09*i,"soft",note(4+i),.30,0) for i in range(7)]
        E+=[(b["tw1"]+.35+.055*j,"mar",note(2+j%12+(j//12)*3),.24,-.5+.05*j) for j in range(21)]
        for a in(b["leave"]+.35,b["leave"]+1.0,b["pull"]+.2,b["pull"]+.95): E+=[(a,"wood",150.,.7,0)]
        for a,_ in SH.values(): E+=[(a+.45,"wood",120.,.5,0)]
        return E
    def track(s,out): b=s.b; s.UI=[(a,"whoosh") for a,_ in list(SH.values())[1:]]+[(b[k]+.1,"ding") for k in("half0","one","two1","knot2","five","seven","tw1","four","six","again","none_","glue","rings2")]+[(b[k]-.1,"whoosh") for k in("too","this","nog","watch")]; return super().track(out)
    def bed(s,n):
        X=[SH[k][0] for k in SH]+[s.total]; v=lambda *q: [(x+.01,y) for x,y in zip(X,q)]; dip=[g for g in GU]
        def duck(L): return L
        L=dict(pluck=v(.9,.55,.6,.6,.8,.7,.8,.5,.9,.7,.9,.7),bass=v(.6,.35,.5,.5,.8,.7,.8,.25,.9,.6,.8,.4),pad=v(.5,.4,.5,.6,.4,.6,.6,.9,1.1,.8,.6,.5),kick=v(.3,.0,.35,.35,.55,.5,.6,0,.5,.3,.5,.2),hat=v(.06,.0,.06,.06,.10,.08,.10,0,.08,.04,.08,.03),fast=v(0,0,0,0,.25,.15,.25,0,.3,0,0,0),drone=v(0,0,0,0,0,0,0,.5,.3,.3,0,0),rise=[(g+1.5,g+T+.1,.30) for g,T in T_["GUESS"]])
        x=tune.tune(s.total,2.4,L,[(b_,.6) for b_ in(s.b["one"],s.b["two1"],s.b["knot2"],s.b["tw1"],s.b["four"],s.b["again"],s.b["none_"])],key=lambda t: [q for q,(a,_) in enumerate(SH.values()) if a<=t][-1]%5)[:n]; x=np.pad(x,((0,n-len(x)),(0,0))); g=.050/max(1e-6,float(np.sqrt((x**2).mean()))); return np.tanh(x*g*2.6)/2.6
if __name__=="__main__": Bagels(D).cli()
