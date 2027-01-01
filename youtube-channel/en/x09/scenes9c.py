"""x09, part 5: the last five, the fat laser, Gut against Math, every chance, the beam around the black hole"""
from scenes9b import *
FIVE=["sg","sm","mc","nr","va"]; BKM={"sg":95.5,"sm":29.4,"mc":8.1,"nr":19.8,"va":3.0}; ODDS={"sg":"1 IN 417","sm":"1 IN 1,356","mc":"1 IN 4,901","nr":"1 IN 2,027","va":"1 IN 13,765"}; THIN={"sg":.1,"sm":2.5,"mc":23.1,"nr":5.5,"va":68.7}; FATW={"sg":15.2,"sm":18.6,"mc":21.4,"nr":21.2,"va":21.5}
FNAME={"sg":"Singapore","sm":"San Marino","mc":"Monaco","nr":"Nauru","va":"Vatican City"}
def outline(i,k,box=None):
    """the true shape of a country, k pixels per km, its middle at 0,0"""
    M=turn(MID[i]); q=skia.Path()
    for p in np.flatnonzero(WHO==i):
        v=PTS[OFF[p]:OFF[p+1]]@M.T
        if v[:,2].min()>.9: q.addPoly([skia.Point(float(x*RE*k),float(-y*RE*k)) for x,y in v[:,:2]],True)
    return q
def ray(b,x0=-5.2,rs=.80,steps=2600,h=.006):
    """the way of light around a black hole (Schwarzschild), flying to the right at height b (in units of Bob's radius); points until it falls in or is far away"""
    # r'' from the conserved quantities: E=1, L=b; integrated in phi with u=1/r
    r=math.hypot(x0,b); ph=math.atan2(b,x0); u=1/r; m=rs/2; f=1-rs*u; du=math.sqrt(max(0.,1/b**2-f*u*u)); o=[(x0,b)]; s=-1. if b>0 else 1.
    for _ in range(steps):
        k1=du; l1=3*m*u*u-u; k2=du+h/2*l1; u2=u+h/2*k1; l2=3*m*u2*u2-u2; u+=h*k2; du+=h*l2; ph+=s*h
        if u<=.05 or u>=1/rs*1.02: break
        o.append((math.cos(ph)/u,math.sin(ph)/u))
    return np.array(o)
