"""x15, part 2 (0 to 124 s): the twins at the party, the rule, Nepal's tablecloth, the test with the dots, round one face to face, round two from behind"""
from show15 import *
POPU="us gb br in id ph jp mx ng de fr it ca za eg tr kr ar es pk bd vn th my au ke et ua pl se ch gr nl be pt co pe cl ve cu jm sa ma dz".split()
X1,X2,YF=322.,1598.,880.; HX,HW=316.,466.
def gone(t,q): return t>=DIE[IX9[q]]
class SceneA(Show15):
    def two(s,c,t,a,b,w=430.,x1=X1,x2=X2,y=YF,ka={},kb={},names=True,dance=1.):
        """two guests left and right; they fall when their time has come"""
        for q,x,k in((a,x1,ka),(b,x2,kb)):
            if q is None: continue
            d=DIE[IX9[q]]; kw=dict(dance=dance,look=(.8 if x<960 else -.8,0.)); kw.update(k); f=t>=d-.02
            if f: kw.update(fear=1.,up=1.,dance=0.,lid=0.)
            drop15(c,t,d,x,y,w,lambda dy,q=q,x=x,kw=kw: guest(c,qz(q),x,y+dy,w,t,sh=dy==0,**kw)); names and t<d and s.nametag(c,UP9[IX9[q]],x,y+54,46,col="#FFFFFF")
    # --- 0: the same outfit --------------------------------------------------------------------------------------------------
    def do_hook(s,c,t,a,b):
        sc=1.30; h=float(sm(t,sc-.03,.10))*(1-float(sm(t,W("o3","Out"),.3))); fr=t>=sc; od=W("o3","Out"); dd=od+.10
        for q in("td","ro"): DIE15[q]=dd
        s.club(c,t,hush=h)
        if t<sc: s.ledvis(c,t,0); s.ledtext(c,t,[("NO TWINS",176,PINK,-95),("ALLOWED!",176,GOLD,95)],-9.,bg=True,dark=.45)
        elif t<Z_("o1")+.12: s.ledbob(c,t,brow=.9,look=(0,.2),big=1.12)
        elif t<AT["o3"]-.05:
            D=s.duel("td","ro","front"); s.led(c,D.image(0.)); s.ledtext(c,t,[("SAME",190,"#FFFFFF",-95),("OUTFIT?!",190,GOLD,95)],W("o2","same"),dark=.52)
        elif t<od: s.ledbob(c,t,brow=.9,look=(0,.5))
        else: s.led(c,s.duel("td","ro","front").image(0.)); s.stamp15(c,"OUT!",t,od,b+1,960,352,240,rot=-7)
        s.desk(c,t,hush=h,look=(0,-.3),brow=.7 if fr else .2)
        for q,x,sg in(("td",HX,1),("ro",1920-HX,-1)):
            kw=dict(dance=1.,look=(.3*sg,.1),up=.0) if not fr else dict(dance=0.,look=(sg,0.),shock=1.,lid=0.,brow=-.9,up=.25*(t>AT["o2"]))
            if t>=dd-.35: kw.update(look=(0,1.))
            if t>=dd: kw.update(fear=1.,up=1.)
            drop15(c,t,dd,x,YF,HW,lambda dy,q=q,x=x,kw=kw: guest(c,q,x,YF+dy,HW,t,sh=dy==0,ph=.0 if x<960 else 1.,**kw)); t<dd and s.nametag(c,UP9[IX9[q]],x,YF+58,54)
        if sc+.05<t<dd-.3: s.say(c,"!?",HX-150,420,80,t,sc+.06,AT["o2"]+.5); s.say(c,"!?",1920-HX+150,420,80,t,sc+.18,AT["o2"]+.5)
        s.hosts(c,t,m=False,gk_=dict(shock=.6*(fr and t<dd),look=(.6,-.8)))
    def do_rule(s,c,t,a,b):
        r=W("o4","only one"); tw_=W("o4","twin"); o=W("o4","out",-.02)
        s.club(c,t)
        if t<r: s.ledvis(c,t,1); s.ledtext(c,t,[("BOB'S",150,"#FFFFFF",-170),("FLAG",230,PINK,0),("PARTY",150,GOLD,172)],a+.05,dark=.40)
        elif t<tw_: s.ledvis(c,t,2); s.ledtext(c,t,[("ONLY",150,"#FFFFFF",-100),("ONE RULE",190,GOLD,90)],r,dark=.50)
        else:
            s.led(c,visuals(t,0,.75),n=40,m=30)
            for X,k in((LX+205,0),(LX+595,1)): cardf(c,"ie",X,LY+205,300,1,2.*math.sin(t*3+k*PI))
            text(c,"=",960,LY+236,120,"#FFFFFF",1,900); t>=o and s.stamp15(c,"OUT!",t,o,b+1,960,LY+440,210,rot=-5); t<o and s.ledtext(c,t,[("TWINS",200,GOLD,150)],tw_,bg=False)
        s.crowd15(c,t,POPU); s.hosts(c,t,h=230.)
    def do_wall(s,c,t,a,b):
        q=W("o6","Quick",-.05); u=W("o5","only one"); sw=(t-u)/1.1
        def hit(i):
            if 0<sw<1.25: x=TOP.place(i,t)[0]; return max(0.,1-abs(x/1920-sw*1.1+.05)*9)
            return 0.
        s.above(c,t,side=False,hit=hit); tx="195 FLAGS" if t<u else "ONLY 1 IS UNIQUE" if t<q else "FIND YOUR FLAG!"; t0=a if t<u else u if t<q else q; big(c,tx,960,46,70,t,t0,b,GOLD if t>=q else "#FFFFFF")
        if t>=q: z=(b-t)/(b-q); rr(c,560,80,800,7,3.5,"#FFFFFF",.20); rr(c,560,80,800*z,7,3.5,GOLD,1)
    # --- Nepal -------------------------------------------------------------------------------------------------------------
    def do_cloth(s,c,t,a,b):
        e_=W("n1","Nepal"); r=W("n1","not even"); d=W("n2","tablecloth",-.25); s.club(c,t); w=640.; x,y=960.,1000.
        if t<r: s.ledvis(c,t,1); s.ledtext(c,t,[("WHO WINS?",170,GOLD,-170)],a+.1,dark=.35)
        else: s.led(c,visuals(t,0,.8),n=40,m=30)
        fall=ease((t-d)/.42); on=t>=d+.42; q="npc" if on else "np"; sh_=.5*math.sin((t-d-.42)*22)*math.exp(-5*(t-d-.42)) if on else 0.
        guest(c,q,x,y,w,t,1. if not d-.1<t<d+.9 else 0.,look=(0,-1.) if W("n2","So Nepal")<t<d+.4 else (.2*math.sin(t*2),.1),rot=sh_*3,brow=.7 if on and t<d+2. else 0.)
        if r<=t<d and not on:
            k=pop(t,r+.05,.2,0); L_=x-w/2; T_0=y-.20*w-.75*w; p=P("#FF7A8A",k,5.); p.setPathEffect(skia.DashPathEffect.Make([18,12],t*40%30)); c.drawRect(skia.Rect.MakeXYWH(L_-6,T_0-6,w+12,.75*w+12),p); tag(c,"not a rectangle!",x+w*.22,y-.20*w-.12*w,40,"#FF9AA6",k)
        if d-.02<t<d+.42: h=w*.75; Y=(y-.20*w-h/2)-(1-fall)*900; c.drawRoundRect(skia.Rect.MakeXYWH(x-w/2,Y-h/2,w,h),20,20,P("#FFFFFF")); [c.drawCircle(x-w/2+18+j*(w-36)/15,Y+h/2,17,P("#FFFFFF")) for j in range(16)]
        on and [c.drawCircle(x-w/2+16+j*(w-32)/17,y-.20*w+6,13,P("#FFFFFF",1)) for j in range(18)]
        s.say(c,"Seriously?",x+40,y-w*.75-.20*w-90,56,t,d+.62,AT["n3"]+.9); s.nametag(c,"NEPAL",x,y+48,54); s.hosts(c,t,h=236.,gk_=dict(cheer=.8*(t>=AT["n3"]) or 0.))
    # --- the test -----------------------------------------------------------------------------------------------------------
    def do_test(s,c,t,a,b):
        """the wall of lights from close by"""
        D=s.duel("td","ro","front"); x,y,w,h=70.,132.,1180.,885.; one=W("t1","We put",.15); two=W("t1","on top",-.1); ck=W("t1","and check",-.05); dots=W("t1","fourteen",-.1); lg=W("t1","Same color",-.05); res=W("t2","all lights",-.1); tw_=W("t3","twins",-.03); fl=DIE[IX9["td"]]
        c.drawRect(skia.Rect.MakeWH(1920,1080),grad(0,0,0,1080,(("#0B0526",1,0),("#220E54",1,.6),("#3A1670",1,1)))); beams(c,t,.6); big(c,"THE TWIN TEST",660,66,86,t,a+.1,1e9,GOLD); rr(c,x-20,y-20,w+40,h+40,22,"#05030F",1); rr(c,x-20,y-20,w+40,h+40,22,"#5B49C8",.9,4.); s.bulbs(c,t,0.,x,y,w,h)
        if t<ck:
            c.save(); c.clipRect(skia.Rect.MakeXYWH(x,y,w,h)); c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),P("#0A0628")); u=ease((t-one)/.45); v=ease((t-two)/.55)
            if u>0: cardf(c,"td",x+w/2,y+h/2,w*.82*u if u<1 else w*.82+(w-w*.82)*v,1,sh=False)
            if t<one: s.ledvis(c,t,0,x=x,y=y,w=w,h=h); s.ledtext(c,t,[("HOW DO WE",200,"#FFFFFF",-120),("FIND TWINS?",200,PINK,120)],a+.15,x,y,w,h,dark=.5)
            if v>0: cardf(c,"ro",x+w/2+(1-v)*900,y+h/2,w*.82+(w-w*.82)*v,.55 if v>.5 else .9,(1-v)*9,sh=False)
            c.restore()
        else:
            u=min(1.,max(0.,(t-res+.9)/1.2)); s.led(c,D.image(u) if t>=res-.9 else D.image(0.),x,y,w,h)
            if t<res-.9: g=min(1.,(t-ck)/.3); c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),P("#05030F",.34*g))
            if ck<=t<lg: z=(t-ck)/.5; n=12; [c.drawCircle(x+w*(i+.5)/n,y+h*(j+.5)/9,16*min(1.,max(0.,z*2-(i+j)/20)),P("#FFFFFF",.5*max(0.,1-max(0.,t-ck-.5)/.4))) for i in range(n) for j in range(9)]
            if lg<=t<res-.9:      # one piece of the wall, very large
                k=pop(t,lg,.25,.15); c.save(); c.translate(x+w/2,y+h/2); c.scale(k,k); rr(c,-330,-250,660,500,24,"#05030F",.96); rr(c,-330,-250,660,500,24,GOLD,1,5.)
                for i in range(8):
                    for j in range(5): on=(t-lg-.25)*9>i+j*.5; col="#FECB00" if i>=3 else "#002664"; X,Y=-266+i*76,-118+j*76; c.drawCircle(X,Y,31,P(col if on else mixk(col,"#05030F",.72))); on and c.drawCircle(X-9,Y-10,8,P("#FFFFFF",.55))
                text(c,"SAME COLOR = LIGHT ON",0,-186,48,"#FFFFFF",1,900); c.restore()
            if 0<u<1: X=x+w*u; c.drawRect(skia.Rect.MakeLTRB(X-60,y,X+5,y+h),skia.Paint(BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeLinear([(X-60,0),(X+5,0)],[C4("#FFFFFF",0),C4("#FFFFFF",.85)])))
        for q,Y,t0 in(("td",232.,one),("ro",516.,two)):
            g=pop(t,t0,.22,.25)
            if g>0:
                f=max(0.,t-fl); Y2=Y+1900*f*f; cardf(c,q,1592,Y2,280*g,1,f*80); f<=0 and s.nametag(c,UP9[IX9[q]],1592,Y+138,42,g)
        if t>=dots: n=D.count(u) if t>=res-.9 else 0; k=pop(t,dots,.2,.2); tag(c,f"{n:,} of 14,400 dots" if t>=res-.9 else "14,400 dots",1592,744,44,"#FFFFFF",k); t>=res and big(c,"100%",1592,850,190,t,res+.25,1e9,GREEN)
        if t>=AT["t3"]: big(c,"95% or more",1592,966,64,t,AT["t3"],1e9,"#FFFFFF"); s.stamp15(c,"TWINS!",t,tw_,b+1,x+w/2,y+h/2,250,rot=-9)
    # --- round one ---------------------------------------------------------------------------------------------------------
    def title15(s,c,t,a,n,tx,col,mode,L=POPU,dance=1.,**k):
        s.club(c,t); s.ledvis(c,t,mode); s.ledtext(c,t,[(f"ROUND {n}",230,"#FFFFFF",-105),(tx,170,col,115)],a+.05,dark=.45); s.crowd15(c,t,L,dance=dance,**k); s.board(c,t)
    def do_r1(s,c,t,a,b): s.title15(c,t,a,1,"FACE TO FACE",GOLD,0,[q for q in POPU if q not in("td","ro")])
    def pct(s,c,t,D,t0,d,tx=None,**k):
        """what the front of the desk says while the lights are checked"""
        u=min(1.,max(0.,(t-t0)/d)); v=100*D.count(u)/ALL; s.desk(c,t,tx=(tx or f"{D.pct:.1f}%" if D.pct<99.995 else "100%") if u>=1 else f"{v:.0f}%",col=GREEN if u<1 or D.pct>=95 else "#FFB02E",k=1+.25*math.exp(-7*max(0.,t-t0-d))*(u>=1),**k)
    def do_monaco(s,c,t,a,b):
        m1=AT["a3"]-1.10; D=s.duel("mc","id","front"); S_=s.duel("id","sg","front"); sg=W("a3","And Singapore",-.1); ck=W("a3","One hundred",-.55); c2=W("a3","Singapore",.25); out=DIE[IX9["mc"]]; s.club(c,t)
        if t<ck: s.ledvis(c,t,2); s.ledtext(c,t,[("WHO WORE",170,"#FFFFFF",-95),("IT FIRST?",170,GOLD,95)],W("a2","Who"),dark=.5)
        elif t<sg+.1: s.leddu(c,t,D,ck,.55)
        elif t<AT["a4"]-.05: s.leddu(c,t,S_,c2,.5)
        elif t<out: s.ledbob(c,t,brow=.8,look=(0,.4))
        else: s.led(c,visuals(t,0,.5),n=40,m=30); s.stamp15(c,"OUT!",t,out-.02,b+1,960,352,240,rot=-7)
        if t<ck: s.desk(c,t)
        elif t<sg+.1: s.pct(c,t,D,ck,.55)
        else: s.desk(c,t); sg+.1<=t<AT["a4"]-.05 and big(c,f"{min(1.,max(0.,(t-c2)/.5))*S_.pct:.0f}%",960,LY+LH-84,110,t,c2,1e9,GREEN,out=16)
        s.two(c,t,"mc","id"); s.say(c,"Me! Since 1881!",X1,455,54,t,m1-.25,ck+.9); s.say(c,"Me! Since 1293!",X2,455,54,t,m1+.45,ck+.9)
        if t>=sg-.1: u=ease((t-sg+.1)/.35); X=960.; Y=1010+(1-u)*420; w=330.; d=DIE[IX9["sg"]]; drop15(c,t,d,X,Y,w,lambda dy: guest(c,"sg",X,Y+dy,w,t,1.*(t<d),look=(0,1. if t>=AT["a4"] else .0),fear=1.*(t>=d),up=1.*(t>=d),sh=dy==0)); t<d and s.nametag(c,"SINGAPORE",X,Y+44,38)
        t<sg-.1 and s.hosts(c,t,m=False) or t>=sg-.1 and s.hosts(c,t,g=False); s.board(c,t)
    def do_aus(s,c,t,a,b):
        D=s.duel("au","nz","front"); ck=AT["a6"]-.75; out=DIE[IX9["au"]]; s.club(c,t)
        if t<ck: s.ledvis(c,t,1); s.ledtext(c,t,[("TOTALLY",170,"#FFFFFF",-95),("DIFFERENT?",170,GOLD,95)],a+.4,dark=.5)
        elif t<AT["a7"]-.05: s.leddu(c,t,D,ck,.65)
        elif t<out: s.ledbob(c,t,brow=.3,look=(0,.4),smile=1.)
        else: s.led(c,D.image(1.)); s.stamp15(c,"OUT!",t,out-.02,b+1,960,352,240,rot=-7)
        s.desk(c,t) if t<ck else s.pct(c,t,D,ck,.65); s.two(c,t,"au","nz"); s.say(c,"We look nothing|alike, mate!",X1,455,50,t,W("a5","we look",-.05),ck+.5); s.say(c,"Nothing, mate!",X2,455,50,t,W("a5","alike",.1),ck+.5); s.hosts(c,t,m=False,quiet=("a5",)); s.board(c,t)
    def do_mont(s,c,t,a,b):
        """four families in a row"""
        k=next((j for j,(g,x,y) in enumerate(MONT) if t<y),3); g,t0,t1=MONT[k]; t0=max(t0,a); L=len(g); c0=t0+.22; s.club(c,t); Ds=[s.duel(g[0],q,"front") for q in g[1:]]
        if k<3:
            j=0 if L==2 or t<c0+.60 else 1; D=Ds[j]; s.leddu(c,t,D,c0+.60*j,.35); s.pct(c,t,D,c0+.60*j,.35) if L==2 else None
        else:
            e1,e2=AT["a9"],AT["a10"]; D=Ds[0]
            if t<e1: s.leddu(c,t,D,c0,.5)
            else:
                s.led(c,D.image(1.)); z=ease((t-e1)/.3); ringmark(c,LX+LW/2,LY+LH/2,150*(1.6-.6*z),t,GOLD,z,8.); t>=e2 and big(c,"ONLY 3%",LX+LW/2,LY+LH-84,92,t,W("a10","three"),b,GOLD,out=14)
            s.pct(c,t,D,c0,.5)
        if L==3:
            w=392.
            for q,x in zip(g,(350,960,1570)): d=DIE[IX9[q]]; kw=dict(look=(0,1.) if t>=d-.25 else ((960-x)/700,0.)); t>=d and kw.update(fear=1.,up=1.,dance=0.); u=pop(t,t0,.22,.12); drop15(c,t,d,x,1000.,w,lambda dy,q=q,x=x,kw=kw: guest(c,q,x,1000+dy+(1-u)*300,w,t,sh=dy==0,**kw)); t<d and s.nametag(c,UP9[IX9[q]],x,1046,44,min(1.,u))
        else: s.two(c,t,*g,ka=dict(look=(.8,0)),kb=dict(look=(-.8,0)))
        k==3 and s.hosts(c,t,m=t>=AT["a10"]-.1); s.board(c,t)
    def do_g1(s,c,t,a,b): s.above(c,t,warn=a+.05)
    # --- round two ---------------------------------------------------------------------------------------------------------
    def do_r2(s,c,t,a,b): s.title15(c,t,a,2,"TURN AROUND",CYAN,1,[q for q in POPU if not gone(t,q)],turn=min(1.,max(0.,(t-a-.75)/.35))-min(1.,max(0.,(t-a-1.25)/.35)))
    def do_ire(s,c,t,a,b):
        D=s.duel("ci","ie","back"); ta=AT["b3"]+.55*DUR["b3"]; tu=ease((t-AT["b4"]+.35)/.55); ck=W("b5","From behind",.1); s.club(c,t); g1,g2=W("b2","Green"),W("b2","Ivory")
        if t<AT["b3"]-.05: s.ledvis(c,t,1); s.ledtext(c,t,[("IRELAND",180,"#FFFFFF",-100),("IS SAFE?",180,GREEN,95)],a+.05,dark=.5)
        elif t<Z_("b3")+.1: s.ledbob(c,t,brow=.4,look=(-.8,.5))
        elif t<ck: s.ledvis(c,t,1); s.ledtext(c,t,[("FRONT",150,"#FFFFFF",-150),("AND BACK!",170,GOLD,90)],W("b5","two sides"),dark=.5)
        else: s.leddu(c,t,D,ck,.9)
        s.desk(c,t,look=(-.7,.2)) if t<ck else s.pct(c,t,D,ck,.9)
        s.two(c,t,"ie","ci",ka=dict(turn=tu,brow=.6*(AT["b3"]<t<AT["b4"]),look=(.6,-.2) if t<AT["b3"] else (1.,-.6)),kb=dict(look=(-.9,.0),shock=.7*(t>AT["b4"]),lid=.1))
        for q,x,t0,cs in(("ie",X1,g1,("GREEN","WHITE","ORANGE")),("ci",X2,W("b2","orange, white"),("ORANGE","WHITE","GREEN"))):
            for j,n in enumerate(cs): z=pop(t,(W("b2",n.lower() if (q=="ci" or j) else "Green",-.05,1 if q=="ie" and n=="ORANGE" and False else 0) if q=="ie" else t0+.42*j),.18,.3)*(t<AT["b3"]); z>0 and text(c,n,x+(j-1)*143,YF-.20*430-.75*430*.5+10,30*min(1.,z)+1,{"GREEN":"#FFFFFF","WHITE":"#1A1030","ORANGE":"#FFFFFF"}[n],1,900)
        s.hosts(c,t,m=t>=AT["b5"]-.1,g=t<AT["b5"]-.1); s.board(c,t)
    def do_runner(s,c,t,a,b):
        """a true story: the flag that was turned around"""
        g=W("b6","won gold"); no=W("b6","no flag"); bo=W("b6","borrowed",-.1); tn=W("b6","just turned",.05); u=ease((t-tn)/.55); s.club(c,t,floor_=False); end=AT["b7"]-.05; out=DIE[IX9["ie"]]
        c.drawRect(skia.Rect.MakeLTRB(0,640,1920,1080),grad(0,640,0,1080,(("#7A2A1E",1,0),("#C2472E",1,1)))); [c.drawLine(960+(i-4)*150,640,960+(i-4)*560,1080,P("#FFFFFF",.55,5.)) for i in range(9)]
        if t<end: s.ledvis(c,t,2); s.ledtext(c,t,[("2018",230,GOLD,-165),("WORLD INDOOR",104,"#FFFFFF",10),("60 METERS",104,"#FFFFFF",140)],W("b6","2018",-.1),dark=.60)
        elif t<out: s.ledbob(c,t,smile=1.,look=(0,.3))
        else: s.led(c,s.duel("ci","ie","back").image(1.)); s.stamp15(c,"OUT!",t,out-.02,b+1,960,352,240,rot=-7)
        x=960.; yy=960.
        if t<end:
            j=abs(math.sin(t*7))*26
            # the runner: a ball in the colors of the Ivory Coast, with a medal
            X=560.; flag(c,fl9(IX9["ci"]),X,yy-150-j,118,roll=.10*math.sin(t*7),yaw=.15,pitch=.12); face(c,X,yy-150-j,118,look=(.6,-.1) if t>bo else (0,0),mood=1. if t<no or t>bo else -.5,say=0.,brow=.5*(no<t<bo)); [limb(c,X+sg*50,yy-60-j,X+sg*64,yy-30-j*.4,X+sg*(60+18*math.sin(t*14+sg)),yy,20,"#F2F4FF") for sg in(-1,1)]
            if t>=g: k=pop(t,g,.25,.4); c.save(); c.translate(X,yy-60-j); c.scale(k,k); [c.drawLine(sg*52,-58,0,8,P("#2EC4FF",1,13)) for sg in(-1,1)]; c.drawCircle(0,24,36,P("#8A5A10")); c.drawCircle(0,24,32,P("#FFC83D")); text(c,"1",0,40,46,"#8A5A10",1,900); c.restore()
            if no<=t<bo: s.say(c,"Where's my flag?",X,yy-300,48,t,no,bo)
            if t>=bo:
                k=pop(t,bo,.25,.2); co=math.cos(PI*u); fx=max(.03,abs(co)); c.save(); c.translate(1230,760); c.scale(fx*k,k); clothf(c,"ie",0,0,620,t,mir=co<0); c.restore(); rr(c,1230-324*fx,480,14,560,7,"#D5DCFF",k); nm="IRELAND" if co>0 else "IVORY COAST"; s.nametag(c,nm,1230,1030,64,k,GOLD if co<0 else "#FFFFFF",620)
            s.hosts(c,t,g=False)
        else: s.two(c,t,"ie","ci",ka=dict(turn=1.,look=(0,0)),kb=dict(look=(-.6,.1)))
        s.board(c,t)
    def do_guinea(s,c,t,a,b):
        D=s.duel("ml","gn","back"); ck=W("b8","Guinea",.12); tu=ease((t-a-.05)/.5); d=DIE[IX9["gn"]]; s.club(c,t); s.leddu(c,t,D,ck,.55); s.pct(c,t,D,ck,.55); w=430.
        drop15(c,t,d,X1,YF,w,lambda dy: guest(c,"gn",X1,YF+dy,w,t,1.*(t<d),turn=tu,fear=1.*(t>=d),up=1.*(t>=d),sh=dy==0)); t<d and s.nametag(c,"GUINEA",X1,YF+54,46); guest(c,"ml",X2,YF,w,t,1.,look=(-.8,0),al=.38); s.nametag(c,"MALI",X2,YF+54,46); tag(c,"already out",X2,YF-230,40,"#FF9AA6"); s.hosts(c,t,g=False); s.board(c,t)
DIE15={}
