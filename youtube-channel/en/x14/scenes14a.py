"""x14, part 2: the beginning, the menu, the first three courses (animals, plants, weapons)"""
from show14 import *
HOOK=who("us","in","br","de","jp","ng","gb","mx","fr","id","ca","tr","za","kr","it","eg","au","pk","es","ph","ar","se")
MENU=ORDER+OUT; NO_={"cheese":"no cheese","veggies":"no broccoli","licorice":"no licorice","cross":"no hot"}
def stamp(c,x,y,w,t,t0,rot=-14,tx="SOLD OUT"):
    if t<t0: return
    k=1+1.1*max(0.,1-(t-t0)/.12); a=min(1.,(t-t0)/.07); c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); h=w*.29; rr(c,-w/2,-h/2,w,h,h*.22,"#FFF6E2",.90*a); rr(c,-w/2,-h/2,w,h,h*.22,"#D8281C",a,w*.030); f=fit(tx,h*.80,900,w*.88); text(c,tx,0,f*.36,f,"#D8281C",a,900); c.restore()
class SceneA(Show14):
    # ------------------------------------------------------------------ the beginning
    def do_guest(s,c,t,a,b,_):
        s.sky(c,t); th=W("o3","He orders",-.15); t1=W("o3","And if",-.05); t2=W("o3","even if",-.05); t3=W("o3","your flag gets",-.05); u=ease((t-th)/.5); X,Y,R=960+530*u,470+40*u,205-52*u; B=lips(t,"B"); mx_,my_=X,Y+R*.25
        ev=[(-.55+.115*j,i) for j,i in enumerate(HOOK)]; end=ev[-1][0]+.95; g=1. if t<end else 0.; rg=np.random.default_rng(5); P_=[(rg.uniform(-.1,1.1),rg.uniform(0,1)) for _ in HOOK]
        bite1,bite2=W("o3","flag, even",.35),t3+.40; 
        for z in(bite1,bite2): g=max(g,1.05*min(1.,max(0.,(t-z+.35)/.15))*min(1.,max(0.,(z+.55-t)/.12)))
        bob(c,X,Y,R,t,say=max(B,.40*abs(math.sin((t-end)*13))*(end<t<end+.5)),gulp=g,look=(-.9,-.1) if t>th else (.8*math.sin(t*2.6),.2),tools=0. if g>.05 else 1.,brow=.6 if t<end else .1,smile=1.,blink=0. if t<.4 else None); bib(c,X,Y-.06*R,R,t)
        for j,(t0,i) in enumerate(ev):      # flags from all sides
            v=(t-t0)/.95
            if not 0<=v<1: continue
            sd=j%4; q=P_[j][0]; x,y=((-90,120+800*q) if sd==0 else (2010,120+800*q) if sd==1 else (200+1500*q,-80) if sd==2 else (150+1600*q,1160)); w_=v**1.5; dx,dy=mx_-x,my_-y; L_=math.hypot(dx,dy); e_=math.sin(PI*v)*.22*L_*(1 if j%2 else -1); small14(c,i,x+dx*w_-dy/L_*e_,y+dy*w_+dx/L_*e_,250*(1-w_)**.62+6,min(1.,(1-v)/.06),(1 if j%2 else -1)*(30-420*v*v))
        t<th+.1 and (big(c,"THIS BLACK HOLE",960,92,104,t,-.3,AT["o2"]-.06,"#FFFFFF",900,.14,out=18),big(c,"EATS FLAGS!",960,972,150,t,-.3,AT["o2"]-.06,GOLD,900,.16,-2,out=24))
        q=talking(t,"B",.02,.3); q and bub14(c,"I'm starving.",X+250,X+110,Y-R*1.13,56,1.,pop(t,AT["o2"]-.02,.16,.3),x0=40.,x1=1880.)
        if t>=th:
            order(c,t,"moon",th+.1,W("o3","dish",.05),1e9,(0,0),size=.62,at=(318,470)) if t<t2 else order(c,t,"meat",t2,t2+.30,1e9,(0,0),size=.62,at=(318,470))
            for q_,ta,tb,(cx,cy,r) in(("tr",t1,bite1,(240,240,128)),("fj",t2+.10,bite2,(480,147,104))):
                if not ta<=t<tb+.30: continue
                k=pop(t,ta,.22,.3); v=max(0.,(t-tb+.30)/.60); w=540*k*(1-v)**.7; x=884+(mx_-884)*v*v; y=470+(my_-470)*v*v-170*math.sin(PI*v); cloth(c,q_,x,y,w,t,.02,1.,-50*v)
                if v<=0: F=(x,y,w); s.mark(c,F,cx,cy,r if q_=="tr" else 30,t,ta+.28,tb,w=9.)
                q_=="fj" and v<=0 and s.look14(c,t,F,"fj",ta+.35,tb-.32,905,690,170,(480,147,92),rot=-40.)
            s.staff(c,t,gx=150.,mx=1758.,y=1068.,m=dict(point=.9*(t%2<1.3)))
        else: s.staff(c,t,gx=190.,mx=1740.,y=1068.,h=230.,g=dict(shock=.6*(t<end),look=(.8,.4),mood=.2 if t<end else 1.),m=dict(look=(-.8,.4)))
    def do_wall(s,c,t,a,b,_):
        """all flags with their names, then the table"""
        s.sky(c,t); u=ease((t-SHRINK)/.95); u>0 and s.put(c,s.flat("table",1920,1080,lambda g:(rr(g,26,106,1328,972,38,"#02040F",.5),checks(g,20,96,1346,1068),rr(g,20,96,1326,972,34,"#5C74E8",.45,3.))),a=u)
        rg=np.random.default_rng(3); D=s.places("drop",lambda:{i:a+.02+.55*(k/195)+rg.uniform(0,.10) for k,i in enumerate(ALPH9)})
        if t<a+.95:
            for i in ALPH9:
                p=MAIN.place(i,t); z=pop(t,D[i],.20,.45)
                if z>0: x,y,w,nm=p; small14(c,i,x,y,w*z); f=fit(UP9[i],min(w*.16,w*nm*.80),800,w*1.10); text(c,UP9[i],x,y+w*.375+f*1.12,f,"#FFFFFF",min(1.,z),800)
        else: MAIN.draw(c,t,LEFT[0])
        t1=W("o5","Only one",-.05); big(c,"FIND YOUR FLAG!",960,36,54,t,a+.05,t1,GOLD,900,.2,out=9); big(c,"ONLY 1 SURVIVES!",960,36,58,t,t1,SHRINK+.10,"#FFFFFF",900,.2,out=9)
        if u>0:
            d=620*(1-u); c.save(); c.translate(d,0); ch=W("o5","somebody",-.05); q=max(0.,t-ch); sh=.5 if q>0 else 0.; s.right(c,t,cnt=True,g=dict(look=(.9 if q%1.1<.55 else -.2,.9) if q>0 else (-.5,.3),mood=.25 if q>0 else 1.,brow=-.5 if q>0 else 0.),m=dict(point=.8,look=(-.9,.1) if q>0 else (-.3,.3)),bob=dict(look=(-.5,-.8))); c.restore(); rail(c,20,1346*u+20*(1-u),24)
            if q>0:      # a search light goes over the three
                z=min(1.,q/.25); K=[(ch,1434,960),(ch+.75,1634,440),(ch+1.45,1770,960),(ch+2.1,1434,960)]; j=max(0,sum(t>=k_[0] for k_ in K)-1); p0=K[max(0,j-1)]; p1=K[j]; e_=ease((t-p1[0])/.35); X,Y=p0[1]+(p1[1]-p0[1])*e_,p0[2]+(p1[2]-p0[2])*e_; h=skia.Path().addRect(skia.Rect.MakeWH(1920,1080)).addCircle(X,Y,205); h.setFillType(skia.PathFillType.kEvenOdd); pa=P("#02040F",.74*z); pa.setMaskFilter(blur(9)); c.drawPath(h,pa); big(c,"SOMEBODY HERE",690,470,112,t,ch,b+1,"#FFFFFF",900,.16,out=20); big(c,"IS CHEATING",690,610,136,t,W("o5","cheating",-.1),b+1,RED,900,.16,-2,out=24)
    # ------------------------------------------------------------------ the menu
    def card14(s,c,t,x=683.,y=582.,k=1.,rot=0.,sold=None,hl=(),fade_=0.,title="TODAY'S MENU"):
        """Bob's menu: fourteen dishes; sold: dish -> second at which the stamp comes down"""
        W0,H0=1236.,930.; c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); rr(c,-W0/2+12,-H0/2+18,W0,H0,36,"#02040F",.55); rr(c,-W0/2,-H0/2,W0,H0,36,"#FFF6E2"); rr(c,-W0/2+16,-H0/2+16,W0-32,H0-32,26,"#D8281C",.85,4.); rr(c,-W0/2+25,-H0/2+25,W0-50,H0-50,20,"#D8281C",.45,2.); text(c,"BLACK HOLE DINER",0,-H0/2+70,32,"#D8281C",1,900); text(c,title,0,-H0/2+140,74,"#1A1030",1,900); P5=[-476,-238,0,238,476]
        for j,d in enumerate(MENU):
            r,q=divmod(j,5); X=P5[q] if r<2 else (q-1.5)*282; Y=-196+r*242; f=1.-(fade_ if d not in hl else 0.); dead=sold and t>=sold.get(d,1e9); hi=d in hl; z=1+.06*math.sin(t*6)*hi; icon(c,d,X,Y,158*z,f*(.42 if dead else 1.)); text(c,NAMES[d],X,Y+112,fit(NAMES[d],27,900,232 if r<2 else 272),"#1A1030",f*(.5 if dead else 1.),900); dead and stamp(c,X,Y+6,206,t,sold[d],-13+5*(q%2))
        c.restore()
    def do_menu(s,c,t,a,b,_):
        s.base(c,t,veil=.75*ease((t-a)/.4),still=True,g=dict(arms=.5*(t<W("m1","Sorry")),mood=1. if t<W("m1","Sorry") else -.1,brow=0. if t<W("m1","Sorry") else -.6,look=(-.5,.3) if t<W("m1","Sorry") else ((.9,.6) if t%1.6<.8 else (-.7,.2)))); u=ease((t-a-.05)/.45); so={d:W("m1",w,.18) for d,w in NO_.items()}; s.card14(c,t,683,582+1150*(1-u),1.,-1.2*(1-u)*6+.5*math.sin(t*1.3),so)
        if t>W("m1","Sorry"): s.sweat(c,1434+92,880,t)
    def sweat(s,c,x,y,t,k=1.):
        for j in range(2): u=(t*1.1+j*.5)%1; X=x+14*j; Y=y+70*u*u; c.save(); c.translate(X,Y); c.scale(k,k); p=skia.Path().moveTo(0,-17).cubicTo(3,-7,10,-1,10,6).cubicTo(10,14,-10,14,-10,6).cubicTo(-10,-1,-3,-7,0,-17).close(); c.drawPath(p,P("#8FDCFF",.95*(1-u)**.5)); c.drawCircle(-3,5,2.6,P("#FFFFFF",.9*(1-u)**.5)); c.restore()
    # ------------------------------------------------------------------ 1: animals
    def do_r_meat(s,c,t,a,b,_): s.base(c,t,veil=.45*fade(t,CARD["meat"][0],CARD["meat"][2]+.2,.2,.3)); s.orders(c,t)
    def do_g_meat(s,c,t,a,b,_):
        t2=W("a5","Sri Lanka",-.12); e1=b-.15; s.base(c,t,veil=ease((t-a)/.25),g=dict(shock=.3*(talking(t,"G") is not None)),bob=dict(brow=-.5 if talking(t,"B",.02,.4) else .15,look=(-1.,-.2)),quiet=("a6",)); F=s.hero(c,t,"mx",W("a3","Mexico",-.10),t2-.06,960.,sub="AN EAGLE WITH A SNAKE",ts=W("a3","an eagle",-.05),subx=440,subw=760); s.look14(c,t,F,"mx",W("a3","an eagle",-.05),t2-.06,1085,770,226)
        if F and t>AT["a4"]: x=1085-62+6*math.sin(t*40)*math.exp(-3*(t-AT["a4"])); ringmark(c,x,770-6,92,t,RED,1.,9.)
        s.trio(c,t,[("lk",t2,"LION + SWORD",W("a5","a lion",-.05)),("bt",W("a5","Bhutan",-.10),"DRAGON",W("a5","a dragon",-.05)),("ad",W("a5","Andorra",-.10),"2 COWS",W("a5","two cows",-.05))],e1)
        k=pop(t,AT["a6"]-.03,.15,.4); AT["a6"]-.03<=t<b-.15 and bub14(c,"Moo!",1230,1180,690,70,1.,k,x0=900.,x1=1340.)
    def do_hide(s,c,t,a,b,_):
        q0,q1=ask("meat"); t2=W("a7","But two",-.05); u=ease((t-t2)/.35); F_=[i for i in GONE[0] if i not in HID]; s.hall14(c,t); MAIN.draw(c,t,LEFT[0],s.hit,.66*(1-u),only=set(LEFT[0])-set(F_)); MAIN.draw(c,t,LEFT[0],(lambda i,T: s.hit(i,T)*(1-u)) if u<1 else None,.80*u,only=set(F_),al=1-.62*u); s.slips(c,t); s.right(c,t,g=dict(look=(-.9,.5)),m=dict(point=.9)); s.banner(c,"2 MORE HIDDEN ANIMALS: WHERE?",t,W("a7","But two",-.05),b,x1=1236.); ring(c,t,q0,q1,1292,54,33)
        t<W("a7","But two",-.1) and big(c,"22 ANIMAL FLAGS",685,560,118,t,W("a7","twenty-two",-.05),W("a7","But two",-.1),"#FFFFFF",900,.18,-2,out=22)
    def dive(s,c,t,i,q,K,mark=None):
        """from the table into flag i, deeper and deeper. K = [(second, cx, cy, pixels per unit of the drawing)]; the first key is filled in: the whole table"""
        x,y,w,_=MAIN.place(i,t); k0=w/640; K=[(K[0][0],320,240,k0)]+K[1:]; j=max(0,sum(t>=q_[0] for q_ in K)-1); A=K[j]; B=K[min(j+1,len(K)-1)]; u=0. if B is A else ease((t-A[0])/(B[0]-A[0])); z=math.exp(math.log(A[3])+(math.log(B[3])-math.log(A[3]))*u); f=u if abs(math.log(B[3]/A[3]))<.05 else (1/A[3]-1/z)/(1/A[3]-1/B[3]) if B is not A else 0.; cx,cy=A[1]+(B[1]-A[1])*f,A[2]+(B[2]-A[2])*f
        v=min(1.,max(0.,math.log(z/k0)/math.log(5.))); sx,sy=x+(683-x)*v,y+(582-y)*v      # where on the screen the looked-at place lies
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(20,96,1346,1068),34,34),skia.ClipOp.kIntersect,True)
        c.translate(sx,sy); c.scale(z/k0,z/k0); c.translate(-(x+(cx-320)*k0),-(y+(cy-240)*k0))
        if z/k0<14: MAIN.draw(c,t,LEFT[0],s.hit,s.dimw(t),skip=(i,))
        else: c.drawRect(skia.Rect.MakeLTRB(0,0,1400,1100),P("#1A2768"))
        c.translate(x,y); c.scale(k0,k0); c.translate(-320,-240); rr(c,-9,-9,658,498,26,GOLD,1.); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeWH(640,480),20 if z/k0<8 else 1,20 if z/k0<8 else 1),skia.ClipOp.kIntersect,True); fdraw(c,q); c.restore(); mark and mark(c,z); c.restore()
    def do_malta(s,c,t,a,b,_):
        t1,t2,t3,t4=W("a8","Malta",-.25),W("a8","Zoom",.05),W("a8","A horse",-.10),W("a8","And under",.05); s.hall14(c,t); K=[(t1,0,0,0),(t2,320,240,1.95),(t2+.12,320,240,1.95),(W("a8","little cross",.15),88,90,6.1),(t3-.45,88,90,6.1),(t3+.10,88,88,15.5),(t4+.10,88,88,15.5),(t4+.55,92,95,21.)]
        def mk(g,z):
            for cx,cy,r,ta,tb in((91,82,13.5,t3+.25,t4+.20),(95,100.5,9.5,W("a8","a dragon",-.05),1e9)):
                if ta<=t<tb: ringmark(g,cx,cy,r,t,RED,1.,8/z)
        s.dive(c,t,HID[0],"mt",K,mk); s.slips(c,t); s.banner(c,"2 MORE HIDDEN ANIMALS: WHERE?",t,0.,a+.3); s.right(c,t,g=dict(shock=.7*(t>t3),look=(-.9,.5)),m=dict(point=1.)); t>t1+.3 and s.lab(c,"MALTA",190,1012,62,"#FFFFFF",pop(t,t1+.3,.2,.3)); big(c,"A HORSE!",980,190,100,t,t3+.15,t4+.15,GOLD,900,.18,-3,out=20); big(c,"A DRAGON!",980,190,100,t,W("a8","a dragon",-.05),b,GOLD,900,.18,-3,out=20)
    def do_para(s,c,t,a,b,_):
        t1,t2,t3,t4=W("a9","Paraguay",-.30),W("a9","Turn",.0),W("a9","there's a lion",-.05),W("a9","on the back",-.05); s.hall14(c,t); K=[(t1,0,0,0),(t2-.15,320,240,1.95),(t3+.15,320,240,1.95),(t3+.85,320,240,7.0),(t4+.30,320,240,7.0),(t4+.85,322,246,11.)]; f=math.cos(PI*ease((t-t2-.10)/.75)); s.hit(HID[1],t)
        # the flag turns around like a card: drawn apart, over the camera
        q="py" if f>0 else "pyB"
        if t<t2+.05 or abs(f)>.999: s.dive(c,t,HID[1],q,K,lambda g,z: t>=t3+.55 and ringmark(g,323,247,27,t,RED,1.,8/z))
        else:
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(20,96,1346,1068),34,34),skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeLTRB(0,0,1400,1100),P("#101A4E")); c.translate(683,582); c.scale(1.95*max(.02,abs(f)),1.95*(1+.10*(1-abs(f)))); c.translate(-320,-240); rr(c,-9,-9,658,498,26,GOLD,1.); fdraw(c,q); c.restore()
        s.slips(c,t); G=talking(t,"G",.02,.3); s.right(c,t,g=dict(shock=.9*(t>t3+.3 and not G),mood=-.8 if G else .6,brow=.9 if G else 0.,arms=.9*bool(G)),m=dict(point=1.)); t>t1+.3 and s.lab(c,"PARAGUAY",250,1012,62,"#FFFFFF",pop(t,t1+.3,.2,.3)); big(c,"THE BACK!",1030,172,92,t,t2+.55,t3+.3,"#FFFFFF",900,.18,out=18); big(c,"A LION!",1030,172,100,t,t3+.35,b,GOLD,900,.18,-3,out=20)
    def do_e_meat(s,c,t,a,b,_): s.base(c,t)
    # ------------------------------------------------------------------ 2: plants
    def do_r_salad(s,c,t,a,b,_): s.base(c,t,veil=.45*fade(t,CARD["salad"][0],CARD["salad"][2]+.2,.2,.3)); s.orders(c,t)
    def do_g_salad(s,c,t,a,b,_):
        t2=W("b4","Lebanon",-.12); t3=W("b6","Look at",-.12); e1=b-.15; G=talking(t,"G",.02,.35); s.base(c,t,veil=ease((t-a)/.25),g=dict(mood=-1. if t<t2 else 1.,brow=-.9 if t<t2 else 0.,shock=.4*bool(G),arms=.8*bool(G)),bob=dict(look=(-1.,-.2))); F=s.hero(c,t,"ca",W("b3","Canada",-.10),t2-.06); s.mark(c,F,320,235,150,t,W("b3","the maple",-.05),t2,RED,10.)
        s.trio(c,t,[("lb",t2,"A TREE",W("b4","a whole",-.05)),("cy",W("b4","Cyprus",-.10),"OLIVE BRANCHES",W("b4","two olive",-.05)),("gd",W("b4","And on",-.05),"A NUTMEG",W("b4","nutmeg",-.05))],t3-.06); ta,tb,tc=W("b6","that's only",-.05),W("b6","But inside",-.10),W("b6","two leaves",-.05)
        F=s.hero(c,t,"vu",t3,e1,960.,sub="A PIG'S TOOTH" if t<tb else "2 LEAVES",ts=ta if t<tb else tc,subx=330,subw=540); t<tb and s.look14(c,t,F,"vu",ta,tb,960,690,262,(93,240,84)); s.look14(c,t,F,"vu",tb,e1,960,690,262,(88,226,40))
    def do_e_salad(s,c,t,a,b,_): s.base(c,t)
    # ------------------------------------------------------------------ 3: weapons
    def do_r_knife(s,c,t,a,b,_): s.base(c,t,veil=.45*fade(t,CARD["knife"][0],CARD["knife"][2]+.2,.2,.3),bob=dict(tools=0.)); s.orders(c,t)
    def do_g_knife(s,c,t,a,b,_):
        t2=W("c3","Angola",-.12); t3=W("c4","And Moz",-.12); e1=b-.15; s.orders(c,t); s.base(c,t,veil=ease((t-a)/.25),g=dict(arms=.9*(t<t2)),bob=dict(look=(-1.,-.2),tools=0. if t<t3 else 1.)); s.orders(c,t); F=s.hero(c,t,"bb",W("c2","Barbados",-.12),t2-.06); t0=W("c2","a fork",-.08)
        if F and t>=t0: k=pop(t,t0,.2,.3)*(1-ease((t-t2+.06)/.16)); X,Y,_k=s.on(F,320,238); ringmark(c,X,Y,190,t,GOLD,1.,8.); k>.02 and fork(c,1120+10*math.sin(t*6),620,470*k,8+5*math.sin(t*5))
        s.trio(c,t,[("ao",t2,"A MACHETE",W("c3","a machete",-.05)),("ke",W("c3","Kenya",-.10),"2 SPEARS",W("c3","two spears",-.05)),("om",W("c3","Oman",-.10),"DAGGER + 2 SWORDS",W("c3","a dagger",-.05))],t3-.06); tr=W("c4","a rifle",-.05)
        F=s.hero(c,t,"mz",t3,e1,960.,sub="A RIFLE",ts=tr,subx=330,subw=540); s.look14(c,t,F,"mz",tr-.15,e1,960,690,262,(105,235,104))
        if t>=AT["c5"]+.2:      # his soup
            k=pop(t,AT["c5"]+.2,.2,.3); c.save(); c.translate(1634,704); c.scale(k,k); b_=skia.Path().moveTo(-92,-16).lineTo(92,-16).cubicTo(88,34,52,52,26,52).lineTo(-26,52).cubicTo(-52,52,-88,34,-92,-16).close(); c.drawOval(skia.Rect.MakeLTRB(-92,-38,92,6),P("#F7931E")); c.drawOval(skia.Rect.MakeLTRB(-92,-38,92,6),P("#FFFFFF",1,7)); c.drawPath(b_,lg(-92,0,92,0,("#DDE9FF",0),("#FFFFFF",.35),("#9FB4E0",1))); c.drawPath(b_,P("#1B2A55",1,5)); [c.drawPath(skia.Path().moveTo(x,-46).quadTo(x+14*math.sin(t*3+x),-66,x,-84).quadTo(x-14*math.sin(t*3+x),-100,x,-116),P("#FFFFFF",.55,7)) for x in(-40,0,40)]; c.restore()
    def do_e_knife(s,c,t,a,b,_): s.base(c,t)