class SceneC(SceneB):
    # --- the last five -------------------------------------------------------------------------------------
    def cards(s,c,t,t0,W1=None,win=None,tw_=1e9,title=None):
        """five cards; win: chances to win, they grow at tw_"""
        for j,k in enumerate(FIVE):
            i=IX9[k]; X=60+j*360+176; z=pop(t,W1[k] if W1 else t0); mine={"nr":ORG,"va":BLUE}.get(k)
            if z<=0: continue
            c.save(); c.translate(X,0); z=min(z,1.12); hi=mine and t>=AT["m2"]-.1; c.save(); c.translate(0,300); c.scale(z,z); c.translate(0,-300); panel(c,-168,140,336,690,1.,28,"#141C4A" if not hi else "#1C2660",mine if hi else "#8FA2FF"); ball(c,i,0,268,96,t,1.,1,mood=1. if hi else .7); text(c,UP9[i],0,428,fit(UP9[i],50,900,300),"#FFFFFF",1,900); c.restore(); c.restore()
    def do_five(s,c,t,a,b,al_):
        w1={k:W("m1",FNAME[k],-.08) for k in FIVE}; big(c,"THE LAST 5",960,72,110,t,a+.05,b,GOLD,out=12); s.cards(c,t,a,w1); tb=W("m3","rubber",-.1); t3=W("m3","The one",-.05); th=W("m3","A line",-.05); tw_=W("m4","the Vat",-.1); tn=W("m4","And Nauru",-.05)
        for j,k in enumerate(FIVE):
            i=IX9[k]; X=60+j*360+176; z=pop(t,tb+.10*j)
            if z>0:
                L=BKM[k]/95.5*300; L=max(L,4.); p=.5+.5*math.sin(t*9); hi=k=="va" and t3<=t<th; rr(c,X-L/2*min(1,z),462,L*min(1,z),18+8*hi*p,9,ORG if not hi else GOLD); text(c,f"{BKM[k]:.0f} km" if BKM[k]>9 else f"{BKM[k]:.1f} km",X,538,46+(10*p if hi else 0),ORG if not hi else GOLD,min(1.,z),900)
            z=pop(t,th+.25+.10*((j+1)%5)); z>0 and (text(c,"HIT: "+ODDS[k],X,606,fit("HIT: "+ODDS[k],38,800,310),"#FFFFFF" if k!="va" else GOLD,min(1.,z),800))
            z=pop(t,tw_ if k!="nr" else tn)
            if z>0: v=THIN[k]; g=float(sm(t,tw_,.7)); h=max(3.,112*v/68.7*g); rr(c,X-110,806-h,220,h,8,GREEN if k=="va" else "#4D94FF",.95); q=pop(t,W("m4","One in",-.05)) if k=="nr" else 0.; text(c,(f"{v:.0f}%" if v>=10 else f"{v:.1f}%") if q<=0 else "1 IN 18",X,806-h-12,(66 if q<=0 else 68)*min(1.15,z if q<=0 else q),"#FFFFFF" if q<=0 else ORG,1,900,out=8); text(c,"WINS",X,(806-h-78),30,"#C9D4FF",1,800) if 0 else None
        z=pop(t,tw_+.1); z>0 and text(c,"CHANCE TO WIN FROM HERE",960,864,36,"#C9D4FF",min(1.,z),800)
        s.duo(c,t,150.,390.,1072.,220.,cards=False,gk_=dict(cheer=1.,jump=.14*abs(math.sin(t*9))) if AT["m2"]-.1<t<Z_("m2")+.4 or t>AT["m5"] else {}); s.says(c,t,570.,1000.,46,22,1); s.bobgun(c,t,None,0.,x=1700.,y=960.,R=74.,gx=1370.,gy=1010.,gs=200.,knob=0.)
    def dial(s,c,x,y,r,v,t):
        """the knob from THIN to FAT"""
        c.drawCircle(x,y,r*1.20,P("#060A20",.55)); c.drawCircle(x,y,r*1.14,lin(x,y-r,x,y+r,(("#8C98B4",0),("#F4F8FF",.35),("#59668C",1)))); c.drawCircle(x,y,r,P("#F4F8FF"))
        for j in range(21): w=(-130+13*j)*DEG; f=j/20; col=(GREEN,GOLD,ORG,RED)[min(3,int(f*4))]; c.drawLine(x+r*.78*math.sin(w),y-r*.78*math.cos(w),x+r*.93*math.sin(w),y-r*.93*math.cos(w),P(col,1,r*.05))
        w=(-130+260*v)*DEG; c.save(); c.translate(x,y); c.rotate(math.degrees(w)); c.drawPath(skia.Path().moveTo(-r*.09,r*.14).lineTo(0,-r*.72).lineTo(r*.09,r*.14).close(),P("#E0253C")); c.restore(); c.drawCircle(x,y,r*.13,P("#15204A")); text(c,"THIN",x-r*.44,y+r*.74,r*.19,"#15204A",1,900); text(c,"FAT",x+r*.46,y+r*.74,r*.19,RED,1,900); text(c,f"{max(0,int(round(100*v)))} km",x,y+r*.42,r*.24,"#15204A",1,900)
    def do_knob(s,c,t,a,b,al_):
        t8=AT["m8"]-.1; v=float(sm(t,t8+.10,1.5)); t9=AT["m9"]-.25
        if t<t9:
            sh=7*(1 if t8+.1<t<t8+1.6 else 0); bx,by=1230.+sh*math.sin(t*91),380.+sh*math.sin(t*77); bob(c,bx,by,180,t,look=(-.8,.35),say=lips(t,"B"),brow=.45,lid=.14,big=1.06); gun(c,330,690,-PI+.10,560,t,0.,v); s.dial(c,960,780,225,v,t); c.drawLine(700,700,770,735,P("#FFFFFF",.8,6)); s.duo(c,t,150.,1760.,1070.,330.,cards=False,gk_=dict(look=(.6,-.3)),mk_=dict(look=(-.6,-.3),shock=.7 if t>AT["m7"]-.1 else 0.)); big(c,"THIS IS BORING.",960,92,120,t,AT["m6"],W("m6","I'm",-.05),out=12); big(c,"I'M TURNING IT UP!",960,92,120,t,W("m6","I'm",-.05),AT["m7"]-.05,RED,out=12); big(c,"MY LASER. MY RULES.",960,92,120,t,AT["m8"],b,RED,out=12)
        else:
            k=4.; y0=520.; u=float(sm(t,t9,.30)); t2=W("m9","Now",-.05); t3=W("m9","The laser",-.05); t4=W("m9","Suddenly",-.05); H=100*k; fl=1+.02*math.sin(t*47); xx=1920*u
            h=H*fl; c.drawRect(skia.Rect.MakeXYWH(0,y0-h*.85,xx,h*1.7),grad(0,y0-h*.85,0,y0+h*.85,(("#FF2030",0.,0.),("#FF2030",.55,.20),("#FF2030",.55,.80),("#FF2030",0.,1.)))); c.drawRect(skia.Rect.MakeXYWH(0,y0-h/2,xx,h),grad(0,y0-h/2,0,y0+h/2,(("#FF2A3A",1.,0.),("#FF5A2C",1.,.10),("#FFA040",1.,.26),("#FFE9A8",1.,.42),("#FFFBEA",1.,.5),("#FFE9A8",1.,.58),("#FFA040",1.,.74),("#FF5A2C",1.,.90),("#FF2A3A",1.,1.))))
            c.drawRect(skia.Rect.MakeXYWH(0,y0-H/2-4,xx,8),blurp("#FF6A50",.9,0,5)); c.drawRect(skia.Rect.MakeXYWH(0,y0+H/2-4,xx,8),blurp("#FF6A50",.9,0,5))
            big(c,"100 km THICK",960,y0 if t<t2 else 1e4,200,t,t9+.15,t2+.01,"#FFFFFF",out=18)
            for j,c_ in enumerate(FIVE):      # the five in their true size
                i=IX9[c_]; X=190+j*385; z=pop(t,t2+.12*j)
                if z<=0: continue
                pa=s.places(("ol",c_),lambda i=i: outline(i,k)); c.save(); c.translate(X,y0); c.scale(z,z); c.drawPath(pa,P("#101C5A")); c.drawPath(pa,P("#101C5A",1,2.)); c.restore(); r=max(20.,BKM[c_]/PI*k*.62); BKM[c_]<40 and c.drawCircle(X,y0,r+14,P("#101C5A",.9*min(1.,z),5)); small(c,i,X-tw(UP9[i],38,900)/2-8,y0+150,24*min(1.1,z)) if 0 else None; f=40.; w=tw(UP9[i],f,900); x0=X-w/2+20; small(c,i,x0-30,y0-H/2-40,24*min(1.1,z)); text(c,UP9[i],x0,y0-H/2-26,f,"#FFFFFF",min(1.,z),900,"l",out=8)
                q=pop(t,t4+.10*j); q>0 and text(c,f"{FATW[c_]:.0f}%",X,y0+H/2+105,104*min(1.12,q),GREEN,1,900,out=12)
            big(c,"THE SAME SCALE",960,92,76,t,t2+.3,t3,"#FFFFFF",out=12); big(c,"THE LASER IS BIGGER!",960,92,110,t,t3,t4,RED,out=12); big(c,"ALMOST THE SAME CHANCE!",960,92,100,t,t4,AT["m10"]-.1,GREEN,out=12); q=pop(t,t4); q>0 and text(c,"CHANCE TO WIN",960,y0+H/2+150,36,"#C9D4FF",1,800) if 0 else None; s.duo(c,t,150.,390.,1072.,220.,cards=False,gk_=dict(cheer=1.,jump=.14*abs(math.sin(t*9))) if t>AT["m10"]-.05 else {}); s.says(c,t,570.,1010.,50,40,1); s.bobgun(c,t,None,1.,x=1730.,y=985.,R=66.,gx=1440.,gy=1020.,gs=190.,knob=1.)
    # --- the duel ------------------------------------------------------------------------------------------------
    def do_three(s,c,t,a,b,al_):
        T=[("sg",a),("sm",W("n1","San",-.16)),("mc",W("n1","Monaco",-.16))]; j=sum(t>=x[1] for x in T)-1; k,t0=T[max(0,j)]; cut=CUT[k]; i=IX9[k]; lo,la=lola(MID[i]); v=s.places(("v3",k),lambda: View([(t0,lo+2,la-1,1700),(t0+2.2,lo,la,2500)])); M,R=s.shoot(c,t,cut,s.ground(t),cam=v,cx=760.,knob=1.); x,y,_=spot(v.M(t),760.,GY,v.R(t),MID[i]); h=DG[i]; gone=t>=h; z=pop(t,t0+.02)
        if not gone: ringmark(c,x,y,26*min(1.,z),t,GOLD,1.,6)
        ball(c,i,x-250,y-190,100*min(1.08,z),t,1.,1,fear=.9 if not gone else 1.,ex=.45 if gone else 1.); c.drawLine(x-172,y-132,x-26,y-20,P("#FFFFFF",1,6)); text(c,UP9[i],x-130,y-210,96,"#FFFFFF" if not gone else "#FF9AA4",1,900,"l",out=12); q=pop(t,h); q>0 and (cross(c,x-250,y-190,70,1.,20),text(c,"GONE!",x-130,y-100,110*min(1.1,q),RED,1,900,"l",out=12)); n={"sg":1013,"sm":1020,"mc":1031}[k]; s.hud(c,t,n); s.duo(c,t)
    def half9(s,c,t,X0,k,cuts,col):
        """one half of the screen: a true map, 4 pixels per km"""
        i=IX9[k]; kk=4.; R=kk*RE; W_=955.; cx=X0+W_/2; cy=600.; M=s.places(("hm",k),lambda: turn(MID[i])); c.save(); c.clipRect(skia.Rect.MakeXYWH(X0,0,W_,1080)); c.drawRect(skia.Rect.MakeXYWH(X0,0,W_,1080),lin(0,0,0,1080,(("#0F3A86",0),("#0A2460",1)))); rg=np.random.default_rng(i)
        for _ in range(70): x,y=X0+rg.uniform(0,W_),rg.uniform(0,1080); w=rg.uniform(14,46); c.drawArc(skia.Rect.MakeXYWH(x+6*math.sin(t*.8+y),y,w,9),200,140,False,P("#7FB4FF",.20,2.5))
        if k=="va": pa=s.places("italy",lambda: outline9(IX9["it"],M,R)); c.save(); c.translate(cx,cy); c.drawPath(pa,P("#33222C")); c.drawPath(pa,P("#8E5A48",.9,4)); c.restore(); text(c,"ITALY",X0+W_-170,cy-250,54,"#8E6A5E",1,900)
        for cu in cuts:
            if t>=CUT[cu].a: trail(c,t,CUT[cu],M,cx,cy,R)
        return i,cx,cy,M,R
    def do_split(s,c,t,a,b,al_):
        t4,t5,t6,t7=MISS["va"],MISS["nr"],AT["n6"],DUEL["va"]; sh=10*math.exp(-(t-t7)*5) if t>t7 else 0.; c.save(); c.translate(sh*math.sin(t*90),sh*math.cos(t*73)); DX=[]
        for X0,k,cuts,col,tm,km,nm in((0.,"nr",("nr1",),ORG,t5,"20 km","NAURU"),(965.,"va",("va1","va2"),BLUE,t4,"15 km","VATICAN CITY")):
            i,cx,cy,M,R=s.half9(c,t,X0,k,cuts,col); gone=k=="va" and t>=t7; pa=s.places(("o4",k),lambda i=i: outline(i,4.)); c.save(); c.translate(cx,cy); c.drawPath(pa,P("#3A2A2A" if gone else "#8BD17C" if k=="nr" else "#FFE07A")); c.drawPath(pa,P("#FFFFFF",1,2.5)); c.restore(); not gone and ringmark(c,cx,cy,30,t,GOLD,1.,6)
            fear=0. if t<t4-.7 else .55+.4*(abs(t-tm)<1.0)+.4*(t>t6); z=pop(t,a+.05); ball(c,i,X0+150,175,92*min(1.05,z),t,1.,1,fear=min(1.,fear) if not gone else 1.,ex=.5 if gone else 1.); text(c,nm,X0+265,160,80 if k=="nr" else 74,"#FFFFFF",1,900,"l",out=12); text(c,"GUT" if k=="nr" else "MATH",X0+265,232,56,col,1,900,"l",out=10)
            if tm+.10<=t<t6-.05 and not gone:      # how close it was: from the country to the edge of the laser
                n=CUT[cuts[0]].n; m=MID[i]; p=unit(m-n*(m@n)); x1,y1,_=spot(M,cx,cy,R,p); g=math.atan2(y1-cy,x1-cx); d=math.hypot(x1-cx,y1-cy)-200.; r0=12 if k=="nr" else 3; arrow(c,cx+r0*math.cos(g),cy+r0*math.sin(g),cx+d*math.cos(g),cy+d*math.sin(g),"#FFFFFF",7); arrow(c,cx+d*math.cos(g),cy+d*math.sin(g),cx+r0*math.cos(g),cy+r0*math.sin(g),"#FFFFFF",7); q=pop(t,tm+.10); sx=-1 if math.cos(g)>0 else 1; text(c,km,cx+sx*(190 if k=="nr" else 200),cy+(20 if 0 else -40),130*min(1.12,q),GOLD,1,900,out=14); text(c,"MISSED!",cx+sx*200,cy+50,64,"#FFFFFF",min(1.,q),900,out=10)
            if gone: q=pop(t,t7); cross(c,X0+150,175,68,1.,20); text(c,"GONE!",cx-60,cy+300,130*min(1.1,q),RED,1,900,out=16)
            if k=="va" and t>t7: f=max(0.,1-(t-t7)*2.5); f>0 and c.drawRect(skia.Rect.MakeXYWH(X0,0,955,1080),P("#FFF0D0",.8*f))
            c.restore(); DX.append((cx,cy,M,R))
        c.drawRect(skia.Rect.MakeXYWH(955,0,10,1080),P("#FFFFFF")); bx,by=960.,955.; act=next(((cu,h) for cu,h in(("va1",1),("nr1",0),("va2",1)) if CUT[cu].a<=t<CUT[cu].b),None); aim=None
        if act: cx,cy,M,R=DX[act[1]]; x,y,_=spot(M,cx,cy,R,CUT[act[0]].at(t)); lo,hi=(0,950) if act[1]==0 else (970,1920); aim=(min(max(x,lo),hi),min(max(y,-50),1100))
        wa=aim or ((1400,650) if t>t6 and (t*1.6)%2<1 else (520,650)); on=1. if act else 0.; bob(c,bx,by-30,78,t,look=((wa[0]-bx)/700,-.5),say=lips(t,"B"),brow=.5,lid=.12); dx,dy=wa[0]-bx,wa[1]-by; g=math.atan2(dy,dx); gx,gy=bx+190*math.cos(g),by-10+190*math.sin(g); gun(c,gx,gy,g,150,t,on,1.); aim and beam(c,gx,gy,*aim,t,26.)
        s.duo(c,t,130.,1790.,1072.,300.,cards=False,gk_=dict(shock=.9*(abs(t-t5)<.9),look=(.5,-.5)),mk_=dict(shock=.9*(abs(t-t4)<.9 or t>t7),look=(-.5,-.5),mood=-1. if t>t7 else .6)); s.says(c,t,330.,760.,50,18,1,keys=("n5",)); z=fade(t,AT["n2"]+.3,CUT["va1"].a+.1,.15,.2); z>0 and (c.drawCircle(960,540,150,P("#0A1030",.85*z)),text(c,"VS",960,600,170,GOLD,z,900)); big(c,"1 LAST SHOT",960,420,170,t,t6,CUT["va2"].a+.05,RED,out=18); c.restore()
    def do_win(s,c,t,a,b,al_):
        i=IX9["nr"]; v=s.places("vwin",lambda: View([(a-.3,168,-2,1500),(a+1.6,172,-4,560),(b,186,-6,560)])); M,R=v.M(t),v.R(t); s.world(c,t,M,960,560,R,s.ground(t)); rs=pop(t,a,.35,.3); y=430+8*math.sin(t*2)
        for j in range(18): w=j*2*PI/18+t*.25; c.drawPath(skia.Path().moveTo(960+190*math.cos(w),y+190*math.sin(w)).lineTo(960+900*math.cos(w-.07),y+900*math.sin(w-.07)).lineTo(960+900*math.cos(w+.07),y+900*math.sin(w+.07)).close(),P(GOLD,.10*min(1.,rs)))
        ball(c,i,960,y,205*min(1.08,rs),t,1.,1,mood=1.,look=(.3*math.sin(t*2),.1)); crown(c,960,y-180*min(1.,rs),270*pop(t,a+.3),rot=-5); big(c,"NAURU WINS!",960,840,190,t,AT["n9"]-.05,b,GOLD,rot=-2,out=18); big(c,"SMALLEST ISLAND COUNTRY IN THE WORLD",960,975,62,t,W("n9","The small",-.05),b,out=12); s.duo(c,t,150.,1775.,1068.,300.,cards=False,mk_=dict(mood=-.7,look=(-.5,-.3))); s.says(c,t,330.,715.,54,16,1); confetti(c,t,a+.1,1.,7,160)
    def do_lesson(s,c,t,a,b,al_):
        t1=W("n10","But with",-.05); t2=W("n10","I win",-.05); t3=AT["n11"]-.05; t4=W("n12","Even",-.1); nr,va=IX9["nr"],IX9["va"]
        if t<t4:
            for X0,tt,nm,x1,x2,col in((130.,t1,"THIN LASER",5.5,68.7,CYAN),(1010.,t3,"FAT LASER",21.2,21.5,RED)):
                z=pop(t,tt)
                if z<=0: continue
                panel(c,X0,90,780,640,min(1.,z)); text(c,nm,X0+390,185,84,col,1,900)
                for x,i,v in((X0+215,nr,x1),(X0+565,va,x2)): g=float(sm(t,tt+.1,.6)); h=270*v/68.7*g; rr(c,x-90,590-h,180,h,12,ORG if i==nr else BLUE); ball(c,i,x,650,48,t,1.,1); text(c,f"{v:.1f}%" if v<10 else f"{v:.0f}%",x,570-h,80,"#FFFFFF",g,900,out=8)
            z=pop(t,t2); z>0 and t<t3 and text(c,"12×",520,470,110*min(1.1,z),GOLD,1,900,out=12)
        big(c,"GOOD ODDS ONLY HELP",960,290,140,t,t4,b,"#FFFFFF",out=14); big(c,"WHILE NOBODY",960,460,150,t,W("n12","as long",-.05),b,GOLD,out=14); big(c,"CHANGES THE GAME!",960,620,150,t,W("n12","nobody",-.0),b,GOLD,out=14); s.duo(c,t,215.,1710.,1065.,310.,cards=False,gk_=dict(cheer=1.) if AT["n11"]-.1<t<Z_("n11")+.3 else {}); s.says(c,t,640.,1010.,52,40,1); t>=t4 and s.bobgun(c,t,None,0.,x=1040.,y=880.,R=92.,gx=640.,gy=940.,gs=250.,knob=1.)
    # --- your turn -------------------------------------------------------------------------------------------------
    def do_table(s,c,t,a,b,al_):
        big(c,"CHANCE TO GET HIT BY 1 RANDOM LINE",960,54,70,t,a+.02,col=GOLD); rw=28; cw=1890/7
        for n,i in enumerate(ALPH9):
            k,r=divmod(n,rw); z=pop(t,a+.05+.05*k+.008*r,.2,.2)
            if z<=0: continue
            x=18+k*cw; y=112+r*34.2; p=P0[i]*100; tx=f"{p:.0f}%" if p>=9.95 else f"{p:.1f}%" if p>=.95 else f"{p:.2f}%" if p>=.095 else f"{p:.3f}%"; r%2==0 and rr(c,x-4,y-4,cw-8,32,7,"#FFFFFF",.05); chip(c,i,x+13,y+12,12); w=tw(tx,23,900); text(c,tx,x+cw-18,y+21,23,GREEN if p<1 else "#FFFFFF" if p<10 else ORG if p<25 else RED,1,900,"r"); text(c,UP9[i],x+32,y+20,fit(UP9[i],22,800,cw-60-w),"#FFFFFF",1,800,"l")
    def do_cta(s,c,t,a,b,al_):
        k="p2"; tc=W(k,"write",-.1); tw2=W(k,"I'll tell",-.05); ts=AT["p3"]-.05; to=W(k,"on the other",-.05); big(c,"WRITE YOUR COUNTRY!",725,92,112,t,tc,b,GOLD,out=12)
        cx,cy,R=480.,620.,340.; lon=-100-16*(t-a); M=turn(ll(lon,12)); es=ll(-4.,40.2); s.G.paint(c,cx,cy,R,M,Ground().only([],.34,0.),side=-1,rim=0.,glow=.8,lum=1.1); c.drawCircle(cx,cy,R,P("#1B3FA8",.34)); s.G.paint(c,cx,cy,R,M,Ground().only([],.62,0.),rim=.5,glow=0.); c.drawCircle(cx,cy,R,P("#BFE2FF",.9,3))
        for lo,la in((-98.,39.),): x0,y0,z0=spot(M,cx,cy,R,ll(lo,la)); x1,y1,z1=spot(M,cx,cy,R,-ll(lo,la)); q=float(sm(t,tw2,.6)); c.drawLine(x0,y0,x0+(x1-x0)*q,y0+(y1-y0)*q,P("#0A1030",.6,15)); c.drawLine(x0,y0,x0+(x1-x0)*q,y0+(y1-y0)*q,P(GOLD,1,8)); c.drawCircle(x0,y0,13,P("#FFFFFF")); q>.9 and c.drawCircle(x1,y1,13,P(GOLD))
        u=pop(t,tc+.1); u>0 and (panel(c,860,220,490,700,min(1.,u),30),text(c,"COMMENTS",1105,285,46,CYAN,1,900))
        for j,(q,a1,a2) in enumerate((("us","USA?","INDIAN OCEAN!"),("es","SPAIN?","NEW ZEALAND!"),("ar","ARGENTINA?","CHINA!"),(None,"YOUR COUNTRY?","???"))):
            t0=tc+.3+.25*j; z=pop(t,t0); y=350+145*j
            if z<=0: continue
            rr(c,880,y-26,370,58,26,"#2A3A86",.95); q and small(c,IX9[q],914,y+3,24); text(c,a1,949 if q else 904,y+17,fit(a1,38,900,290),"#FFFFFF",1,900,"l"); z2=pop(t,tw2+.2*j); z2>0 and (rr(c,950,y+40,380,58,26,"#1E8F5A" if q else GOLD,min(1.,z2)),text(c,a2,1140,y+83,fit(a2,38,900,350),"#FFFFFF" if q else INK,min(1.,z2),900))
        z=pop(t,ts)
        if z>0: k_=1+.03*math.sin(t*8); c.save(); c.translate(725,985); c.scale(min(z,1.15)*k_,min(z,1.15)*k_); rr(c,-300,-62,600,124,62,"#E6212F"); text(c,"SUBSCRIBE",0,30,86,"#FFFFFF",1,900); c.restore()
        s.column(c,t); s.says(c,t,1508.,742.,40,17,-1)
    def do_gag(s,c,t,a,b,al_):
        """the beam goes around Bob and hits him from behind: a true light path around a black hole"""
        bx,by,R=1130.,500.,128.; t1=Z_("q1")+.35; t2=AT["q2"]-.03; path=s.places("ray",lambda: ray(2.0745)); hit=t>=t2; sh=14*math.exp(-(t-t2)*4) if hit else 0.; X=bx+path[:,0]*R; Y=by-path[:,1]*R; gx,gy=X[0],Y[0]; e=float(sm(t,a,.4)); u=min(1.,max(0.,(t-t1)/(t2-t1))); n=max(2,int(len(path)*u**1.15)); ox,oy=sh*math.sin(t*83),sh*math.cos(t*67)
        c.save(); c.translate(960,470); z=1+.07*float(sm(t,t1-.2,.8)); c.scale(z,z); c.translate(-960,-470)
        bob(c,bx+ox,by+oy,R,t,look=(-.7,-.2) if t<t1 else (.9,0) if not hit else (0,.1),say=lips(t,"B") if not hit else max(.9*math.exp(-(t-t2)*1.5),lips(t,"B")),brow=.4 if not hit else -.8*math.exp(-(t-t2)*.3),smile=1. if not hit else -.8,lid=.12 if not hit else 0.,big=1.08 if not hit else 1.3); on=1. if t1<=t<t2+.12 else 0.
        if on:
            q=skia.Path().moveTo(float(X[0]),float(Y[0])); [q.lineTo(float(x),float(y)) for x,y in zip(X[1:n],Y[1:n])]; f=1+.12*math.sin(t*61)
            for col,k,al2,bl in((HOT,4.2,.35,2.),(HOT,2.1,.75,.8),("#FF8A7A",1.15,.95,0.),("#FFFFFF",.55,1.,0.)): p=P(col,al2,12*k*f); bl and p.setMaskFilter(blur(12*bl)); c.drawPath(q,p)
        if hit:
            x,y=X[-1],Y[-1]; w=math.exp(-(t-t2)*6); c.drawCircle(x,y,150*w+30,skia.Paint(AntiAlias=True,Shader=rad(x,y,150*w+30,(("#FFFFF0",w,0),("#FFB040",.8*w,.3),("#FF2030",0,1))),BlendMode=skia.BlendMode.kPlus)); rg=np.random.default_rng(3)
            for j in range(26): g=rg.uniform(0,2*PI); v=rg.uniform(180,760); q=(t-t2); k=max(0.,1-q/rg.uniform(.4,.9)); k>0 and c.drawCircle(x+v*q*math.cos(g),y+v*q*math.sin(g)+500*q*q,5*k+1,P(("#FFF2A0","#FF8A3C")[j%2],k))
            for j in range(9): q=(t-t2-.12*j)%1.6; (t-t2>.12*j) and c.drawCircle(x+14*math.sin(j*2+t*2),y-110*q,12+26*q,P("#9AA3C4",.35*(1-q/1.6)))
        gun(c,gx-4,gy,0.,330,t,on,1.); ts=W("q4","sale",-.3) if "sale" in al("q4")[0] else AT["q4"]
        z_=pop(t,ts-.3,.25,.3)
        if z_>0: c.save(); c.translate(gx-150,gy+176); c.rotate(5*math.sin(t*2.6)); c.scale(z_,z_); c.drawLine(0,-70,0,10,P("#FFFFFF",.9,5)); c.drawPath(skia.Path().moveTo(-215,60).lineTo(0,6).lineTo(215,60).lineTo(215,235).lineTo(-215,235).close(),P(GOLD)); c.drawCircle(0,40,11,P("#0A1030")); text(c,"SALE -50%",0,125,70,"#B3122B",1,900); text(c,"NOT FOR USE NEAR",0,175,38,INK,1,800); text(c,"BLACK HOLES",0,217,42,INK,1,900); c.restore()
        c.restore(); s.duo(c,t,215.,1690.,1065.,330.,cards=False,gk_=dict(look=(.5,-.5)),mk_=dict(look=(-.5,-.5),point=.8*(AT["q3"]<t<Z_("q3")))); s.says(c,t,430.,760. if 0 else 1010.,52,40,1); big(c,"LIGHT BENDS AROUND BLACK HOLES",960,76,84,t,AT["q3"]-.05,AT["q4"]-.1,CYAN,out=12)
def outline9(i,M,R):
    q=skia.Path()
    for p in np.flatnonzero(WHO==i):
        v=PTS[OFF[p]:OFF[p+1]]@M.T
        if v[:,2].min()>.9 and np.abs(v[:,:2]).min(0).max()*R<2500: q.addPoly([skia.Point(float(x*R),float(-y*R)) for x,y in v[:,:2]],True)
    return q
class Scenes(SceneC): pass
