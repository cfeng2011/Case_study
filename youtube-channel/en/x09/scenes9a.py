"""x09, part 3: opening, rules, line 1 to line 3, the first question"""
from show9 import *
ALIVE=np.full(N9,1e9)
def titles(c,t,L,x=GX,y=540.):
    """words that replace one another: [(text, from, to, size, color)]"""
    for tx,a,b,sz,col in L: big(c,tx,x,y,sz,t,a,b,col,out=14)
def boat(c,x,y,s,t,rot=0.,a=1.):
    """a small sailing boat with Gut's colors"""
    c.save(); c.translate(x,y); c.rotate(rot+5*math.sin(t*3.1)); c.scale(s,s); c.drawPath(skia.Path().moveTo(-.55,0).lineTo(.55,0).quadTo(.42,.30,.25,.30).lineTo(-.28,.30).quadTo(-.45,.28,-.55,0).close(),lin(0,0,0,.3,(("#B5652C",0),("#6E3413",1)),a)); c.drawLine(0,0,0,-.95,P("#F4E3C2",a,.05)); c.drawPath(skia.Path().moveTo(.05,-.92).quadTo(.62,-.5,.52,-.10).lineTo(.05,-.10).close(),P("#FF9A3C",a)); c.drawPath(skia.Path().moveTo(-.05,-.80).quadTo(-.42,-.4,-.40,-.10).lineTo(-.05,-.10).close(),P("#FFFFFF",a)); c.restore()
def coin(c,x,y,r,t,a=1.): w=abs(math.cos(t*2.2))*.75+.25; c.save(); c.translate(x,y); c.scale(w,1); c.drawCircle(0,0,r,P("#8A5A10",a)); c.drawCircle(0,0,r*.94,skia.Paint(AntiAlias=True,Alphaf=a,Shader=rad(-r*.3,-r*.35,r*1.5,(("#FFF3B8",1,0),("#FFC83D",1,.5),("#D98F1E",1,1))))); text(c,"€",0,r*.46,r*1.3,"#7A4A08",a,900); c.restore()
def rocket(c,x,y,h,t,fire=1.,a=1.):
    c.save(); c.translate(x,y); c.scale(h,h)
    if fire>0:
        for w,l,col,al_ in((.15,.95,"#FF7A2A",.75),(.10,.70,"#FFC24A",.9),(.05,.45,"#FFFFF0",1.)): l*=fire*(.85+.15*math.sin(t*47+w*90)); c.drawPath(skia.Path().moveTo(-w,0).quadTo(-w*.9,l*.5,0,l).quadTo(w*.9,l*.5,w,0).close(),P(col,al_*a))
    for s_ in(-1,1): c.drawRoundRect(skia.Rect.MakeXYWH(s_*.155-.055,-.52,.11,.52),.05,.05,lin(s_*.155-.055,0,s_*.155+.055,0,(("#DCE4F4",0),("#FFFFFF",.4),("#93A0BE",1)),a)); c.drawPath(skia.Path().moveTo(s_*.155-.055,-.50).quadTo(s_*.155,-.68,s_*.155+.055,-.50).close(),P("#F0354A",a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-.10,-.86,.20,.86),.05,.05,lin(-.1,0,.1,0,(("#E6ECF8",0),("#FFFFFF",.4),("#9AA7C4",1)),a)); c.drawPath(skia.Path().moveTo(-.10,-.84).quadTo(-.085,-1.06,0,-1.14).quadTo(.085,-1.06,.10,-.84).close(),P("#26366E",a)); c.drawRect(skia.Rect.MakeXYWH(-.10,-.60,.20,.05),P("#26366E",a)); c.restore()
