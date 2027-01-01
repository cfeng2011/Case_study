"""x14, part 4: who wrote the menu, three dishes are enough, only eight flags can win, why the USA can't, the table with all flags, the end"""
from scenes14b import *
import rule as RU
WN=["jm","ua","ng","ma","bd","al","am","bt"]; assert set(WN)==set(RU.WIN); PAGES=[ALPH9[i:i+65] for i in range(0,195,65)]
T3=[W("k6","Red",-.06),W("k6","White",-.06),W("k6","And blue",.04)]; L3=[[IX9[q] for q in x] for x in RU.serve(("ketchup","milk","blueberries"))]
XS4=[190.,520.,850.,1180.]
ALB=["orange","milk","cheese","veggies"]; LA=[[IX9[q] for q in x] for x in RU.serve(ALB)]; TA=[W("l3c",w,-.05) for w in("an orange","Then milk","Then cheese","And broccoli")]; EA2=[(TA[0]+.10,TA[1]-.05),(TA[1]+.10,TA[2]-.05),(TA[2]+.10,TA[3]-.02),(TA[3]+.10,TA[3]+.95)]
def order_a(M): return M
WALA=Wall([(0.,list(ALPH9),BOX,0.)],[([i for i in (list(ALPH9) if j==0 else LA[j-1]) if i not in LA[j]],a-.05,max(b+FLY*.62,a+FLY+.05)) for j,(a,b) in enumerate(EA2)],seed=4)
class SceneC(SceneB):
    def table0(s,c,t,veil=.75): s.hall14(c,t); veil and rr(c,20,96,1326,972,34,"#050A22",.80*veil)
    def clip14(s,c): c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(20,96,1346,1068),34,34),skia.ClipOp.kIntersect,True)
    # ------------------------------------------------------------------ who is cheating?
    def do_stop(s,c,t,a,b,_):
        t1=W("k1","Look at",-.12); ws=[W("k1",w,-.06) for w in("no cheese","no broccoli","no licorice","no hot")]; s.hall14(c,t); s.slips(c,t); s.right(c,t,g=dict(look=(.9,.7) if t%1.5<.75 else (-.7,.3),mood=-.2,brow=-.7,shock=.4),m=dict(look=(-1.,0.),point=.9),bob=dict(lid=.3,look=(-.4,-.8))); s.sweat(c,1434+92,880,t,1.1)
        if t<t1+.3:      # Math steps in front of the picture
            k=1-ease((t-t1)/.3); c.save(); s.clip14(c); c.translate(0,1100*(1-k)); cloth(c,"jm",685,565,907,t,.022); rr(c,20,96,1326,972,34,"#3A0610",.72); u=ease((t-a)/.25); M=lips(t,"M"); mth(c,330,1120+500*(1-u),640*(1+.02*(M>.05)),t,say=M,mood=.1,look=(.5,.3),point=1.,brow=0.) if False else mth(c,330,1120+500*(1-u),640*(1+.02*(M>.05)),t,say=M,mood=.1,look=(.5,.3),point=1.); hand14(c,330,1120+500*(1-u),640,t,1.); big(c,"NOT SO FAST!",915,290,118,t,AT["k1"]-.04,b,"#FFFFFF",900,.16,-3,out=24); big(c,"SOMEBODY",985,800,104,t,W("k1","somebody",-.05),b,"#FFFFFF",900,.16,0,out=20); big(c,"IS CHEATING",965,930,104,t,W("k1","cheating",-.05),b,RED,900,.16,0,out=22); c.restore()
        if t>=t1:
            u=ease((t-t1)/.45); n=sum(t>=w for w in ws); hl=(OUT[n-1],) if n else (); c.save(); s.clip14(c); s.card14(c,t,683,582+1150*(1-u),1.,0.,{d:0. for d in OUT},hl,.45*(n>0)); v=ease((t-ws[0]+.1)/.25); v>0 and rr(c,20,96,1326,972,34,"#050A22",.90*v); s.four(c,t,ws,XS4,470.); c.restore()
    def four(s,c,t,ws,X_,y,k=1.3,names=True):
        """the four dishes that are not there"""
        for j,(d,X) in enumerate(zip(OUT,X_)):
            if t<ws[j]: continue
            z=pop(t,ws[j],.2,.35); icon(c,d,X,y,208*k*z,.75); stamp(c,X,y+4,200*k,t,ws[j]+.16,-13); names and text(c,NAMES[d],X,y+168*k,fit(NAMES[d],44,900,300),"#FFFFFF",min(1.,z),900)
    def do_match(s,c,t,a,b,_):
        """the four dishes that were missing, and the flag of Jamaica"""
        s.table0(c,t,.9); s.slips(c,t); s.right(c,t,g=dict(look=(.9,.7),mood=-.3,brow=-.7,shock=.5*(t>W("k2","That's"))),m=dict(look=(-1.,0.),point=.9),bob=dict(lid=.3,look=(-.5,-.7))); s.sweat(c,1434+92,880,t,1.1); ws=[W("k2",w,-.06) for w in("Yellow","green","black","and a cross")]; t2=W("k2","That's",-.10); tj=W("k2","Jamaica",-.1); XS=XS4; F=None; m_=ease((t-t2+.1)/.35); YI=470-208*m_; kk=1.3-.3*m_; YL=YI+168*kk+10*m_
        if t>=t2: F=(685,815,560*pop(t,t2,.25,.2)); cloth(c,"jm",*F,t,.012); t>=tj and s.lab(c,"JAMAICA",685,1046,60,GOLD,pop(t,tj,.2,.3))
        for j,(d,X) in enumerate(zip(OUT,XS)):
            icon(c,d,X,YI,208*kk,.75); stamp(c,X,YI+4,200*kk,t,a-1,-13); t<ws[j] and text(c,NAMES[d],X,YL,fit(NAMES[d],44,900,300),"#FFFFFF",1,900)
            if t>=ws[j]: q=MEANS[d] if d!="cross" else "CROSS"; z=pop(t,ws[j],.2,.4); f=fit(q,56,900,230); w_=tw(q,f,900); c.save(); c.translate(X,YL-12); c.scale(z*(1+.2*(1-m_)),z*(1+.2*(1-m_))); rr(c,-w_/2-24,-42,w_+48,84,24,"#0B0B12" if d=="licorice" else COLR[d]); rr(c,-w_/2-24,-42,w_+48,84,24,"#FFFFFF",.8,4.); text(c,q,0,f*.36,f,"#FFFFFF" if d=="licorice" else "#101010",1,900); c.restore()
            if F and t>=t2+.25+.12*j: u=ease((t-t2-.25-.12*j)/.3); px,py=(s.on(F,*((118,92),(320,62),(90,240),(320,240))[j])[:2]); c.drawLine(X,490,X+(px-X)*u,490+(py-490)*u,P("#050818",.9,15.)); c.drawLine(X,490,X+(px-X)*u,490+(py-490)*u,P("#FFFFFF" if d in("licorice","cross") else COLR[d],1,8.)); u>=1 and c.drawCircle(px,py,13,P("#FFFFFF")); u>=1 and c.drawCircle(px,py,13,P("#050818",1,4.))
    def do_guilty(s,c,t,a,b,_):
        s.table0(c,t,1.); s.slips(c,t); neon(c,"BLACK HOLE DINER",1634,66,48,"#FF4FA0",t); s.bob14(c,t,lid=.25,look=(-1.,-.6)); s.staff(c,t,gx=None,m=dict(look=(-1.,.2),point=.95)); ta=AT["k4"]-.06; t2=AT["k5"]-.05; G=lips(t,"G"); c.save(); s.clip14(c); z=max(0.,1-ease((t-t2)/.4)*.42); X,Y=683-270*ease((t-t2)/.4),1100.; c.drawRect(skia.Rect.MakeLTRB(20,96,1346,1068),skia.Paint(Shader=rad(X,560,640,(("#FFC23A",.62,0),("#FF9A1A",.26,.5),("#FF8A10",0,1))),BlendMode=skia.BlendMode.kPlus)); h=650*z
        on=t>=ta; u=pop(t,ta,.22,.3) if on else 0.
        for sg in(-1,1):      # two small flags of Jamaica
            if u>0: hx,hy=X+sg*h*(.57),Y-h*.88; c.save(); c.translate(hx,hy); c.rotate(sg*14+16*math.sin(t*9+sg)); c.scale(u*z,u*z); rr(c,-7,-250,14,330,7,"#8A5A2A"); c.translate(0,-178); cloth(c,"jm",(128 if sg>0 else -128),0,250,t*1.6+sg,.035,sh=False); c.restore()
        Y+=0 if t>a+.2 else 300*(1-ease((t-a)/.2)); gut(c,X,Y,h*(1+.02*(G>.05)),t,say=G,mood=1. if on else -.5,brow=0. if on else -1.,look=(0,.1) if on else ((.9,.5) if t%1.1<.55 else (-.9,.5)),arms=1. if on else 0.,cheer=.9*on,shock=.8*(not on)); cap14(c,X,Y,h,t)
        if on:      # a scarf in green, black and yellow
            c.save(); c.translate(X,Y); c.scale(h,h); c.rotate(2.2*math.sin(t*2.6)); [c.drawPath(skia.Path().moveTo(-.335,-.255+dy).quadTo(0,-.095+dy,.335,-.255+dy),P(k,1,.036)) for dy,k in((0,"#009B3A"),(.032,"#FED100"),(.064,"#101010"))]; c.restore()
        else: s.sweat(c,X+230,380,t,2.); s.sweat(c,X-250,420,t+.3,1.7)
        c.restore(); q=talking(t,"G",.02,.3); q and bub14(c,"Jamaica is my|favorite flag!",1010,900,360,56,1.,pop(t,ta,.16,.3),x0=620.,x1=1340.)
        t1=W("k3","Who wrote",-.05); big(c,"WHO WROTE THIS MENU?",683,185,84,t,t1,ta,"#FFFFFF",900,.2,out=18); big(c,"THE SECRET",930,420,120,t,W("k5","the secret",-.05),W("k5","whoever",-.08),GOLD,900,.18,-3,out=24); big(c,"WHOEVER WRITES",930,250,84,t,W("k5","whoever",-.05),b,"#FFFFFF",900,.18,out=18); big(c,"THE MENU",930,360,84,t,W("k5","the menu",-.05),b,"#FFFFFF",900,.18,out=18); big(c,"PICKS",960,520,130,t,W("k5","picks",-.05),b,GOLD,900,.18,-2,out=24); big(c,"THE WINNER",950,660,116,t,W("k5","the winner",-.05),b,GOLD,900,.18,-2,out=24)
    def do_three(s,c,t,a,b,_):
        """red, white, blue: everything is gone but Jamaica"""
        s.hall14(c,t); G=s.places("g3",lambda:grid14(ALPH9,BOX,0.)); J=IX9["jm"]; n=195; fl=0.; fk=None; tj=W("k6","Jamaica",-.1)
        for j,(q,k) in enumerate(zip(T3,("#FF3B30","#FFFFFF","#3D7BFF"))):
            if t>=q+.20: n=len(L3[j])
            if 0<=t-q<.55: fl,fk=1-(t-q)/.55,k
        L0=[set(ALPH9)]+[set(x) for x in L3]
        for i in ALPH9:
            x,y,w=G[i]; d=next((j for j in range(3) if i not in L0[j+1]),None); u=0.
            if d is not None: u=min(1.,max(0.,(t-T3[d]-.16*(x/1346))/.24)); 
            if u>=1 or (i==J and t>=tj): continue
            hot=d is not None and t>=T3[d]-.02; small14(c,i,x,y,w*(1+.35*math.sin(PI*min(1.,u*1.4)))*(1-u)**.6+.01,1.,40*u*(1 if i%2 else -1),0.,("#FF3B30","#FFFFFF","#3D7BFF")[d] if hot else None,3.)
        fk and rr(c,20,96,1326,972,34,fk,.42*fl); t1=W("k6","Three",-.05); 
        if t<T3[0]: w_=W("k6","ten dishes",-.05); v=ease((t-w_+.1)/.25); v>0 and rr(c,20,96,1326,972,34,"#050A22",.72*v*(1-ease((t-T3[0]+.25)/.25))); big(c,"10 DISHES?",683,585,170,t,w_,t1,"#FFFFFF",900,.18,out=30); big(c,"3 DISHES!",683,585,210,t,t1,T3[0]-.05,GOLD,900,.18,-3,out=36)
        for j,(d,X) in enumerate(zip(("ketchup","milk","blueberries"),(420,685,950))):
            if T3[j]<=t<tj: k=pop(t,T3[j],.2,.4); rr(c,X-112*k,206-112*k,224*k,224*k,40*k,"#0A1030",.92); icon(c,d,X,206,186*k); s.lab(c,str(len(L3[j])),X,366,96,GOLD if j<2 else GREEN,pop(t,T3[j]+.20,.2,.3)) if t>=T3[j]+.2 else None
        if t>=tj: u=ease((t-tj)/.45); x,y,w=G[J]; cloth(c,"jm",x+(685-x)*u,y+(585-y)*u,w+(900-w)*u,t,.022*u); s.lab(c,"JAMAICA",685,188,100,GOLD,pop(t,tj+.2,.2,.3)); s.lab(c,"NO RED. NO WHITE. NO BLUE.",685,1010,64,"#FFFFFF",pop(t,W("k6","without",-.05),.2,.3) if t>=W("k6","without",-.05) else 0.)
        rail(c,20,1346,24); s.right(c,t,g=dict(shock=.6,look=(-.9,.5)),m=dict(point=.9),bob=dict(look=(-1.,-.2),say=max(lips(t,"B"),.5*(fl>.3))),cnt=False); s.count(c,t,n)
    # ------------------------------------------------------------------ only eight
    def do_quiz2(s,c,t,a,b,_):
        G=talking(t,"G",.02,.3); t1=AT["l2"]-.05; s.table0(c,t,.8); rail(c,20,1346,24); s.right(c,t,g=dict(cheer=.9*(t<t1),jump=.10*abs(math.sin(t*9))*(t<t1),look=(-.5,.5) if t>=t1 else (0,.3)),m=dict(point=.8*(t>=t1)),cnt=False); s.count(c,t,195,lab="FLAGS"); big(c,"I CAN MAKE",685,430,120,t,W("l1","I can",-.05),t1,"#FFFFFF",900,.18,out=22); big(c,"ANY FLAG WIN!",685,590,140,t,W("l1","any",-.05),t1,GOLD,900,.18,-2,out=26)
        if t>=t1: s.quiz(c,t,t1,b,"l2",[("14 DISHES, 195 FLAGS:","With these"),("HOW MANY CAN WIN?","how many")],("ALL 195","ABOUT 100","ONLY 8"),("A: all","B: about","Or C"),2,"eightw","l3",lambda c_,t_,j,f:(s.minis(c_,t_,(60,30,8)[j],f)),(40,112,1326,1050)); tq=W("l2","A: all",-.15); [icon(c,d,142+181*(j%7),640+200*(j//7),142*pop(t,t1+.25+.05*j,.2,.4)*(1-ease((t-tq+.12)/.16))) for j,d in enumerate(MENU) if t<tq+.05]
    def minis(s,c,t,n,f):
        """a little heap of flags inside an answer"""
        L=s.places(("mini",n),lambda:[IX9[q] for q in WN] if n==8 else ([i for k,i in enumerate(ALPH9) if k%3==0][:60] if n==60 else [i for k,i in enumerate(ALPH9) if k%6==0][:30])); k=10 if n==60 else 6 if n==30 else 4; w={10:31,6:48,4:72}[k]; [small14(c,i,(j%k-(k-1)/2)*w*1.08,-30+(j//k-(-(-n//k)-1)/2)*w*.86,w,f) for j,i in enumerate(L)]
    def chips(s,c,D,x,y,sz,t,t0=None,step=.07,a=1.,gap=1.06):
        """small pictures of dishes in a row"""
        n=len(D); [icon(c,d,x+(j-(n-1)/2)*sz*gap,y,sz*(1. if t0 is None else pop(t,t0+step*j,.18,.4)),a) for j,d in enumerate(D)]
    def do_winners(s,c,t,a,b,_):
        ws=[W("l3",w,-.08) for w in("Jamaica","Ukraine","Nigeria","Morocco","Bangladesh","Albania","Armenia","Bhutan")]; t1=W("l3","I tried",-.05); t2=W("l3","Only eight",-.08); s.table0(c,t,.95); rail(c,20,1346,24); s.right(c,t,g=dict(shock=.7*(t<ws[2]),look=(-.9,.5)),m=dict(point=.9),cnt=False); s.count(c,t,8 if t>=t2 else 195,lab="CAN WIN" if t>=t2 else "FLAGS")
        if t<t2:
            n=int(16384*ease((t-t1)/max(.5,(t2-t1-.45)))) if t>=t1 else 0; rg=np.random.default_rng(int(t*14)); M=[d for d in MENU if rg.random()<.5] if n<16384 else MENU; [(rr(c,142+181*(j%7)-76,372+205*(j//7)-88,152,176,24,"#FFF6E2" if d in M else "#1A2660",.97 if d in M else .8),icon(c,d,142+181*(j%7),372+205*(j//7),126,1. if d in M else .30)) for j,d in enumerate(MENU)]; s.lab(c,f"{n:,}",685,770,170,GOLD,1.); s.lab(c,"MENUS TRIED",685,910,70,"#FFFFFF",1.); return
        s.lab(c,"ONLY 8 FLAGS CAN WIN",685,186,82,GOLD,pop(t,t2,.2,.3))
        for j,(q,t0) in enumerate(zip(WN,ws)):
            X=196+326*(j%4); Y=362+400*(j//4); k=pop(t,t0,.22,.35)
            if k<=0: rr(c,X-140,Y-105,280,210,18,"#FFFFFF",.07); text(c,"?",X,Y+34,96,"#FFFFFF",.25,900); continue
            cloth(c,q,X,Y,290*k,t+j,.02); s.lab(c,UP9[IX9[q]],X,Y+140,42,"#FFFFFF",k); D=RU.shortest(q); D=s.places(("so",q),lambda:RU.shortest(q)); sz=min(56,282/len(D)); s.chips(c,D,X,Y+205,sz,t,t0+.25)
        t>=ws[0]+.3 and s.lab(c,"BELOW EACH FLAG: ITS SHORTEST MENU",685,1034,34,GOLD,pop(t,ws[0]+.3,.2,.3))
    def do_albania(s,c,t,a,b,_):
        """four dishes, and only Albania is left"""
        s.hall14(c,t); A=IX9["al"]; td=W("l3c","Done",-.10); mouth=lambda T:(BOBX,BOBY+40); n=WALA.alive(t,ALPH9) if t<td else 1; J=next((j for j in range(4) if EA2[j][0]-.05<=t<EA2[j][1]+.45),None)
        H=lambda i,T: min(1.,max(0.,(T-WALA.die.get(i,1e9)+.30)/.12)) if i in WALA.die else 0.
        t<td+.1 and WALA.draw(c,t,ALPH9,H,0.,name=False,skip=(A,) if t>=td else ()); q=t>=td
        if q: u=ease((t-td)/.4); x,y,w,_n=WALA.place(A,t); cloth(c,"al",x+(685-x)*u,y+(612-y)*u,w+(900-w)*u,t,.022*u); s.lab(c,"ALBANIA WINS!",685,222,96,GOLD,pop(t,td+.15,.2,.3))
        t<AT["l3c"] and s.mark(c,(WALA.place(A,t)[0],WALA.place(A,t)[1],WALA.place(A,t)[2]),320,240,330,t,W("l3b","Albania",-.05),td,RED,7.)
        rail(c,20,1346,24); L_=[195]+[len(x) for x in LA]
        for j,d in enumerate(ALB):
            if t>=TA[j]: u=t-TA[j]; ticket(c,d,420+176*j,24,150 if False else 124,"–"+str(L_[j]-L_[j+1]) if t>=EA2[j][1]+.35 else None,1.,3.*math.sin(u*9)*math.exp(-3*u),math.exp(-8*u)*.8)
        eat=max([0.]+[min(1.,max(0.,(t-x+.12)/.12))*min(1.,max(0.,(y+.45-t)/.12)) for x,y in EA2]); G=talking(t,"G",.02,.3); s.right(c,t,g=dict(arms=.8*bool(G),cheer=.9*q,jump=.12*abs(math.sin(t*9))*q,look=(-.8,.5)),m=dict(point=.9),bob=dict(gulp=eat,tools=1.-eat,look=(-1.,-.2)),cnt=False); s.count(c,t,n); q and confetti(c,t,td+.05,1.,9,110)
    def do_why(s,c,t,a,b,_):
        """the USA and Poland"""
        t1=W("l5","Poland",-.08); t2=AT["l7"]-.05; t3=W("l7","So every",-.05); t4=W("l7","As long",-.05); G=talking(t,"G",.02,.3); s.table0(c,t,.9); rail(c,20,1346,24); s.right(c,t,g=dict(shock=.6*bool(G),mood=.2,arms=.6*bool(G),look=(-.8,.5),brow=-.5*(t<t2)),m=dict(point=.9),cnt=False); UD=["ketchup","milk","blueberries","star"]; PD=["ketchup","milk"]; XU,XP=362.,1004.
        # two dishes are served for both: red, then milk, then blueberries only for the USA
        ser=[(t3+.55,"ketchup",True),(t3+1.75,"milk",True),(t4-.05,"blueberries",False)]; gU=gP=1.; bite=None
        for q,d,both in ser:
            v=t-q
            if 0<=v<1.05: z=1-min(1.,max(0.,v/.28)) if v<.60 else min(1.,max(0.,(v-.72)/.25)); gU=z; gP=z if both else 1.; bite=(d,v,both)
        k0=pop(t,a+.05,.22,.3); kp=pop(t,t1,.22,.3)
        k0>0 and (cloth(c,"us",XU,400,560*k0*max(.02,gU),t,.02,min(1.,gU*3)),s.lab(c,"USA",XU,160,76,"#FFFFFF",k0)); kp>0 and (cloth(c,"pl",XP,400,560*kp*max(.02,gP),t,.02,min(1.,gP*3)),s.lab(c,"POLAND",XP,160,76,"#FFFFFF",kp)); t<t1 and k0>.5 and s.lab(c,"WHY NOT?",XP,400,110,GOLD,k0)
        tw_=[W("l7","red and",-.05),W("l7","white, and",-.05)]; tu=[W("l7","red and",-.05,1),W("l7","white, too",-.05),W("l7","blue",-.05),W("l7","stars",-.05)]
        for D,X,T_ in((PD,XP,tw_),(UD,XU,tu)):
            for j,(d,q) in enumerate(zip(D,T_)):
                if t<q: continue
                x=X+(j-(len(D)-1)/2)*142; k=pop(t,q,.2,.4); act=bite and bite[0]==d and bite[1]<.60; rr(c,x-64*k,716-64*k,128*k,128*k,26*k,"#FFF6E2" if act else "#26305F",1.); rr(c,x-64*k,716-64*k,128*k,128*k,26*k,GOLD if act else "#9FB0FF",.95,5.); icon(c,d,x,716,106*k); text(c,MEANS[d],x,816,27,"#FFFFFF",k if k<1 else 1,900)
        if bite and bite[1]<.60: s.lab(c,"CHOMP!",XU,400,100,RED,pop(bite[1],.18,.15,.4)); bite[2] and s.lab(c,"CHOMP!",XP,400,100,RED,pop(bite[1],.18,.15,.4))
        t>=W("l7","nothing else",-.05) and t<t3 and s.lab(c,"NOTHING ELSE",XP,930,52,GOLD,pop(t,W("l7","nothing else",-.05),.2,.3)); t3<=t<t4 and s.lab(c,"WHAT EATS POLAND ALSO EATS THE USA",685,960,58,GOLD,pop(t,t3,.2,.3)); t>=W("l7","Poland is",-.05) and s.lab(c,"POLAND IS ALWAYS STILL THERE",685,960,62,GOLD,pop(t,W("l7","Poland is",-.05),.2,.3))
    def do_same(s,c,t,a,b,_):
        N=("pl","id","mc","at","pe","qa","bh","lv"); t0=W("l9","They all",-.05); ws=[a+.05]+[W("l9",w,-.08) for w in("Indonesia","Monaco","Austria","Peru")]+[t0+.15*j for j in range(3)]; G=talking(t,"G",.02,.3); s.table0(c,t,.9); rail(c,20,1346,24); s.right(c,t,g=dict(cheer=.9*(t<AT["l9"]),arms=.8*bool(G),mood=1. if t<AT["l9"] else -.5,look=(-.8,.5)),m=dict(point=.9),cnt=False)
        u=ease((t-AT["l9"]+.1)/.35)
        if u<1: x_,y_,w_=683+(196-683)*u,560+(330-560)*u,820+(284-820)*u; cloth(c,"pl",x_,y_,w_,t,.02); u<.3 and big(c,"POLAND WINS?",683,160,104,t,a+.1,AT["l9"],GOLD,900,.2,out=20)
        for j,(q,z) in enumerate(zip(N,ws)):
            X=196+326*(j%4); Y=330+300*(j//4); k=pop(t,z,.22,.35) if j else float(u>=1); k>0 and (cloth(c,q,X,Y,284*k,t+j,.02),s.lab(c,UP9[IX9[q]],X,Y+138,42,"#FFFFFF",k))
        if t>=t0: s.lab(c,"ALL 8 TASTE THE SAME",685,1006,66,GOLD,pop(t,t0+.3,.2,.3) if t>=t0+.3 else 0.); s.chips(c,["ketchup","milk"],685,880,150,t,W("l9","just red",-.05),.25,gap=1.35)
    def do_taste(s,c,t,a,b,_):
        w0=W("l10","some flags",-.05)
        if t<w0: return s.do_same(c,t,st("same")[0],a+9,_)
        I=[("fi","gr","Finland"),("ee","bw","Estonia"),("us","kp","The USA")]; s.table0(c,t,.9); rail(c,20,1346,24); s.right(c,t,m=dict(point=.9),g=dict(look=(-.8,.5)),bob=dict(look=(-1.,-.3)),cnt=False); u=ease((t-W("l10","Finland",-.45))/.35); s.lab(c,"THE SAME TASTE",685,585+(176-585)*u,140+(80-140)*u,GOLD,pop(t,w0,.2,.3))
        for j,(p,q,w) in enumerate(I):
            t0=W("l10",w,-.08); t1=W("l10",{"fi":"Greece","ee":"Botswana","us":"North Korea"}[p],-.08); Y=366+272*j; D=[d for d in DISHO if d in FE[p]]; k=pop(t,t0,.22,.3); k2=pop(t,t1,.22,.3); k>0 and (cloth(c,p,196,Y,272*k,t+j,.02),s.lab(c,UP9[IX9[p]],196,Y+128,38,"#FFFFFF",k)); k2>0 and (cloth(c,q,1174,Y,272*k2,t+j+.5,.02),s.lab(c,UP9[IX9[q]],1174,Y+128,38,"#FFFFFF",k2)); assert FE[p]==FE[q]; k2>0 and s.chips(c,D,685,Y-8,132,t,t1+.1,.08); k2>0 and [s.lab(c,MEANS[d],685+(i-(len(D)-1)/2)*132*1.06,Y+84,24,"#FFFFFF",pop(t,t1+.1+.08*i,.18,.3)) for i,d in enumerate(D)]
    # ------------------------------------------------------------------ all flags, the end
    def do_table(s,c,t,a,b,_):
        """three pages: who can win, and who is in the way"""
        s.sky(c,t); d=(b-a)/3; p=min(2,int((t-a)/d)); u=t-a-p*d; s.put(c,s.flat(("page",p),1920,1080,lambda g:s.page(g,p)),0,26*(1-ease(u/.22)),min(1.,u/.18+.35))
        s.lab(c,"CAN YOUR FLAG WIN?",560,40,54,GOLD,1.); c.drawCircle(1012,40,15,P(GREEN)); text(c,"YES",1038,51,32,"#FFFFFF",1,800,"l"); c.drawCircle(1160,40,15,P(CYAN)); text(c,"SAME TASTE AS",1186,51,32,"#FFFFFF",1,800,"l"); c.drawCircle(1506,40,15,P(RED)); text(c,"ALWAYS BEATEN BY",1532,51,32,"#FFFFFF",1,800,"l"); c.drawRect(skia.Rect.MakeXYWH(0,1074,1920*(1-min(1.,u/d)),6),P(GOLD,.9))
    def page(s,g,p):
        cw,rh=1888/5,76.
        for j,i in enumerate(PAGES[p]):
            q,r=divmod(j,13); x=16+q*cw; y=84+r*rh; k,o=RU.why(CC9[i]); col={"win":GREEN,"twin":CYAN,"way":RED}[k]; rr(g,x+4,y+3,cw-8,rh-7,12,"#145C38" if k=="win" else "#0E1644",.95); rr(g,x+4,y+3,cw-8,rh-7,12,col,.85 if k=="win" else .30,2.5); small14(g,i,x+50,y+rh/2-1,76); f=fit(UP9[i],25,900,cw-116); text(g,UP9[i],x+98,y+32,f,"#FFFFFF",1,900,"l")
            if k=="win": text(g,"CAN WIN!",x+98,y+60,23,GREEN,1,900,"l")
            else: small14(g,IX9[o],x+118,y+52,36); text(g,UP9[IX9[o]],x+144,y+60,fit(UP9[IX9[o]],20,800,cw-160),col if k=="twin" else "#FF9AA4",1,800,"l")
    def jaws(s,c,t):
        """his teeth close on the camera"""
        u=(t-JAW+.16)/.16
        if u<=0: return
        u=min(1.,u)**2; H=540*u+6*math.sin(t*60)*(u>=1)*max(0.,1-(t-JAW)/.25)
        for sg in(-1,1):
            c.save(); c.translate(0,540+sg*(540-H)+sg*0); c.scale(1,sg); c.drawRect(skia.Rect.MakeLTRB(0,0,1920,1100),lg(0,0,0,560,("#7A1020",0),("#2A0410",1))); [rr(c,20+j*236,-26 if u>=1 else -4,222,250,44,"#FFFDF2") or rr(c,20+j*236,150,222,74,30,"#E7D9B8",.55) for j in range(8)]; c.restore()
        c.drawRect(skia.Rect.MakeWH(1920,1080),P("#05010A",min(1.,max(0.,(t-JAW-.16)/.34))))
    def do_save(s,c,t,a,b,_):
        """a new dish; he comes closer"""
        t1=W("n2","Invent",-.08); t2=AT["n3"]-.05; t3=AT["n4"]-.05; tz=W("n4","Or he",-.05); s.sky(c,t); k=pop(t,a+.05,.24,.2); z=ease((t-tz)/2.2)**1.6; B=lips(t,"B"); R=150+1500*z; X,Y=1480-520*z,500+60*z
        c.save(); c.translate(470-900*ease((t-tz)/.6),560); c.rotate(-1.5+.6*math.sin(t*1.5)); c.scale(k,k); w,h=840,820; rr(c,-w/2+10,-h/2+16,w,h,34,"#02040F",.55); rr(c,-w/2,-h/2,w,h,34,"#FFF6E2"); rr(c,-w/2+15,-h/2+15,w-30,h-30,25,"#D8281C",.85,4.); text(c,"DISH NUMBER 15",0,-h/2+104,70,"#1A1030",1,900); c.drawLine(-320,-190,320,-190,P("#1A1030",.25,4))
        t>=t1 and [(icon15(c,n,-270,-112+154*j,108*pop(t,t1+.35+.45*j,.2,.4)),t>=t1+.35+.45*j and (text(c,nm,-180,-118+154*j,42,"#1A1030",1,900,"l"),text(c,"= "+mn+"?",-180,-68+154*j,42,"#D8281C",1,900,"l"))) for j,(n,nm,mn) in enumerate((("pizza","PIZZA","TRIANGLES"),("bacon","BACON","STRIPES"),("donut","COOKIES","CIRCLES")))]
        t>=W("n2","write it",-.05) and (rr(c,-330,304,660,78,24,"#D8281C",pop(t,W("n2","write it",-.05),.2,0)),text(c,"YOUR IDEA IN THE COMMENTS!",0,357,38,"#FFFFFF",1,900)); c.restore()
        g=min(1.3,1.35*ease((t-tz-.5)/1.3)); bob(c,X,Y,R,t,say=B,look=(-.7,-.1) if t<tz else (0.,0.),gulp=g,tools=1. if t<tz else 0.,brow=.15+.5*(t>=tz),smile=1.); t<tz+.8 and bib(c,X,Y-.06*R,R,t); q=talking(t,"B",.02,.3); q and bub14(c,"Something sweet,|please.",1560,1510,Y-R*1.22,46,1.,pop(t,t2,.16,.3))
        v=ease((t-tz)/.5); G=lips(t,"G"); M=lips(t,"M"); gut(c,1180+0*v,1072+420*v,230,t,say=G,mood=1.,look=(.4,.5),arms=.8*(G>.1)); cap14(c,1180,1072+420*v,230,t); mth(c,1770,1072+420*v,230,t,say=M,look=(-.4,.4),point=.8); hand14(c,1770,1072+420*v,230,t,.8); big(c,"SUBSCRIBE!",1480,112,112,t,t3,tz+.25,RED,900,.18,-2,out=22); s.jaws(c,t)
JAW=END-.62
DISHO=["cheese","veggies","ketchup","blueberries","milk","licorice","orange","star","cross","moon","sun","meat","salad","knife"]
def icon15(c,n,x,y,s_):
    if s_<=2: return
    c.save(); c.translate(x,y); c.scale(s_,s_)
    if n=="pizza": p=skia.Path().moveTo(0,.46).lineTo(-.40,-.28).quadTo(0,-.46,.40,-.28).close(); body(c,p,lg(0,-.4,0,.4,("#FFD65A",0),("#FFB52E",1)),.034); q=skia.Path().moveTo(-.40,-.28).quadTo(0,-.46,.40,-.28); c.drawPath(q,P("#3A1A08",1,.17)); c.drawPath(q,P("#D08A3C",1,.11)); [(c.drawCircle(X,Y,.085,P("#8E1F14")),c.drawCircle(X,Y,.068,P("#E2402C"))) for X,Y in((-.13,-.14),(.15,-.10),(.0,.14))]
    elif n=="bacon": p=skia.Path().moveTo(-.44,-.14).cubicTo(-.25,-.34,-.12,.06,.05,-.14).cubicTo(.20,-.30,.30,-.02,.44,-.16).lineTo(.44,.18).cubicTo(.30,.32,.20,.04,.05,.20).cubicTo(-.12,.40,-.25,.0,-.44,.20).close(); body(c,p,lg(0,-.3,0,.3,("#E8503C",0),("#B92A1E",1)),.034); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); [c.drawPath(skia.Path().moveTo(-.46,-.14+dy).cubicTo(-.25,-.34+dy,-.12,.06+dy,.05,-.14+dy).cubicTo(.20,-.30+dy,.30,-.02+dy,.46,-.16+dy),P("#FFD9B0",1,.05)) for dy in(.10,.24)]; c.restore()
    else: o=oval(0,0,.42,.42); body(c,o,rg_(-.12,-.15,.6,("#F6CF8A",0),("#D9964A",.7),("#B46E28",1)),.034); [c.drawCircle(X,Y,.062,P("#4A220C")) for X,Y in((-.18,-.14),(.12,-.22),(.22,.06),(-.05,.06),(-.22,.16),(.06,.25),(-.02,-.30))]
    c.restore()
