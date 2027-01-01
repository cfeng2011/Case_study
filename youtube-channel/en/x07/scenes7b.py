"""x07, part 4b: equator, European Union, stars, names, five flags, two eagles, two pyramids, the winner"""
from scenes7a import *
GULF=json.load(open(H7+"/gulf.json")); NOA=[i for i in ABC if "a" not in rules.plain(NAME[i])]; STARS=[i for i in ABC if CC[i] in rules.STAR]; EU="at be bg hr cy cz dk ee fi fr de gr hu ie it lv lt lu mt nl pl pt ro sk si es se".split()
def dashed(c,x0,y0,x1,y1,col,w,a=1.,on=26,off=16,ph=0.): p=P(col,a,w); p.setPathEffect(skia.DashPathEffect.Make([on,off],ph)); c.drawLine(x0,y0,x1,y1,p)
def letters(c,s_,x,y,sz,t,T,col="#FFFFFF",hot=None,w=900):
    """letters that come one by one; T = second of each, hot {index: color}"""
    W_=[tw(ch,sz,w)+sz*.06 if ch!=" " else sz*.34 for ch in s_]; X=x-sum(W_)/2
    for i,ch in enumerate(s_):
        u=min(1.,max(0.,(t-T[i])/.18))
        if u>0 and ch!=" ": k=u*(1+.4*math.sin(u*PI)); c.save(); c.translate(X+W_[i]/2,y); c.scale(k,k); text(c,ch,0,sz*.35+5,sz,"#050818",.7,w); text(c,ch,0,sz*.35,sz,(hot or {}).get(i,col),1.,w); c.restore()
        X+=W_[i]
