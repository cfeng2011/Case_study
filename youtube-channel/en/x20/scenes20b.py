"""x20, scenes: the list, rooms 5 to 9, and the question who did it."""
from scenes20a import *
RED20="ma cn tr vn kg tn al to ch me dk ws tl tt pe mv bh mk at by ca no".split()      # at least 60 % of the flag is red (measured)
def note20(c,x,y,s_,k=0,col="#FFFFFF",a=1.,rot=0.):
    """a music note: 0 quaver, 1 two quavers, 2 crotchet"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s_,s_); p=P(col,a)
    def head(X,Y): c.save(); c.translate(X,Y); c.rotate(-22); c.drawOval(skia.Rect.MakeLTRB(-.20,-.145,.20,.145),p); c.restore()
    if k==1: head(-.25,.35); head(.27,.27); c.drawRect(skia.Rect.MakeLTRB(-.115,-.45,-.06,.33),p); c.drawRect(skia.Rect.MakeLTRB(.405,-.53,.46,.25),p); c.drawPath(skia.Path().moveTo(-.115,-.45).lineTo(.46,-.54).lineTo(.46,-.38).lineTo(-.115,-.29).close(),p)
    else: head(0,.35); c.drawRect(skia.Rect.MakeLTRB(.135,-.50,.19,.33),p); k==0 and c.drawPath(skia.Path().moveTo(.135,-.50).cubicTo(.20,-.25,.48,-.25,.36,.06).cubicTo(.38,-.14,.22,-.16,.135,-.20).close(),p)
    c.restore()
def notes20(c,t,t0,t1,x,y,w,n=7,up=330.,sz=58.,seed=1,a=1.):
    """notes fly up from a place"""
    rg=random.Random(seed)
    for i in range(int((t1-t0)*n)+1):
        b=t0+i/n+rg.uniform(0,.1); X=x+rg.uniform(-w,w); k=rg.randrange(3); col=rg.choice((GOLD,"#FFFFFF",CYAN,"#FF9AC6")); u=(t-b)/1.5; ph=rg.uniform(0,6)
        if 0<=u<1 and b<t1: note20(c,X+22*math.sin(u*7+ph),y-up*u,sz*(.7+.5*min(1,u*4)),k,col,a*min(1.,(1-u)*2.2),14*math.sin(u*6+ph))
class Scene20B(Scene20A):
    # ------------------------------------------------ the list, and somebody who stands in front of it
    def corkb(s,c):
        def f(g):
            g.drawRect(skia.Rect.MakeWH(1920,1080),lin(0,0,1920,1080,(("#C99A62",0),("#9C6E3A",1)))); rg=random.Random(1); [g.drawCircle(rg.uniform(0,1920),rg.uniform(0,1080),rg.uniform(1,3.4),P("#6E4A22",.45)) for _ in range(2600)]; paper(g,960,520,1560,960,-.6); [g.drawLine(190,y,1730,y-14,P("#8FB3E0",.30,2)) for y in range(200,1000,76)]; text(g,"THE FAKES",960,142,68,"#C2283A",1,900); [(g.drawCircle(960+a,66,15,P("#E8303F")),g.drawCircle(955+a,61,5,P("#FFFFFF",.7))) for a in(-690,690)]; vign(g,.30)
        s.put(c,s.flat("board",1920,1080,f))
    def do_list(s,c,t,a,b):
        s.corkb(c); z0=W("f1","Four fakes",-.05); W4=["Mexico","Argentina","Trinidad and Tobago","Honduras"]
        for i,q in enumerate(W4):
            t0=W("f1",q,-.10); tx=NM20[i+1]; Y=300+i*128; m=int(max(0,min(len(tx),(t-t0)/.035))); text(c,f"{i+1}",372,Y,62,"#8A6A3E",.9 if t>=z0 else .9,800,"r"); m and text(c,tx[:m],420,Y,min(92,fit(tx,92,900,980)),"#17223F",1,900,"l"); k=pop(t,t0+.25,.25,.35); k>0 and (c.save(),c.translate(1585,Y-34),c.scale(k,k),framef(c,FAKE[i+1]+"_f",0,0,84,None,glass=0.),cross(c,0,0,30,1.,10.),c.restore())
        tj=W("f1","What do they",-.18); u=min(1.,max(0.,(t-tj)/.34)); bx=-420+(1-(1-u)**3)*980; l=lips(t,"M"); j=.10*math.sin(min(1.,max(0.,(t-tj)/.42))*PI)
        gut(c,1745,1066,250,t,say=lips(t,"G"),mood=.6,look=(-.8,.5),arms=.8*(lips(t,"G")>.2),brow=.5); cap(c,1745,1066,250,t)
        if t>=tj: mth(c,bx,1085,830,t,say=l,mood=1.,look=(0,-.05),arms=.95+.05*math.sin(t*9),jump=j,shock=.25*(t<AT["f2"])); deer(c,bx,1085,830,t,j)
        s.talk(c,t,1,G=(1610.,960.,-1),M=(960.,905.,1))
        if t>=AT["f2"]: big(c,"NEXT ROOM!",1290,780,110,t,W("f2","Next",-.05),1e9,"#E0283C",rot=-4)
    # ------------------------------------------------ room 5
    def do_r5(s,c,t,a,b):
        ta=W("g2","Switzerland",-.05); tb=W("g3","real",-.05); tq=W("g3","a square",-.05)
        def ex():
            x,y,h,ns=hang(5)["ch"]; k=fade(t,tq,tq+1.7,.15,.3)
            if k>0: [arrow(c,*p,CYAN,7,k) for p in((x,y+h/2+20,x+h/2,y+h/2+20),(x,y+h/2+20,x-h/2,y+h/2+20),(x+h/2+22,y,x+h/2+22,y-h/2),(x+h/2+22,y,x+h/2+22,y+h/2))]; labf(c,"1 : 1",x+h/2+92,y,44,CYAN,k)
        s.entry(c,t,a,5,lambda c,t: s.clockroom(c,t,5,[(("ch",),ta,tb)],[(ta,tb+.6,"ch")],gk=dict(arms=.9*(ta<t<Z_("g2"))),extra=ex),"g1")
    def do_fix5(s,c,t,a,b):
        ts=W("g4","Denmark",.05); tl=W("g4","further",-.15); u=sm(t,tl,.75); to=AT["g5"]-.05; tn=W("g5","its neighbors",-.1); tp=AT["g6"]-.05; N=[("no","Norway"),("se","Sweden"),("fi","Finland"),("is","Iceland")]; J=(t>=tp)
        def af(c,X,Y,w,h):
            k=w/370.; v=fade(t,W("g4","The cross",-.1),tl,.2,.15)
            if v>0: x=X+(185-185)*k; c.drawLine(X,Y-h/2-16,X,Y+h/2+16,P(RED,v,6)); labf(c,"IN THE MIDDLE",X-10,Y-h/2-44 if False else Y+h*.36,40,RED,v)
            v=fade(t,tl,to+.3,.2,.3); v>0 and arrow(c,X,Y-h*.37,X-45*k,Y-h*.37,GREEN,13,v)
            big(c,"THE OLDEST FLAG STILL IN USE",960,742 if t<tn else 742,58,t,W("g5","oldest",-.05),tn,GOLD)
            for i,(q,nm) in enumerate(N):
                t0=tn+.25+i*.22; g=pop(t,t0,.24,.35)
                if g>0: x=960+(i-1.5)*370; jj=14*abs(math.sin(t*9+i))*J; c.save(); c.translate(x,736-jj); c.scale(g,g); framef(c,q,0,0,104,None,glass=0.); labf(c,nm.upper(),0,82,33,"#FFFFFF",1.); c.restore()
        s.reveal(c,t,5,a,b,ts,lambda g,w,h: fx5(g,w,h,u,t),tl-.05,tl+.85,H=390.,Y=382.,after=af,gk=dict(jump=.13*abs(math.sin(t*9))*J,arms=.95*J,shock=.9*J,look=(.7,.5))); siren(c,t,.9*fade(t,W("g6","Call",-.05),b,.1,.1))
    # ------------------------------------------------ room 6
    def do_r6(s,c,t,a,b):
        ta=W("h2","Romania",-.05); tb=W("h3","both",-.05); td=AT["h4"]-1.2; d=sm(t,td,.8)
        def ex():
            H=hang(6); k=fade(t,ta+.5,tb+1.2,.2,.3); p,q=H["ro"],H["td"]; k>0 and (c.drawLine(p[0],p[1],p[0]+(q[0]-p[0])*sm(t,ta+.5,.5),p[1]+(q[1]-p[1])*sm(t,ta+.5,.5),P(GOLD,.55*k,7)),)
            if d>0: notes20(c,t,td,T_["CLOCK"]["r6"][1],118,860,90,5,300,52,6)
        s.entry(c,t,a,6,lambda c,t: s.clockroom(c,t,6,[(("ro","td"),ta,tb,"SAME?","BOTH REAL")],[(ta,ta+1.1,"ro"),(ta+1.1,tb+.6,"td")],gk=dict(arms=max(.9*(ta<t<Z_("h2")),d*(.5+.5*math.sin(t*12.2))),jump=.13*d*abs(math.sin(t*6.1*1.0)),cheer=.6*d),mk=dict(jump=.06*d*abs(math.sin(t*6.1+.4))),extra=ex),"h1")
    def do_fix6(s,c,t,a,b):
        ts=W("h5","Ireland",.05); tr=W("h5","Green",-.1); ti=W("h5","Like this",-.05); u=min(1.,max(0.,(t-tr)/.62)); X=960.
        def card(g,w,h): g.scale(turnc(u),1.); fx6(g,w,h,u,t)
        def af(c,X,Y,w,h):
            v=fade(t,tr+.65,ti,.2,.2); v>0 and labf(c,"GREEN FIRST",X-w/3+14,Y+h*.34,46,GREEN,v)
            k=pop(t,ti+.35,.28,.3)
            if k>0: c.save(); c.translate(1706,Y+70); c.scale(k,k); framef(c,"ci",0,0,176,None,glass=0.); labf(c,"IVORY COAST",0,128,42,"#FFFFFF",1.); c.restore()
            k=pop(t,ti+.75,.25,.3); k>0 and (labf(c,"SAME ORDER",960,742,60,GOLD,k),[arrow(c,960+sg*240,742,960+sg*560,Y+170,GOLD,9,min(1.,k)) for sg in(-1,1)])
        s.reveal(c,t,6,a,b,ts,card,tr,tr+.64,H=400.,after=af,gk=dict(look=(.8,.6),shock=.5*(t>ti)))
    # ------------------------------------------------ room 7
    def do_r7(s,c,t,a,b):
        ta=W("i2","Andorra",-.05); tb=W("i3","does",-.1); tm=W("i2","Who puts",-.15)
        def ex():
            x,y,h,ns=hang(7)["ad"]; k=fade(t,tm,tb+1.3,.25,.3)
            if k>0:
                im=pic20("ad"); w_,h_=im.width(),im.height(); X,Y=x+40,y+h*1.28; r=168*ease(k); q=.046*w_; c.drawLine(x+.045*h*asp("ad"),y+.043*h,X,Y,P("#FFFFFF",.6*k,4)); mag(c,X,Y,r,1.,lambda g: g.drawImageRect(im,skia.Rect.MakeLTRB(.5445*w_-q,.543*h_-q,.5445*w_+q,.543*h_+q),skia.Rect.MakeLTRB(X-r,Y-r,X+r,Y+r),SP),k)
        s.entry(c,t,a,7,lambda c,t: s.clockroom(c,t,7,[(("ad",),ta,tb)],[(ta,tb+.6,"ad")],gk=dict(arms=.9*(ta<t<Z_("i2"))),extra=ex),"i1")
    def do_fix7(s,c,t,a,b):
        ts=W("i4","Dominica",.05); tz=W("i4","The parrot",-.25); tp=W("i5","Purple",-.15); u=min(1.,max(0.,(t-tp)/1.15)); z=1+2.5*sm(t,tz,.7)-2.5*sm(t,Z_("i6")-.35,.6); k_=430.*asp("dm")/1200.
        def af(c,X,Y,w,h):
            if tp-.3<t<tp+1.5: v=sm(t,tp-.3,.3); yy=Y+min(h*.44,(372-300-138*1.05*u)*k_*z); brush(c,X+w*.11*math.sin(t*14)*(t<tp+1.15),yy+(1-v)*240+sm(t,tp+1.2,.3)*320,230,-26+12*math.sin(t*14),"#9461C9",min(1.,v*2)*(1-sm(t,tp+1.25,.25)))
        s.reveal(c,t,7,a,b,ts,lambda g,w,h: fx7(g,w,h,u,t,z),tp-.1,tp+1.25,after=af,fl2=(lambda g,w,h: fx7(g,w,h,0.,t,2.6)),gk=dict(shock=.9*(t>AT["i6"]-.1),look=(.7,.6) if t<AT["i6"]-.1 else (0,0),arms=.8*(t>AT["i6"]-.1)))
    # ------------------------------------------------ who did it?
    def do_vote(s,c,t,a,b):
        s.lineup(c); q0,q1=ask("vote"); I=[("A",0,W("j1","A:",-.08) if "A:" in LINE["j1"][3] else 0.,"GUT"),("B",1,W("j1","B:",-.08),"MATH"),("C",2,W("j1","Or C",-.05),"BOB")]; on=sm(t,a,.25); z=1+.02*ease((t-a)/(b-a)); text(c,"WHO DID IT?",960,112,96,GOLD,on,900)
        for i,(let,w,t0,nm) in enumerate(I):
            k=pop(t,t0,.26,.35); x=400+i*560; l=lips(t,"GMB"[w]); hi=(w==2 and W("j2","It was Bob",-.05)<=t<AT["j4"]-.1)
            if k<=0: rr(c,x-205,190,410,560,24,"#FFFFFF",.05); text(c,let,x,530,170,"#FFFFFF",.16,900); continue
            c.save(); c.translate(x,470+(-8*abs(math.sin(t*8)) if hi else 0)); k*=1+.05*hi; c.scale(k,k); s.portrait(c,w,0,-10,400,1.,t,GOLD if not hi else RED,dict(say=l) if w!=2 else dict(say=l,smile=1.,brow=-.5*hi)); labf(c,let,-172,-226,120,GOLD,1.); labf(c,nm,0,268,76,"#FFFFFF",1.); c.restore()
            hi and t<AT["j3"]-.1 and big(c,"HE EATS EVERYTHING!",x,190,40,t,W("j2","Bob eats",-.05),AT["j3"]-.1,RED)
        if q0-.3<t<q1+.3: clock20(c,t,q0,q1,1776,962,92)
        if t>=q0-.35 and t<q1+.15:
            k=min(1.,(t-q0+.35)/.25); text(c,"A, B OR C? CHOOSE NOW!",900,886,66,"#FFFFFF",k,900); tx="The fakes so far: "+", ".join(NM9[IX9[FAKE[n]]] for n in range(1,8)); text(c,tx,900,956,fit(tx,36,700,1480),"#FFE9B5",k*.95,700); text(c,"Write your letter in the comments before you go on!",900,1016,30,"#BFD0FF",k*.9,700)
        s.talk(c,t,1,sz=52,keys=("j1",),G=(400.,826.,0),B=(1520.,832.,0)) if t>=q1 else None
    # ------------------------------------------------ room 8
    def do_r8(s,c,t,a,b):
        ta=W("k2","Cyprus",-.05); tb=W("k3","Cyprus",-.05); th=W("k4","Two of these",-.05); s.entry(c,t,a,8,lambda c,t: s.clockroom(c,t,8,[(("cy",),ta,tb)],[(ta,tb+.6,"cy")],gk=dict(arms=.9*(ta<t<Z_("k2"))),say="FIND THE FAKE!" if t<th else "2 FLAGS ARE THE SAME!"),"k1")
    def do_fix8(s,c,t,a,b):
        ti=W("k5","Iceland",-.05); tf=W("k5","But one",-.45)-a-.62; tw_=AT["k6"]-.1; tc=W("k6","a red cross",-.15); u=min(1.,max(0.,(t-tc)/.9))
        def af(c,X,Y,w,h):
            k=pop(t,a+.62+tf+.45,.28,.3)
            if k>0: c.save(); c.translate(1660,Y+70); c.scale(k,k); framef(c,"no",0,0,210,None,glass=0.); labf(c,"NORWAY",0,148,46,"#FFFFFF",1.); c.restore()
            v=fade(t,ti,tc-.1,.15,.2); v>0 and c.drawRoundRect(skia.Rect.MakeXYWH(X-150,Y+h/2+28,300,80),14,14,P(RED,v,7))
        s.reveal(c,t,8,a,b,ti+.1,lambda g,w,h: fx8(g,w,h,u,t),tc-.15,tc+.95,after=af,d0=tf,also=("no",),gk=dict(look=(.8,.6),shock=.5*(t<tw_)))
    # ------------------------------------------------ room 9
    def do_r9(s,c,t,a,b):
        ta=W("l2","Nepal",-.05); tb=W("l3","real",-.05); th=W("l4","it's red",-.1); tl=W("l5","listen",-.1); k=sm(t,th,.5)
        def ex():
            if t>=tl: notes20(c,t,tl,T_["CLOCK"]["r9"][1],960,960,880,9,520,58,3,.9)
        s.entry(c,t,a,9,lambda c,t: s.clockroom(c,t,9,[(("np",),ta,tb)],[(ta,tb+.6,"np")],gk=dict(arms=.9*(ta<t<Z_("l2") or t>AT["l6"]-.1)),only=(k,RED20) if k>0 else None,extra=ex,say="FIND THE FAKE!" if t<th else "IT IS RED!" if t<tl else "LISTEN TO THE MUSIC!"),"l1","The last")
    def do_fix9(s,c,t,a,b):
        ts=W("l7","Türkiye",.05); tr=W("l7","open",-.15); u=min(1.,max(0.,(t-tr)/1.0)); tm=AT["l8"]-.05
        def af(c,X,Y,w,h):
            v=fade(t,W("l7","The moon",-.05),tr,.15,.1); v>0 and arrow(c,X-60,Y-h*.40,X-240,Y-h*.40,RED,13,v); v=fade(t,tr+.5,tm,.2,.3); v>0 and arrow(c,X-240,Y-h*.40,X-40,Y-h*.40,GREEN,13,v)
            if t>=tm: notes20(c,t,tm,b,960,760,700,9,560,66,5); big(c,"THE TURKISH MARCH",960,752,76,t,W("l8","Turkish",-.05),1e9,GOLD)
        s.reveal(c,t,9,a,b,ts,lambda g,w,h: fx9(g,w,h,u,t),tr-.05,tr+1.05,after=af,gk=dict(look=(.8,.6),shock=.7*(t>tm)))
