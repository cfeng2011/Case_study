"""x15, part 4 (268 s to the end): the USA's relatives, sixty and fifty percent, the last seven, photo finish, the winner dances with Bob, Nepal without its tablecloth, everybody's closest relative"""
from scenes15b import *
LAST=("ug","zw","cf","za","jm","bt","bn"); LX7={q:150+270*j for j,q in enumerate(LAST)}; LW7=212.; LY7=1000.
SHORT7={"cf":"C. AFRICAN REP."}
class SceneC(SceneB):
    def do_quiz3(s,c,t,a,b):
        s.backdrop(c,t,.5); e=W("h2","Who comes",-.05)
        if t<e: big(c,"THE USA IS SAFE?",690,120,110,t,a+.05,1e9,"#FFFFFF"); guest(c,"us",690,1005,680,t,1.25,look=(.4*math.sin(t*3),.1),up=.5+.5*math.sin(t*PI/BEAT))
        else: fv=("lr","ws","my"); pic=lambda c_,t_,j,f: clothf(c_,fv[j],0,14,300,t_+j,.02,f); s.quiz(c,t,e,b,"h2",[("WHO LOOKS MOST","Who comes"),("LIKE THE USA?","closest")],("LIBERIA","SAMOA","MALAYSIA"),("A: Lib","B: Sam","Or C"),1,"usa","h5",pic,(70,80,1310,960)); cardf(c,"us",1530,170,230*pop(t,e+.2,.2,.2),1,2*math.sin(t*2))
        s.hostbig(c,t)
    def bigwall(s,c,t,title,a): s.backdrop(c,t,.5); big(c,title,660,66,80,t,a+.05,1e9,GOLD); x,y,w,h=70.,132.,1180.,885.; rr(c,x-20,y-20,w+40,h+40,22,"#05030F",1); rr(c,x-20,y-20,w+40,h+40,22,"#5B49C8",.9,4.); s.bulbs(c,t,0.,x,y,w,h); return x,y,w,h
    def do_liberia(s,c,t,a,b):
        """thirteen stripes against eleven"""
        x,y,w,h=s.bigwall(c,t,"USA OR LIBERIA?",a); u13=W("h4","thirteen",-.1); l11=W("h4","eleven",-.1); so=W("h4","So red",-.1); pc=W("h4","Not even",-.15); D=s.duel("us","lr","front"); hx=x+w*.5; us,lr=picf("us"),picf("lr")
        c.save(); c.clipRect(skia.Rect.MakeXYWH(x,y,w,h))
        if t<so:      # half of each flag side by side: the stripes do not meet
            c.drawImageRect(us,skia.Rect.MakeXYWH(800,0,800,1200),skia.Rect.MakeXYWH(x,y,w*.5,h),SP,skia.Paint(AntiAlias=True)); c.drawImageRect(lr,skia.Rect.MakeXYWH(800,0,800,1200),skia.Rect.MakeXYWH(hx,y,w*.5,h),SP,skia.Paint(AntiAlias=True)); c.drawRect(skia.Rect.MakeXYWH(hx-4,y,8,h),P("#05030F"))
            for n,t0,X,m in((13,u13,x+w*.25,13),(11,l11,x+w*.75,11)):
                k=min(n,int((t-t0)/.055)+1) if t>=t0 else 0
                for j in range(k): Y=y+(j+.5)*h/n; c.drawCircle(X,Y,27,P("#0B0526")); c.drawCircle(X,Y,27,P(GOLD,1,3.)); text(c,str(j+1),X,Y+11,32,"#FFFFFF",1,900)
        elif t<pc: s.led(c,D.image(min(1.,(t-so-.25)/1.9) if t>so+.25 else 0.),x,y,w,h); 
        else: s.led(c,D.image(1.),x,y,w,h)
        c.restore(); ok=AT["h4"]-.05
        for q,Y in(("us",232.),("lr",516.)): cardf(c,q,1592,Y,280,1,1.5*math.sin(t*2+Y)); s.nametag(c,UP9[IX9[q]],1592,Y+138,42,edge=False)
        t>=u13 and big(c,"13 STRIPES",1592,232,62,t,u13,so,GOLD,out=14); t>=l11 and big(c,"11 STRIPES",1592,516,62,t,l11,so,GOLD,out=14)
        if t>=so: n=D.count(min(1.,max(0.,(t-so-.25)/1.9))); big(c,f"{100*n/ALL:.0f}%",1592,790,190,t,so+.2,1e9,"#FF6A7A" if t>=pc else "#FFFFFF"); t>=pc and big(c,"NOT EVEN HALF",1592,920,58,t,pc,1e9,"#FFFFFF")
        s.smallhosts(c,t,ok)
    def smallhosts(s,c,t,t0):
        """Gut and Math below on the right, small"""
        G,M=lips(t,"G"),lips(t,"M"); g=t<t0
        if g: gut(c,1592,1066,212*(1+.03*(G>.05)),t,say=G,mood=1.,look=(-.6,-.4),arms=.7*(G>.25),brow=.3); s.hat(c,1592,1066,212,t); s.sayf(c,t,"G",1592,1592,806,46,16,x0=1300)
        elif t<W("h4","So red",-.1): mth(c,1592,1060,230*(1+.03*(M>.05)),t,say=M,mood=.8,look=(-.6,-.3),point=.8*(M>.2))
    def do_samoa(s,c,t,a,b):
        x,y,w,h=s.bigwall(c,t,"THE USA'S BEST MATCH",a); D=s.duel("us","ws"); ck=a+.55; u=min(1.,max(0.,(t-ck)/1.1)); s.led(c,D.image(u),x,y,w,h)
        for q,Y in(("us",232.),("ws",516.)): cardf(c,q,1592,Y,280,1,1.5*math.sin(t*2+Y)); s.nametag(c,UP9[IX9[q]],1592,Y+138,42,edge=False)
        big(c,f"{100*D.count(u)/ALL:.0f}%",1592,830,210,t,ck,1e9,GOLD)
    def do_g60(s,c,t,a,b):
        by=W("h7","Goodbye",-.1); d=DIE[IX9["us"]]; i_=IX9["us"]; s.above(c,t,warn=AT["h6"]+.2,hit=lambda i: (1. if i==i_ and AT["h7"]-.1<t<d else 0.)); t>=by and t<b and big(c,"BYE, USA!",676,560,150,t,max(by,d-.2),b,GOLD,out=22)
    # --- the last seven ------------------------------------------------------------------------------------------------------
    def row7(s,c,t,a,L=LAST,enter=None,look=None,hot=None,names=True,dance=1.,**k):
        """the last guests in one row"""
        for j,q in enumerate(L):
            i=IX9[q]; d=DIE[i]; x=LX7[q]; u=1. if enter is None else pop(t,enter+.10*j,.3,.15); z=1+.13*(hot==q)
            if u<=0: continue
            kw=dict(dance=dance,look=(.5*math.sin(t*.8+j),.1) if look is None else look,ph=j%2); kw.update(k)
            if t>=d-.3: kw.update(look=(0,1.))
            if t>=d-.02: kw.update(fear=1.,up=1.,dance=0.,lid=0.)
            drop15(c,t,d,x,LY7,LW7*z,lambda dy,q=q,x=x,kw=kw,z=z,u=u: guest(c,q,x,LY7+dy+(1-u)*420,LW7*z,t,sh=dy==0,**kw)); names and t<d and t>=W("i2",NAME7[q],-.08) and s.nametag(c,SHORT7.get(q,UP9[i]),x,LY7+40,34,1.,GOLD if hot==q else "#FFFFFF",250,edge=False)
    def do_seven(s,c,t,a,b):
        s.club(c,t); hf=W("i1","No other",-.05); wh=AT["i3"]-.05; tm=[(W("i2",NAME7[q],-.08),q) for q in LAST]; hot=next((q for (x,q),y in zip(tm,[v for v,_ in tm[1:]]+[wh]) if x<=t<y),None); q0,q1=ask("seven")
        if t<hf: s.ledvis(c,t,0); s.ledtext(c,t,[("THE LAST",170,"#FFFFFF",-110),("7",300,GOLD,120)],a+.1,dark=.5)
        elif t<tm[0][0]: s.ledvis(c,t,2); s.ledtext(c,t,[("NO MATCH",160,"#FFFFFF",-100),("OVER 50%",170,GOLD,90)],hf,dark=.55)
        elif t<wh: s.led(c,visuals(t,0,.6),n=40,m=30); hot and clothf(c,hot,LX+LW/2,LY+LH/2-34,560*pop(t,dict((v,k) for k,v in tm)[hot],.15,.1),t); hot and s.nametag(c,UP9[IX9[hot]],LX+LW/2,LY+LH-50,64,1.,GOLD,760,edge=False)
        elif t<q1+.1: s.ledvis(c,t,1); s.ledtext(c,t,[("MOST UNIQUE?",130,"#FFFFFF",-170)],wh,dark=.6); ring(c,t,q0,q1,LX+LW/2,LY+LH/2+70,130); t<q0 and big(c,"GUESS!",LX+LW/2,LY+LH/2+70,170,t,W("i3","Make",-.1),q0,GOLD)
        else: j0=AT["i4"]-.1; s.ledvis(c,t,1,.3); s.ledtext(c,t,[("NO RED",150,"#FF5A6E",-170),("NO WHITE",150,"#FFFFFF",0),("NO BLUE",150,"#5AA2FF",170)],W("i4","without",-.1),dark=.6) if t>=W("i4","without",-.1) else clothf(c,"jm",LX+LW/2,LY+LH/2,600,t)
        s.desk(c,t,y=742,R=78.,w=640.); s.row7(c,t,a,enter=a+.05,hot="jm" if t>=AT["i4"]-.1 and t<b-.2 else hot); s.gm7(c,t); s.board(c,t)
    def gm7(s,c,t,**k):
        """Gut and Math at the sides while seven flags dance"""
        G,M=lips(t,"G"),lips(t,"M"); kw=dict(say=G,mood=1.,brow=.3,look=(.7,.1),arms=.6*(G>.25),jump=.03*hop(t)); kw.update(k); gut(c,420,690,210*(1+.03*(G>.05)),t,**kw); s.hat(c,420,690-210*kw["jump"],210,t); mth(c,1500,690,210*(1+.03*(M>.05)),t,say=M,mood=.8,look=(-.7,.1),point=.7*(M>.2 and t%4<2.4)); s.sayf(c,t,"G",330,410,430,38,18,x1=548)
    def do_final(s,c,t,a,b):
        s.club(c,t); SEQ7=[("ug",W("i5","Uganda",-.1),.35),("zw",W("i5","Zimbabwe",-.1),.35),("cf",W("i5","Central",-.1),.55),("za",W("i7","Forty",-.25),.8),("jm",W("i8","Forty",-.25),.8)]; now=max([j for j,(q,x,_) in enumerate(SEQ7) if t>=x],default=-1)
        if now<0: s.ledbob(c,t,look=(0,.5),brow=.5)
        elif AT["i6"]-.1<=t<SEQ7[3][1]: s.ledvis(c,t,1); s.ledtext(c,t,[("SIX",220,"#FFFFFF",-110),("COLORS!",180,GOLD,110)],W("i6","six",-.1),dark=.55) if t>=W("i6","six",-.1) else clothf(c,"za",LX+LW/2,LY+LH/2,600,t)
        elif SEQ7[3][1]+2.6<=t<SEQ7[4][1] and t>=AT["i8"]-.1: clothf(c,"jm",LX+LW/2,LY+LH/2,600,t)
        else:
            q,x,d=SEQ7[now]; z=TWN[q]["twin"]; D=s.duel(q,z); u=s.leddu(c,t,D,x+.05,d); rr(c,LX,LY+LH-118,LW,118,0,"#05030F",.80); text(c,f"{100*D.count(u)/ALL:.0f}%  {UP9[IX9[z]]}",LX+LW/2,LY+LH-34,fit(f"{D.pct:.0f}%  {UP9[IX9[z]]}",84,900,LW-50),GOLD,1,900)
        d_=next((DIE[IX9[q]] for q,_,_ in SEQ7 if DIE[IX9[q]]<=t<DIE[IX9[q]]+.55),None); d_ and s.stamp15(c,"OUT!",t,d_,d_+.55,960,LY+240,200,rot=-7)
        s.desk(c,t,y=742,R=78.,w=640.); s.row7(c,t,a); s.gm7(c,t,shock=.5*(AT["i6"]-.1<t<AT["i8"] or t>AT["i9"]-.1)); s.board(c,t)
    def do_photo(s,c,t,a,b):
        """two flags, two numbers"""
        s.club(c,t,hush=.75); df=W("i10","the difference",-.1); f0=W("i10","And out",.0); A={q:TWN[q]["dots"] for q in("bt","bn")}; s.led(c,visuals(t,0,.85),n=40,m=30); s.ledtext(c,t,[("PHOTO",190,"#FFFFFF",-130),("FINISH!",190,GOLD,70)] if t<f0 else [("DOTS LIKE",120,"#FFFFFF",-210),("THEIR TWIN",120,"#FFFFFF",-90)],a+.1 if t<f0 else f0,dark=.6)
        for q,x in(("bt",X1),("bn",X2)):
            d=DIE[IX9[q]]; guest(c,q,x,YF,470,t,.25,look=(.9 if x<960 else -.9,-.2),brow=-.5,shock=.3*(t>df)); s.nametag(c,UP9[IX9[q]],x,YF+54,54)
            if t>=f0: u=min(1.,(t-f0)/(df-f0)); v=int(A[q]*(1-(1-u)**2.2)); rr(c,x-190,188,380,150,28,"#05030F",.92); rr(c,x-190,188,380,150,28,"#8FA2FF" if t<df+.4 else (RED if q=="bt" else GREEN),1,5.); text(c,f"{v:,}",x,298,106,"#FFFFFF",1,900)
        if t>=df: z=1+.06*math.sin(t*16); c.save(); c.translate(960,LY+440); c.scale(z,z); text(c,f"{A['bt']-A['bn']} DOTS",0,40,150*pop(t,df,.2,.2)+1,GOLD,1,900,out=24); c.restore()
        s.desk(c,t,hush=.7,look=(.7*math.sin(t*2.2),-.5),tx="? ? ?"); s.hosts(c,t,gk_=dict(shock=.5,look=(.7,-.8))); s.board(c,t)
    def spot(s,c,x,y,w,a=1.,col="#FFF2C8"):
        c.drawPath(skia.Path().moveTo(x-40,-20).lineTo(x+40,-20).lineTo(x+w,y).lineTo(x-w,y).close(),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeLinear([(0,0),(0,y)],[C4(col,.30*a),C4(col,.06*a)]))); c.drawOval(skia.Rect.MakeLTRB(x-w,y-w*.16,x+w,y+w*.16),skia.Paint(Color4f=skia.Color4f(1,.95,.75,.22*a),AntiAlias=True,BlendMode=skia.BlendMode.kPlus,MaskFilter=blur(14)))
    def do_win(s,c,t,a,b):
        w=W("i11","Brunei",-.06); mu=AT["i12"]-.05; s.club(c,t); db=DIE[IX9["bt"]]; drop15(c,t,db,X1,YF,470,lambda dy: guest(c,"bt",X1,YF+dy,470,t,0.,fear=1.,up=1.,sh=dy==0))
        if t<w: s.ledvis(c,t,0); s.ledtext(c,t,[("THE WINNER IS",112,"#FFFFFF",-60),("...",200,GOLD,70)],a+.1,dark=.55)
        else: s.ledvis(c,t,0); s.ledtext(c,t,[("BRUNEI",190,GOLD,-212)]+([("THE MOST UNIQUE FLAG",84,"#FFFFFF",-82)] if t>=mu else []),w,dark=.45)
        s.desk(c,t,smile=1.); u=ease((t-w)/.5) if t>=w else 0.; x=X2+(960-X2)*u; y=YF+145*u; z=470+60*u; t>=w and s.spot(c,x,y,z*.62); guest(c,"bn",x,y,z,t,1.3,look=(0,0),up=.9*u,brow=.3); k=pop(t,w+.35,.25,.4); k>0 and crown(c,x,y-z*.20-z*.75-z*.20-hop(t)*z*.1,z*.17*k); t<w and s.nametag(c,"BRUNEI",x,y+54,54,1.,edge=False); t>=w and confetti(c,t,w); s.hosts(c,t,gk_=dict(cheer=1.) if t>=w else {}); s.board(c,t)
    # --- alone ---------------------------------------------------------------------------------------------------------------
    def do_alone(s,c,t,a,b):
        h1=a+.15; al_=W("j1","all alone",-.1); d0=AT["j2"]-.45; d1=Z_("j2")+.1; u=ease((t-d0)/.9); w=.0+1.*ease((t-d1)/1.0); s.put(c,s.flat("wall",1920,1080,s.wall15)); s.speakers(c,t,1.); s.led(c,visuals(t*.35,0,.35 if t>d1 else .88),n=40,m=30); dance_floor(c,t*.5,hush=.55 if t>d1 else .9); c.drawRect(skia.Rect.MakeWH(1920,1080),P("#0A0420",.42*(1-.5*w))); mirrorball(c,960,150,96,t)
        if t>d1-.3:      # spots of light from the mirror ball
            v=min(1.,(t-d1+.3)/.8)
            for i in range(70): an=i*2.4+t*.35; r=200+((i*137)%900); X,Y=960+r*math.cos(an)*1.25,420+r*math.sin(an)*.7; c.drawOval(skia.Rect.MakeLTRB(X-13,Y-9,X+13,Y+9),P(DISCO[i%6],.34*v))
        sw=math.sin((t-d1)*PI/1.0)*w; xb=960+(-30*u)+46*sw; yb=1000.; s.spot(c,960,1000,520,.9); guest(c,"bn",960+190*u+52*sw,yb,420,t,0. if t<d1 else .25,look=(.8*math.sin(t*1.7) if t<d0 else -.9,0. if t<d0 else -.1),rot=5*sw,brow=-.6*(t<d0),up=.12+.25*u,wave=0.,lid=.30 if t>d1 else .1,ph=0.)
        if u>0: bob(c,960-250*u+52*sw-500*(1-u),700+20*math.sin(t*2)-10*abs(sw),118,t,look=(.9,-.05),say=lips(t,"B"),smile=1.,lid=.25 if t>d1 else .1); s.phones(c,960-250*u+52*sw-500*(1-u),700+20*math.sin(t*2)-10*abs(sw),118)
        else: s.desk(c,t,hush=1.,look=(.3,-.4),y=862.) if False else None
        s.say(c,"Hello? Anybody?",960,440,60,t,h1+.35,W("j1","And now",-.1)); q_=talking(t,"B",.02,.5); q_ and bubf(c,"May I have|this dance?",500,690,540,50,1.,min(1.,pop(t,AT["j2"],.15,.15)))
        if t>d1:
            for i in range(9): z=(t-d1-.25*i)%2.25; zz=z/2.25; t-d1>.25*i and _heart(c,800+((i*173)%360)+18*math.sin(t*3+i),560-330*zz,30*(1-.3*zz),"#FF6FA8",math.sin(PI*zz))
        g=lips(t,"G"); gut(c,150,1066,210*(1+.03*(g>.05)),t,say=g,mood=.3 if t<d1 else 1.,look=(.8,-.5),brow=.2); s.hat(c,150,1066,210,t); mth(c,1770,1066,210,t,mood=.9,look=(-.8,-.5)); s.beside(c,t,"G",150+210*.56,1006.)
    def do_nep2(s,c,t,a,b):
        w=W("j4","Nepal",-.05); wo=W("j4","would have",-.05); pc=W("j4","twenty",-.15); off=W("j4","without",.0); s.club(c,t); u=ease((t-off)/.5); q="npc" if t<off else "np"; x,y=960.,1000.; W_=530.
        if t<wo: s.led(c,visuals(t,0,.7),n=40,m=30)
        else: s.ledvis(c,t,0); s.ledtext(c,t,[("BEST MATCH",104,"#FFFFFF",-230),("ONLY 23%",150,GOLD,-108)] if t>=pc else [("WOULD HAVE",112,"#FFFFFF",-230),("WON!",160,GOLD,-108)],pc if t>=pc else wo,dark=.5)
        s.spot(c,x,y,420,.6); guest(c,q,x,y,W_,t,1.,look=(.3*math.sin(t*2),-.1),brow=.3,up=.7*(t>wo)); k=pop(t,wo,.25,.4); k>0 and crown(c,x,y-W_*1.15-hop(t)*W_*.1,W_*.16*k)
        if off<=t<off+.7: h=W_*.75; z=(t-off)/.7; c.save(); c.translate(x+900*z*z,y-.20*W_-h/2-260*z); c.rotate(50*z); c.drawRoundRect(skia.Rect.MakeXYWH(-W_/2,-h/2,W_,h),20,20,P("#FFFFFF",1-z*.3)); [c.drawCircle(-W_/2+18+j*(W_-36)/15,h/2,17,P("#FFFFFF",1-z*.3)) for j in range(16)]; c.restore()
        s.nametag(c,"NEPAL",x,y+48,54); s.hosts(c,t,h=236.)
    # --- everybody's relative --------------------------------------------------------------------------------------------------
    def do_table(s,c,t,a,b):
        h=(b-a)/4; pg=min(3,int((t-a)/h)); L=ALPH9[pg*52:pg*52+52]; p0=a+pg*h; c.drawRect(skia.Rect.MakeWH(1920,1080),P("#0C0728")); text(c,"YOUR FLAG'S CLOSEST RELATIVE",36,70,56,GOLD,1,900,"l"); text(c,f"PAUSE!  PAGE {pg+1} OF 4",1884,68,46,"#FFFFFF" if math.sin(t*6)>-.4 else GOLD,1,900,"r")
        for j,i in enumerate(L):
            q=CC9[i]; d=TWN[q]; k,r=divmod(j,13); x=20+k*472; y=96+r*75.2; u=min(1.,max(0.,(t-p0-.004*j)/.15)); v=PCT[q]; tw_=v>=95; rr(c,x,y,464,69,14,"#4A1236" if tw_ else "#1C1450",u); q=="bn" and c.drawRoundRect(skia.Rect.MakeXYWH(x,y,464,69),14,14,P(GOLD,u,4.))
            cardf(c,qz(q),x+46,y+34.5,78,u,sh=False); text(c,UP9[i],x+96,y+31,fit(UP9[i],28,800,186),"#FFFFFF",u,800,"l"); text(c,UP9[IX9[d["twin"]]],x+96,y+59,fit(UP9[IX9[d["twin"]]],23,700,186),"#B7A9F5",u,700,"l"); cardf(c,qz(d["twin"]),x+328,y+34.5,78,u,way=d["way"],sh=False); text(c,f"{int(v)}%",x+455,y+47,37,"#FF7FB6" if tw_ else GOLD,u,900,"r")
    def do_bye(s,c,t,a,b):
        L=[q for q in POPU if q not in("td","ro")]; s.club(c,t); k3=AT["k3"]-.1
        if t<k3: s.ledvis(c,t,1); s.ledtext(c,t,[("WHO IS YOUR",130,"#FFFFFF",-180),("FLAG'S TWIN?",150,GOLD,-20)]+([("TELL US!",130,PINK,150)] if t>=W("k2","Tell us",-.1) else []),a+.05,dark=.45)
        else: s.ledbob(c,t,look=(0,.3),brow=.5,ty=70)
        s.crowd15(c,t,L,up=.5+.5*math.sin(t*PI/BEAT) if t>k3 else 0.); s.hosts(c,t,h=230.)
        v=max(0.,(t-b+.45)/.45); v>0 and c.drawRect(skia.Rect.MakeWH(1920,1080),P("#05020F",min(1.,v)))
NAME7=dict(ug="Uganda",zw="Zimbabwe",cf="The Central",za="South Africa",jm="Jamaica",bt="Bhutan",bn="And Brunei")
def _heart(c,x,y,r,col,a=1.): p=skia.Path().moveTo(x,y+r*.9).cubicTo(x-r*1.5,y-r*.2,x-r*.7,y-r*1.2,x,y-r*.35).cubicTo(x+r*.7,y-r*1.2,x+r*1.5,y-r*.2,x,y+r*.9); c.drawPath(p,P(col,a)); c.drawPath(p,P("#FFFFFF",.35*a,r*.08))
