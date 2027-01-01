"""What If One Ant Doubled Every 3 Seconds? One film, one clock: the second of the film is the age of the ants."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from saga import *
import words,tune
KG=lambda n: 5e-6*2.**n; EARTH,SUN=5.972e24,1.989e30
NAMES=["","thousand","million","billion","trillion","quadrillion","quintillion","sextillion","septillion","octillion","nonillion","decillion","undecillion","duodecillion","tredecillion","quattuordecillion","quindecillion","sexdecillion","septendecillion","octodecillion","novemdecillion"]
def sig(x,k=3):
    """three digits that count, without useless zeros"""
    if x>=100: return f"{x:,.0f}"
    s=f"{x:.{max(0,k-1-int(math.floor(math.log10(x))))}f}"; return s.rstrip("0").rstrip(".") if "." in s else s
def words_(x,k=3):
    if x<1e6: return f"{x:,.0f}" if x>=100 else sig(x,k)
    i=int(math.log10(x)/3+1e-9); return sig(x/1e3**i,k)+" "+NAMES[i]
def weight(n):
    m=KG(n)
    if m<1e-3: return f"{m*1e6:,.0f} mg"
    if m<1: return f"{sig(m*1e3)} g ({sig(m*35.274,2)} oz)"
    if m<1e3: return f"{sig(m)} kg ({sig(m*2.20462)} lb)"
    if n<96: return words_(m/1e3)+" tons"
    if m<.9*EARTH: return f"{m/EARTH*100:.0f}% of the Earth"
    if n<112: return words_(m/EARTH,2 if m<10*EARTH else 3)+" Earths"
    if m<.9*SUN: return f"{m/SUN*100:.{0 if m>.095*SUN else 1}f}% of the Sun"
    return words_(m/SUN,2)+" Suns"
def clock(t):
    """the second the clock shows: real time, and at the end two jumps ahead"""
    if t<388: return t
    if t<394.7: return 388+(477.02-388)*sm(t,388,3.2)
    return 477.02+(585.02-477.02)*sm(t,394.7,1.95)
# what the ants have left behind: second, line, second line
MILE=[(30.0,"1,024 ants weigh as much as *1 nickel*",""),(45.0,"*1 cup* of ants",""),(60.0,"Heavier than *the cat*",""),(72.0,"Heavier than *Yellow*",""),(90.0,"Heavier than *an elephant*",""),(99.0,"More ants than *people on Earth*",""),(138.0,"Heavier than *the Empire State Building*",""),(153.0,"Heavier than *the Great Pyramid*",""),(165.0,"More ants than *in all of nature*",""),(171.0,"Heavier than *all people together*",""),(204.0,"Higher than *Mount Everest*",""),(207.9,"Heavier than *everything alive*",""),(244.8,"Heavier than *all the air*",""),(264.0,"Heavier than *all the oceans*",""),(282.0,"Heavier than *the Moon*",""),(327.0,"Heavier than *Jupiter*",""),(357.0,"Heavier than *the Sun*","57 seconds after the Earth"),(391.4,"Heavier than *the Milky Way*",""),(396.8,"Heavier than *everything we can see*","")]
OPT=("5 minutes","5 days","5 years")
def size_(s,f): return sum(tw(p,f) for p in s.split("*"))
class Ants(Saga):
    AT=words.AT; END=words.END; SHOTS=[("sA",0,69),("sB_1",69,103.6),("sB_2",103.6,132),("sD",132,171),("sE_1",171,182.4),("sAn",182.4,186.4),("sE_2",186.4,213),("sF",213,267),("sG",267,306),("sH",306,363),("sI",363,391),("sJ",391,404),("sK",404,442)]
    BEATS=dict(five=("a2","Five minutes"),days=("a2","Five days"),years=("a2","five years"),th=("a5","Ten doublings"),mi=("a5","Ten more will"),bi=("a5","a billion"),zeros=("a5","Every thirty"),anth=("e2","Anthony"),twenty=("k2","twenty minutes"),hours=("k2","forty-four"),food=("k3","runs out"),forever=("k3","Nothing"),yours=("k4","what did yours"),but=("k5","anything"))
    # ---- pieces
    def rich(s,c,L,x,y,f,a=1.,al="c",col="#FFFFFF"):
        X=x-(size_(L,f)/2 if al=="c" else size_(L,f) if al=="r" else 0)
        for i,p in enumerate(L.split("*")):
            if p: text(c,p,X,y,f,YEL if i%2 else col,a,800,"l",out=9); X+=tw(p,f)
    def pill(s,c,t,t0,d,L,sub="",x=960,y=966,f=58,mark=True):
        g=pop(t,t0,.32)*(1-sm(t,t0+d-.22,.22))
        if g<=0: return
        w=size_(L,f)+(96 if mark else 0)+76; h=98 if not sub else 138; c.save(); c.translate(x,y); c.scale(g,g); rr(c,-w/2+6,-h/2+8,w,h,44,"#000000",.30); rr(c,-w/2,-h/2,w,h,44,"#0B142B",.90); y0=20 if not sub else -2; X=-w/2+38
        if mark:
            c.drawCircle(X+34,y0-20,34,skia.Paint(Color=C4("#2FBF5B"),AntiAlias=True)); p=skia.Path(); p.moveTo(X+18,y0-19); p.lineTo(X+30,y0-6); p.lineTo(X+51,y0-34); c.drawPath(p,skia.Paint(Color=C4("#FFFFFF"),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=10,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)); X+=96
        for i,p in enumerate(L.split("*")):
            if p: text(c,p,X,y0,f,YEL if i%2 else "#FFFFFF",1,800,"l"); X+=tw(p,f)
        if sub: text(c,sub,0,46,36,"#AFC6F5",1,700,"c")
        c.restore()
    def options(s,c,t,T,t1,y=972,res=None):
        """three answers A B C; res: second at which A turns out to be right"""
        W_=[tw(o,54)+150 for o in OPT]; x=960-(sum(W_)+2*36)/2
        for i,(o,w,t0) in enumerate(zip(OPT,W_,T)):
            g=pop(t,t0,.3)*(1-sm(t,t1-.22,.22))
            if g>0:
                ok=res is not None and t>res; col=("#2FBF5B" if i==0 else "#59637A") if ok else "#0B142B"; z=1+.10*(ok and i==0)*math.exp(-(t-res)*3)*math.cos((t-res)*12) if ok else 1; c.save(); c.translate(x+w/2,y); c.scale(g*z,g*z); rr(c,-w/2+5,-50+7,w,100,50,"#000000",.3); rr(c,-w/2,-50,w,100,50,col,.94); c.drawCircle(-w/2+52,0,34,skia.Paint(Color=C4("#FFFFFF" if ok and i==0 else ("#F7C531","#4FB8FF","#FF7FA8")[i]),AntiAlias=True)); text(c,"ABC"[i],-w/2+52,17,48,"#0B142B",1,900,"c"); text(c,o,-w/2+102,19,54,"#FFFFFF",1 if not ok or i==0 else .6,800,"l"); c.restore()
            x+=w+36
    def tag_(s,c,t,t0,t1,L,x,y,f=46,col="#FFFFFF",fg="#0B142B"): g=pop(t,t0,.28)*(1-sm(t,t1-.2,.2)); s.tagp(c,L,x,y,f,col,g,fg)
    def line(s,c,t,t0,t1,L,y=900,f=66,x=960): a=sm(t,t0,.2)*(1-sm(t,t1-.2,.2)); z=.92+.08*pop(t,t0,.3); a>0 and (c.save(),c.translate(x,y),c.scale(z,z),s.rich(c,L,0,0,f,a),c.restore())
    def glow(s,c,x,y,r,col,a,k=2.1):
        if a<=0: return
        c.drawCircle(x,y,r*k,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kScreen,Shader=skia.GradientShader.MakeRadial((x,y),r*k,[C4(col,a*.25),C4(col,a*.9),C4(col,a*.32),C4(col,a*.08),C4(col,0)],[0,.97/k,1.18/k,1.55/k,1.])))
    def flash(s,c,t,t0,a=.9,d=.5,col="#FFFFFF"): u=(t-t0)/d; 0<=u<1 and c.drawRect(skia.Rect.MakeWH(1920,1080),skia.Paint(Color=C4(col,a*(1-u)**2)))
    def hud(s,c,t):
        a=1-sm(t,403.3,.4)
        if a<=0: return
        T=clock(t); n=int(T/3+1e-6); u=(T%3)/3; ff=388<t<391.25 or 394.7<t<396.7; b=math.exp(-(T%3)*5.) if not ff else 0
        rr(c,36,30,346,128,34,"#0B142B",.80*a); q=skia.Paint(Color=C4("#33467F",a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=13); c.drawCircle(104,94,38,q); p=skia.Path(); p.addArc(skia.Rect.MakeLTRB(66,56,142,132),-90,360*(u if not ff else (t*2.3)%1)); c.drawPath(p,skia.Paint(Color=C4(YEL,a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=13,StrokeCap=skia.Paint.kRound_Cap)); k=int(T); text(c,f"{k//60}:{k%60:02}",268,125,88,"#FFFFFF",a,900,"c")
        if ff:
            for j in(0,1): p=skia.Path(); X=404+j*34; p.moveTo(X,68); p.lineTo(X+32,94); p.lineTo(X,120); p.close(); c.drawPath(p,skia.Paint(Color=C4(YEL,a),AntiAlias=True))
        N=2**n; L1=(f"{N:,}" if N<1e6 else words_(float(N)))+(" ants" if N>1 else " ant"); L2=f"{N:,}" if N>=1e6 else ""; L3=weight(n); f2=32 if len(L2)<48 else 27 if len(L2)<62 else 23; w=max(tw(L1,64),tw(L2,f2,700) if L2 else 0,tw(L3,46)); h=150 if not L2 else 190
        rr(c,1884-w-60,30,w+60,h,34,"#0B142B",.74*a); c.save(); c.translate(1854,92); z=1+.085*b; c.scale(z,z); text(c,L1,0,0,64,"#FFFFFF",a,900,"r"); c.restore(); y=92
        if L2: y+=42; text(c,L2,1854,y,f2,"#9FC3FF",a,700,"r")
        text(c,L3,1854,y+56,46,YEL,a,800,"r")
    # ---- the film
    def draw(s,c,t):
        if 345.03<=t<375.1:      # light around the stars
            ho=t>=363; x,y=s.an("ball"); r=abs(s.an("ballr")[0]-x); k=(t-345)/12; col=mixcol("#FF9A4A","#FFE2A0",min(1,k)) if t<357 else mixcol("#FFE2A0","#6FA4FF",sm(t,357,6)); s.glow(c,x,y,r,col,.75+1.0*math.exp(-(t-345.03)*2.5)*(t<350),2.0 if not ho else 1.75)
            if 350.6<t<363: x,y=s.an("sun"); s.glow(c,x,y,abs(s.an("sunr")[0]-x),"#FFB53A",.7,1.8)
        if 337<t<345.03: x,y=s.an("ball"); s.glow(c,x,y,abs(s.an("ballr")[0]-x),"#FF5A1E",.75*sm(t,337,8),1.6)
        if 375.1<t<391: x,y=s.an("hole"); s.glow(c,x,y,abs(s.an("holer")[0]-x)*1.1,"#FF8A3A",.45*sm(t,375.3,1.),2.4)
        if 391<=t<395.2: x,y=s.an("hole"); s.glow(c,x,y,70,"#FFC46A",.8*(1-sm(t,394.6,.5)),3.4)
        if t<3.4: x,y=s.an("ant"); s.tag_(c,t,.75,3.1,"Anthony",x+330,y+250,58)
        s.line(c,t,3.0,6.3,"*×2* every *3 seconds*",930,84)
        s.line(c,t,7.0,16.2,"How long until they outweigh the *EARTH*?",872,70); s.options(c,t,(s.five,s.days,s.years),16.2)
        s.line(c,t,16.6,20.4,"runs in *real time*",114,52,620)
        for t0,L,q in((s.th,"1,000","0:30"),(s.mi,"1,000,000","1:00"),(s.bi,"1,000,000,000","1:30")):
            g=pop(t,t0,.3)*(1-sm(t,42.6,.3)); X=(430,880,1440)[("0:30","1:00","1:30").index(q)]
            if g>0: w=tw(L,60)+70; c.save(); c.translate(X,960); c.scale(g,g); rr(c,-w/2,-78,w,148,36,"#0B142B",.90); text(c,q,0,-24,42,"#9FC3FF",1,800,"c"); text(c,L,0,44,60,"#FFFFFF",1,900,"c"); c.restore()
        for t0,L,sub in MILE:
            if t0-.1<t<t0+3.6: s.pill(c,t,t0+.05,3.4 if not sub else 4.2,L,sub,1130 if 103<t0<132 else 960)
        if 76.6<t<79.2: x,y=s.an("yellow"); s.tag_(c,t,77.0,79.1,"nope.",x+120,y-30,46)
        if 91.2<t<99: x,y=s.an("elephant"); s.tag_(c,t,91.3,95.5,"5.4 tons",x-330,y+110,50)
        if 104.9<t<122.9:      # how full the garden is
            n=int(t/3+1e-6); L={35:"1/32 full",36:"1/16 full",37:"1/8 full",38:"1/4 full",39:"1/2 full",40:"FULL"}[min(40,n)]; x,y=s.an("lev"); g=min(1,pop(t,105.0,.3))*(1+.16*math.exp(-(t-3*n)*5))*(1-sm(t,122.7,.2)); s.tagp(c,L,min(1780,x+10),min(1000,y-34),48 if n<39 else 60,"#FFFFFF" if n<39 else YEL,g)
            s.line(c,t,105.4,111.6,"When is it *half* full?",960,70,1180)
        s.line(c,t,122.9,130.2,"from half full to full: *one* doubling",960,70,1180)
        if 133.5<t<137.6: x,y=s.an("esb"); s.tag_(c,t,134.3,137.6,"331,000 tons",x+190,y+250,44)
        if 155.5<t<160: x,y=s.an("pyr"); s.tag_(c,t,155.6,159.6,"6 million tons",x,y-40,44)
        s.line(c,t,180.1,182.3,"1 *quintillion* ants",950,84)
        if t>183.2 and t<186.4: x,y=s.an("ant"); s.tag_(c,t,s.anth,186.6,"Anthony!",x-330,y-40,64)
        s.line(c,t,190.2,195.2,"1,000,000,000,000,000,000",960,92)
        if 197.3<t<202.4: x,y=s.an("plane"); s.tag_(c,t,197.5,202.2,"planes fly here",x,y-70,40)
        if 205.3<t<212: x,y=s.an("everest"); s.tag_(c,t,207.95,211.6,"Everest 29,032 ft",min(1640,x+40),y-44,44)
        s.line(c,t,222.2,227.7,"*65 feet* deep (20 meters)",960,74); s.line(c,t,237.05,239.9,"*half* the planet",960,84); s.line(c,t,240.1,244.3,"*ALL* of it",960,96)
        if 272<t<282: x,y=s.an("moon"); s.tag_(c,t,272.4,281.6,"Moon",x,y-54,46)
        if 286.6<t<300: x,y=s.an("earth"); s.tag_(c,t,286.9,290.9,"Earth",x,y-56,50)
        for t0,L in((291.03,"13%"),(294.03,"27%"),(297.03,"53%")):
            if t0<=t<t0+2.97: z=pop(t,t0,.3); c.save(); c.translate(960,320); c.scale(z,z); text(c,L,0,0,190,YEL,1,900,"c",out=16); text(c,"of the Earth",0,66,48,"#FFFFFF",1,800,"c",out=8); c.restore()
        if 300.03<=t<306.3: z=pop(t,300.05,.35)*(1-sm(t,306.0,.3)); c.save(); c.translate(1475,800); c.scale(z,z); text(c,"5 MINUTES",0,0,130,YEL,1,900,"c",out=16); text(c,"heavier than the Earth",0,70,56,"#FFFFFF",1,800,"c",out=9); c.restore()
        s.options(c,t,(300.9,300.95,301.0),306.2,res=301.6)
        s.line(c,t,307.9,316.9,"The Sun = *330,000* Earths",900,76); s.line(c,t,312.6,316.9,"how much longer?",986,58)
        if 331.2<t<344.8:      # gravity
            x,y=s.an("ball"); r=abs(s.an("ballr")[0]-x); a=sm(t,331.2,.4)*(1-sm(t,344.3,.4)); q=((t*.9)%1)
            for i in range(10): w=math.tau*i/10+.16; o=r*(1.52-.34*q); s.arrow(c,x+math.cos(w)*(o+r*.20),y+math.sin(w)*(o+r*.20),x+math.cos(w)*o,y+math.sin(w)*o,"#8FC0FF",a*math.sin(math.pi*min(1,q*1.05)),13)
            s.line(c,t,333.2,339.2,"its own *gravity* squeezes it",980,64)
        s.line(c,t,345.1,349.8,"It's a *STAR!*",975,104); s.flash(c,t,345.03,.95,.7); s.flash(c,t,375.0,1.,.9)
        s.line(c,t,377.7,382.4,"a *black hole* made of ants",975,84); s.line(c,t,383.2,388.0,"Physics says *stop*. Math doesn't care.",975,70)
        # the end
        s.line(c,t,404.9,407.6,"*1* ant",930,92); s.line(c,t,408.1,410.7,"Can that *really* happen?",130,84); s.line(c,t,411.0,s.hours-.25,"1 bacterium: *×2* every *20 minutes*",130,76); s.line(c,t,s.hours-.15,420.0,"*44 hours* and it's heavier than the Earth",130,76); s.line(c,t,s.food,s.forever-.1,"out of *food*",130,92); s.line(c,t,s.forever,426.2,"Nothing doubles *forever*.",130,84)
        s.line(c,t,427.2,434.1,"What did *your* gut say?",872,70); s.options(c,t,(s.yours,s.yours+.15,s.yours+.3),434.1)
        s.line(c,t,434.5,442.3,"What should we *double* next?",150,84)
        g=pop(t,437.7,.35)
        if g>0: c.save(); c.translate(960,975); z=g*(1+.05*max(0,math.sin((t-438.2)*5))*(t<440.2)); c.scale(z,z); rr(c,-190,-52,380,104,52,"#E5122B"); text(c,"Subscribe",0,20,60,"#FFFFFF",1,800,"c"); c.restore()
        s.hud(c,t)
    # ---- sound
    def sounds(s):
        E=[(3.*k,"wood",330*2**((k%5)/5),.30,(-.3,.3)[k%2]) for k in range(1,11)]
        for a,g in((89.95,1.),(152.95,1.),(203.93,1.),(268.95,.8),(271.3,.6),(285.55,1.),(300.05,1.),(324.2,.7)): E.append((a,"thud",62.,g,0))
        E+=[(a,"clack",900.,.5,0) for a in(103.93,104.07,104.21,104.35,43.8,23.4,56.0,67.3,436.5)]
        for a,b in((114,120),(291,300),(354,357)): E+=[(float(k),"tick",1700.+40*(k-a),.34,0) for k in range(a,b)]
        return E
    def track(s,out):
        s.UI=[(t0,"ding") for t0,*_ in MILE]+[(a,"ding") for a in(117.,120.,300.1,301.6,345.05)]+[(a,"whoosh") for a in(69.,103.5,122.9,132.,171.,182.3,186.3,213.,267.,284.4,306.,322.9,350.5,363.,374.6,388.2,394.8,404.,408.3,425.5)]; return super().track(out)
    def bed(s,n):
        L=dict(pluck=[(0,.5),(6,.55),(7,.75),(30,.85),(103,.9),(105,.35),(117,.45),(120,.5),(122,.8),(213,.7),(240,.6),(244,.9),(285,.9),(299,1.),(299.4,0),(302,.0),(304,.7),(345,.9),(363,1.),(366,.5),(374,.6),(375,0),(381,.25),(388,.3),(391,.5),(404,.3),(408,.7),(436,.8),(442,.5)],
            fast=[(0,0),(284,0),(290,.25),(299.2,.8),(299.5,0),(337,0),(344.8,.5),(345,.55),(362,.5),(363,0),(387.5,0),(388,.6),(391,.8),(391.4,0),(394.6,.5),(396.6,.8),(397,0)],
            bass=[(0,0),(6,.0),(7,.5),(30,.65),(103,.8),(105,.2),(116,.2),(117,.7),(122,.55),(132,.9),(213,.7),(240,.9),(299.2,1.),(299.5,0),(303,.4),(317,.7),(345,1.),(363,.9),(370,.3),(375,0),(404,0),(410,.5),(442,.4)],
            pad=[(0,.35),(16,.5),(60,.5),(104,.8),(122,.5),(171,.9),(213,1.),(299.2,1.),(299.5,0),(300.2,1.),(345,1.1),(374,1.),(375.2,0),(380,.4),(391.5,1.3),(403,1.3),(405,.5),(442,.5)],
            kick=[(0,0),(29.9,0),(30,.35),(60,.5),(103.5,.55),(104,0),(116.9,0),(117,.6),(121,.6),(122,0),(131.9,0),(132,.65),(212,.7),(213,.4),(239.9,.4),(240,.8),(243,.4),(285,.6),(290,.85),(299.2,1.),(299.4,0),(316.9,0),(317,.5),(345,.8),(363,.8),(366,.3),(374,0),(404,0),(409,.3),(442,.2)],
            hat=[(0,0),(16,0),(17,.06),(60,.09),(103,.10),(104,0),(132,.10),(213,.05),(240,.08),(299,.16),(299.4,0),(317,.08),(345,.14),(363,.10),(370,0),(409,0),(410,.05),(442,.03)],
            climb=[(0,0),(3,.9),(30,.9),(60,.75),(103,.7),(104,1.),(122,1.),(132,.7),(240,.8),(299,1.),(301,0),(317,.6),(363,.8),(374,.6),(375,0)],
            drone=[(0,0),(104,0),(106,.35),(117,.5),(120,0),(171,.1),(213,.35),(240,.3),(290,.2),(299,.5),(299.4,0),(300,.45),(317,.2),(345,.1),(363,.4),(374.6,1.),(375.1,1.2),(388,.9),(404,.5),(406,0)],
            rise=[(112,117,.35),(290,299.5,.9),(337,345,.6),(366,374.9,1.1),(388,391.3,.7),(394.6,396.7,.7)])
        x=tune.tune(s.total,3.,L,[(60,.25),(90,.35),(117,.35),(120,.5),(132,.4),(153,.5),(171,.4),(204,.5),(240,.7),(285.5,.5),(300.03,1.2),(345.03,.9),(357,.5),(375.0,1.3),(391.3,.6),(396.7,.8)],key=lambda t: min(5,int(t//60)) if t<404 else 0)[:n]; x=np.pad(x,((0,n-len(x)),(0,0))); g=.052/max(1e-6,float(np.sqrt((x**2).mean()))); return np.tanh(x*g*2.6)/2.6
def mixcol(a,b,u): return "#"+"".join("%02X"%int(round(int(a[i:i+2],16)*(1-u)+int(b[i:i+2],16)*u)) for i in(1,3,5))
if __name__=="__main__": Ants(D).cli()