class SceneB(SceneA):
    def ready(s): s.cam4=path_([(0,-62,-4,2.9)]); super().ready()
    def st_equator(s,c,t,n,a,b,al_):
        t2=AT["d4"]-.15; s.frame_(c,al_)
        if t<t2:
            c.drawPaint(P("#123B7A",al_)); K=108.; to=lambda lo,la:(729+(lo-8.3)*K,575-(la-.85)*K); hit=W("d3","misses",-.05)
            for k,R_ in GULF.items():
                p=skia.Path(); [p.addPoly([skia.Point(*map(float,to(x,y))) for x,y in r],True) for r in R_]; own=k=="gnq"; c.drawPath(p,P("#0A2450",.8*al_,10)); c.drawPath(p,P("#2E8B57" if own else "#4B5B8C",al_)); c.drawPath(p,P("#FFFFFF" if own else "#8CA0D8",.9*al_,3. if own else 1.6))
            x0,y0=to(0,0); pu=.5+.5*math.sin(t*6); dashed(c,26,y0,1432,y0,RED,9,al_,ph=-t*30); big_tag(c,"THE EQUATOR",215,y0-40,38,t,a,t2,"#FF8A94")
            for (lo,la),r in(((5.63,-1.45),40),((8.69,3.48),60)): x,y=to(lo,la); c.drawCircle(x,y,r+4*pu,P(GOLD,al_*float(sm(t,a+.2,.3)),5))
            x,y=to(10.35,1.62); c.drawOval(skia.Rect.MakeLTRB(x-140,y-100,x+140,y+100),P(GOLD,al_*float(sm(t,a+.2,.3)),5)); x,y=to(5.63,-1.45); big_tag(c,"ANNOBÓN",x,y+74,32,t,a+.3,t2); x,y=to(8.69,3.48); big_tag(c,"BIOKO",x,y-90,32,t,a+.3,t2); x,y=to(10.35,1.62); big_tag(c,"MAINLAND",x,y+2,32,t,a+.3,t2); c.save(); g=min(1.,max(0.,(t-a)/.3)); s.ball(c,IX["gq"],190,290,96*g,t,al_,1,mood=.9); c.restore(); big_tag(c,"EQUATORIAL GUINEA",250,420,36,t,a+.1,t2); big(c,"SURVIVES!",1130,930,92,t,W("d3","survives",-.05),t2,GREEN,rot=-4); big(c,"IT MISSES THE LAND!",1010,930,70,t,hit,W("d3","survives",-.07),GOLD)
        else:
            cam=(*s.cam4(t),600.); dead={CC[i] for i in range(N_) if DEAD[i]<t}; eq={k:float(sm(t,t2+.1+.05*j,.3)) for j,k in enumerate(("co","br"))}; WLD.draw(c,cam,dead,{"ec":float(sm(t,t2+.2,.25)),"br":float(sm(t,AT["d6"],.25)),"co":float(sm(t,AT["d6"],.25))},t,al_); y=WLD.ll(cam,0,0)[1]; dashed(c,26,y,1432,y,RED,8,al_,ph=-t*30); big_tag(c,"THE EQUATOR",1240,y-38,34,t,a,b,"#FF8A94")
            p=WLD.ll(cam,-78.5,-1.5); big_tag(c,"ECUADOR = EQUATOR",p[0]-110,p[1]-130,44,t,W("d4","Ecuador is"),b,GOLD); t>W("d4","Ecuador is") and arrow(c,p[0]-60,p[1]-92,p[0]-6,p[1]-16,GOLD,7,al_); q=WLD.ll(cam,-50.2,-.2)
            if t>W("d6","mouth",-.1): arrow(c,q[0]+190,q[1]+190,q[0]+22,q[1]+24,CYAN,8,al_); big_tag(c,"THE MOUTH OF THE AMAZON",q[0]+190,q[1]+232,40,t,W("d6","mouth",-.1),b,CYAN)
        s.frame2(c,al_)
    def st_eu(s,c,t,n,a,b,al_):
        cam=(*s.cam5(t),600.); s.frame_(c,al_); dead={CC[i] for i in range(N_) if DEAD[i]<t}; t2=W("e8","two",-.1); g=float(sm(t,t2,.25)); WLD.draw(c,cam,dead,{},t,al_,{"pl":g,"ro":g}); z=WLD.to(cam,0,0)
        c.save(); c.translate((X0+X1)/2,cam[3]); c.scale(cam[2],cam[2]); c.translate(-cam[0],-cam[1]); [c.drawPath(WLD.P[k],P("#4B7BFF",.9*al_*(1-.5*g),.75)) for k in EU]; c.restore(); hem(c,al_); big(c,"27 COUNTRIES",729,1000,84,t,W("e8","Twenty",-.05),t2,"#8FB0FF"); big(c,"2 LEFT",729,1000,100,t,t2,b,GOLD)
        for lo,la,tx,w in((19,52.4,"POLAND","Poland"),(25,46,"ROMANIA","Romania")): p=WLD.ll(cam,lo,la); big_tag(c,tx,p[0],p[1],46,t,W("e8",w),b,GOLD)
        s.frame2(c,al_)
    def st_usa(s,c,t,n,a,b,al_):
        u=min(1.,(t-a)/.25); c.save(); c.translate(729,590); k=u*(1+.10*math.sin(u*PI)); c.scale(k,k); card_flag(c,"us",0,0,1140,al_,lw=6); c.restore(); t5=W("f3","Fifty",-.03); t>t5 and rr(c,150,420,1160,330,60,INK,.55*al_); big(c,"50 STARS",729,590,240,t,t5,b,GOLD,rot=-4)
    def st_stars(s,c,t,n,a,b,al_):
        t2=AT["f7"]-.1; t3=AT["f8"]-.05; t4=W("f9","A star",-.1); t5=AT["f10"]-.08
        if t<t2:
            big(c,"ABOUT 70 FLAGS WITH A STAR",729,150,58,t,a,t2,GOLD)
            for j,i in enumerate(STARS):
                q,w=divmod(j,10); x=98+w*140; y=250+q*116; u=min(1.,max(0.,(t-a-.05-j*.014)/.16)); u and card_flag(c,CC[i],x,y,118*u*(1+.2*math.sin(u*PI)),al_*(.38 if DEAD[i]<t else 1.),lw=2)
        elif t<t3: u=min(1.,(t-t2)/.25); k=u*(1+.1*math.sin(u*PI)); c.save(); c.translate(729,590); c.scale(k,k); card_flag(c,"ar",0,0,1100,al_,lw=6); c.restore(); big_tag(c,"THAT'S NOT A STAR!",729,190,54,t,t2+.3,t3); arrow(c,420,800,632,655,ORG,12,float(sm(t,W("f7","That's the",-.1),.2))); big(c,"THE SUN",400,880,110,t,W("f7","That's the",-.05),t3,ORG,rot=-4)
        elif t<t5:
            z=float(sm(t,t3,.7)); c.save(); c.clipRect(skia.Rect.MakeLTRB(26,118,1432,1060)); k=1+5.2*z; c.translate(729,590); c.scale(k,k); z<1 and card_flag(c,"ar",0,0,1100,al_*(1-z),lw=6/k); c.restore(); r=90+190*z; c.drawCircle(729,590,r*2.1,skia.Paint(AntiAlias=True,Shader=rad(729,590,r*2.1,(("#FFD36A",.85*z*al_,0),("#FF8A3C",.55*z*al_,.48),("#FF5A2E",0,1))))); s.sunball(c,729,590,r,t,z*al_); big(c,"WHAT IS THE SUN?",729,210,84,t,t3+.2,t4); big(c,"A STAR!",729,210,130,t,t4,t5,GOLD,rot=-3)
            if t>t4: icon(c,"star",729,590,r*.62*min(1.,(t-t4)/.2),.28*al_)
        else:
            for j,(k,w) in enumerate((("ar","Argentina"),("uy","Uruguay"))): u=min(1.,(t-t5)/.25); x=385+j*690; card_flag(c,k,x,560,600*u,al_,lw=5); text(c,NAME[IX[k]],x,870,70,"#FFFFFF",al_,900); g=W("f10","gone",-.05); t>g and cross(c,x,560,190*min(1.,(t-g)/.15),al_,34.)
    def sunball(s,c,x,y,r,t,a):
        im=s.__dict__.get("_sun") or s.__dict__.setdefault("_sun",load(H7+"/sun.png")); globe(c,im,x,y,r,lon=t*.25,tilt=.1,ex=1.5,vn=0.,al=a)
    def st_names(s,c,t,n,a,b,al_):
        t2=AT["g4"]-.1; t3=AT["g7"]-.15
        if t<t2:
            big(c,"30 NAMES WITHOUT AN “A”",729,160,62,t,a,t2,GOLD)
            for j,i in enumerate(NOA): q,w=divmod(j,10); x=70+q*478; y=252+w*84; u=min(1.,max(0.,(t-a-.05-j*.02)/.16)); d=DEAD[i]<t; u and (chip(c,i,x+18,y,32*u,al_*(.35 if d else 1.)),text(c,NAME[i],x+66,y+14,fit(NAME[i],40,800,390),"#FFFFFF" if not d else "#8E9AC4",al_*(.7 if d else 1.),800,"l"),d and cross(c,x+18,y,16,al_*.9,5.))
        elif t<t3:
            X,T0,_=al("g4"); p0=X.index("S, O"); tl=[AT["g4"]+T0[p0+j] for j,ch in enumerate(X[p0:]) if ch in "SOUTHKORE" and ch.isalpha()][:9]; u=min(1.,(t-t2)/.25); s.ball(c,IX["kr"],729,330,150*u,t,al_,1,mood=.9 if t<AT["g5"] else -1.,fear=float(sm(t,AT["g5"]+.1,.2))); letters(c,"SOUTH",729,640,210,t,tl[:5]); letters(c,"KOREA",729,880,210,t,tl[5:]+[AT["g5"]],hot={4:RED}); g=AT["g5"]; t>g and (lambda w: c.drawCircle(729+sum(w)/2-w[-1]/2,880,(128+9*math.sin(t*9))*min(1.,(t-g)/.2),P(RED,al_,12)))([tw(k,210,900)+12.6 for k in "KOREA"])
        else:
            te=W("g7","In French",-.1); u=min(1.,(t-t3)/.25); s.ball(c,IX["ci"],729,300,120*u,t,al_,1,mood=-.5 if t<te else .7); big(c,"IVORY COAST",729,560,128,t,t3+.1,b,"#FFFFFF"); w0=tw("IVORY COAST",128,900); x=729-w0/2+tw("IVORY CO",128,900)+tw("A",128,900)/2; t>t3+.45 and (text(c,"A",x,560+128*.35,128,RED,al_,900),c.drawCircle(x,562,78,P(RED,al_,10))); text(c,"ENGLISH",729,470,38,"#9FB0FF",al_,800); t>te and text(c,"FRENCH",729,720,38,"#9FB0FF",al_*float(sm(t,te,.2)),800); big(c,"CÔTE D’IVOIRE",729,810,128,t,W("g7","Côte",-.05),b,GREEN); big(c,"NO “A”!",729,950,76,t,W("g7","No A",-.05),b,GREEN,rot=-3); big(c,"BOB ONLY SPEAKS ENGLISH",729,1030,48,t,W("g7","But Bob",-.05),b,ORG)
    def st_five(s,c,t,n,a,b,al_):
        K=("mx","eg","ye","pe","bj"); t0,t1=ask("r8"); big(c,"WHICH TWO SURVIVE?",729,210,92,t,W("h2","Which",-.05),AT["h3"]+6); ph={"ye":"Yemen","bj":"Benin","pe":"Peru"}
        for j,k in enumerate(K):
            x=729+(j-2)*276; u=min(1.,max(0.,(t-a-.05-j*.09)/.22)); dead=k in ph and t>W("h3",ph[k],.35); safe=k not in ph and t>Z_("h3")-.25; y=560-(26 if safe else 0)
            if u: c.save(); c.translate(x,y); g=u*(1+.2*math.sin(u*PI)); c.scale(g,g); card_flag(c,k,0,0,258,al_*(.45 if dead else 1.),lw=8. if safe else 4.,col=GREEN if safe else "#FFFFFF"); text(c,NAME[IX[k]],0,158,46,"#FFFFFF" if not dead else "#FF9AA4",al_,900); dead and cross(c,0,0,72*min(1.,(t-W("h3",ph[k],.35))/.15),al_,20.); c.restore()
        for k,w in ph.items(): big(c,"ONLY STRIPES",729,860,90,t,W("h3","only",-.03,("ye","bj","pe").index(k)),W("h3","only",.80,("ye","bj","pe").index(k)),RED)
        if t0<=t<t1: z=t1-t; d=int(math.ceil(z/((t1-t0)/3))); v=1-z/(t1-t0); X,Y=729,880; c.drawCircle(X,Y,84,P("#FFFFFF",.16,13)); c.drawArc(skia.Rect.MakeLTRB(X-84,Y-84,X+84,Y+84),-90,360*(1-v),False,P(GOLD,1,13)); e=1+.25*math.exp(-8*((t-t0)%((t1-t0)/3))); text(c,str(d),X,Y+35*e,98*e,"#FFFFFF",1,900)
    def emblem(s,c,k,x,y,w,h,z,a=1.,box=(.5,.5,.62)):
        """a flag that fills the card, zoomed in on its middle: z 0 … 1"""
        im=rect_(k); W_,H=im.width(),im.height(); sw=W_*(1-z*(1-box[2]*w/h*H/W_)) if w/h*H/W_*box[2]<1 else W_; sh=sw*h/w; sh=min(sh,H); sw=min(sw,sh*w/h); r=skia.Rect.MakeXYWH(x-w/2,y-h/2,w,h); c.save(); c.clipRRect(skia.RRect.MakeRectXY(r,26,26),skia.ClipOp.kIntersect,True); c.drawImageRect(im,skia.Rect.MakeXYWH(W_*box[0]-sw/2,H*box[1]-sh/2,sw,sh),r,SP,skia.Paint(Alphaf=a)); c.restore(); c.drawRoundRect(r,26,26,P("#FFFFFF",.9*a,5))
    def st_eagles(s,c,t,n,a,b,al_):
        t2=W("h6","And Mexico",-.1); t3=AT["h8"]-.15; z=float(sm(t,a+.5,1.2))
        if t<t2:
            big(c,"SAVED BY A BIRD",729,185,80,t,a,t2,GOLD)
            for x,k in((380,"eg"),(1078,"mx")): u=min(1.,(t-a)/.25); s.emblem(c,k,x,590,650*u,650*u,z,al_,(.5,.5,.50 if k=="eg" else .46)); text(c,NAME[IX[k]],x,985,62,"#FFFFFF",al_,900)
        elif t<t3:
            s.emblem(c,"mx",729,590,1300,900,1.,al_,(.5,.5,.46))
            for tx,w,x,y,X,Y in(("EAGLE","eagle",1200,300,945,425),("CACTUS","cactus",1190,850,800,695),("SNAKE","snake",270,470,528,500)): g=W("h6",w,-.05,1 if w=="eagle" and "eagle" in LINE["h6"][3][:60] else 0); t>g and arrow(c,x+(150 if x<700 else -165),y,X,Y,RED,10,al_); big_tag(c,tx,x,y,58,t,g,t3)
        else:
            s.frame_(c,al_); c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,118),(0,1060)],[C4(k,al_) for k in("#F6B26B","#F9DDB0","#F2C48A")],[0.,.55,1.]))); [c.drawPath(skia.Path().moveTo(x0,790).lineTo(x0+w_/2,790-h_).lineTo(x0+w_,790).close(),P(k,.8*al_)) for x0,w_,h_,k in((-60,620,300,"#C98E5A"),(300,520,210,"#D9A56C"),(860,720,330,"#B97E52"))]; c.drawRect(skia.Rect.MakeLTRB(26,780,1432,1060),P("#2F7FA8",al_)); [c.drawLine(40+((i*211)%1380)+14*math.sin(t*1.4+i),800+i*13,120+((i*211)%1380)+14*math.sin(t*1.4+i),800+i*13,P("#9FD6EA",.45*al_,4)) for i in range(20)]; u=min(1.,(t-t3)/.35); c.drawOval(skia.Rect.MakeLTRB(430,770,1028,880),P("#8A6A3A",al_)); c.save(); z_=skia.Path().addCircle(729,540,300*u); c.drawCircle(729,540,300*u+12,P("#FFFFFF",al_)); c.clipPath(z_,skia.ClipOp.kIntersect,True); im=rect_("mx"); q=im.height()*.50; c.drawImageRect(im,skia.Rect.MakeXYWH(im.width()/2-q/2,im.height()/2-q/2,q,q),skia.Rect.MakeXYWH(729-300*u,540-300*u,600*u,600*u),SP,skia.Paint(Alphaf=al_)); c.restore(); big(c,"AN OLD AZTEC LEGEND",729,185,66,t,t3+.15,W("h8","Today",-.1),"#5B2A10",shadow=False); big(c,"MEXICO CITY",729,970,130,t,W("h8","Mexico City",-.05),b,GOLD,rot=-2); s.frame2(c,al_)
    def pyr(s,c,x,y,w,h,top,a=1.,cols=("#E9C27E","#B98A4A","#FFE2A8")):
        """a pyramid from the front, a little turned; top = width of its flat top"""
        k=.30; L,R_=x-w/2,x+w/2; e=x+w*k*.5; tl,tr=x-top/2,x+top/2; te=x+top*k*.5; f=skia.Path().moveTo(L,y).lineTo(e,y+14).lineTo(te,y-h+5*(top>0)).lineTo(tl,y-h).close(); g=skia.Path().moveTo(e,y+14).lineTo(R_,y).lineTo(tr,y-h).lineTo(te,y-h+5*(top>0)).close(); c.drawPath(f,P(cols[0],a)); c.drawPath(g,P(cols[1],a)); n=int(h/15)
        c.save(); z=skia.Path(f); z.addPath(g); c.clipPath(z,skia.ClipOp.kIntersect,True); [c.drawLine(L-20,y+14-i*15,R_+20,y+14-i*15,P("#000000",.13*a,2)) for i in range(1,n+1)]; c.restore()
    def st_pyramids(s,c,t,n,a,b,al_):
        s.frame_(c,al_); c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,118),(0,900)],[C4(k,al_) for k in("#3F8FE0","#9FD0F5","#FBE3B5")],[0.,.6,1.]))); gy=868.; c.drawRect(skia.Rect.MakeLTRB(26,gy,1432,1060),P("#E3BE7C",al_)); c.drawRect(skia.Rect.MakeLTRB(560,gy,1432,1060),skia.Paint(Shader=skia.GradientShader.MakeLinear([(540,0),(720,0)],[C4("#7FB069",0.),C4("#7FB069",al_)],[0.,1.]))); K=1.95; xe,xm=292.,968.; hill=float(sm(t,W("i8","looks"),.7)); u=float(sm(t,a,.5))
        s.pyr(c,xe,gy,230*K,138.5*K*u,0.,al_); s.pyr(c,xm,gy,400*K,66*K*u,87*K,al_,("#CDA46A","#A07A45","#FFE2A8"))
        if hill>0:
            z=skia.Path().moveTo(xm-215*K,gy+6).quadTo(xm-140*K,gy-20*K,xm-60*K,gy-64*K).quadTo(xm,gy-72*K,xm+60*K,gy-64*K).quadTo(xm+140*K,gy-20*K,xm+215*K,gy+6).close(); c.drawPath(z,P("#4E9A4A",al_*hill)); [c.drawCircle(xm-170*K+i*14*K,gy-8-max(0,(1-abs(i-12)/13))*52*K*(.30+((i*7)%5)/7),9+((i*5)%7),P("#3B7E3B",.9*al_*hill)) for i in range(25)]; ch=float(sm(t,W("i8","church",-.1),.3)); ch and church(c,xm,gy-66*K,74*ch,al_)
        hs=float(sm(t,a+.3,.4)); ht=W("i6","But it's",-.1)
        if t<W("i6","So let's",-.1):
            arrow2v(c,62,gy,gy-138.5*K*hs,RED,7,al_); big_tag(c,"138 METERS",xe+50,gy-138.5*K-50,48,t,W("i4","one hundred",-.05),b,"#FFFFFF"); t>W("i4","only",-.1) and arrow2v(c,xm,gy,gy-66*K,RED,7,al_); big_tag(c,"66 METERS",xm,gy-66*K-50,48,t,W("i4","only",-.05),W("i6","So let's",-.1)); big_tag(c,"GIZA, EGYPT",xe,980,46,t,a+.15,b,GOLD); big_tag(c,"CHOLULA, MEXICO",xm,980,46,t,W("i4","the pyramid of",-.05),b,GOLD); t>ht and arrow2(c,xm-200*K,gy+40,xm+200*K,gy+40,RED,9,float(sm(t,ht,.2)))
        else:
            big_tag(c,"GIZA, EGYPT",xe,980,46,t,a+.15,b,GOLD); big_tag(c,"CHOLULA, MEXICO",xm,980,46,t,a+.15,b,GOLD); m=min(1.,1-(float(sm(t,AT["i8"]-.2,.3)) if t>AT["i8"]-.2 else 0.)); q0=W("i6","So let's",-.1)
            if m>0:
                panel(c,70,150,1320,330,al_*m*float(sm(t,q0,.25)),26); text(c,"HOW MUCH IS INSIDE?",729,212,50,"#FFFFFF",al_*m*float(sm(t,q0,.25)),900)
                for j,(nm,v,ph,tx,col) in enumerate((("EGYPT",2.5,"Egypt","2.5 MILLION M³","#E9C27E"),("MEXICO",4.45,"Mexico: almost","4.45 MILLION M³","#7FD08A"))): t0=W("i6",ph); g=float(sm(t,t0,.9)); y=292+j*100; text(c,nm,110,y+16,44,col,al_*m*float(sm(t,q0+.1,.25)),900,"l"); rr(c,330,y-30,640*v/4.45*g,60,12,col,al_*m); g>.9 and text(c,tx,330+640*v/4.45+18,y+15,42,"#FFFFFF",al_*m*float(sm(t,t0+.7,.2)),900,"l")
            big(c,"THE BIGGEST IN THE WORLD!",729,538,70,t,W("i6","biggest",-.1),AT["i7"],GOLD,rot=-2); big(c,"IT LOOKS LIKE A HILL",729,300,84,t,W("i8","looks",-.1),W("i8","there's",-.1)); big(c,"WITH A CHURCH ON TOP",729,300,84,t,W("i8","there's",-.05),b,GOLD)
        s.frame2(c,al_)
    def st_two(s,c,t,n,a,b,al_): s.grid(c,t,al_)
    def st_winner(s,c,t,n,a,b,al_):
        u=min(1.,max(0.,(t-a-.05)/.3)); x0,y0=POS[8][WIN]; x=x0+(729-x0)*float(sm(t,a,.4)); R=150+90*u; c.drawCircle(729,560,620,skia.Paint(AntiAlias=True,Shader=rad(729,560,620,(("#FFC83D",.42*al_,0),("#FF8A3C",.14*al_,.5),("#FF8A3C",0,1))))); [c.drawPath(skia.Path().moveTo(729,560).lineTo(729+900*math.cos(q-.07),560+900*math.sin(q-.07)).lineTo(729+900*math.cos(q+.07),560+900*math.sin(q+.07)).close(),P("#FFE08A",.10*al_)) for q in [i*PI/6+t*.25 for i in range(12)]]; s.ball(c,WIN,x,590-16*abs(math.sin((t-a)*5)),R,t,al_,1,mood=1.,say=.6); d=min(1.,max(0.,(t-a-.35)/.3)); d and crown(c,x,590-R*.90-16*abs(math.sin((t-a)*5))-320*(1-d)**2,250,al_,0); big(c,"MEXICO WINS!",729,960,130,t,W("i11","Mexico survives",-.1),b,GOLD); confetti(c,t,a+.3)
