"""x18, first part: the hook, the rule, the row of 195 balls"""
from row18 import *
HK_=["sg","kn","mv","mt","gd","vc","bb","ag","sc","pw","ad","lc","fm","to","dm","mh","li","sm","tv","nr","mc","va"]; HT=[.30+a for a,_ in words.notes("hook")[0]]
def sil(c,n,x,y,R,t,a=1.,eyes=True,col="#141C4A"):
    """the shadow of a hungry thing, only its eyes can be seen"""
    p=skia.Paint(AntiAlias=True,ColorFilter=skia.ColorFilters.Blend(skia.Color(*[int(col[i:i+2],16) for i in(1,3,5)],int(255*a)),skia.BlendMode.kSrcIn)); c.saveLayer(None,p); thing(c,n,x,y,R,t,0.); c.restore()
    if eyes:
        k=R/100
        for X,Y in((4,-46),(45,-43)): bl=(t+n*.7)%2.9<.12; c.drawCircle(x+X*k,y+Y*k,17*k*(1 if not bl else .0),P("#FFFFFF",a)) if not bl else c.drawLine(x+(X-15)*k,y+Y*k,x+(X+15)*k,y+Y*k,P("#FFFFFF",a,4*k)); bl or c.drawCircle(x+(X+6)*k,y+Y*k,8.5*k,P("#10142E",a))
def rays(c,t,x,y,c0,c1,a=1.,n=18): c.drawRect(skia.Rect.MakeWH(1920,1080),P(c0,a)); [pol(c,[(x,y),(x+2400*math.cos(w),y+2400*math.sin(w)),(x+2400*math.cos(w+PI/n),y+2400*math.sin(w+PI/n))],c1,a) for w in [i*2*PI/n+t*.05 for i in range(n)]]
def building(c,x,y,h,fl=16,t=0.):
    """a house with fl floors; the middle of its foot at x,y"""
    w=h*.42; rr(c,x-w/2,y-h,w,h,h*.012,"#E8A15B"); rr(c,x-w/2,y-h,w*.16,h,h*.012,"#C97F3D"); rr(c,x-w*.56,y-h-h*.018,w*1.12,h*.03,h*.01,"#8A4E22")
    for f in range(fl):
        Y=y-h+h*(f+.24)/fl
        for j in range(5): rr(c,x-w*.36+j*w*.17,Y,w*.11,h*.52/fl,h*.004,"#FFF2B8" if (f*3+j*5)%7<3 else "#4F7FA8")
    rr(c,x-w*.07,y-h*.8/fl,w*.2,h*.8/fl,2,"#5A2E14")
