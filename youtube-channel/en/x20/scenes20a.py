"""x20, scenes: room 1, what happened last night, rooms 2, 3 and 4."""
from fix20 import *
def broom(c,x,y,h,rot=0.,a=1.):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(h,h); c.drawRoundRect(skia.Rect.MakeXYWH(-.020,-1.,.040,.80),.02,.02,lin(-.02,0,.02,0,(("#D9A05B",0),("#9A6530",1)),a)); c.drawPath(skia.Path().moveTo(-.07,-.24).lineTo(.07,-.24).lineTo(.15,0).lineTo(-.15,0).close(),lin(0,-.24,0,0,(("#F2D272",0),("#C98F2E",1)),a)); [c.drawLine(u*.07,-.22,u*.14,-.01,P("#8A5A1C",.55*a,.008)) for u in np.linspace(-.85,.85,7)]; c.drawRect(skia.Rect.MakeXYWH(-.078,-.262,.156,.05),P("#D8383F",a)); c.restore()
def thief(c,x,y,h,t,sg=1,flag_="mx_f",a=1.,run=1.):
    """somebody in a long black coat carries a flag away; nobody can see who it is"""
    c.save(); c.translate(x,y-h*.05*abs(math.sin(t*11))*run); c.scale(h*sg,h); c.rotate(5*run+2*math.sin(t*11)); K="#04050C"
    for s_ in(0,1): q=math.sin(t*11+s_*PI)*.16*run; c.drawPath(skia.Path().moveTo(0,-.24).quadTo(q*.9+.03,-.14,q,0).lineTo(q+.10,0),P(K,a,.075))
    z=skia.Path().moveTo(-.17,-.98).cubicTo(-.24,-.70,-.25,-.42,-.36-.05*math.sin(t*9),-.15).cubicTo(-.16,-.11,.10,-.11,.25,-.17).cubicTo(.21,-.45,.20,-.70,.16,-.98).close(); c.drawPath(z,P(K,a)); c.drawOval(skia.Rect.MakeLTRB(-.17,-1.12,.19,-.80),P(K,a)); c.drawPath(z,P("#5A78C8",.45*a,.010))
    bl=t%2.3<.10
    for X in(.03,.12): c.drawOval(skia.Rect.MakeXYWH(X-.026,-.985+(.022 if bl else 0),.052,.006 if bl else .060),P("#FFFFFF",a)); bl or c.drawCircle(X+.010,-.955,.014,P(K,a))
    text_q=.0; c.save(); c.translate(.27,-.50); c.rotate(-9+4*math.sin(t*11)); w=.52; u=w/asp(flag_); c.drawRect(skia.Rect.MakeXYWH(-w/2-.026,-u/2-.026,w+.052,u+.052),P("#C99236",a)); c.drawImageRect(pic20(flag_),skia.Rect.MakeXYWH(-w/2,-u/2,w,u),SP,skia.Paint(Alphaf=.92*a)); c.drawRect(skia.Rect.MakeXYWH(-w/2,-u/2,w,u),P("#0A1440",.35*a)); c.restore(); c.drawPath(skia.Path().moveTo(.02,-.66).quadTo(.22,-.62,.30,-.44),P(K,a,.075)); c.restore()
def zoomp(c,z,x,y): c.translate(x,y); c.scale(z,z); c.translate(-x,-y)
def mag(c,x,y,r,k,draw,a=1.):
    """a magnifying glass: draw(c) is shown k times larger around x,y"""
    if r<2: return
    c.save(); c.clipPath(skia.Path().addCircle(x,y,r),skia.ClipOp.kIntersect,True); draw(c); c.restore(); c.drawCircle(x,y,r,P("#FFFFFF",.9*a,7)); c.drawCircle(x,y,r+5,P("#7A4A16",a,5)); c.save(); c.translate(x,y); c.rotate(45); rr(c,r+6,-11,r*.95,22,11,"#8A5420",a); rr(c,r+6,-11,r*.95,9,5,"#FFFFFF",.18*a); c.restore()
