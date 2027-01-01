"""x19, second part: ten rounds and the two questions"""
from scenes19a import *
def loupe(c,x,y,r,px,py,pr,col=GOLD):
    """a magnifying glass at x,y over something tiny at px,py: two lines lead to it; whatever is drawn afterwards between loupe() and c.restore() is cut to the glass"""
    d=math.hypot(px-x,py-y); w=math.atan2(py-y,px-x); q=math.acos(max(-1.,min(1.,(r-pr)/max(1.,d)))); [ln(c,x+r*math.cos(w+sg*q),y+r*math.sin(w+sg*q),px+pr*math.cos(w+sg*q),py+pr*math.sin(w+sg*q),col,4) for sg in(-1,1)]; c.drawCircle(px,py,pr,P(col,1,4)); c.drawCircle(x,y,r+8,P("#0A1030",.9)); c.save(); c.clipPath(skia.Path().addCircle(x,y,r),skia.ClipOp.kIntersect,True); c.drawCircle(x,y,r,rg_(x,y-r*.4,r*1.5,"#DDF3FF","#8FC9F0"))
def rim(c,x,y,r,col=GOLD): c.restore(); c.drawCircle(x,y,r,P(col,1,10)); qd(c,[(x-r*.72,y-r*.28),(x-r*.62,y-r*.62),(x-r*.28,y-r*.74)],"#FFFFFF",9,.7)
class SceneB(SceneA):
    def setup(s): super().setup(); s.VR=262.                                                        # the Vatican on the screen in round 1
    # --- 1 our own channel ------------------------------------------------------------------------------------------------------
    def do_c1(s,c,t,a,b):
        """first only the channel, then the camera goes back and the Vatican stands there like a mountain"""
        Rv=s.VR; r0=Rv*RT[0]/RK["va"]; bo=T_["BONK"]["va"]; z0=7.6; u=ease((t-(bo-1.30))/.72); Z=math.exp(math.log(z0)*(1-u)); xv=1240.; x1=xv-2*math.sqrt(Rv*r0); run=ease((t-(bo-.62))/.60); xc=620+(x1-620)*run; ba=t-bo; zo=ease((t-W("c4","Vatican",-.3))/.5)
        if ba>=0: xc=x1-34*(1-math.exp(-5*ba))-10*math.exp(-3*ba)*abs(math.sin(ba*8))
        draw(c,0,120+t*6,t); lp=lips(t,"U"); hop=abs(math.sin((t-a)*5))*.10*(t<bo-1.3)*(1 if lp<=0 else .3); R=r0*Z; x=xc; y=G-R*(1+hop)
        shake=5*math.exp(-9*ba)*math.sin(ba*60) if ba>=0 else 0.; ball(c,IX9["va"],xv+(xv-620)*(Z-1)*.9+shake,G-Rv*Z**.9,Rv*Z**.9,t,mood=.7,look=(-.9,-.7) if ba>.9 else (.5*math.sin(t*.8),.3),say=.35*max(0.,math.sin(ba*8))*(1.2<ba<2.4)) if u>0 else None
        u>=1 and s.label(c,"va",xv,G,Rv,min(1.,(t-bo+.55)*5),True)
        drop=a+.55; y-=900*max(0.,1-(t-a)/.55)**2; K=dict(look=(.9,.1),say=lp,sy=1-.16*math.exp(-8*(t-drop))*math.cos(24*(t-drop)) if t>drop else 1.)
        if 0<=ba<2.: K.update(look=(math.cos(ba*9),math.sin(ba*9)),fear=.4); 
        if ba>=2.: K.update(m=.9*abs(math.sin(t*9))*(t<Z_("c3")+.2),look=(.9,-.5))
        u<1 and c.drawOval(skia.Rect.MakeLTRB(x-.62*R,G-4,x+.62*R,G+8),P("#02040F",.35)); thing(c,0,x,y,R,t,**K)
        0<=ba<.7 and s.pow_(c,x+14,G-96,ba/.7,.9)
        if ba>.35: g=pop(t,bo+.35,.25,.1); lx,ly,lr=430.,520.,158.*g+1; loupe(c,lx,ly,lr,x,G-r0,r0+12); thing(c,0,lx,ly+26,108*g,t,**{**K,"rot":8*math.sin(ba*9)*math.exp(-ba)}); rim(c,lx,ly,lr)
        t1=W("c1","Round",-.05); s.title(c,t,0,t1,W("c1","One tiny",-.05),b); s.medals(c,t,0); w=W("c1","three",-.1); big(c,"3 SUBSCRIBERS",1180,420,92,t,w,bo-1.3,GOLD,out=16,rot=-4)
        s.facts(c,t,20,236,480,[(W("c4","The Vatican",-.05),"va","THE VATICAN","517",GREEN),(W("c4","We",-.1),0,"GUT VS MATH","3",GOLD)],b,40) if False else None
        q=W("c4","The Vatican",-.05); v=pop(t,q,.25,.15); v>0 and (c.save(),c.translate(1690,420),c.scale(v,v),rr(c,-200,-128,400,256,26,"#0A1030",.90),rr(c,-200,-128,400,256,26,"#FFFFFF",.35,2.5),cardf(c,"va",-130,-64,82,1.,sh=False,h=82),text(c,"517",50,-36,92,GREEN,1,900),thing(c,0,-130,62,38,t,0.,hats=False),text(c,"3",50,92,92,GOLD,min(1.,max(0.,(t-W("c4","We",-.1))*6)),900),c.restore())
        talking(t,"U",.02,.35) and s.saynum(c,t,"U",(x+R+230)*(1-u)+(x-170)*u,x+.7*R*(1-u),G-2*R+10-30*u,54,22,x0=200.); s.dash(c,t,195,[],total=1,tt="EATEN IN THIS ROUND") if t<bo else s.nobody(c,t,bo); s.crew(c,t,gk_=dict(mood=-1.,shock=.8) if 0<=ba<2. else {})
    def nobody(s,c,t,z):
        """the board of a round in which nobody was eaten"""
        x0,y0,x1,y1=372.,858.,1896.,1066.; rr(c,x0,y0,x1-x0,y1-y0,26,"#070C26",.80); rr(c,x0,y0,x1-x0,y1-y0,26,"#FFFFFF",.22,2.5); text(c,"195",x0+118,y0+118,104,"#FFFFFF",1,900); text(c,"COUNTRIES LEFT",x0+118,y0+154,20,"#AFC0FF",1,800); rr(c,x0+28,y0+170,180,14,7,"#39D98A"); c.drawLine(x0+236,y0+20,x0+236,y1-20,P("#FFFFFF",.20,2)); xm=(x0+236+x1)/2; u=pop(t,z+.5,.25,.3); u>0 and (c.save(),c.translate(xm,y0+112),c.scale(u,u),text(c,"EATEN: 0",0,22,84,RED,1,900),c.restore())
    # --- 2 … 6 ---------------------------------------------------------------------------------------------------------------------
    def do_c2(s,c,t,a,b):
        def more(c,t,r,xe,y,R):
            C,px=r.view(t); X=EX+(r.eo-C)*px
            if t<r.tc-.05 and t>a+.15: u=pop(t,a+.15,.25,.3); arrow(c,X+4,G-130*u,X+1,G-16,GOLD,9) if u>.5 else None; labf(c,"THAT'S US!",X+6,G-162,42,GOLD,u)
            s.facts(c,t,20,236,480,[(W("d1","nine",-.1),1,"PEOPLE ON BOARD","9,950",GOLD)],r.ch[0][0]+.2,38); s.facts(c,t,20,236,480,[(W("d4","Everybody",-.1),"tv","TUVALU",short(AREA["tv"]),"#FFFFFF"),(W("d4","this",-.1),1,"THE SHIP","9,950",GOLD),(W("d4","five",-.1),None,"FREE BEDS","564",GREEN)],b,38)
        s.round(c,t,1,more)
    def do_c3(s,c,t,a,b):
        def more(c,t,r,xe,y,R): s.facts(c,t,20,236,490,[(W("e1","sixty",-.1),2,"ONE SCHOOL","61,345",GOLD),(W("e3","Monaco",-.1),"mc","MONACO",short(AREA["mc"]),"#FFFFFF"),(W("e3","Liechtenstein",-.1),"li","LIECHTENSTEIN",short(AREA["li"]),"#FFFFFF")],b,36)
        s.round(c,t,2,more)
    def do_c4(s,c,t,a,b):
        def more(c,t,r,xe,y,R): s.facts(c,t,20,236,490,[(W("f3",w,-.1),q,NM18[q],short(AREA[q]),"#FFFFFF") for w,q in(("Andorra","ad"),("Tonga","to"),("Grenada","gd"))]+[(W("f3","this",-.1),3,"THE STADIUM","132,000",GOLD)],r.bonk-.1,34); s.facts(c,t,20,236,490,[(W("f4","The",-.1),"sc","SEYCHELLES","134,980",GREEN),(W("f4","Three",-.1),3,"THE STADIUM","132,000",GOLD)],b,36)
        s.round(c,t,3,more)
    def do_c5(s,c,t,a,b):
        def more(c,t,r,xe,y,R): s.facts(c,t,20,236,490,[(W("g4","Iceland",-.1),"is","ICELAND",short(AREA["is"]),"#FFFFFF"),(W("g4","five",-.1),4,"ONE CONCERT","5 x ICELAND",GOLD)],r.bonk-.1,34); s.facts(c,t,20,236,490,[(W("g5","Slovenia",-.1),"si","SLOVENIA","2,114,570",GREEN),(W("g5","Slovenia",.25),4,"THE CONCERT","2,100,000",GOLD)],W("g6","Okay",-.05),34); s.facts(c,t,20,236,490,[(W("g6","Mongolia",-.1),"mn","LAND","1,564,116 km²","#FFFFFF")],b,34)
        s.round(c,t,4,more)
    def do_c6(s,c,t,a,b):
        def more(c,t,r,xe,y,R): s.facts(c,t,20,236,490,[(W("h1","In twenty",-.1),5,"EVERY DAY IN 2018","3.59 M",GOLD)],W("h3","Mongolia",-.05),36); s.facts(c,t,20,236,490,[(W("h4","huge",-.15),"mn","LAND","18TH PLACE","#FFFFFF"),(W("h4","empty",-.15),"mn","PEOPLE","131ST PLACE",GOLD)],b,36)
        s.round(c,t,5,more)
    # --- 7 the game ------------------------------------------------------------------------------------------------------------------
    def q7(s,c,t,a,b):
        rays(c,t,690,480,"#1B1650","#241D66"); c.drawCircle(1620,600,330,rg_(1620,600,330,"#8E6BFF","#3C2E9A","#1F1959")); s.quiz(c,t,a,b,"i1",[("HOW MANY COUNTRIES","How many"),("CAN ONE GAME EAT?","can one")],("2","22","72"),("two","twenty","seventy"),2,"quiz","j1"); sil(c,6,1620,640-20*abs(math.sin(t*2.2)),205,t); big(c,"ROUND 7",1620,980,64,t,a+.1,b,GOLD,out=13); big(c,"ONE VIDEO GAME",1620,905,62,t,W("i1","only one",-.1),b,"#FFFFFF",out=14)
    def do_quiz(s,c,t,a,b): s.q7(c,t,a,b+9)
    def do_c7(s,c,t,a,b):
        z=s.RUN[6].t0
        if t<z: s.q7(c,t,TS["quiz"],z+1.); return
        def more(c,t,r,xe,y,R):
            s.facts(c,t,20,236,490,[(W("j1","On one",-.1),6,"OCT 11, 2025","SATURDAY","#FFFFFF"),(W("j1","At the",-.1),6,"AT ONCE","25,868,678",GOLD)],r.ch[0][0]+.3,34); s.facts(c,t,20,236,490,[(W("j3",w,-.1),q,NM18[q],short(AREA[q]),"#FFFFFF") for w,q in(("Sweden","se"),("Portugal","pt"),("Greece","gr"))],r.bonk-.1,36); s.facts(c,t,20,236,490,[(W("j4","Mali",-.1),"ml","MALI","25,932,277",GREEN),(W("j4","Sixty",-.1),6,"THE GAME","25,868,678",GOLD)],b,34)
        s.round(c,t,6,more)
    def do_c8(s,c,t,a,b):
        def more(c,t,r,xe,y,R): s.facts(c,t,20,236,490,[(W("k4","One",-.1),7,"ONE CITY","41.9 M",GOLD),(W("k4","Canada",-.15),"ca","CANADA",short(AREA["ca"]),"#FFFFFF")],b,38)
        s.round(c,t,7,more)
    def do_c9(s,c,t,a,b):
        def more(c,t,r,xe,y,R): s.facts(c,t,20,236,490,[(W("l1","one hundred",-.1),8,"PLAYERS A DAY","151 M",GOLD)],r.ch[0][0]+.3,38); s.facts(c,t,20,236,490,[(W("l4","The biggest",-.1),"ru","LAND","1ST PLACE","#FFFFFF"),(W("l4","But",-.1),"ru","PEOPLE","9TH PLACE",RED)],b,38)
        s.round(c,t,8,more)
    # --- eight left -----------------------------------------------------------------------------------------------------------
    def do_vote(s,c,t,a,b):
        rays(c,t,960,700,"#1A1046","#23175C"); c.drawRect(skia.Rect.MakeLTRB(0,760,1920,1080),lg(0,760,0,1080,"#41289A","#170C3C")); big(c,"8 COUNTRIES LEFT",960,84,104,t,a+.05,b,"#FFFFFF",out=17); big(c,"WHO WILL BE THE LAST ONE?",960,196,70,t,W("m1","Which",-.1),b,GOLD,out=14); L=ROW[-8:]; k=1846/(2*sum(RK[q] for q in L)*1.02); x=36.
        for j,q in enumerate(L):
            R=RK[q]*k; x+=R*1.02; z=pop(t,a+.25+.08*j,.25,.2)
            if z>0: pk=s.pick(t); me=pk and pk[1]==q and t>W("m2","United"); y=760-R*z-(.18*R*abs(math.sin(t*6+j)) if me or(ask("vote")[0]<t<ask("vote")[1]) else 0); me and c.drawCircle(x,y,R+9,P(GOLD,1,8)); ball(c,IX9[q],x,y,R*z,t,mood=.9,look=(.6*math.sin(t*.9+j),.2)); nm=NM18[q]; text(c,nm,x,760-2*R-16-.18*R,min(34.,1.96*R/(tw(nm,100,800)/100)),"#FFFFFF",min(1.,z),800,out=6)
            x+=R*1.02
        p,q_=ask("vote"); ring(c,t,p,q_,560,380,74); s.talk(c,t)
    # --- 10 ---------------------------------------------------------------------------------------------------------------------------
    def do_c10(s,c,t,a,b):
        z=W("n5","They",-.15); z2=W("n6","Wait",-.1); r=s.RUN[9]
        def more(c,t,r,xe,y,R):
            C,px=r.view(t); w=W("n4","third",-.35); s.facts(c,t,20,240,490,[(w+.16*i,q,tx,nu,k) for i,(q,tx,nu,k) in enumerate((("in","1. INDIA","1,477 M","#FFFFFF"),("cn","2. CHINA","1,413 M","#FFFFFF"),(9,"3. THIS CHANNEL","533 M",GOLD),("us","4. USA","349 M","#FFFFFF")))],W("n5","But",-.05),34)
            for q in("cn","in"):
                x=EX+(r.x[q]-C)*px; Rr=r.r[q]*px; k=pop(t,z-.1,.3,.4)
                if k>0 and x-Rr<1950: crown(c,min(x,1900.),G-2*Rr-6,170*k,1.,5*math.sin(t*3+(q=="in")))
            t>z and confetti(c,t,z,1. if t<z2 else max(0.,1-(t-z2)/.5)); big(c,"CHINA AND INDIA WIN!",900,120,104,t,z,z2,GOLD,out=18); big(c,"ROUND 11?",900,120,120,t,W("n6","eleven",-.15),b,"#FFFFFF",out=18,rot=-3)
        s.round(c,t,9,more)