class SceneA(Show9):
    # --- opening: the worst possible line -----------------------------------------------------------
    def do_worst(s,c,t,a,b,al_):
        cut=CUT["worst"]; cx=730.; g=s.ground(t,DO,np.zeros(N9,int),[cut.n]); M,R=s.shoot(c,t,cut,g,cx=cx); O=s.order(cut,lambda i:True); s.tags(c,t,cut,O,M,cx,GY,R,fly=False); n=sum(DO[i]<=t for i in O); t3=AT["o3"]-.05; u=t-max([DO[i] for i in O if DO[i]<=t]+[-9.]); x0,y0=1330.,322.
        panel(c,x0,y0,566,740); k=1+.10*math.exp(-u*9); tx=str(n); w=tw(tx,250,900); c.save(); c.translate(x0+283,y0+145); c.scale(k,k); text(c,tx,0,88,250,RED if n else "#FFFFFF",1,900); c.restore(); text(c,"COUNTRIES GONE" if n!=1 else "COUNTRY GONE",x0+283,y0+292,54,"#FFFFFF",1,900)
        for j,i in enumerate(O):
            T=DO[i]; z=pop(t,T,.2,.5); z>0 and chip(c,i,x0+62+(j%7)*73.8,y0+356+(j//7)*64,28*z)
        titles(c,t,[("38 COUNTRIES",t3,W("o3","With",-.05),132,RED),("WITH 1 LINE!",W("o3","With",-.05),b,150,"#FFFFFF")],cx-40); s.duo(c,t)
    def do_find(s,c,t,a,b,al_):
        t1=W("o4","Today",-.1); t2=W("o4","the lines",-.05); t3=W("o4","And they",-.05); t4=AT["o5"]-.12; e=float(sm(t,t4,1.0)); u=float(sm(t,a+.15,.8)); lon=-20-46*(t-a)-26*e*(t-t4); M=mix(CUT["worst"].M(a),turn(ll(lon,18)),float(sm(t,a,1.2))); R=560*(1+.06*e); cx=960.
        g=s.ground(t,DO,np.zeros(N9,int),[CUT["worst"].n]); g.st[:,3]*=1-u; u>0 and g.fire.__setitem__((slice(None),0),-1.); s.world(c,t,M,cx,GY+(20 if 0 else 0),R,g,sea=1.)
        rg=np.random.default_rng(12)
        for j in range(12):      # random lines, one after the other
            n=unit(rg.normal(size=3)); q=t-(t2+.16*j)
            if 0<=q<.75 and t<t4+.3: k=1-q/.75; p=half(M,cx,GY,R,n); c.drawPath(p,blurp(HOT,.8*k,22,9)); c.drawPath(p,P("#FFD0B0",k,6.))
        titles(c,t,[("JUST A TEST",a+.1,t1,150,"#FFFFFF"),("EVERY LINE: RANDOM",t2,t3,150,"#FFFFFF"),("ONLY 1 SURVIVES",W("o4","only",-.1),t4,170,GOLD)],960.,540.); big(c,"FIND YOUR COUNTRY!",960,150,160,t,W("o5","find",-.1),b,GOLD,out=14)
    # --- the rules -----------------------------------------------------------------------------------
    def do_gun(s,c,t,a,b,al_):
        tg=W("r1","So I",-.05); ts=W("r3","on sale",-.05); z=pop(t,tg,.35,.3); bx,by=1090.,400.; say=lips(t,"B"); bob(c,bx+(1-float(sm(t,a,.5)))*1100,by+10*math.sin(t*1.7),190,t,say=say,look=(-.5,-.1) if t<AT["r2"] else (-.9,.4) if t<AT["r3"] else (0,0),brow=.3*(t>AT["r3"]),lid=.12,smile=1.,big=1.08)
        if z>0:
            gx,gy=520.,700.; c.save(); c.translate(gx,gy); c.scale(z,z); gun(c,0,0,-PI+.16+.03*math.sin(t*2.3),640,t,on=.0); c.restore()
            if t>=ts:
                v=pop(t,ts,.25,.4); w=9*math.sin((t-ts)*5)*math.exp(-(t-ts)*.8)+4; c.save(); c.translate(800,770); c.rotate(w); c.scale(v,v); c.drawLine(0,-46,0,20,P("#FFFFFF",.9,5)); c.drawPath(skia.Path().moveTo(-150,60).lineTo(0,12).lineTo(150,60).lineTo(150,200).lineTo(-150,200).close(),P(GOLD)); c.drawCircle(0,44,11,P("#0A1030")); text(c,"SALE",0,135,84,"#B3122B",1,900); text(c,"-50%",0,186,52,INK,1,900); c.restore()
        titles(c,t,[("I'M FULL.",AT["r1"],tg,150,"#FFFFFF"),("A LASER!",W("r1","laser",-.1),AT["r2"]-.1,150,RED)],960.,120.); s.duo(c,t,230.,1700.,1065.,400.,cards=False,gk_=dict(look=(.6,-.5)),mk_=dict(look=(-.6,-.5))); s.says(c,t,420.,620.,50,18,1)
    def do_how(s,c,t,a,b,al_):
        k="r4"; t1=W(k,"Every",-.05); t2=W(k,"It goes",-.05); t3=W(k,"And one",-.05); t4=W(k,"Even",-.05); t5=W(k,"smallest",.0); cut=s.places("demo1",lambda: Cut(thru(-30,10,25),(-30,-20),[(t2+.25,0.),(t3-.25,359.)],[(t2,520),(t3-.3,520)],sig=.3,lead=24.)); es=s.places("demo2",lambda: Cut(thru(-15.55,27.95,194),(-11.,46.),[(t4+.2,0.),(t5+.25,18.3),(b+.3,46.)],[(t4,640),(t5+.2,900),(b,900)],back=False,sig=.4)); v=s.places("demo3",lambda: View([(t4-.3,-12,30,640),(t5+.2,-9.5,34.5,1150),(b,-8,35.5,1250)]))
        D=s.places("demo4",lambda: np.where(np.arange(N9)==IX9["es"],es.hit.get(IX9["es"],1e9),1e9)); cx=690.
        if t<t2+.02:
            M=turn(ll(20+14*(t-a),14)); M=mix(M,cut.M(t2),float(sm(t,t2-.7,.7))); s.world(c,t,M,cx,GY,520,Ground()); rg=np.random.default_rng(5); tip=None
            for j in range(9):
                q=t-(t1+.20+.155*j); n=unit(rg.normal(size=3))
                if 0<=q<.60: z=1-q/.60; p=half(M,cx,GY,520,n); c.drawPath(p,blurp(HOT,.8*z,20,8)); c.drawPath(p,P("#FFD0B0",z,5.5)); tip=(cx+300*math.sin(j*2.1),GY+300*math.cos(j*1.7))
            mz=s.bobgun(c,t,tip,1. if tip else 0.); tip and beam(c,*mz,*tip,t,8.,.8)
        elif t<t4-.02:      # not the laser, only the way it will take
            M=cut.M(t); s.world(c,t,M,cx,GY,520,Ground()); f=float(cut.f(min(max(t,cut.a),cut.b))); s.bobgun(c,t,None,0.)
            if f>.01: p=trace(M,cx,GY,520,cut.L,0.,f); c.drawPath(p,blurp(CYAN,.6,20,8)); c.drawPath(p,P("#FFFFFF",1,6)); x,y,z=spot(M,cx,GY,520,cut.L.at(f)); z>0 and t<cut.b and c.drawCircle(x,y,17,P("#FFFFFF"))
        else: s.shoot(c,t,es,s.ground(t,D,np.zeros(N9,int),[es.n]),cx=cx,cam=v)
        R_=[("1","EVERY LINE IS RANDOM",t1),("2","PERFECTLY STRAIGHT,|ALL AROUND THE EARTH",t2),("3","1 TOUCH = GONE",t3)]
        for j,(n,tx,q) in enumerate(R_):
            z=pop(t,q,.25,.2); y=440+190*j
            if z<=0: continue
            c.save(); c.translate(1585,y); c.scale(z,z); now=j==sum(t>=r[2] for r in R_)-1; panel(c,-322,-78,644,156,1.,28,"#1A2A6E" if now else "#0A1030",GOLD if now else "#8FA2FF"); c.drawCircle(-262,0,40,P(GOLD)); text(c,n,-262,20,56,INK,1,900); L=tx.split("|"); [text(c,l,-202,14+(i-(len(L)-1)/2)*50,fit(l,42,900,500),"#FFFFFF",1,900,"l") for i,l in enumerate(L)]; c.restore()
        if t>=t4:
            x,y,_=spot(v.M(t),cx,GY,v.R(t),ll(-15.6,27.95)); h=es.hit.get(IX9["es"],1e9); z=pop(t,t4+.5); z>0 and t<h and ringmark(c,x,y,46,t); q=pop(t,h,.2,.4); q>0 and (ball(c,IX9["es"],x+190,y+130,50*q,t,1.,1,fear=1.),text(c,"SPAIN: GONE!",x+258,y+150,56,RED,min(1.,q),900,"l",out=10))
        s.duo(c,t,cards=False)
    def do_picks(s,c,t,a,b,al_):
        t1=W("r5","Kiribati",-.05); t6=AT["r6"]-.2; ki,va=IX9["ki"],IX9["va"]; v=s.places("vp",lambda: View([(a,-12,30,900),(t1+.1,-172,0,640),(t6,-174,-1,760),(t6+1.3,12.45,42.2,1800),(b,12.45,42.0,2100)])); M=v.M(t); R=v.R(t); cx=690.; g=Ground().dim(.55*float(sm(t,t1-.3,.4))*(1-float(sm(t,t6+.3,.5))),[ki]); s.world(c,t,M,cx,GY,R,g)
        if t1<=t<t6+.5:
            for j,p in enumerate(s.places("ki",lambda: isles(ki))): x,y,z=spot(M,cx,GY,R,p); z>.05 and ringmark(c,x,y,17*pop(t,t1+.012*j),t+j*.1,GOLD,1.,3.4)
            z=pop(t,t1); c.save(); c.translate(690,100); c.scale(z,z); tag(c,"KIRIBATI",0,0,92,GOLD,1.,w=900); c.restore(); big(c,"A FEW TINY DOTS",690,985,84,t,W("r5","It's just",-.05),W("r5","Nobody",-.05),out=12); big(c,"NOBODY CAN HIT THAT!",690,985,84,t,W("r5","Nobody",-.05),t6,ORG,out=12)
        tv=W("r6","Vatican",-.05)
        if t>=tv:
            x,y,_=spot(M,cx,GY,R,MID[va]); z=pop(t,tv); ball(c,va,x,y-120,74*z,t,1.,1,mood=1.); c.drawLine(x,y-46*z,x,y,P("#FFFFFF",z,6)); ringmark(c,x,y,15,t,GOLD,min(1.,z),4.); c.save(); c.translate(690,100); c.scale(z,z); tag(c,"VATICAN CITY",0,0,92,GOLD,1.,w=900); c.restore(); big(c,"THE SMALLEST COUNTRY IN THE WORLD",690,985,58,t,W("r6","The small",-.05),b,out=12)
        s.column(c,t); s.says(c,t,1508.,742.,40,17,-1)
    # --- line 1 ------------------------------------------------------------------------------------
    def do_cut(s,c,t,a,b,al_):      # which round this is: the scene decides
        getattr(s,"cut_"+next(sc for n,sc,x,y in STG if x==a))(c,t,a,b)
    def call(s,c,t,k,n,col="#FFFFFF"):
        """Bob calls the next line"""
        big(c,f"LINE {n}",GX,540,230,t,AT[k]-.06,min(Z_(k)+.25,AT[k]+1.05),col,out=18)
    def cut_l1(s,c,t,a,b):
        cut,M,R=s.line(c,t,"l1",0,()); us=IX9["us"]; h=cut.hit[us]; s.duo(c,t); s.says(c,t,430.,700.,46,18,1)
        if t>=AT["a6"]-.05: z=pop(t,AT["a6"]-.05); c.save(); c.translate(GX,300); c.scale(z,z); tag(c,"ALASKA = USA",0,0,92,"#FFFFFF",1.,w=900); c.restore(); big(c,"1 TOUCH = GONE",GX,430,92,t,W("a6","One touch",-.05),b,RED,out=12)
        s.call(c,t,"a1",1)
    def do_gone(s,c,t,a,b,al_): cut,M,R=s.line(c,t,"l1",0,()); titles(c,t,[("27 COUNTRIES",AT["a7"]-.05,W("a7","With",-.05),150,"#FFFFFF"),("1 SINGLE LINE",W("a7","With",-.05),b,150,RED)],GX,540); s.duo(c,t); s.says(c,t)
    # --- how many does a line hit -----------------------------------------------------------------
    def do_quiz(s,c,t,a,b,al_): getattr(s,"quiz_"+next(sc for n,sc,x,y in STG if x==a))(c,t,a,b)
    def quiz_q1(s,c,t,a,b): s.quiz(c,t,a,b,"b1",[("HOW MANY COUNTRIES DOES","How many"),("A RANDOM LINE HIT?","does a")],("3","13","30"),("A: three","B: thirteen","Or C"),1,"q1","b2")
    def do_empty(s,c,t,a,b,al_):
        cut=CUT["empty"]; M,R=s.shoot(c,t,cut,s.ground(t,DE,np.zeros(N9,int),[cut.n])); t1=AT["b3"]; t2=W("b3","Not a",-.05); t3=W("b3","And this",-.05); t4=W("b3","Russia",-.05); ru=IX9["ru"]
        u=float(sm(t,t1,max(.5,t2-t1-.1))); panel(c,LX0,330,626,400 if t<t4 else 400); text(c,f"{int(40e6*u):,}",LX0+313,425,86,GOLD,1,900); text(c,"LINES TESTED",LX0+313,482,44,"#FFFFFF",1,800); z=pop(t,t2); z>0 and (text(c,"0",LX0+313,620,130*z,RED,1,900),text(c,"MISSED EVERYBODY",LX0+313,690,48,"#FFFFFF",min(1.,z),900))
        big(c,"THE EMPTIEST LINE",GX,110,96,t,t3,b,out=12); q=pop(t,t4); q>0 and (panel(c,LX0,760,626,190),ball(c,ru,LX0+110,855,62*q,t,1.,1,fear=.7),text(c,"ONLY RUSSIA",LX0+200,875,62,"#FFFFFF",min(1.,q),900,"l"))
        if t>=AT["b4"]-.1:
            f=float(cut.f(min(t,cut.b)))-7*DEG; x,y,z=spot(M,GX,GY,R,cut.L.at(f)); z2=pop(t,AT["b4"]-.1); z>.1 and boat(c,x,y-20,150*z2,t)
        s.duo(c,t); s.says(c,t,430.,790.,46,18,1)
    # --- line 2: France in South America --------------------------------------------------------------
    def cut_l2(s,c,t,a,b):
        cut,M,R=s.line(c,t,"l2",1,(0,)); fr=IX9["fr"]; h=cut.hit[fr]; t4=AT["c4"]; t6=AT["c5"]+.9; al1=fade(t,h+.35,AT["c6"]-.1,.25,.25); g=s.ground(t)
        if al1>0:      # the other part of France, in a window
            X,Y,r=262.,440.,190.; c.save(); c.clipPath(skia.Path().addCircle(X,Y,r),skia.ClipOp.kIntersect,True); c.drawCircle(X,Y,r,P("#0B1440",al1)); s.G.paint(c,X,Y,1150,turn(ll(2.6,46.6)),g,glow=0.,a=al1,clip=(X-r-2,Y-r-2,X+r+2,Y+r+2)); c.restore(); c.drawCircle(X,Y,r,P("#FFFFFF",al1,7)); tag(c,"FRANCE",X,Y+r+8,48,"#FFFFFF",al1,w=900); x,y,_=spot(M,GX,GY,R,ll(-53.1,4.)); q=float(sm(t,t4-.1,.4)); q>0 and c.drawLine(X+r*.94,Y+r*.34,X+r*.94+(x-40-X-r*.94)*q,Y+r*.34+(y-10-Y-r*.34)*q,P(GOLD,al1,7)); q>0 and tag(c,"FRENCH GUIANA",x+40,y+110,54,GOLD,al1*q,w=900)
            te=W("c4","They",-.05); tr=W("c4","And Europe",-.05); z=pop(t,te); z>0 and coin(c,X+r-6,Y-r+44,66*z,t,al1); z=pop(t,te+.15); z>0 and coin(c,x+330,y+40,60*z,t+1,al1)
            if t>=tr:
                kx,ky,_=spot(M,GX,GY,R,ll(-52.65,5.2)); v=max(0.,t-W("c4","rockets",-.25)); up=90*v*v+20*v; z=pop(t,tr); rocket(c,kx+8,ky-6-up,235*z,t,1. if v>0 else 0.,al1)
                for j in range(14): q=v-.05*j; (0<q<1.4 and v>0) and c.drawCircle(kx+8+18*math.sin(j*2.4)*(1+q),ky+4-min(up,90*(v-q)**2+20*(v-q))+30*q,16+46*q,P("#E8EEFF",.35*al1*(1-q/1.4)))
        s.duo(c,t); s.says(c,t,430.,790.,46,18,1); s.call(c,t,"c1",2); big(c,"152 LEFT",GX,540,190,t,W("c6","One hundred",-.05),b,GOLD,out=16)
    # --- line 3: little Liechtenstein -----------------------------------------------------------------
    def cut_l3(s,c,t,a,b):
        cut,M,R=s.line(c,t,"l3",2,(0,1)); i=IX9["li"]; z=pop(t,AT["d3"]+.45)
        if z>0: x,y,_=spot(M,GX,GY,R,MID[i]); ringmark(c,x,y,34*min(1.,z),t,GOLD,1.,6.); ball(c,i,x-175,y-175,72*z,t,1.,1,fear=.9 if t>AT["d4"] else .5); c.drawLine(x-122,y-122,x-28,y-28,P("#FFFFFF",min(1.,z),6)); tag(c,"LIECHTENSTEIN",x+60,y-262 if 0 else y-290,66,"#FFFFFF",min(1.,z),w=900)
        big(c,"1 IN 718",GX,800,170,t,W("d4","one in",-.05),b,GOLD,out=16); big(c,"BAD LUCK!",GX,930,90,t,W("d4","Bad",-.05),b,RED,out=12); s.duo(c,t); s.says(c,t,430.,790.,46,18,1); s.call(c,t,"d1",3)
    def do_wall(s,c,t,a,b,al_): n=left9(a+.05); s.wall(c,t,a,f"{n} LEFT. IS YOURS STILL HERE?" if n>100 else f"{n} LEFT. FIND YOURS!")