def arrow2v(c,x,y0,y1,col,w,a): arrow(c,x,(y0+y1)/2,x,y0,col,w,a); arrow(c,x,(y0+y1)/2,x,y1,col,w,a)
def church(c,x,y,h,a=1.):
    c.save(); c.translate(x,y+4); c.scale(h/74,h/74); k=P("#F6C945",a); e=P("#8A5A1A",.9*a,2.5); [ (c.drawRect(r,k),c.drawRect(r,e)) for r in(skia.Rect.MakeXYWH(-40,-36,80,36),skia.Rect.MakeXYWH(-52,-58,20,58),skia.Rect.MakeXYWH(32,-58,20,58))]; z=skia.Path().addArc(skia.Rect.MakeXYWH(-24,-62,48,52),180,180).close(); c.drawPath(z,P("#E86A4A",a)); [c.drawPath(skia.Path().addArc(skia.Rect.MakeXYWH(X,-70,24,24),180,180).close(),P("#E86A4A",a)) for X in(-54,30)]; c.drawLine(0,-62,0,-80,P("#8A5A1A",a,3)); c.drawLine(-6,-73,6,-73,P("#8A5A1A",a,3)); c.drawRoundRect(skia.Rect.MakeXYWH(-9,-22,18,22),8,8,P("#6B4216",a)); c.restore()
