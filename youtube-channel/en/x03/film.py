"""x03: The fastest things ever vs. you on the couch. Every racer gets one second."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from saga import *
import words,tune
T_=json.load(open(D+"/times.json")); GO,DUR=T_["GO"],T_["DUR"]; YEL="#FFD54A"; DIST=words.DIST
NAME=dict(snail="Racing snail",tortoise="Tortoise",sahara="Sahara ant",pink="Pink, walking",bolt="Usain Bolt",cat="House cat",cheetah="Cheetah",car="Car, 75 mph",f1="Formula 1 car",falcon="Peregrine falcon",shuttle="Badminton shuttle",jet="Passenger jet",sound="Sound",bullet="Rifle bullet",sr71="SR-71 Blackbird",moon="The Moon",iss="Space station",apollo="Apollo 10",voyager="Voyager 1",parker="Parker Solar Probe",light="Light",couch="The couch")
WHO=dict(snail=("Archie","racing snail"),tortoise=("Bertie","fastest tortoise on record"),sahara=("Sahara ant","fastest ant on Earth"),pink=("Pink","goes for a walk"),bolt=("Usain Bolt","fastest human"),cat=("The cat","house cat"),cheetah=("Cheetah","fastest land animal"),car=("Car","on the highway, 75 mph"),jet=("Passenger jet","at cruising speed"),sound=("Sound","in air"),iss=("Space station","around the Earth"),apollo=("Apollo 10","coming home from the Moon, 1969"),voyager=("Voyager 1","on its way to the stars"),parker=("Parker Solar Probe","fastest thing humans have built"),light=("Light","the last racer"))
ORDER=["snail","tortoise","sahara","pink","bolt","cat","cheetah","car","f1","falcon","shuttle","jet","sound","couch1","bullet","sr71","moon","iss","apollo","voyager","couch2","parker","couch3","light"]
def dist(m):
    if m<.1: return f"{m*1000:g} mm",f"{m/.0254:.2f} in"
    if m<1: return f"{round(m*100,1):g} cm",f"{m/.0254:.0f} in"
    if m<100: return f"{m:.1f} m",f"{m/.3048:.0f} ft"
    if m<2000: return f"{m:,.0f} m",f"{m/.3048:,.0f} ft"
    if m<20000: return f"{m/1000:.1f} km",f"{m/1609.344:.1f} miles"
    return f"{m/1000:,.0f} km",f"{m/1609.344:,.0f} miles"
def speed(m): k=m*3.6; h=k/1.609344; f=lambda v: f"{v:.3f}" if v<.1 else f"{round(v,1):g}" if v<100 else f"{float(f'{v:.3g}'):,.0f}"; return f"{f(h)} mph",f"{f(k)} km/h"
NTH=lambda n: f"{n}{'th' if 10<=n%100<=20 else {1:'st',2:'nd',3:'rd'}.get(n%10,'th')}"
class Speed(Saga):
    AT=T_["AT"]; END=T_["END"]; SHOTS=T_["SHOTS"]
    BEATS=dict(snail=("a1","a snail"),cheetah=("a1","A cheetah"),bullet=("a1","A rifle"),craft=("a1","And the fastest"),last=("a4","Last"),tenth=("a4","Tenth"),second=("a4","Or second"),l1=("i3","last"),l2=("i3","tenth"),l3=("i3","or second"),f_c=("f9","And it brings"),g_e=("g4","the Earth"),g_c=("g4","and the couch"),floor=("i1","If you ask the floor"),milky=("i1","If you ask the Milky"),half=("i1","half a million"))
    def size_(s,L,f): return sum(tw(p,f) for p in L.split("*"))
    def rich(s,c,L,x,y,f,a=1.,al="c",col="#FFFFFF"):
        X=x-(s.size_(L,f)/2 if al=="c" else s.size_(L,f) if al=="r" else 0)
        for i,p in enumerate(L.split("*")):
            if p: text(c,p,X,y,f,YEL if i%2 else col,a,800,"l",out=9); X+=tw(p,f)
    def line(s,c,t,t0,t1,L,y=930,f=66,x=960): a=sm(t,t0,.2)*(1-sm(t,t1-.2,.2)); z=.92+.08*pop(t,t0,.3); a>0 and (c.save(),c.translate(x,y),c.scale(z,z),s.rich(c,L,0,0,f,a),c.restore())
    def options(s,c,t,T,t1,OPT,y=960,res=None,good=2):
        W_=[tw(o,54)+150 for o in OPT]; x=960-(sum(W_)+36*(len(OPT)-1))/2
        for i,(o,w,t0) in enumerate(zip(OPT,W_,T)):
            g=pop(t,t0,.3)*(1-sm(t,t1-.22,.22))
            if g>0:
                ok=res is not None and t>res; hit=i==good; col=("#2FBF5B" if hit else "#59637A") if ok else "#0B142B"; z=1+.10*math.exp(-(t-res)*3)*math.cos((t-res)*12) if ok and hit else 1; c.save(); c.translate(x+w/2,y); c.scale(g*z,g*z); rr(c,-w/2+5,-50+7,w,100,50,"#000000",.3); rr(c,-w/2,-50,w,100,50,col,.94); c.drawCircle(-w/2+52,0,34,skia.Paint(Color=C4("#FFFFFF" if ok and hit else ("#F7C531","#4FB8FF","#FF7FA8")[i]),AntiAlias=True)); text(c,"ABC"[i],-w/2+52,17,48,"#0B142B",1,900,"c"); text(c,o,-w/2+102,19,54,"#FFFFFF",1,800,"l"); c.restore()
            x+=w+36
    # ---- the couch's place
    def place(s,t):
        """(place, of how many) after everything that has finished at second t"""
        done=[k for k in ORDER if t>=GO[k]+1]; co=max([DIST[k] for k in done if k.startswith("couch")] or [0]); R=[k for k in done if not k.startswith("couch")]; return 1+sum(DIST[k]>co for k in R),len(R)+1
    def hud(s,c,t):
        a=sm(t,GO["snail"]+1.3,.4)*(1-sm(t,s.AT["i1"]-.6,.3))
        if a>0:
            p,n=s.place(t); ch=[GO[k]+1 for k in ORDER if GO[k]+1<=t and s.place(GO[k]+1.001)[0]!=s.place(GO[k]+.99)[0]]; b=math.exp(-(t-ch[-1])*3.)*(1 if ch and t-ch[-1]<3 else 0) if ch else 0; good=p<=2 and n>2; w=470; rr(c,1884-w,30,w,132,34,"#0B142B" if not good else "#1E7F4A",.82*a); s.sofa(c,1884-w+78,104,a); text(c,"The couch",1884-w+150,78,36,"#AFC6F5" if not good else "#D9FFE6",a,700,"l"); c.save(); c.translate(1884-w+150,136); z=1+.22*b; c.scale(z,z); text(c,NTH(p),0,0,62,YEL if good else "#FFFFFF",a,900,"l"); q=tw(NTH(p),62); text(c,f"of {n}",q+16,0,40,"#AFC6F5" if not good else "#D9FFE6",a,700,"l"); c.restore()
    def sofa(s,c,x,y,a):
        P=lambda col: skia.Paint(Color=C4(col,a),AntiAlias=True); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-36,y-34,72,40),12,12),P("#27A594")); c.drawCircle(x-4,y-20,21,P("#FFD338")); [c.drawCircle(x-4+d,y-24,5.5,P("#FFFFFF")) for d in(-8,8)]; [c.drawCircle(x-3+d,y-24,2.6,P("#0B1020")) for d in(-8,8)]; c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-46,y-10,92,30),11,11),P("#1E8E7E")); [c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x+d-10,y-22,20,42),9,9),P("#2FB5A2")) for d in(-44,44)]
    def watch(s,c,t):
        """the stop watch: one second"""
        for k in GO:
            g=GO[k]; L=words.LONG.get(k,1.)
            if k in("falcon","shuttle","sr71","moon","couch4") or not g-1.0<t<g+L+1.0: continue
            u=max(0.,min(1.,(t-g)/L)); a=sm(t,g-(1.0 if k not in("couch2","couch3") else .42),.25)*(1-sm(t,g+L+.7,.3)); z=1+.12*math.exp(-max(0,t-g-L)*7)*(t>g+L); c.save(); c.translate(960,118); c.scale(z,z); rr(c,-190,-88,380,166,44,"#0B142B",.84*a); q=skia.Paint(Color=C4("#33467F",a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=15); c.drawCircle(-112,-5,48,q); p=skia.Path(); p.addArc(skia.Rect.MakeLTRB(-160,-53,-64,43),-90,360*u); c.drawPath(p,skia.Paint(Color=C4(YEL if u<1 else "#2FBF5B",a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=15,StrokeCap=skia.Paint.kRound_Cap)); text(c,f"{u*1.:.2f}" if L==1 else f"{u:.2f}",54,18,78,"#FFFFFF",a,900,"c"); text(c,"second" if L==1 else "5× slower",54,58,32,"#AFC6F5" if L==1 else YEL,a,700,"c"); c.restore()
    def name_(s,c,t,k,t0,t1,x=None,y=300):
        """who is at the start line"""
        g=pop(t,t0,.3)*(1-sm(t,t1-.2,.2))
        if g<=0: return
        A,B=WHO[k]; w=max(tw(A,84),tw(B,42,700))+90; x,y=90+w/2 if x is None else x,y; c.save(); c.translate(x,y); c.scale(g,g); rr(c,-w/2+6,-84+8,w,166,36,"#000000",.28); rr(c,-w/2,-84,w,166,36,"#FFFFFF",.96); text(c,A,0,-2,84,"#0B142B",1,900,"c"); text(c,B,0,54,42,"#4A5A80",1,700,"c"); c.restore()
    def result(s,c,t,k,t0,t1,key=None,x=960,y=930,big=True):
        """distance and speed after a run"""
        g=pop(t,t0,.3)*(1-sm(t,t1-.2,.2))
        if g<=0: return
        d,e=dist(DIST[k]); u,v=speed(DIST[k]); w=max(tw(d,128)+tw(e,58,700)+50,tw(u+"  ·  "+v,46,700))+100; c.save(); c.translate(x,y); c.scale(g,g); rr(c,-w/2+6,-118+8,w,226,44,"#000000",.30); rr(c,-w/2,-118,w,226,44,"#0B142B",.90); W=tw(d,128)+34+tw(e,58,700); text(c,d,-W/2,18,128,YEL,1,900,"l"); text(c,e,-W/2+tw(d,128)+34,18,58,"#FFFFFF",1,700,"l"); text(c,f"{u}  ·  {v}",0,80,46,"#AFC6F5",1,700,"c"); c.restore()
    def small(s,c,t,K):
        """labels over the racers in the wide picture; they make room for each other"""
        B=[]
        for k in K:
            if t<GO[k]+1.25: continue
            try: x,y=s.an("couch" if k.startswith("couch") else "r_"+k)
            except KeyError: continue
            L=dist(DIST[k])[0]; B.append([y-14,min(1840,max(80,x)),tw(L,40)+44,L,k])
        B.sort(reverse=True); P=[]
        for y,x,w,L,k in B:
            for _ in range(9):
                hit=[q for q in P if abs(q[1]-x)<(q[2]+w)/2-4 and abs(q[0]-y)<62]
                if not hit: break
                y=min(q[0] for q in hit)-63
            P.append((y,x,w)); g=pop(t,GO[k]+1.25,.25); s.tagp(c,L,x,y,40,"#0B142B" if not k.startswith("couch") else YEL,g,"#FFFFFF" if not k.startswith("couch") else "#0B142B")
    def streaks(s,c,t,k):
        """lines of wind behind a fast racer"""
        u=t-GO[k]; n="couch" if k.startswith("couch") else k
        if not 0<u<1.1 or "n_"+n not in s._A or "x10" not in s._A: return
        x0,y0=s.an("x0"); x1,y1=s.an("x10"); L=math.hypot(x1-x0,y1-y0); d=((x1-x0)/L,(y1-y0)/L); v=min(1.,s.reach.get(k,0)/5.); a=v*min(1,u/.08)*(1-sm(t,GO[k]+1.,.1)); nx,ny=s.an("n_"+n); by=s.an("m_"+n)[1]-(s.an("m_"+n)[0]-nx)*d[1]/d[0]; h=by-ny
        if a<.15: return
        for i in range(7): f=(i+.5)/7; l=(70+190*((math.sin(i*5.3)+1)/2))*v*(.75+.25*math.sin(t*50+i*2)); q=nx-12-46*((t*6+i*.37)%1); y=ny+h*f*.94; c.drawLine(q,y+(q-nx)*d[1],q-l*d[0],y+(q-l-nx)*d[1],skia.Paint(Color=C4("#FFFFFF",.80*a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=5+3*((i*3)%4)/3,StrokeCap=skia.Paint.kRound_Cap))
    reach={k:DIST[k]/d*10 for d,K in((1.,("snail","tortoise","sahara")),(40.,("pink","bolt","cat","cheetah","car")),(500.,("f1","falcon","shuttle","jet","sound","couch1")),(1100.,("bullet","sr71","moon")),(32000.,("iss","apollo","voyager","couch2")),(250000.,("parker","couch3"))) for k in K}
    def wide(s): x0=s._A.get("x0"); x1=s._A.get("x10"); return bool(x0 and x1 and 0<x0[0]*16/9<1500 and x1[0]*16/9<1919 and abs(x1[0]-x0[0])>420)
    def scale_(s,c,t,D_,a=1.):
        """numbers along the track"""
        for i in range(0,11,2):
            if "x%d"%i not in s._A: continue
            x,y=s.an("x%d"%i); m=D_*i/10; L="START" if i==0 else (f"{m*100:.0f} cm" if D_<2 else f"{m:,.0f} m" if D_<2000 else f"{m/1000:,.0f} km"); text(c,L,x,y+44,30,"#FFFFFF",a,800,"c",out=7)
    def draw(s,c,t):
        A=s.AT; W=s.wide(); sh=s.shot(int(t*FPS+1e-6))[0]; DS=dict(s1=1.,s2=40.,s3=500.,s4=1100.,s5=32000.,s6=250000.)
        if sh in DS and W:
            [s.streaks(c,t,k) for k in s.reach if s.shot(int((GO[k]+.5)*FPS))[0]==sh]; s.scale_(c,t,DS[sh]); s.small(c,t,[k for k in ORDER if k in GO and s.shot(int((GO[k]+.5)*FPS))[0]==sh])
        if sh=="s0":
            s.line(c,t,.5,A["a1"]-.3,"Everyone gets *1 SECOND*",980,104)
            for k,L,w in(("snail","snail","cheetah"),("cheetah","cheetah","bullet"),("bullet","rifle bullet","craft"),("craft","fastest spacecraft","")): s.line(c,t,s.b.get(k,0),(s.b.get(w,0) if w else A["a2"]-.2),L,960,92)
            s.line(c,t,A["a2"]+.9,A["a3"]-.3,"Yellow. On the *couch*.",960,92); s.line(c,t,A["a3"]+1.,SH_("s0")[1]-.1,"Which place for the *couch*?",118,92); s.options(c,t,(s.last,s.tenth,s.second),SH_("s0")[1]-.05,("Last","10th","2nd"),990)
        for k,n,r in(("snail","b1","b2"),("tortoise","b3","b4"),("sahara","b5","b6"),("pink","c1","c2"),("bolt","c3","c4"),("cat","c5","c6"),("cheetah","c7","c8"),("car","c9","c10"),("jet","d3","d4"),("sound","d5","d6"),("iss","f2","f3"),("apollo","f4","f5"),("voyager","f6","f7"),("parker","g1","g2")):
            s.name_(c,t,k,A[n]+(.15 if k!="parker" else 1.7),GO[k]-.34); e=A[r]+DUR[r]+.45; e=min(e,GO[k]+1.28+6.4); e=min(e,A["c10"]+2.3) if k=="car" else e; W or s.result(c,t,k,GO[k]+1.28,e)
        # three at a time
        for ks,n,r,win in((("f1","falcon","shuttle"),"d1","d2","shuttle"),(("bullet","sr71","moon"),"e1","e2","moon")):
            g=GO[ks[0]]; s.options(c,t,(A[n]+DUR[n]-1.2,A[n]+DUR[n]-.9,A[n]+DUR[n]-.6),g-.35,[{"f1":"Formula 1 car","falcon":"Falcon","shuttle":"Shuttle","bullet":"Bullet","sr71":"SR-71 jet","moon":"The Moon"}[k] for k in ks],965); W or s.result(c,t,win,g+1.28,A[r]+DUR[r])
        s.line(c,t,A["c10"]+2.5,A["c10"]+DUR["c10"]+.5,"*1 second* on your phone = 33 meters blind",985,70); s.line(c,t,A["c11"]+.1,SH_("s2")[1]-.1,"Still *last*.",960,104)
        s.line(c,t,A["d7"]+.1,A["d7"]+DUR["d7"]+.4,"about that *couch* …",960,92); s.line(c,t,A["d8"]+2.4,GO["couch1"]-.5,"The Earth turns. And takes *everything* along.",985,68); s.result(c,t,"couch1",GO["couch1"]+1.5,A["d10"]-.1); s.line(c,t,A["d10"]+.05,SH_("s3")[1]-.1,"*1st* place!",960,120)
        s.line(c,t,A["e2"]+5.0,A["e3"]-.4,"The Moon is *faster than a bullet*.",985,76); s.line(c,t,A["e3"]+.3,SH_("s4")[1]-.1,"*4th* place.",960,104)
        if sh=="s5":
            s.line(c,t,A["f1"]+2.2,A["f2"]-.4,"*New York*",960,110)
            if W:
                for k,L in(("parkb","Central Park"),("man","Manhattan")): x,y=s.an(k); text(c,L,x,y+4,28,"#FFFFFF",.95,800,"c",out=7)
            s.line(c,t,A["f8"]+.1,A["f9"]-.3,"and the *couch*?",960,92); s.line(c,t,A["f9"]+2.2,GO["couch2"]-.55,"The Earth flies around the *Sun*.",985,76); s.result(c,t,"couch2",GO["couch2"]+1.4,SH_("s5")[1]-.1)
        if sh=="s6":
            for k,L in(("ny","New York"),("nh","New Haven"),("pr","Providence"),("bo","Boston")):
                x,y=s.an(k)
                if W and 40<x<1880: text(c,L,x,y-6,40 if k in("ny","bo") else 28,"#FFFFFF",1,900,"c",out=8)
            s.line(c,t,A["g3"],A["g4"]-.3,"Can a *couch* beat that?",985,92); s.line(c,t,A["g4"]+2.2,GO["couch3"]-.65,"The Sun flies around the *Milky Way*.",985,76); s.result(c,t,"couch3",GO["couch3"]+1.4,A["g6"]-.15); s.line(c,t,A["g6"]+.3,SH_("s6")[1]-.1,"(the rocket gets this ride for free, too)",985,56)
        if sh=="s7": s.light(c,t)
        if sh=="s8": s.end(c,t)
        s.watch(c,t); s.hud(c,t)
    LAP=299792.458/40075.
    def light(s,c,t):
        A=s.AT; P=[s.an("g%d"%i) for i in range(72)]; cx,cy=s.an("c"); R=abs(s.an("cr")[0]-cx); back=[math.cos(i/72*math.tau)*math.cos(.42)<0 for i in range(72)]      # y = -cos(a)cos(tilt): in front when cos(a) > 0
        def draw(a0,a1,al,w,col):
            n=max(2,int((a1-a0)/(math.tau/144))); last=None
            for j in range(n+1):
                a=(a0+(a1-a0)*j/n); f=a/math.tau*72; i=int(math.floor(f)); u=f-i; p=[P[i%72][q]*(1-u)+P[(i+1)%72][q]*u for q in(0,1)]; hid=math.cos(a)<0 and math.hypot(p[0]-cx,p[1]-cy)<R*.995
                if last is not None and not hid: k=j/n if a1-a0<math.tau*.9 else 1.; c.drawLine(last[0],last[1],p[0],p[1],skia.Paint(Color=C4(col,al*k),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,BlendMode=skia.BlendMode.kScreen if w>20 else skia.BlendMode.kSrcOver))
                last=None if hid else p
            return last
        g,sl=GO["light"],GO["slow"]; on=None
        if g<=t<g+1: on=(t-g)*s.LAP*math.tau; ln=math.tau*min(.98,(t-g)*s.LAP)
        elif g+1<=t<g+1.5: on=s.LAP*math.tau; ln=math.tau*.98*(1-(t-g-1)/.5)
        elif sl<=t<sl+5: on=(t-sl)/5*s.LAP*math.tau; ln=min(on,math.tau*.34)
        elif sl+5<=t: on=s.LAP*math.tau; ln=math.tau*.34*max(.05,1-(t-sl-5)/2.)
        if on is not None and ln>.01:
            for w,al,col in((64,.16,"#FFD873"),(36,.30,"#FFE27A"),(15,.95,"#FFF3B8"),(6,1.,"#FFFFFF")): h=draw(on-ln,on,al,w,col)
            if h: [c.drawCircle(h[0],h[1],r,skia.Paint(Color=C4(col,al),AntiAlias=True,BlendMode=skia.BlendMode.kScreen)) for r,al,col in((70,.25,"#FFD873"),(36,.6,"#FFF3B8"),(17,1.,"#FFFFFF"))]
        if g<=t<A["h2"]-.1 or sl<=t<A["h5"]-.2:
            n=min(s.LAP,(t-g)*s.LAP if t<A["h2"]-.1 else (t-sl)/5*s.LAP); z=1+.10*math.exp(-((n%1)*1.34)*6)*(n>=1 and t<sl+5 and t>sl); c.save(); c.translate(330,560); c.scale(z,z); text(c,f"{n:.1f}" if n>=s.LAP-.001 else f"{int(n)}",0,0,210,YEL,1,900,"c",out=16); text(c,"times around",0,70,50,"#FFFFFF",1,800,"c",out=8); c.restore()
        if A["h4"]+3.<t<A["h5"]-.2: s.result(c,t,"light",A["h4"]+3.,A["h5"]-.2)
        s.name_(c,t,"light",A["h1"]+1.75,GO["light"]-.3); s.line(c,t,A["h5"]+.1,A["h5"]+2.2,"1st: *light*",960,110); s.line(c,t,A["h5"]+2.2,SH_("s7")[1]-.05,"2nd: *the couch!*",960,110)
    def end(s,c,t):
        A=s.AT; a0=SH_("s8")[0]; R=np.random.default_rng(5); W=t<A["i1"]-.15 or A["i2"]-.15<t<A["i3"]-.15
        for i in range(150):
            x,y0,v,ph,k=R.uniform(0,1920),R.uniform(-1100,-20),R.uniform(210,360),R.uniform(0,6.3),int(R.integers(5)); y=y0+(t-a0)*v
            if -20<y<1100: c.save(); c.translate(x+34*math.sin(t*2+ph),y); c.rotate(math.degrees(t*3+ph)); c.scale(1,abs(math.cos(t*5+ph))*.9+.1); c.drawRect(skia.Rect.MakeXYWH(-11,-7,22,14),skia.Paint(Color=C4(("#FFC42E","#FF7FA8","#4FB8FF","#7ED957","#9B6BFF")[k]),AntiAlias=True)); c.restore()
        if W: [text(c,L,*[v+d for v,d in zip(s.an(k),(0,26))],96,"#0B142B",1,900,"c") for k,L in(("p1","1"),("p2","2"),("p3","3"))]
        s.line(c,t,s.b.get("floor",0),s.b.get("milky",0)-.1,"The floor says: *0* mph",960,84); s.line(c,t,s.b.get("milky",0),A["i2"]-.3,"The Milky Way says: *515,000* mph",960,84); s.line(c,t,A["i2"]+2.2,A["i3"]-.3,"\"I'm already doing *half a million*.\"",985,76)
        s.line(c,t,A["i3"]+.1,s.total+1,"What did *your* gut say?",118,88); s.options(c,t,(s.l1,s.l2,s.l3),s.total+1,("Last","10th","2nd"),236,res=s.l3+1.1)
        g=pop(t,A["i3"]+4.6,.35)
        if g>0: c.save(); c.translate(960,985); z=g*(1+.05*max(0,math.sin((t-A["i3"]-5.1)*5))*(t<A["i3"]+7.1)); c.scale(z,z); rr(c,-190,-52,380,104,52,"#E5122B"); text(c,"Subscribe",0,20,60,"#FFFFFF",1,800,"c"); c.restore()
    # ---- sound
    def sounds(s):
        E=[]
        for k,g in GO.items():
            if k in("falcon","shuttle","sr71","moon","couch4"): continue
            L=words.LONG.get(k,1.); E+=[(g,"mar",1046.5,.55,0),(g+L,"bell",1318.5,.42,0),(g+L,"bell",1975.5,.24,0)]
            if L==1: E+=[(g+.25*i,"tick",1900.,.42,0) for i in(1,2,3)]
            else: E+=[(g+i*5/s.LAP,"bell",659.25*2**(i/12),.34,0) for i in range(1,8)]
        return E
    def track(s,out): s.UI=[(GO[k]+.02,"whoosh") for k in GO if k not in("falcon","shuttle","sr71","moon","couch4","slow")]+[(a,"whoosh") for _,a,_ in s.SHOTS[1:]]+[(GO[k]+1.5,"ding") for k in("couch1","couch2","couch3")]+[(s.b.get(k,0),"pop") for k in("last","tenth","second","l1","l2","l3")]+[(s.b.get("l3",0)+1.1,"ding")]; return super().track(out)
    def bed(s,n):
        X=[a for _,a,_ in s.SHOTS]+[s.total]; G=sorted(g for k,g in GO.items() if k!="slow"); dip=[]
        for g in sorted(set(G)): dip+=[(g-.9,1.),(g-.5,.25),(g+1.05,.25),(g+1.4,1.)]
        b=lambda *v: [(x+.01,q) for x,q in zip(X,v)]
        L=dict(pluck=b(.9,.6,.8,.8,.7,.8,.9,.5,1.,1.),bass=b(.7,.3,.7,.9,.9,.8,1.,.3,1.,.6),pad=b(.4,.5,.3,.4,.8,.7,.9,1.1,.5,.5),kick=b(.5,0,.5,.8,.8,.6,.9,0,.8,.5),hat=b(.08,.0,.08,.12,.10,.08,.12,0,.10,.05),fast=b(0,0,0,.25,.35,.15,.4,.5,0,0),drone=b(0,0,0,0,.2,.1,.3,.4,0,0),rise=[(GO["couch1"]-4,GO["couch1"],.5),(GO["couch2"]-4,GO["couch2"],.6),(GO["couch3"]-5,GO["couch3"],.9),(GO["light"]-2,GO["light"],.7)])
        x=tune.tune(s.total,2.4,L,[(GO["couch1"]+1,.7),(GO["couch2"]+1,.8),(GO["couch3"]+1,1.1),(GO["light"]+1,.9),(s.SHOTS[-1][1]+.1,.9)],key=lambda t: [q for q,(_,a,_) in enumerate(s.SHOTS) if a<=t][-1]%4)[:n]; x=np.pad(x,((0,n-len(x)),(0,0))); g=.050/max(1e-6,float(np.sqrt((x**2).mean()))); return np.tanh(x*g*2.6)/2.6
SH_=lambda n: next((a,b) for k,a,b in T_["SHOTS"] if k==n)
if __name__=="__main__": Speed(D).cli()