class SceneA(Row18):
    def setup(s):
        super().setup(); rest=ROW[22:40]; s.H=Run(3,HK_+rest,list(zip(HT,HK_)),0.,st("hook")[1],None,None,178.,start=-RK["sg"]-1.10*RT[3]); s.H.T0=-.3
        # the way along the row: kilometer and pixels per kilometer as a function of 0…194
        X=[0.]; [X.append(X[-1]+2*math.sqrt(RK[a]*RK[b])+.10*(RK[a]+RK[b])) for a,b in zip(ROW,ROW[1:])]; s.RX=X
    # --- 1 ----------------------------------------------------------------------------------------------------------------------
    def do_hook(s,c,t,a,b):
        r=s.H; xe,y,R=s.stage(c,t,r,area=False); t1=W("a1","This",-.1); t2=W("a1","twenty",-.10); big(c,"THIS AIRPORT IS BIGGER THAN",900,58,54,t,-1.,b,"#FFFFFF",out=12); k=sum(z<=t for z in HT); u=1+.20*math.exp(-9*(t-HT[k-1])) if k else 1.
        u=1. if t<t2 else 1+.20*math.sin(PI*min(1.,(t-t2)/.25)); c.save(); c.translate(900,160); c.scale(u,u); text(c,"YOUR COUNTRY?" if t<t2 else "22 COUNTRIES",0,42,118,GOLD,1,900,out=20); c.restore(); s.dash(c,t,195,list(zip(HT,HK_)),tt="EATEN BY ONE AIRPORT",names=0.); s.crew(c,t,gk_=dict(mood=-.6,shock=.5 if t>1. else .8))
    # --- 2 the rule ---------------------------------------------------------------------------------------------------------------
    def do_title(s,c,t,a,b):
        q=W("a4","Fourteen",-.12)
        if t<q: s.rule(c,t,a,q)
        else: s.fourteen(c,t,q,b)
        s.talk(c,t)
    def rule(s,c,t,a,b):
        rays(c,t,960,470,"#1B2A78","#22358F"); big(c,"THE RULE",960,84,96,t,W("a3","rule",-.1),b,GOLD,out=16); R=118.; t1=W("a3","bigger",-.15); t2=W("a3","your country gets",-.1)
        for j,(x0,col,q,tx,sub) in enumerate(((70,RED,"mt","EATEN","the thing is bigger"),(985,GREEN,"is","SAVED","the country is bigger"))):
            u=pop(t,a+.25+.28*j,.25,.12)
            if u<=0: continue
            w,h=865.,560.; c.save(); c.translate(x0+w/2,160+h/2); c.scale(u,u); c.translate(-w/2,-h/2); rr(c,0,0,w,h,36,"#0B1238",.92); rr(c,0,0,w,h,36,col,1,6); g=430.; c.drawLine(40,g,w-40,g,P("#FFFFFF",.35,4)); P_=1.7; v=((t-a)%P_)/P_
            if j==0:
                hit=.52; x=170+ (ease(v/hit) if v<hit else 1)*330; r0=66.; m=ease(v/.3)*(1-ease((v-hit+.05)/.05)) if v<hit else 0.; gone=v>=hit
                def prey(g_,x=x): z=max(0.,(v-hit+.16)/.16); k=1-.45*z; (not gone and z>0) and ball(g_,IX9["mt"],(640+(x+45-640)*z-x)/1.18,(g-r0+(-20)*z-(g-R))/1.18,r0*k/1.18,t,fear=1.,mood=-1,look=(-1,.2))
                if not gone and v<hit-.16: ball(c,IX9["mt"],640,g-r0,r0,t,fear=.9,mood=-1,look=(-1,.3))
                thing(c,3,x,g-R,R,t,m=m,prey=prey)
                if gone: [crumb18(c,x+70+260*k_*(v-hit)*2.2,g-R-120*z_*math.sin((v-hit)*6)+500*(v-hit)**2,6+5*z_,("#FFFFFF","#CF142B")[i%2],i*40+t*300) for i,(k_,z_) in enumerate(rnd(77,10,(-.6,1),(.2,1)))]
            else:
                hit=.48; x=150+(ease(v/hit) if v<hit else 1-.28*ease((v-hit)/.3))*150; r1=172.; X=x; ball(c,IX9["is"],590+(9*math.exp(-8*(v-hit))*math.sin((v-hit)*50) if v>hit else 0),g-r1,r1,t,mood=1.,look=(-1,.3),say=.4*(v>hit)*(v<.8)); thing(c,3,X,g-R,R,t,m=ease(v/.3)*.8 if v<hit-.04 else 0.,sx=1-.14*math.exp(-9*(v-hit))*math.cos(28*(v-hit)) if v>hit else 1.,look=(.9,0) if v<hit else (math.cos(t*9),math.sin(t*9)))
                0<=v-hit<.28 and s.pow_(c,X+R+6,g-R*.95,(v-hit)/.28,.8)
            text(c,tx,w/2,h-62,76,col if t>=(t1 if j else t2) or 1 else "#FFFFFF",1,900); text(c,sub,w/2,h-22,32,"#C9D2FF",1,800); c.restore()
    def fourteen(s,c,t,a,b):
        rays(c,t,960,760,"#2B1459","#341C6C"); c.drawRect(skia.Rect.MakeLTRB(0,760,1920,1080),lg(0,760,0,1080,"#4C2C8F","#1B0F3D")); t2=W("a4","Every",-.1); t3=W("a4","Who",-.1); big(c,"14 ROUNDS",960,96,112,t,a+.05,t3,"#FFFFFF",out=18); big(c,"EVERY ROUND, SOMETHING BIGGER",960,196,58,t,t2,t3,GOLD,out=12); big(c,"WHO SURVIVES?",960,130,140,t,t3,b,GOLD,out=22)
        X=[]; x=0.; RS_=[24+5.2*i+.14*i*i for i in range(14)]
        for i,R in enumerate(RS_): x+=R*1.03+(RS_[i-1]*1.03 if i else 0); X.append(x)
        k=(1860-RS_[0]-RS_[-1])/(X[-1]-X[0])
        for i in reversed(range(14)):
            z=t-a-.10-.09*i
            if z<0: continue
            R=RS_[i]*min(1.,k); y=760-R-560*max(0.,1-z/.25)**2-(.35*R*abs(math.sin((t-t3)*7-i*.5)) if t>t3 else 0); xx=30+RS_[0]+(X[i]-X[0])*k; sil(c,i,xx,y,R,t,1.,True,"#0D1030"); text(c,str(i+1),xx,798,24,GOLD,1,900)
    # --- 3 the row ------------------------------------------------------------------------------------------------------------------
    def do_line(s,c,t,a,b):
        t1=W("b2","If",-.25); t2=W("b3","Find",-.15)
        if t<t1: s.roll(c,t,a,t1)
        elif t<t2: s.pea(c,t,t1,t2)
        else: s.find(c,t,t2,b)
        s.talk(c,t,gk_=dict(cheer=.7) if t2<t<W("b3","I take") else {})
    def roll(s,c,t,a,b):
        """three maps roll themselves up, all at one scale"""
        draw(c,0,(t-a)*40,t); Rg=1040.; km=Rg/6371.; big(c,"ALL COUNTRIES, ROLLED INTO BALLS",960,66,64,t,a+.1,b,"#FFFFFF",out=13); tm=W("b1","More",-.1); big(c,"MORE LAND = BIGGER BALL",960,158,72,t,tm,b,GOLD,out=15)
        for j,(q,x) in enumerate((("it",330),("eg",860),("ar",1440))):
            i=IX9[q]; u=ease((t-a-.35)/.35); v=ease((t-a-1.25-.42*j)/.75); r=RK[q]*km
            if u<=0: continue
            _,w,h,_,_=s.cutout(i,Rg); yb=G-r; ym=G-h/2-16
            if v<1: c.save(); c.translate(x,ym+(yb-ym)*v); c.rotate(540*v*v); k=(1-v)*u+.02; s.drawcut(c,i,Rg,0,0,k,1.); c.restore()
            if v>.25: z=ease((v-.25)/.75); ball(c,i,x,yb-60*math.sin(PI*min(1,z)),r*z,t,roll=9*(1-v),mood=1.,look=(0,-.2)); 
            if v>=1: s.label(c,q,x,G,r,min(1.,(t-a-2.-.42*j)*4))
    def pea(s,c,t,a,b):
        """from a pea to a house: the camera goes along the whole row"""
        t1=W("b2","Russia",-.45); u=(t-t1)/1.75; R0=150.; rv,rr_=RK["va"],RK["ru"]
        v=0. if u<=0 else ease(min(1.,u)); lo,hi=math.log(rv),math.log(rr_); k=math.exp(lo+(hi-lo)*v); tgt=R0+(200.-R0)*v; px=tgt/k; LR=s.__dict__.setdefault("_lr",np.log([RK[q] for q in ROW])); j=float(np.interp(math.log(k),LR,range(195))); i0=int(j); X=s.RX[i0]+((s.RX[min(194,i0+1)]-s.RX[i0])*(j-i0)); cx=820+220*v
        n=min(12,int(v*13)); draw(c,0 if v<.5 else 4,t*30+v*900,t)
        for i in range(194,-1,-1):
            q=ROW[i]; x=cx+(s.RX[i]-X)*px; R=RK[q]*px
            if x-R>1950 or x+R<-40 or R<2.2: continue
            ball(c,IX9[q],x,G-R,R,t,mood=1.,look=(0,-.1)); (u<=0 or u>=1) and s.label(c,q,x,G,R,1.,area=False)
        if u<=.35: z=1-max(0.,u)/.35; xp=cx-R0*2.5; c.save(); c.translate(xp,G); c.scale(z*pop(t,W("b2","pea",-.35),.25,.3)+1e-3,z*pop(t,W("b2","pea",-.35),.25,.3)+1e-3); c.drawCircle(0,-R0,R0,rg_(-50,-R0-60,R0*1.7,"#C9F58A","#6DBE3C","#2F7D22")); c.drawCircle(-52,-R0-62,26,P("#FFFFFF",.35)); text(c,"A PEA",0,-2*R0-22,40,"#FFFFFF",1,900,out=9); c.restore(); z>.5 and W("b2","pea")<t and big(c,"8 mm",xp,G-R0,54,t,W("b2","pea",-.1),t1+.3,"#FFFFFF",out=11)
        if u>.55: R=RK["ru"]*px; z=pop(t,W("b2","sixteen",-.30),.3,.15); xh=cx+R+190; c.save(); c.translate(xh,G); c.scale(1,max(.001,z)); building(c,0,0,2*R); c.restore(); big(c,"50 m",xh,G-2*R-52,56,t,W("b2","floor",-.1),b,GOLD,out=11); big(c,"16 FLOORS",xh,G+32,30,t,W("b2","floor",-.1),b,"#FFFFFF",out=8)
        big(c,"THE VATICAN = A PEA",960,80,80,t,W("b2","If",-.05),t1+.1,"#FFFFFF",out=15); big(c,"RUSSIA = A 16-FLOOR BUILDING",960,80,80,t,W("b2","Russia",.05),b,GOLD,out=15)
    def find(s,c,t,a,b):
        rays(c,t,960,500,"#0E1A52","#122163"); big(c,"FIND YOUR COUNTRY",960,46,62,t,a+.05,b,GOLD,out=13); big(c,"SAY IT OUT LOUD!",1210,966,84,t,Z_("b3")+.32,b,"#FFFFFF",out=16,rot=-3); pk=W("b3","Malta")
        for m,i in enumerate(ALPH9):
            cc,rw=m%13,m//13; x=78+cc*146.5; y=112+rw*48.; u=pop(t,a+.02*rw+.006*cc,.18,.2)
            if u<=0: continue
            q=CC9[i]; me=q=="mt" and t>pk; me and rr(c,x-70,y-23,142,46,10,GOLD,.9); cardf(c,q,x-44,y,48*u,1.,sh=False,h=34*u); nm=SHORT9.get(NM9[i],NM9[i]); z=min(18.,86/(tw(nm,100,700)/100)); text(c,nm,x-14+min(86.,tw(nm,z,700))/2,y+6,z,"#15204A" if me else "#FFFFFF",u,700)