class Scene20A(Hall):
    # ------------------------------------------------ what all rooms have in common
    def clockroom(s,c,t,n,acc=(),tg=(),gk={},mk={},extra=None,keys=(),only=None,say="FIND THE FAKE!"):
        """the room while the clock runs"""
        t0,t1=T_["CLOCK"][f"r{n}"]; s.roomv(c,t,n,only=only); s.beam(c,t,n,tg,.35+.65*sm(t,t0-.4,.6)); extra and extra()
        for z in acc: s.accuse(c,t,n,*z)
        s.duo20(c,t,n,gk,mk); sp=s.talk(c,t,n,keys=keys)
        if not sp and t>=t0-.3 and t1-t>.15: z=54 if n<8 else 42; y=964 if n<8 else 1016 if n==8 else 1022; text(c,say,820,y+z*.35,z*(1+.025*math.sin(t*6)),GOLD,.92*min(1.,(t-t0+.3)/.3),900)
        (clock20(c,t,t0,t1,1788,964,88) if n<8 else clock20(c,t,t0,t1,1838,1014 if n==8 else 1018,52))
    def reveal(s,c,t,n,a,b,stmp,fx,t_fix,t_real,H=430.,X=960.,Y=404.,good="REAL",after=None,copy=True,keys=(),gk={},mk={},fl2=None,ends=True,B=(1446.,962.,-1),d0=0.,also=()):
        """a…b: the lights go out, the spot finds the fake, the frame comes off the wall; stmp: FAKE!; t_fix: the small copy of the fake appears; t_real: REAL"""
        q=FAKE[n]; x,y,h,ns=hang(n)[q]; c0=T_["CLOCK"][f"r{n}"][1]; s.roomv(c,t,n,bar=False); u=sm(t,a+.62+d0,.62); d=sm(t,a,.22)
        w=h*asp(q); e=h*.052+5
        if u>0: c.drawRect(skia.Rect.MakeLTRB(x-w/2-e,y-h/2-e,x+w/2+e,y+h/2+e+ns*1.9),P(WALL[n][1],1.)); c.drawRect(skia.Rect.MakeLTRB(x-w/2-e,y-h/2-e,x+w/2+e,y+h/2+e),P("#FFE0A0",.10)); c.drawCircle(x,y-h*.36,max(2.,h*.02),P("#FFD36B"))
        k=sm(t,a+.10,.42); r=max(w,h)*.62+30; X1=x+(960-x)*u; Y1=y+(Y-y)*u; R1=r+(760-r)*u; wob=(1-k); dark(c,.88*d,[(960+(x-960)*k+math.sin(t*16)*330*wob,330+(y-330)*k+math.cos(t*13)*150*wob,r if u<=0 else R1,(1.-.45*u)*d)]+[(960+(hang(n)[z][0]-960)*k-math.sin(t*16)*330*wob,330+(hang(n)[z][1]-330)*k-math.cos(t*13)*150*wob,r,(1-u)*d) for z in also]); siren(c,t,.85*fade(t,a,a+1.5,.1,.5)); s.topbar(c,t,n)
        hh=h+(H-h)*u; end=b-.85; fixed=t>=t_fix
        if u>0:
            jx=8*math.sin(t*70)*max(0.,1-(t-stmp)/.25) if t>=stmp else 0.; framef(c,q+"_f",X1+jx,Y1,hh,None,a=1.,fl=(lambda g,w_,h_: fx(g,w_,h_)) if u>=1 else None); plate(c,named(q,H,38),X1+jx,Y1+hh/2+hh*.052+3+max(ns,38*u)*1.02,max(ns,38*u),1.,hh*asp(q)+80)
        else:
            for z in (q,)+tuple(also): x2,y2,h2,_=hang(n)[z]; w2=h2*asp(z); e2=h2*.052+5; c.drawRoundRect(skia.Rect.MakeLTRB(x2-w2/2-e2-6,y2-h2/2-e2-6,x2+w2/2+e2+6,y2+h2/2+e2+6),8,8,P(RED,k*(.6+.4*math.sin(t*20)),6))
        W_=H*asp(q); after and after(c,X1,Y1,W_,H)
        if t>=stmp: stamp(c,"FAKE!",X+W_/2-90,Y-H/2+46,74,t,stmp,RED,-11.,t_fix+.05 if copy else 1e9)
        if copy and fixed:
            g=pop(t,t_fix,.3,.25); v=ease((t-end)/.55) if ends else 0.; w2=min(330.,(960-W_/2-60)*1.0,190*asp(q)); w2=max(w2,250.); h2=w2/asp(q); cx,cy=max(w2/2+34,(960-W_/2)/2+4),Y+70; sx,sy=1402+(n-1)*57,39; px,py=cx+(sx-cx)*v,cy+(sy-cy)*v-140*math.sin(PI*v); kk=g*(1+(46/w2-1)*v)
            if kk>0 and t<FIXE[n]+.02: c.save(); c.translate(px,py); c.scale(kk,kk); framef(c,q+"_f",0,0,h2,None,glass=0.) if fl2 is None else framef(c,q+"_f",0,0,h2,None,glass=0.,fl=fl2); text(c,"FAKE",0,-h2/2-26,44,RED,1-v,900,out=0); cross(c,w2/2-6,h2/2-4,24,1.,10.); c.restore()
        if t>=t_real: k=pop(t,t_real,.26,.35); labf(c,good,X+W_/2-60,Y-H/2+6,62,GREEN,k); check(c,X+W_/2+70 if W_<800 else X+W_/2+66,Y-H/2+6,26*k,1.,11.); sparkle(c,t,t_real,X,Y,W_,H)
        s.duo20(c,t,n,gk,mk); s.talk(c,t,n,keys=keys,B=B)
        if n>1: big(c,"TIME IS UP!",960,404,150,t,c0+.02,a+.66+d0,RED)
    def entry(s,c,t,a,n,draw,key,ph="Room"):
        """the hall, the next name on the list, and through the next door"""
        s.enter(c,t,a,n,draw); t0=W(key,ph,-.05); u=sm(t,a+1.15,.5)
        if t<a+1.75: z=1-u; big(c,f"ROOM {n}",960,958,92,t,t0,a+1.75,GOLD); big(c,D20.ROOMS[n][0],960,1032,50,t,t0+.25,a+1.75)
    # ------------------------------------------------ room 1
    def do_r1(s,c,t,a,b):
        z=1+.020*ease((t-a)/(b-a)); c.save(); zoomp(c,z,960,420); s.clockroom(c,t,1,say="",gk=dict(look=(.6,.8) if t<5.4 else (.9*math.sin(t*2.2),.7)),keys=("a1",)); c.restore()
        t1=W("a1","Which",-.06); text(c,"ONE OF THESE FLAGS IS A FAKE!",838,1071 if False else 944,57,"#FFFFFF",1,900); k=pop(t,t1,.24,.4); k>0 and big(c,"WHICH ONE?",838,1010,70,t,t1,1e9,GOLD)
        text(c,"All flags: official shape, seen from the front. Shades don’t count.",838,1066,25,"#FFE2B8",.85,700)
    def do_fix1(s,c,t,a,b):
        t0=W("a3","green",-.05); t1=Z_("a3")+.05; u=min(1.,max(0.,(t-t0)/(t1-t0)))
        def af(c,X,Y,w,h):
            if t0-.35<t<t1+.35: v=sm(t,t0-.35,.35); brush(c,X-w/3+w*.135*math.sin(t*15)*(t<t1)*(t>t0),Y-h/2+h*1.02*u+(1-v)*-120+sm(t,t1,.35)*300,250,24+10*math.sin(t*15),"#00683F" if t>=t0 else "#00683F",min(1.,v*2)*(1-sm(t,t1+.1,.25)))
        s.reveal(c,t,1,a,b,W("a2","Mexico",.30),lambda g,w,h: fx1(g,w,h,u,t),t0-.35,t1+.10,after=af,gk=dict(jump=.10*abs(math.sin(t*9))*(t<Z_("a2")),shock=.6*(t<Z_("a2")),arms=.9*(t<Z_("a2"))))
    # ------------------------------------------------ last night
    def doorpops(s,c,t,t0,step,tx=None):
        for i in range(1,10):
            k=pop(t,t0+(i-1)*step,.2,.6)
            if k>0: x=DX(i); y=HFL-DH-58; c.drawCircle(x,y,33+26*min(1.,(t-t0-(i-1)*step)/.4),P(GOLD,max(0.,1-(t-t0-(i-1)*step)/.4),6)); tx and labf(c,tx,x,HFL-DH*.50,92*k,RED,1.,a=1.)
    def do_crime(s,c,t,a,b):
        tn=W("b1","Last night",-.12); tr=W("b1","Nine rooms",-.10); tf=W("b1","in every room",-.05); nt=fade(t,tn,tr,.25,.25); z=1+.05*ease((t-a)/(b-a)); c.save(); zoomp(c,z,960,540)
        s.hall(c,t,1,a+.35); 
        if nt>0:
            c.drawRect(skia.Rect.MakeWH(1920,1080),P("#03061A",.80*nt))
            for i in range(3): x=260+i*620; c.drawPath(skia.Path().moveTo(x+90,0).lineTo(x+330,0).lineTo(x+60,1080).lineTo(x-320,1080).close(),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeLinear([(0,0),(0,1080)],[C4("#7FA4FF",.16*nt),C4("#7FA4FF",.05*nt)],[0,1])))
            L=tr-tn; F=("mx_f","ar_f","dk_f"); u=(t-tn)/L*3; i=min(2,int(u)); v=u-i; sg=1 if i%2==0 else -1; x=-240+2400*v if sg>0 else 2160-2400*v; thief(c,x,1030 if i!=1 else 985,430 if i!=1 else 330,t,sg,F[i],nt)
        s.doorpops(c,t,tr,.10); s.doorpops(c,t,tf,.07,"?"); c.restore(); siren(c,t,.9*fade(t,a,tn+.1,.05,.3))
        if nt<.5: s.duo20(c,t,1,dict(shock=.8,look=(.6,.5),arms=.6),dict(look=(-.6,.4)))
        if t<tn: big(c,"8 MORE FAKES!",838,964,88,t,W("b1","not the only",-.05),tn,RED)
        big(c,"LAST NIGHT",960,150,110,t,tn+.1,tr,"#BFD2FF"); big(c,"9 ROOMS",600,964,88,t,tr,1e9,GOLD); big(c,"9 FAKES",1090,964,88,t,W("b1","one flag is a fake",-.05),1e9,RED)
    def do_note(s,c,t,a,b):
        s.hall(c,t,1); dark(c,.62); s.duo20(c,t,1,dict(shock=.9*(t<Z_("b2")),arms=.95*(t<Z_("b2")),jump=.12*abs(math.sin(t*9))*(t<Z_("b2")),look=(.9,.6)),only="G"); t0=AT["b3"]-.12; u=ease((t-a-.10)/.55); y=1500-1070*u+8*math.sin(t*1.7); c.save(); c.translate(960,y); c.rotate(-16*(1-u)-2.2+.5*math.sin(t*1.3)); paper(c,0,0,1130,520,0.); [c.drawLine(-565,q,565,q,P("#8FB3E0",.35,2)) for q in range(-200,240,52)]; c.drawCircle(0,-236,13,P("#D8283C")); c.drawCircle(-4,-240,4.5,P("#FFFFFF",.7)); ransom(c,("THE FAKES","WILL TELL YOU","WHO I AM"),0,-96,86,t,t0,.050); c.restore()
        k=ease((t-AT["b3"]+.45)/.4); k>0 and (broom(c,1800,1050,360,9+4*math.sin(t*2)),bob(c,1640+420*(1-k),880,132,t,look=(-.9,.5),say=lips(t,"B"),smile=.9)); s.talk(c,t,1,who="G")
    def lineup(s,c):
        def f(g):
            g.drawRect(skia.Rect.MakeWH(1920,1080),lin(0,0,0,1080,(("#46507A",0),("#2A3156",.75),("#1A1F3C",1))))
            for i in range(9): y=150+i*84; g.drawRect(skia.Rect.MakeXYWH(0,y,1920,42),P("#FFFFFF",.045)); g.drawLine(0,y,1920,y,P("#FFFFFF",.16,2)); text(g,str(90-i*10),52,y+12,30,"#FFFFFF",.35,800); text(g,str(90-i*10),1868,y+12,30,"#FFFFFF",.35,800)
            g.drawRect(skia.Rect.MakeLTRB(0,905,1920,1080),lin(0,905,0,1080,(("#3A2A20",0),("#1C120C",1)))); g.drawRect(skia.Rect.MakeXYWH(0,900,1920,7),gold(0,900,0,907)); vign(g,.45)
        s.put(c,s.flat("lineup",1920,1080,f))
    def do_trio(s,c,t,a,b):
        s.lineup(c); I=[(370,"G",W("b4","Gut",-.15),"GUT","the guard"),(960,"B",W("b6","Bob",-.12),"BOB","the cleaner"),(1550,"M",W("b8","And me",-.15),"MATH","the director")]; tq=W("b8","one of us",-.08); tf=W("b8","Find all",-.05); hp=sm(t,tf,.4)
        text(c,"HERE LAST NIGHT",960,86,64,"#FFE9B5",min(1.,(t-a)/.2),900)
        for i,(x,v,t0,nm,jb) in enumerate(I):
            on=sm(t,t0,.18); l=lips(t,v); c.drawOval(skia.Rect.MakeXYWH(x-230,868,460,64),P("#000000",.45)); on>0 and c.drawPath(skia.Path().moveTo(x-70,0).lineTo(x+70,0).lineTo(x+290,905).lineTo(x-290,905).close(),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeLinear([(0,0),(0,905)],[C4("#FFF0C0",.34*on),C4("#FFF0C0",.08*on)],[0,1])))
            sh=dict(alpha=1.); c.saveLayer(skia.Rect.MakeLTRB(x-330,120,x+330,960),None); j=.05*max(0.,math.sin((t-t0)*PI/.3)) if t0<=t<t0+.3 else 0.
            if v=="G": slp=AT["b5"]-.1<=t; gut(c,x,905,500,t,say=l,mood=.5,jump=j,look=(0,0) if not slp else (.6,0),shock=.5*(l>0),arms=.8*(l>.2)); cap(c,x,905,500,t,j)
            elif v=="M": mth(c,x,905,500,t,say=l,mood=.9,jump=j,look=(-.6,0) if t>=tq else (0,.1),arms=.4*(l>.3)); deer(c,x,905,500,t,j)
            else: broom(c,x+215,905,430,7); bob(c,x-10,640,170,t,look=(0,0),say=l,smile=.9)
            on<1 and c.drawRect(skia.Rect.MakeLTRB(x-330,120,x+330,960),skia.Paint(Color4f=skia.Color4f(.03,.04,.10,1-on*1.),BlendMode=skia.BlendMode.kSrcATop)); c.restore()
            k=pop(t,t0+.05,.24,.3); labf(c,nm,x,966,66,"#FFFFFF",k); text(c,jb,x,1040,40,GOLD,on,800); q=pop(t,tq+i*.12,.25,.5); q>0 and labf(c,"?",x+(185 if i!=1 else 205),250+10*math.sin(t*5+i),150*q,RED,1.,a=1-hp)
        for v,x,y,sd in(("G",580,420,1),("B",1180,430,1)):
            if talking(t,v,.02,.3): s.talk(c,t,1,sz=52,who=v,G=(x,y,sd),B=(x,y,sd))
        if hp>0:
            c.drawRect(skia.Rect.MakeWH(1920,1080),P("#04061A",.66*hp)); text(c,"FIND ALL 9 FAKES",960,330,92,"#FFFFFF",hp,900)
            for i in range(9):
                k=pop(t,tf+.10+i*.075,.22,.4); x=960+(i-4)*196
                if k>0: c.save(); c.translate(x,500); c.scale(k,k); framef(c,"mx_f",0,0,96,None,glass=0.,w=150,fl=None if i==0 else (lambda g,w,h: (g.drawRect(skia.Rect.MakeLTRB(-w/2,-h/2,w/2,h/2),P("#17224C")),text(g,"?",0,26,74,"#FFFFFF",.9,900)))); i==0 and cross(c,0,0,38,1.,12.); c.restore()
            big(c,"AND YOU WILL KNOW WHO!",960,690,92,t,W("b8","you will know",-.05),1e9,GOLD)
    def do_title(s,c,t,a,b):
        s.hall(c,t,1); dark(c,.55); z=1+.03*ease((t-a)/(b-a)); c.save(); zoomp(c,z,960,500); big(c,"GUESS FIRST.",960,330,178,t,W("b9","Guess",-.08),1e9,ORG); big(c,"THEN CHECK!",960,540,178,t,W("b9","Then",-.08),1e9,BLUE); big(c,f"9 ROOMS  ·  {sum(len(D20.flags(n)) for n in D20.ROOMS)} FLAGS  ·  9 FAKES",960,730,66,t,W("b9","Then",.35),1e9,"#FFE9B5"); c.restore(); s.duo20(c,t,1,dict(cheer=.8,jump=.08*abs(math.sin(t*8))),dict(arms=.8,look=(0,0)),h=250.,x0=190.,x1=1730.,y=1062.)
    # ------------------------------------------------ room 2
    def do_r2(s,c,t,a,b):
        ta=W("c2","Uruguay",-.05); tb=W("c3","real",-.05); s.entry(c,t,a,2,lambda c,t: s.clockroom(c,t,2,[(("uy",),ta,tb)],[(ta,tb+.6,"uy")],gk=dict(arms=.9*(ta<t<Z_("c2")))),"c1")
    def do_fix2(s,c,t,a,b):
        ts=W("c4","Argentina",.05); tz=W("c4","Its sun",-.25); tr=W("c5","real flag",-.25); tl=W("c5","looks at you",-.05); z=1+3.1*sm(t,tz,.7)-2.45*sm(t,AT["c6"]+1.05 if False else Z_("c6")-.25,.6); u=sm(t,tr,.55); tg=W("c6","math teacher",-.1); bl=max([max(0.,1-abs(t-q)/.10) for q in(tl+.15,tl+.55,tl+1.2,tg+.9)])
        def sun(g,w,h):
            fx2(g,w,h,u,t,z,bl); k=pop(t,tg,.25,.4)
            if k>0: r=w/800.*3.9; [g.drawCircle((x-400)*w/800.,(246.-250)*w/800.,r*k,P("#15204A",1,w/800.*.9)) for x in(390.4,409.8)]; g.drawLine((394.4-400)*w/800.,(245.6-250)*w/800.,(405.8-400)*w/800.,(245.6-250)*w/800.,P("#15204A",1,w/800.*.9))
        s.reveal(c,t,2,a,b,ts,sun,tr,tr+.62,fl2=(lambda g,w,h: fx2(g,w,h,0.,t,1.9)),gk=dict(shock=.7*(t>AT["c6"]),look=(.7,.6)))
    # ------------------------------------------------ room 3
    def do_r3(s,c,t,a,b):
        ta=W("d2","Brunei",-.05); tb=W("d3","real",-.05); tu=W("d2","Everybody",-.05)
        def ex():
            H=hang(3); k=fade(t,tu,tb,.25,.25)
            if k>0:
                for q,(x,y,h,ns) in H.items(): w=h*asp(q); e_=.36; d=-1 if q!="bn" else 1; v=sm(t,tu+(0 if d<0 else 1.1),.4); v>0 and arrow(c,x-w*e_,y-d*h*e_*.8,x-w*e_+2*w*e_*v,y-d*h*e_*.8+2*d*h*e_*.8*v,GOLD if d<0 else RED,9,k)
        s.entry(c,t,a,3,lambda c,t: s.clockroom(c,t,3,[(("bn",),ta,tb)],[(ta,tb+.6,"bn")],gk=dict(arms=.95*(ta<t<Z_("d2")),jump=.07*abs(math.sin(t*9))*(ta<t<Z_("d2"))),extra=ex),"d1")
    def do_fix3(s,c,t,a,b):
        ts=W("d4","Trinidad",.25); tr=W("d4","go down",-.25); u=min(1.,max(0.,(t-tr)/.6)); 
        def card(g,w,h): g.scale(turnc(u),1.); fx3(g,w,h,u,t)
        def af(c,X,Y,w,h):
            for q,d,t0,col in((0,-1,ts+.45,RED),(1,1,tr+.65,GREEN)):
                k=fade(t,t0,tr if q==0 else t0+1.7,.2,.15 if q==0 else .4)
                if k>0: v=sm(t,t0,.45); arrow(c,X-w*.47,Y-d*h*.46,X-w*.47+w*.94*v,Y-d*h*.46+d*h*.92*v,col,16,k*.95)
        s.reveal(c,t,3,a,b,ts,card,tr,tr+.62,after=af,gk=dict(shock=.8*(t>AT["d5"]),arms=.7*(t>AT["d5"])))
    # ------------------------------------------------ room 4
    def do_r4(s,c,t,a,b):
        ta=W("e2","Forty-eight",-.05); tb=W("e2","real",-.05)
        def ex():
            x,y,h,ns=hang(4)["us"]; L=[("48",ta),("49",W("e2","forty-nine",-.05)),("50",W("e2","fifty",-.05))]
            for i,(q,t0) in enumerate(L): big(c,q,x,y,120,t,t0,L[i+1][1] if i<2 else t0+.75,GOLD)
        s.entry(c,t,a,4,lambda c,t: s.clockroom(c,t,4,[(("us",),ta,tb,"")],[(ta-.4,tb+.6,"us")],gk=dict(arms=.9*(ta<t<Z_("e2"))),extra=ex),"e1")
    def do_fix4(s,c,t,a,b):
        ts=W("e3","Honduras",.05); tc=W("e3","Six",-.05); tm=W("e4","Five",-.1); t6=AT["e5"]-.05; tb_=AT["e6"]-.15; tg=AT["e6"]+.55; C5=[("gt","Guatemala"),("sv","El Salvador"),("hn","Honduras"),("ni","Nicaragua"),("cr","Costa Rica")]
        gone=1. if t>=tg else 0.; u=sm(t,tg+.55,.5); shake=ease((t-t6)/.5)*(t<tg); S5=[(-10,-3.2),(0,-3.2),(10,-3.2),(-10,2.8),(10,2.8)]; xs=(960-660,960-330,960,960+330,960+660)
        def af(c,X,Y,w,h):
            k=w/72.; S6=[(-10,-3.2),(0,-3.2),(10,-3.2),(-10,2.8),(0,2.8),(10,2.8)]
            for i,(p,q) in enumerate(S6):
                t0=tc+i*.11; v=fade(t,t0,tm-.05,.12,.2); v>0 and (c.drawCircle(X+p*k,Y+q*k,3.0*k*(1+.5*max(0,1-(t-t0)/.2)),P(RED,v,6)),text(c,str(i+1),X+p*k,Y+(q-3.8 if q<0 else q+6.6)*k,46,RED,v,900))
            for i,(q,nm) in enumerate(C5):
                t0=W("e4",nm,-.08); g=pop(t,t0,.24,.3)*(1-sm(t,t6+.1,.3)); x=xs[i]
                if g>0:
                    c.save(); c.translate(x,738); c.scale(g,g); framef(c,q,0,0,100,None,glass=0.); labf(c,nm.upper(),0,80,33,"#FFFFFF",1.); c.restore(); v=min(1.,(t-t0)/.35); p,r=S5[i]; X2,Y2=X+p*k,Y+r*k; xx,yy=x+(X2-x)*v,700+(Y2-700)*v-60*math.sin(PI*v); c.drawPath(star20(xx,yy,(2.1+1.2*math.sin(PI*v))*k,v*6.2832),P(GOLD,g)); v>=1 and c.drawCircle(X2,Y2,2.1*k*(1+1.6*min(1.,(t-t0-.35)/.3)),P(GOLD,g*max(0.,1-(t-t0-.35)/.3),5))
            big(c,"?",X+4.6*k,Y+6.0*k,110,t,t6+.35,tb_+.2,RED)
            p=ease((t-tb_+.35)/.4)*(1-ease((t-b+.75)/.5))
            if p>0:
                bx,by=1660+420*(1-p),640; gl=max(0.,1.15*fade(t,tg-.25,tg+.45,.2,.2)); bob(c,bx,by,150,t,look=(-.9,.3),say=lips(t,"B"),gulp=gl,brow=.5*(t<tg+.5),smile=1.)
                v=(t-tg)/.42
                if 0<=v<1: sx,sy=X,Y+2.8*k; q=v*v; xx,yy=sx+(bx-sx)*q,sy+(by+10-sy)*q-130*math.sin(PI*v); c.drawPath(star20(xx,yy,2.1*k*(1.3-.9*q),t*14),P(RED)); c.drawPath(star20(xx,yy,2.1*k*(1.3-.9*q),t*14),P("#FFFFFF",1,3))
        s.reveal(c,t,4,a,b,ts,lambda g,w,h: fx4(g,w,h,u,t,gone,shake),tg+.2,tg+1.02,H=370.,Y=372.,after=af,gk=dict(look=(.8,.6),shock=.6*(t>t6)),B=(1490.,520.,-1))
