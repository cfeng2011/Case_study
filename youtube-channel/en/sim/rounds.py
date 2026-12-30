"""The simulation rounds. Each class: words (SAY), question, options, and how simulation time follows the narration.
Used twice with the same audio: as a Short of its own and as one round of the long quiz."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sims import *; from show import Round,CD,rich,Tm,tag
NUM=[("Two hundred forty","240"),("two hundred forty","240"),("Two hundred twenty","220"),("sixty thousand","60,000"),("ten thousand","10,000"),("Ten thousand","10,000"),("One thousand, one hundred and three","1,103"),("Three thousand, one hundred and forty-one","3,141"),("three hundred fourteen","314"),("thirty-one","31"),("three, one, four, one","3, 1, 4, 1"),("Twenty-three","23"),("three hundred seventy-four","374"),("Three percent","3%"),("nine seconds","9 seconds"),("five seconds","5 seconds"),("Ten seconds","10 seconds"),("seven seconds","7 seconds"),("eight seconds","8 seconds"),("forty-seven hundred","4,700"),("a quarter of a million","250,000"),("a billion","a billion"),("one kilo","1 kg"),("five centimeters","5 cm"),("a thousand","1,000"),("a hundred times","100 times"),("one and a half times","1.5 times")]
def label(c,s,x,y,sz,col=FG,a=1,sub=None):
    text(c,s,x,y,sz,col,a,800,"c",out=8); sub and text(c,sub,x,y+sz*.62,sz*.42,DIM if col==FG else col,a,600,"c",out=6)
class RFill(Round):
    name="Doubling"; ask="It's full after 10 seconds.\n*When was it half full?*"; opts=("5 seconds","8 seconds","9 seconds"); ans=2; opt_at="So when"; take="Nothing, nothing, *everything.*"; take_at=("x","That's doubling"); disp=NUM
    SAY=[("q","This ring is full. Ten seconds ago, it held one single ball. Every second, each ball split in two. So when was the ring half full?"),("a","After nine seconds. One second before the end, half of it was still empty."),("w","And after five seconds? Three percent."),("x","That's doubling. It looks like nothing, until it's everything.")]
    F=11.6
    def prep(s,left): s.sim=s.sim or Fill(); s.run=max(.8,9.28-left("q","Every second")-.1-CD); s.hold={"a":1.35,"x":.25,"y":1.0}
    def knots(s,T):
        r=T.at("q","Ten seconds",-.05); g=T.at("q","Every second"); w=T.at("w","after five",-.25); x=T.at("x","It looks"); z=T.at("x","until it's",-.1); f=T.stop("a")+.05
        return [(T.q,s.F-.3),(r,s.F),(r+1.15,0),(g,0),(T.ans,9.28),(f,9.985),(f+1.2,s.F-.4),(T.start("w"),s.F-.2),(w,s.F),(w+.8,5.02),(T.stop("w")+.2,5.6),(x,6.2),(z,7.6),(z+1.35,s.F-.45),(T.end,s.F-.3)]
    def over(s,c,t):
        u=s.u(t); n=int(s.sim.d["n"][s.sim.fr(u,len(s.sim.d["n"]))]); g=1+.12*max(0,1-(u%1)/.2)*(1<=u<11); label(c,f"{n:,}",540,500,150*g,FG,1); text(c,"ball" if n==1 else "balls",540,575,54,FG,1,600,out=6); k=min(10,int(u+.001)); text(c,f"after {k} s",540,660,58,YEL,1,800,out=6)
        a=e(t,s.T.ans+.1,.3)*(1-sm(t,s.T.stop("a")-.1,.12)); text(c,"HALF FULL",540,305,84,TEAL,a,out=8); a=e(t,s.T.at("w","Three percent"),.25)*(1-sm(t,s.T.start("x")-.1,.2)); text(c,"3% FULL",540,305,96,RED,a,out=8)
    def extra(s,T): return [(T.at("q","Ten seconds"),"whoosh"),(T.at("w","after five")-.2,"whoosh")]+([(T.at("y",p)-.1,"whoosh") for p in("Ten more seconds","Ten more, and")] if T.has("y") else [])
    MORE=(("y","And if nothing stops it? Ten more seconds, and you have over a million balls. Ten more, and it's a billion."),); more="+10 seconds: *× 1,024*"
    def shot(s,f):
        g=surf(1080,1080); f(g.getCanvas()); im=g.makeImageSnapshot(); return im.withDefaultMipmaps() if hasattr(im,"withDefaultMipmaps") else im
    def rings(s,c,u,im):
        """from one full ring (u=0) out to a ring filled with 1,024 of them (u=1)"""
        D=s.sim.d; X=D["X"][-1].astype(float); R=s.sim.R+7; r=s.sim.r; i0=int(np.argmin(np.hypot(*(X-540).T))); k0=R/r; k=k0**(1-u); w=(1/k-1/k0)/(1-1/k0); C_=X[i0]+(540-X[i0])*w; Q=(X-C_)*k+540; q=r*k; m=np.abs(Q-540).max(1)<560+q; R*k<4000 and c.drawCircle(*map(float,(540-C_)*k+540),R*k,P("#C9D4F5",.95,8*min(1.,k)))
        for x,y in Q[m]: z=540*q/R; c.drawImageRect(im,skia.Rect.MakeWH(1080,1080),skia.Rect.MakeXYWH(float(x)-z,float(y)-z,2*z,2*z),SM)
    def bonus(s,c,t):
        T=s.T
        if not hasattr(s,"im"): s.im=s.shot(lambda g:s.sim.draw(g,11.9)); s.im2=s.shot(lambda g:s.rings(g,1,s.im))
        a,b=T.at("y","Ten more seconds",.1),T.at("y","Ten more, and",.05); u,v=sm(t,a,2.3),sm(t,b,2.0); s.rings(c,v,s.im2) if v>0 else s.rings(c,u,s.im); k=int(10+10*u+10*v+.001); label(c,f"{2**k:,}",540,520,min(150,fit(f"{2**k:,}",150,800,960))); text(c,"balls",540,592,54,FG,1,600,out=6); text(c,f"after {k} s",540,676,58,YEL,1,800,out=6)
    def bonus_sound(s): T=s.T; return [(T.at("y",p,.1)+i*.115,"mar",note(4+i),.5,math.sin(i)*.5) for p in("Ten more seconds","Ten more, and") for i in range(18)]
class RHeart(Round):
    name="Times tables"; ask="Join every number to its\ndouble. *Which shape appears?*"; opts=("a star","a spiral","a heart"); ans=2; opt_at="What shape"; run=4.6; take="It's just the *2 times table.*"; take_at=("x","And you"); disp=NUM; hold={"w":.3,"x":.2,"y":.9}
    SAY=[("q","These are times tables. Put two hundred forty numbers on a circle, and join every number to its double: one to two, two to four, three to six. What shape appears?"),("a","A heart. Every single line is straight, but together they bend."),("w","Now try times three. Times four. Times five. And it never gets boring."),("x","And you thought times tables were dull.")]
    def prep(s,left): s.sim=s.sim or Heart()
    def knots(s,T): return [(T.q,0),(T.end,1)]
    def state(s,t):
        T=s.T; j=[T.at("q","one to two"),T.at("q","two to four"),T.at("q","three to six"),T.at("q","What shape")]; p=T.at("q","Put two",-.1)
        if t<p+.7: return 1-sm(t,p,.7),20+(t-T.q)*1.6
        if t<j[3]: k=sum(t>=q for q in j[:3])+0.
        elif t<T.go: k=3+(t-j[3])*7
        else: k0=3+(T.go-j[3])*7; k=k0+(240-k0)*sm(t,T.go,s.run)
        m=2+sum(sm(t,T.at("w",p,-.15),.7) for p in("three","four","five")); z=T.at("w","And it never"); v=(t-z)/(T.end-z); t>z and (m:=5+15*(.55*v+.45*v*v)); return min(240,k)/240,m
    def draw(s,c,t):
        T=s.T; k,m=s.state(t); n=240; put=T.at("q","Put two",-.1); dots=n*(1 if t<put+.45 else sm(t,put+.45,1.1)); R=478; c.save(); c.translate(540,530); c.scale(.965,.965); c.translate(-540,-540); an=lambda i:np.pi/2+2*np.pi*i/n; pt=lambda i:(540+490*math.cos(an(i)),540+490*math.sin(an(i))); s.sim.draw(c,0,m=m,upto=max(0,k))
        if dots<n-1: p=P("#0A0E1B",1,16); c.drawArc(skia.Rect.MakeXYWH(50,50,980,980),90+360*dots/n,360-360*dots/n,False,p)
        a=1-sm(t,T.go+.6,.6)
        if a>0 and t>put+1:
            for i,(x,y) in enumerate(((1,2),(2,4),(3,6))):
                g=e(t,T.at("q",("one to two","two to four","three to six")[i]),.25)
                if g>0: A,B=pt(x*7),pt(y*7); c.drawLine(*A,A[0]+(B[0]-A[0])*g,A[1]+(B[1]-A[1])*g,P(YEL,a,7)); [ (c.drawCircle(*q,9,P(YEL,a)),text(c,str(v),540+(q[0]-540)*.90,540+(q[1]-540)*.90+14,40,FG,a*g,out=5)) for q,v in((A,x),(B,y)) ]
        c.restore(); q=t>T.at("w","three",-.15) or t<put+.35; q and text(c,f"× {m:.0f}",540,560,120,FG,.95,out=9)
    def sound(s):
        T=s.T; o=[]; last=0; t0=T.at("q","one to two",-.1); p=T.at("q","Put two",-.1); o+=[(T.q+.02+i*.085,"mar",note(6+(i*5)%13),.26,math.sin(i)*.6) for i in range(int((p-T.q)/.085))]
        for f in range(int(T.q*60),int(T.ans*60)):
            k=int(s.state(f/60)[0]*240)
            if t0<f/60 and k>last and (k<30 or f%3==0): o.append((f/60,"mar",note(4+int(14*abs(math.sin(math.pi*k/240)))),.5 if k<30 else .36,math.sin(k*.13)*.6))
            last=max(last,k)
        z=T.at("w","And it never"); return o+[(T.at("w",p),"bell",note(8+i*2),.35,0) for i,p in enumerate(("three","four","five"))]+[(z+i*.085,"mar",note(6+(i*5)%13),.26,math.sin(i)*.6) for i in range(int((T.end-z)/.085))]
class REllipse(Round):
    name="One bounce"; ask="240 balls, one bounce.\n*Then where are they?*"; opts=("everywhere","back home","one point"); ans=2; opt_at="Then where"; run=3.6; take="Every path has *the same length.*"; take_at=("w","every path"); disp=NUM
    SAY=[("q","Two hundred forty balls start at one spot, all at the same speed, each in its own direction. They bounce once. Then where are they?"),("a","In one point. All of them, at the same instant."),("w","The wall is an ellipse. From one dot, to the wall, to the other dot, every path is exactly the same length."),("x","Some hospitals use it: a spark at one dot, and the kidney stone at the other.")]
    def prep(s,left): s.sim=s.sim or Ellipse(); s.M=2*s.sim.A/s.sim.k["v"]; s.hold={"x":.9,"y":1.9}
    def knots(s,T): M=s.M; b=T.at("w","From one"); x=T.at("x","a spark"); z=T.stop("x")+.05; return [(T.q,.02),(T.go,.62),(T.ans,M),(T.ans+.55,M+.02),(T.start("w")-.1,2*M-.02),(b-.02,2*M),(b,0),(T.stop("w"),M),(x-.02,M+.02),(x,0),(z,M),(T.end,M+.75)]
    def draw(s,c,t):
        T=s.T; u=s.u(t); E=s.sim; f=float(E.d["f"]); b=T.at("w","From one"); x=T.at("x","a spark"); paths=b<=t<T.start("x")-.05; stone=t>=T.start("x")-.05; z=T.stop("x")+.05; c.save(); c.translate(0,-20)
        if paths: X=E.d["X"]; i=E.fr(u,len(X)); c.save(); E_col=E.col.copy(); 
        E.draw(c,u)
        if paths:
            c.drawOval(skia.Rect.MakeXYWH(540-E.A,540-E.B,2*E.A,2*E.B),P("#0D1428",.72)); [c.drawCircle(540+q*f,540,9,P(FG)) for q in(-1,1)]
            for k,col in((52,YEL),(96,RED),(190,TEAL)):
                p=skia.Path(); p.moveTo(*(X[0,k]+540)); [p.lineTo(*(X[j,k]+540)) for j in range(2,i,2)]; p.lineTo(*(X[i,k]+540)); c.drawPath(p,P(col,.95,7)); balls(c,X[i,k][None]+540,15,int("FF"+col[1:],16))
            c.restore()
        if stone:
            g=max(0,t-z); r=np.random.default_rng(4); q=540+f
            if g<=0:
                p=skia.Path(); [ (p.moveTo if j==0 else p.lineTo)(q+34*(1+.18*math.sin(j*2.4))*math.cos(j*.785),540+34*(1+.18*math.cos(j*1.7))*math.sin(j*.785)) for j in range(8)]; p.close(); c.drawPath(p,P("#B9A98C")); c.drawPath(p,P("#6E6250",1,4))
            else: [c.drawCircle(float(q+a*g*260*k),float(540+b_*g*260*k+240*g*g),float(9*(1-min(1,g/1.1))+1),P("#B9A98C",1-min(1,g/1.2))) for a,b_,k in zip(r.normal(0,.7,26),r.normal(0,.7,26),r.uniform(.4,1.3,26))]
            text(c,"spark",540-f,615,40,YEL,e(t,x-.1,.3)); text(c,"stone",540+f,625,40,"#D8C8A8",e(t,T.at("x","and the kidney"),.3)*(1-sm(t,z,.2)))
        for q,p in((T.ans,1),(z,1)):
            g=(t-q)/.6; 0<=g<1 and (glow(c,540+f,540,260,YEL,.8*(1-g)),c.drawCircle(540+f,540,40+230*g,P(YEL,1-g,8)))
        c.restore()
    def sound(s): N=[q for q in s.sim.notes() if q[1]=="mar"]; T=s.T; return s.mapped(N)+[(z,"bell",f,.5,.6) for z in(T.ans,T.stop("x")+.05) for f in(440,660,880)]
class RJump(Round):
    name="Random jumps"; ask="Random corner, jump halfway,\nleave a dot. *What appears?*"; opts=("just noise","full triangle","a fractal"); ans=2; opt_at="What do"; run=7.; take="Random steps, *perfect order.*"; take_at=("w","So the holes"); disp=NUM
    SAY=[("q","Three corners. Pick one at random, jump halfway there, and leave a dot. Do that sixty thousand times. What do you get?"),("a","A fractal. It's pure chance, and still no dot ever lands in the holes."),("w","Every jump shrinks the whole picture into one of the three corners. So the holes get copied, too, over and over.")]
    def prep(s,left): s.sim=s.sim or Jump(); s.hold={"w":.7}
    def knots(s,T): return [(T.q,.25),(T.go,3.2),(T.ans,13.2),(T.stop("a"),14),(T.end,14)]
    def draw(s,c,t):
        T=s.T; w=T.start("w"); c.save(); c.translate(0,-20); c.translate(540,540); c.scale(.96,.96); c.translate(-540,-540)
        if t<w: s.sim.draw(c,s.u(t))
        else:   # three half-size copies slide out of the whole and back
            g=sm(t,T.at("w","shrinks",-.1),.9); q=T.at("w","So the holes",-.05); V=s.sim.d["V"]
            if t>=q: s.dive(c,(t-q)*.85)
            elif g<=0: s.sim.draw(c,14)
            else:
                for j in range(3): c.save(); z=1-.5*g; v=V[j]; c.translate(*map(float,v)); c.scale(z,z); c.translate(*map(float,-v)); s.sim.draw(c,14); c.restore()
        c.restore(); n=getattr(s.sim,"count",0); tag(c,f"{n:,}","dot" if n==1 else "dots",a=1-sm(t,w-.2,.2))
    def dive(s,c,p):
        """zoom into the top corner for ever: every doubling shows the same picture, so it can start over"""
        J=s.sim; X=J.d["x"]; k=J.d["k"]; kp=np.r_[k[:1],k[:-1]]; V=J.d["V"]; u=p%1; z=2**u; Y=V[0]+(X-V[0])*z; g=u*u*(3-2*u); C0=np.array([[(int(q)>>h)&255 for h in(16,8,0)] for q in J.C],float); top=k==0
        for j in range(3):
            for m,col,a in((top&(kp==j),C0[0]*(1-g)+C0[j]*g,1.),((k==j)&~top,C0[j],1-g)):
                q=Y[m&(Y[:,1]<1090)&(Y[:,0]>-10)&(Y[:,0]<1090)]
                if a<=.01 or not len(q): continue
                P_=skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(int(255*a),*map(int,col)),StrokeWidth=3.4+1.2*u); P_.setStrokeCap(skia.Paint.kRound_Cap); c.drawPoints(skia.Canvas.PointMode.kPoints_PointMode,[skia.Point(float(a_),float(b_)) for a_,b_ in q],P_)
class RClack(Round):
    name="Clacks"; ask="How many clacks\nat *1,000,000 kg?*"; opts=("1,000","3,141","10,000"); ans=1; opt_at="So what comes"; run=8.2; take="*3.141…* no circle in sight."; take_at=("a","That's pi"); disp=NUM
    SAY=[("q","A wall, a one kilo block, and another one sliding in. Same weight: three clacks. A hundred times heavier: thirty-one. Ten thousand times: three hundred fourteen. So what comes next, at a million?"),("a","Three thousand, one hundred and forty-one. Look at the digits: three, one, four, one. That's pi."),("w","There's no circle anywhere. Just two blocks, a wall, and perfect bounces. Every hundred times more weight gives you one more digit.")]
    RT=(1,100,10000,1000000)
    def prep(s,left): s.sims=getattr(s,"sims",None) or [Clack(ratio=r) for r in s.RT]; s.sim=s.sims[-1]; s.hold={"w":.5,"y":1.2}
    def tie(s,T):
        s.T=T; h=[T.at("q","Same weight"),T.at("q","A hundred times"),T.at("q","Ten thousand times"),T.at("q","So what comes")]; P_=[]
        ends=[T.at("q","three clacks",.25),T.at("q","thirty-one",.2),T.at("q","three hundred",.45)]
        for j in range(3): C_=s.sims[j]; a=(T.q if j==0 else h[j]-.12); b=ends[j]; l=float(C_.d["T"][-1]); f=float(C_.d["T"][1]); k=[(a,1.3),(b,l)] if j==0 else [(a,f-.5)]+s.pace(C_,a+.32,b,1); z=h[j+1]-.12; P_.append((j,k+[(z,l+(z-b)*1.3)]))
        C_=s.sim; Tm_=C_.d["T"]; a=h[3]-.12; go=T.go; hit=float(Tm_[1]); k=[(a,.9),(T.cd,1.2),(go,1.9)]+s.pace(C_,go+.75,T.ans,1.6); k.append((T.ans+3.2,float(Tm_[-1])+2.2)); k.append((T.end,float(Tm_[-1])+3.4)); P_.append((3,k)); s.P_=P_; s.K=k
    def pace(s,C_,a,b,pw):
        """video times for the hits: part of the time runs as in the simulation, the rest is shared out evenly over the hits, so that a thousand of them in a tenth of a second can be watched"""
        T=C_.d["T"][1:]; n=len(T); f=min(.55,.7*(b-a)/(T[-1]-T[0])); N=np.arange(n)/(n-1); w=np.where(N<.5,(2*N)**pw/2,1-(2-2*N)**pw/2); w=w if pw==1 else np.interp(N,(lambda x:x**3*(x*(6*x-15)+10)*.8+.2*x)(np.linspace(0,1,400)),np.linspace(0,1,400)); V=a+f*(T-T[0])+(b-a-f*(T[-1]-T[0]))*w; i=np.unique(np.r_[0:min(n,12),np.linspace(0,n-1,160).astype(int),max(0,n-14):n]); return [(float(V[q]),float(T[q])) for q in i]
    def seg(s,t):
        for j,k in reversed(s.P_):
            if t>=k[0][0] or j==0: s.K=k; return j,s.u(t)
    def draw(s,c,t):
        T=s.T; j,u=s.seg(t); C_=s.sims[j]; x2=C_.at(u)[1]; z=max(.5,min(1,1040/(C_.XW+x2+C_.W2))); c.save(); c.translate(0,860); c.scale(z,z); c.translate(0,-800); C_.draw(c,u); c.restore(); n=C_.at(u)[2]; pi=t>=T.at("a","That's pi",-.05); label(c,"3.141…" if pi else f"{n:,}",540,330,190 if j==3 else 170,YEL if pi else FG); text(c,"clacks" if n!=1 else "clack",540,398,50,DIM,1-sm(t,T.at("a","That's pi",-.2),.2),600)
        for i,q in enumerate(("× 1","× 100","× 10,000","× 1,000,000")):
            a=e(t,T.at("q",("Same weight","A hundred times","Ten thousand times","So what comes")[i]),.3); g=e(t,T.at("q",("three clacks","thirty-one","three hundred")[i],.15) if i<3 else T.q,.25); x=(105,325,590,890)[i]; text(c,q,x,72,38,DIM,a,600); text(c,("3","31","314","3,141" if t>=T.ans else "?")[i],x,136,62,YEL if i==3 and t<T.ans else TEAL,min(a,g))
    def sound(s):
        o=[]
        for j,k in s.P_:
            end=s.P_[j+1][1][0][0] if j<3 else 1e9; o+=[q for q in s.mapped(s.sims[j].notes(),k) if q[0]<end]
        return o
class RFlies(Round):
    name="Fireflies"; ask="See a flash? Blink a bit sooner.\n*What happens?*"; opts=("still chaos","waves","all as one"); ans=2; opt_at="What happens"; take="No leader. *No plan.*"; take_at=("a","No leader"); disp=NUM
    SAY=[("q","Two hundred twenty fireflies, each blinking to its own beat. There's just one rule: when you see a flash, blink a tiny bit sooner. What happens?"),("a","They all flash as one. No leader, no plan."),("w","Each of them only nudges the neighbors it can see. That's enough."),("x","Real fireflies do this too, every year, in the Great Smoky Mountains.")]
    def prep(s,left): s.sim=s.sim or Flies(); q=left("q","Two hundred"); s.S0=.6; s.run=16.217-s.S0-q-.1-CD+.02; s.hold={"x":.6,"y":1.4}
    def knots(s,T): F=s.sim.last[0]; z=T.q; return [(z,s.S0),(z+39,s.S0+39)]
    def draw(s,c,t): c.save(); c.translate(0,-30); s.sim.draw(c,s.u(t)); c.restore()
class RAnt(Round):
    name="The ant"; ask="2 rules, 10,000 steps.\n*What is the ant doing?*"; opts=("still a mess","a square","a road"); ans=2; opt_at="After ten"; run=7.5; take="Always? *Nobody can prove it.*"; take_at=("w","And nobody"); disp=NUM
    SAY=[("q","This ant knows two rules. Dark square: turn right. Yellow square: turn left. Each time, it flips the square and steps forward. After ten thousand steps, what is it doing?"),("a","It's building a road. Ten thousand steps of mess, and then it walks off in a straight line, forever."),("w","Every starting pattern anyone has tried ends in this road. And nobody can prove that it always will.")]
    def prep(s,left): s.sim=s.sim or Ant(); s.hold={"w":.6}
    def knots(s,T): return [(T.q,.02),(T.at("q","After ten"),1.6),(T.go,3.0),(T.ans,11.0),(T.stop("a"),14.4),(T.end,16)]
    def over(s,c,t): n=s.sim.count; tag(c,f"{n:,}","steps")
class RDomino(Round):
    name="Dominoes"; ask="Each domino is 1.5× bigger.\n*How many to beat the Eiffel Tower?*"; opts=("23","230","2,300"); ans=0; opt_at="How many"; run=8.; take="374 m, after *22 steps* of ×1.5"; take_at=("a","That last"); disp=NUM
    SAY=[("q","The first domino is five centimeters tall. Every next one is one and a half times bigger. How many until one is taller than the Eiffel Tower?"),("a","Twenty-three. That last one is three hundred seventy-four meters tall."),("w","And all it took was one little push. That's what growing by half does: small, small, small, enormous.")]
    def prep(s,left): s.sim=s.sim or Domino(); s.hold={"w":.5}
    def knots(s,T): t0=s.sim.d["t0"]; n=len(t0); a=T.go; b=T.ans; g=(b-a)/(n-1); return [(T.q,-.01),(a,-.01)]+[(a+g*(i+.0),float(t0[i])) for i in range(1,n)]+[(T.at("w","And all")+.3,float(t0[-1])+5.2),(T.at("w","enormous",-.1),float(s.sim.d["T"])),(T.end,float(s.sim.d["T"])+.4)]
    def cam(s,t):
        """from the first domino out to the Eiffel Tower while the question is asked, back to the first one for the push"""
        T=s.T; a=T.at("q","Every next"); b=T.at("q","How many",.15); e_=T.at("q","Eiffel",.25); g=T.at("w","enormous",.75)
        if t>T.ans: return 22*(1-sm(t,g,1.15))
        return 2.6*sm(t,a,b-a-.1)+19.4*sm(t,b,e_-b)-22*sm(t,T.go-1.15,.95)
    def draw(s,c,t):
        T=s.T; a=t<T.go+.05; z=T.at("w","enormous",.7); s.sim.draw(c,s.u(t),cam=s.cam(t) if a or t>z else None,names=1 if a else e(t,T.ans,.5)); h=s.sim.d["h"]
        if a:
            q=1-e(t,T.at("q","Every next",-.1),.25); text(c,"5 cm",150,765,84,YEL,q); [c.drawLine(a_,b_,c_,d_,P(YEL,q,7)) for a_,b_,c_,d_ in((290,592,290,878),(270,592,310,592),(270,878,310,878))]
            for i in range(3): g=pop(t,T.at("q","Every next",.35+.42*i),.3)*(1-sm(t,T.at("q","How many"),.3)); g>0 and text(c,"×1.5",540,330,120*g,YEL,1) if i==0 else None
            g=pop(t,T.at("q","Eiffel",.3),.35)*(1-sm(t,T.go-1.2,.25)); g>0 and text(c,"?",800,470,330*g,YEL,1,800,"c",10)
        d=(t-T.go)/.12; z=e(t,T.go-.75,.45)*(1-sm(t,T.go+.18,.25))      # a finger gives the push
        if z>0: k=287; X0=430-.3*.05*287/.0576; x=-330+z*(X0+330-6)+16*max(0,min(1,d)); rr(c,x-420,592,420,74,37,"#F2B28C"); rr(c,x-46,600,34,30,13,"#FFE0CE")
        s.over(c,t)
    def sound(s):
        T=s.T; o=s.mapped(s.sim.notes()); a=T.at("q","How many",.15); b=T.at("q","Eiffel",.25); return [q for q in o if q[0]>=T.go-.05]+[(a+(b-a)*i/19,"mar",note(2+i),.4,-.5+i/19) for i in range(20)]+[(T.go-1.1+.05*i,"mar",note(20-i),.25,0) for i in range(18)]
    def over(s,c,t):
        T=s.T; u=s.u(t); n=s.sim.now(u) if t>=T.go else 0; h=s.sim.d["h"]; H=float(h[max(0,n-1)]); lab=f"{H*100:.0f} cm" if H<1 else f"{H:.1f} m" if H<10 else f"{H:,.0f} m"; tag(c,f"#{max(1,n)}",lab+" tall",YEL,e(t,T.go,.2)*(1-sm(t,T.at("w","enormous",.7),.25)))
class RSand(Round):
    name="Sandpile"; ask="1 rule, 262,144 grains.\n*What does the pile look like?*"; opts=("a round heap","a square","a carpet"); ans=2; opt_at="What does"; run=7.; take="1 rule, *1.2 billion* topples"; take_at=("a","One rule"); disp=NUM
    SAY=[("q","Drop sand on one square. With four grains, it topples, and each neighbor gets one. Now drop a quarter of a million grains. What does the pile look like?"),("a","Like a carpet. One rule, and over a billion topples."),("w","And the order doesn't matter. Topple the squares any way you like, and you always end with this exact picture.")]
    def prep(s,left): s.sim=s.sim or Sand(); s.hold={"w":.6}
    def knots(s,T): return [(T.q,0),(T.go,.02),(T.ans,6.99),(T.end,7)]
    def draw(s,c,t):
        T=s.T
        if t<T.go: s.mini(c,t); return
        u=s.u(t); z=1+.9*sm(t,T.at("w","Topple"),2.2)*(1-sm(t,T.at("w","and you always"),1.6)); c.save(); c.translate(540,540); c.scale(z,z); c.translate(-540,-540); s.sim.draw(c,u); c.restore(); n=s.sim.count; tag(c,f"{n:,}","grains",a=1-sm(t,T.start("w")-.2,.2))
    def mini(s,c,t):
        """the rule, shown on a few squares: 1, 2, 3, 4 grains, topple"""
        T=s.T; a=T.at("q","Drop sand"); b=T.at("q","With four",-.15); tp=T.at("q","it topples",.1); d=T.at("q","Now drop"); g=np.zeros((5,5),int); fall=[a+.05,a+.5,a+.95,b+.1]; more=[tp+1.2+.32*i for i in range(40)]; n=sum(t>=q+.22 for q in fall); g[2,2]=n; k=0
        if t>=tp:
            g[2,2]=0; 
            for x,y in((1,2),(3,2),(2,1),(2,3)): g[y,x]=1
            for q in more:
                if t>=q+.22: g[2,2]+=1
                for _ in range(9):
                    w=np.argwhere(g>=4)
                    if not len(w): break
                    for y,x in w:
                        g[y,x]-=4
                        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
                            if 0<=x+dx<5 and 0<=y+dy<5: g[y+dy,x+dx]+=1
        S_=176; o=540-2.5*S_; pal=("#0D1428","#3460D6",YEL,RED)
        for y in range(5):
            for x in range(5):
                v=int(min(3,g[y,x])); fl=1 if v and t>=tp and t<tp+.35 and (x,y)!=(2,2) else 0; rr(c,o+x*S_+5,o+y*S_+5,S_-10,S_-10,18,"#1B2748" if v==0 else pal[v],1); v and [c.drawCircle(o+(x+.5)*S_+q[0]*36,o+(y+.5)*S_+q[1]*36,17,P(BG,.85)) for q in ({1:((0,0),),2:((-.7,-.7),(.7,.7)),3:((0,-.8),(-.8,.7),(.8,.7))}[v])]
        if t<tp and t>=b+.32: rr(c,o+2*S_+5,o+2*S_+5,S_-10,S_-10,18,FG); [c.drawCircle(540+x*30,540+y*30,17,P(BG,.9)) for x in(-1,1) for y in(-1,1)]
        for q in fall+more:
            u=(t-q)/.22; 0<=u<1 and c.drawCircle(540,120+420*u*u,17,P(FG))
        g_=(t-tp)/.35
        if 0<=g_<1: [c.drawCircle(540+x*S_*g_,540+y*S_*g_,17,P(FG)) for x,y in((1,0),(-1,0),(0,1),(0,-1))]
    def sound(s):
        T=s.T; a=T.at("q","Drop sand"); b=T.at("q","With four",-.15); tp=T.at("q","it topples",.1); o=[(a+.27,"mar",note(6),.5,0),(a+.72,"mar",note(7),.5,0),(a+1.17,"mar",note(8),.5,0),(b+.32,"mar",note(9),.5,0)]+[(tp+.35,"mar",note(q),.4,p) for q,p in((11,-.5),(12,.5),(13,0))]+[(tp+1.42+.32*i,"mar",note(6+i%4),.28,0) for i in range(int(max(0,(T.go-tp-1.4)/.32)))]
        return o+[(T.go+i*.075,"mar",note(3+(i*7)%17-(i%3)),.16+.26*i/93,math.sin(i*1.3)*.7) for i in range(int(s.run/.075))]
class RLife(Round):
    name="Game of Life"; ask="5 cells, 3 rules.\n*How many steps until it's calm?*"; opts=("10","100","1,103"); ans=2; opt_at="How many"; run=11.; take="5 cells, *1,103 steps*"; take_at=("a","All of that"); disp=NUM
    SAY=[("q","Five living cells. With two or three neighbors, a cell lives on. With exactly three, a new one is born. All the others die. How many steps until it's calm?"),("a","One thousand, one hundred and three. All of that, from five cells."),("w","And there's no shortcut. If you want to know how it ends, you have to play every single step.")]
    def prep(s,left): s.sim=s.sim or Life(); s.hold={"w":.6}
    def knots(s,T): return [(T.go,.0),(T.ans,14.),(T.end,20.)]
    def g(s,t): T=s.T; q=T.at("q","With two"); return s.sim.gen(s.u(t)) if t>=T.go+1.2 else int(max(0,(t-q)*2.0)) if t<T.go else int(max(0,(T.go-q)*2.0))+int((t-T.go)*5)
    def now(s,t):
        T=s.T; g0=int(max(0,(T.go-T.at("q","With two"))*2.0)); w=T.at("w","If you want",-.1)
        if t<T.go: return s.g(t)
        if t>=w: return int(1103*min(1,(t-w)/(T.stop("w")+.1-w))**1.5)+int(max(0,t-T.stop("w")-.1)*8)      # play it all again
        return max(g0+int((t-T.go)*7),s.sim.gen(s.u(t)))
    def draw(s,c,t):
        g=s.now(t); T=s.T; z=1+1.2*sm(t,T.ans,1.1)*(t<T.at("w","If you want",-.1)); c.save(); c.translate(585,575); c.scale(z,z); c.translate(-585,-575); s.sim.draw(c,0,g=min(g,len(s.sim.H)-1)); c.restore(); tag(c,f"{min(g,1103):,}","steps")
    def sound(s): T=s.T; p=s.sim.d["pop"]; q=T.at("q","With two"); return [(q+i/2.0,"mar",note(4+int(p[i])%11),.4,0) for i in range(int((T.go-q)*2.0))]+[(T.go+z,"mar",n,a,b) for z,_,n,a,b in [(x[0]/14*s.run,*x[1:]) for x in s.sim.notes()]]+[(t,"mar",note(3+int(p[min(1103,s.now(t))])%13),.30,math.sin(t*9)*.5) for t in np.arange(T.at("w","If you want"),T.stop("w"),.1)]
class RPend(Round):
    name="1,000 pendulums"; ask="1,000 pendulums, almost equal.\n*How long do they stay one?*"; opts=("7 seconds","1 minute","forever"); ans=0; opt_at="How long"; take="Tiny difference, *different end.*"; take_at=("w","The rules"); disp=NUM
    SAY=[("q","This looks like one pendulum. It's a thousand of them, each turned a millionth of a degree further than the last. How long do they stay together?"),("a","About seven seconds. Then a difference that you could never see decides everything."),("w","That's chaos. The rules are exact, the start is almost the same, and the ends have nothing in common."),("x","It's also why weather forecasts run out after about two weeks.")]
    def prep(s,left): s.sim=s.sim or Pend(); s.run=5.4; s.hold={"x":.5,"y":3.6}
    def knots(s,T): return [(T.q,.2),(T.cd-.12,6.0),(T.cd-.1,0),(T.go,0),(T.ans,s.sim.split+.12),(T.ans+1.6,s.sim.split+1.0),(T.end,23.9)]
    def over(s,c,t): u=s.u(t); tag(c,f"{u:.1f} s",a=e(t,s.T.cd-.1,.2))
class RMona(Round):
    name="Mona Lisa"; ask="Send every ball back.\n*Does she return?*"; opts=("never","half of her","perfectly"); ans=2; opt_at="Does she"; run=5.4; take="One ball off, *and she's gone.*"; take_at=("x","And that's"); disp=NUM
    SAY=[("q","The Mona Lisa, made of forty-seven hundred bouncing balls. I let them bounce for eight seconds. Now I stop, and send every ball back the way it came. Does she return?"),("a","Perfectly. Every single bounce, undone."),("w","Now the same again, but I move one ball first. By less than a billionth of a pixel."),("x","And that's chaos. The way back exists, but only if everything is exactly right.")]
    def prep(s,left): s.sim=s.sim or Mona(); s.hold={"w":3.4,"x":.8}
    def knots(s,T): return [(T.q,0),(T.end,1)]
    def st(s,t):
        T=s.T; D=s.sim.T; b=T.at("q","I let"); q=T.at("q","Now I stop",-.05); w=T.at("w","but I move",.3); x=T.start("x")+.2
        if t<b: return 0,0.
        if t<T.cd: return 0,D*min(1,(t-b)/(q-b))
        if t<T.start("w")-.1: return 1,D*min(1,(t-T.cd)/(T.ans-T.cd))
        if t<w: return 2,0.
        return 2,D*min(1,(t-w)/(x-w))
    def draw(s,c,t):
        T=s.T; k,u=s.st(t); s.sim.draw(c,u,run=k); a=T.at("w","but I move",-.1); z=T.at("w","but I move",.3)
        if a<=t<z+2.2 and k==2:
            X=s.sim.d["C"]; p=X[s.sim.fr(u,len(X)),int(s.sim.d["moved"])]; g=e(t,a,.4); c.drawCircle(*map(float,p),20+60*(1-g),P(RED,g,7)); c.drawCircle(*map(float,p),9,P(RED,g))
        a=T.at("q","send every",-.1); f=T.at("q","the way it",0); b=T.cd+.25
        if a<t<b and k==0:      # which way they were going, and then the way back
            X=s.sim.d["A"]; N=np.arange(11,X.shape[1],31); q=X[-1][N]; v=(X[-1]-X[-4])[N]*3.2; g=e(t,a,.35)*(1-sm(t,b-.3,.3)); w=math.pi*sm(t,f,.5); co,si=math.cos(w),math.sin(w); col=YEL if t>f+.25 else FG
            for (x,y),(dx,dy) in zip(q,v):
                dx,dy=(dx*co-dy*si)*g,(dx*si+dy*co)*g; L=math.hypot(dx,dy)
                if L<6: continue
                x,y,dx,dy=map(float,(x,y,dx,dy)); ux,uy=dx/L,dy/L; p=skia.Path(); p.moveTo(x,y); p.lineTo(x+dx,y+dy); p.moveTo(x+dx-13*ux+9*uy,y+dy-13*uy-9*ux); p.lineTo(x+dx,y+dy); p.lineTo(x+dx-13*ux-9*uy,y+dy-13*uy+9*ux); c.drawPath(p,P("#05080F",.9*g,9)); c.drawPath(p,P(col,g,4.5))
        g=T.at("q","Now I stop",-.05); 0<=t-g<.5 and c.drawRect(skia.Rect.MakeWH(1080,1080),P(FG,.35*(1-(t-g)/.5)))
        v=u if k==0 else s.sim.T-u; tag(c,f"{v:.1f} s","backward" if k else "forward",YEL if k else FG,1 if t>T.at("q","I let") and not (k==1 and t>T.ans+.05) else 0)
        if t>=T.ans and k==1: q=(t-T.ans)/.7; q<1 and glow(c,540,540,620,YEL,.45*(1-q))
        if k==2 and t>=T.start("x")+.25: text(c,"GONE",540,560,190,RED,e(t,T.start("x")+.25,.25)*(1-sm(t,T.stop("x")+.1,.2)),out=12)
    def sound(s):
        T=s.T; o=[]; r=np.random.default_rng(6); D=s.sim.T; V={}
        for k,Z in enumerate("ABC"): X=s.sim.d[Z]; j=np.arange(0,X.shape[1],37); v=np.diff(X[:,j],axis=0); turn=(np.abs(np.diff(v,axis=0)).sum(2)>3.2); V[k]=[(int(f)+1,float(X[f,j[i],0]),float(X[f,j[i],1])) for f,i in np.argwhere(turn)]
        B=[{} for _ in range(3)]; [B[k].setdefault(f,[]).append((x,y)) for k in V for f,x,y in V[k]]; last=None
        for n in range(int(T.q*60),int(T.end*60)):
            t=n/60; k,u=s.st(t); f=int(u*60)
            if last and last[0]==k and f>last[1]:
                for q in range(last[1]+1,f+1):
                    for x,y in B[k].get(q,[])[:3]: o.append((t+float(r.uniform(0,.016)),"mar",note(4+int((1040-y)/75)),.24,(x-540)/540))
            last=(k,f)
        return o+[(T.at("q","Now I stop"),"thud",90,.9,0)]
def cup(s,c,t):
    """a lamp on the rim of a round cup: every ray is reflected once, and the reflected rays are the times table of 2"""
    T=s.T; y=T.start("y"); a=T.at("y","a lamp",-.1); b=T.at("y","the two times",-.2); R=430; cx,cy=500,520; n=240; an=lambda i:np.pi/2+2*np.pi*i/n; pt=lambda i:(cx+R*math.cos(an(i)),cy+R*math.sin(an(i)))
    c.drawOval(skia.Rect.MakeXYWH(cx+R-10,cy-120,190,240),P("#E9E4D8",1,44)); c.drawCircle(cx,cy,R+34,P("#E9E4D8")); c.drawCircle(cx,cy,R+34,P("#B9B2A2",1,5)); p=skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeRadial((cx,cy),R,[C4("#4A2A17"),C4("#2B170C")])); c.drawCircle(cx,cy,R,p); L=pt(0); g=e(t,a,.4); u=sm(t,a+.3,1.5); v=sm(t,b,1.7)
    q=skia.Paint(AntiAlias=True,StrokeWidth=2.4); q.setBlendMode(skia.BlendMode.kPlus)
    for k in range(1,n):
        A=pt(k); f=max(0,min(1,u*2.2-abs(k-n/2)/n*2))
        if f>0: q.setColor(C4("#FFB347",.16*(1-.75*v))); c.drawLine(*L,L[0]+(A[0]-L[0])*f,L[1]+(A[1]-L[1])*f,q)
        if v>0: B=pt(2*k); f=max(0,min(1,v*1.6-.3)); f>0 and (q.setColor(C4("#FFD27A",.42)),c.drawLine(*A,A[0]+(B[0]-A[0])*f,A[1]+(B[1]-A[1])*f,q))
    g>0 and (glow(c,*L,120*g,"#FFE9A8",.95),c.drawCircle(*L,17*g,P("#FFF6D8"))); text(c,"lamp",L[0]+44,L[1]+62,44,YEL,g,800,"l",out=7)
RHeart.MORE=(("y","Light does this too. Put a lamp at the edge of a round cup, and the two times table shows up in your coffee."),); RHeart.more="Your coffee *knows math.*"
RHeart.bonus=cup; RHeart.bonus_sound=lambda s:[(s.T.at("y","a lamp")+i*.09,"mar",note(3+(i*5)%14),.3,math.sin(i)*.6) for i in range(int((s.T.last-s.T.at("y","a lamp")-.4)/.09))]
# 2 ellipse: start beside the dot
def beside(s,c,t):
    T=s.T; a=T.at("y","Start a little",-.05); u=max(0,(t-a)*1.0); c.save(); c.translate(0,-20); s.E2.draw(c,u); f=float(s.E2.d["f"]); x=540-f+70; g=e(t,a-.25,.3); c.drawCircle(x,540,13,P(YEL,g*(1-sm(t,a+1.2,.4)))); text(c,"start",x+6,620,40,YEL,g*(1-sm(t,a+1.2,.4)),800,out=6); c.restore()
REllipse.MORE=(("y","But only from that exact spot. Start a little to the side, and they never all meet."),); REllipse.more="A little to the side: *a mess*"; REllipse.tie2=lambda s,T:setattr(s,"E2",getattr(s,"E2",None) or Ellipse(off=70.)); REllipse.bonus=beside
REllipse.bonus_sound=lambda s:[(s.T.at("y","Start a little",-.05)+q[0],*q[1:]) for q in s.E2.notes() if q[1]=="mar"]
# 4 clacks: where the circle is
def circle(s,c,t):
    T=s.T; C_=s.sims[1]; S_=C_.d["S"]; M=C_.k["ratio"]; X=S_[:,3]*math.sqrt(M); Y=-S_[:,2]; r=math.hypot(X[0],Y[0]); R=400; cx,cy=560,520; Q=np.stack([cx+R*X/r,cy+R*Y/r],1); ph=np.arctan2(Y,X); y=T.start("y"); a=T.at("y","as one point",-.2); b=T.at("y","Energy",-.1); w=T.at("y","every clack",-.15); z=T.last-1.3
    g=e(t,y+.2,.4); c.drawLine(cx-R-70,cy,cx+R+70,cy,P("#5870AD",g,4)); c.drawLine(cx,cy-R-60,cx,cy+R+60,P("#5870AD",g,4)); text(c,"speed of the big block",cx+R+60,cy+52,34,"#8FB9FF",g*(1-sm(t,w-.1,.3)),600,"r",out=5); text(c,"speed of the small one",cx+22,cy-R-30,34,YEL,g,600,"l",out=5)
    o=sm(t,b,1.1); c.drawArc(skia.Rect.MakeXYWH(cx-R,cy-R,2*R,2*R),180,360*o,False,P(FG,.9,7)); n=C_.N; k=0 if t<w else min(n,int((t-w)/(z-w)*n)+1)
    for i in range(1,k+1):
        A=ph[i]; B=ph[max(0,i-2)]; d=(A-B+math.pi)%(2*math.pi)-math.pi; p=skia.Paint(AntiAlias=True,Color=C4(hsv(i/n*.86,.70,1),.62)); c.drawArc(skia.Rect.MakeXYWH(cx-R+5,cy-R+5,2*R-10,2*R-10),math.degrees(B),math.degrees(d),True,p)
    p=skia.Path(); p.moveTo(*map(float,Q[0])); [p.lineTo(*map(float,Q[i])) for i in range(1,k+1)]; c.drawPath(p,P(FG,.55,3)); h=pop(t,a,.35); h>0 and (glow(c,*map(float,Q[k]),70,YEL,.6),c.drawCircle(*map(float,Q[k]),17*h,P(YEL)))
    k and label(c,f"{k}",cx,cy+50,150,FG)
RClack.MORE=(("y","So where's the circle? Draw the two speeds as one point. Energy keeps it on a circle, and every clack cuts off an equal slice. Count the clacks, and you count the slices."),); RClack.more="31 clacks, *31 equal slices*"; RClack.bonus=circle
def slices(s): T=s.T; w=T.at("y","every clack",-.15); z=T.last-1.3; n=s.sims[1].N; return [(w+i*(z-w)/n,"clack",900.+18*i,.6,0) for i in range(n)]
RClack.bonus_sound=slices
# 5 fireflies: short-sighted ones
def waves(s,c,t): T=s.T; k=s.K2; u=float(np.interp(t,[q[0] for q in k],[q[1] for q in k])); c.save(); c.translate(0,-30); s.F2.draw(c,u); c.restore()
def tie_f(s,T): s.F2=getattr(s,"F2",None) or Flies(see=90.,eps=.012); a=T.at("y","And then",-.1); y=T.start("y"); s.K2=[(y-.1,13.),(a,13.+(a-y+.1)*1.0),(a+1.7,33.0),(T.last+.1,33.0+(T.last+.1-a-1.7))]
RFlies.MORE=(("y","Did you say waves? If they can only see their closest neighbors, waves roll across the field first. And then, slowly, they still find each other."),); RFlies.more="Short-sighted: *waves first*"; RFlies.tie2=tie_f; RFlies.bonus=waves; RFlies.bonus_sound=lambda s:s.mapped(s.F2.notes(),s.K2)
# 7 pendulums: a thousand times closer
def closer(s,c,t): T=s.T; a=T.at("y","a thousand",-.2); u=max(0,(t-a))*2.05; s.P9.draw(c,min(23.9,u)); tag(c,f"{min(23.9,u):.1f} s")
RPend.MORE=(("y","And if they start a thousand times closer? That buys you less than five more seconds."),); RPend.more="1,000× closer: *+4.7 s*"; RPend.tie2=lambda s,T:setattr(s,"P9",getattr(s,"P9",None) or Pend(step=1e-9)); RPend.bonus=closer; RPend.bonus_sound=lambda s:[(s.T.at("y","a thousand",-.2)+q[0]/2.05,*q[1:]) for q in s.P9.notes()]
ALL=dict(fill=RFill,heart=RHeart,ellipse=REllipse,jump=RJump,clack=RClack,flies=RFlies,ant=RAnt,domino=RDomino,sand=RSand,life=RLife,pend=RPend,mona=RMona)
