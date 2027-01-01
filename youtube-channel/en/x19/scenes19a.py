"""x19, first part: the hook, the rule, the row of 195 balls"""
from row19 import *
HK_=["ca","ar","es","kr","co","it","za","fr","gb","th","de","tr","vn","ph","eg","jp","mx","ru","br","id","us"]; HT=[.25+a for a,_ in words.notes("hook")[0]]
def sil(c,n,x,y,R,t,a=1.,eyes=True,col="#141C4A"):
    """the shadow of a hungry crowd, only its eyes can be seen"""
    p=skia.Paint(AntiAlias=True,ColorFilter=skia.ColorFilters.Blend(skia.Color(*[int(col[i:i+2],16) for i in(1,3,5)],int(255*a)),skia.BlendMode.kSrcIn)); c.saveLayer(None,p); thing(c,n,x,y,R,t,0.); c.restore()
    if eyes:
        k=R/100
        for X,Y in((4,-46),(45,-43)): bl=(t+n*.7)%2.9<.12; c.drawCircle(x+X*k,y+Y*k,17*k*(1 if not bl else .0),P("#FFFFFF",a)) if not bl else c.drawLine(x+(X-15)*k,y+Y*k,x+(X+15)*k,y+Y*k,P("#FFFFFF",a,4*k)); bl or c.drawCircle(x+(X+6)*k,y+Y*k,8.5*k,P("#10142E",a))
def rays(c,t,x,y,c0,c1,a=1.,n=18): c.drawRect(skia.Rect.MakeWH(1920,1080),P(c0,a)); [pol(c,[(x,y),(x+2400*math.cos(w),y+2400*math.sin(w)),(x+2400*math.cos(w+PI/n),y+2400*math.sin(w+PI/n))],c1,a) for w in [i*2*PI/n+t*.05 for i in range(n)]]
class SceneA(Row19):
    def setup(s): super().setup(); s.H=Run(9,HK_+["cn","in"],list(zip(HT,HK_)),0.,st("hook")[1],None,None,182.,start=-RK["ca"]-1.12*RT[9]); s.H.T0=-.3
    # --- 1 ----------------------------------------------------------------------------------------------------------------------
    def do_hook(s,c,t,a,b):
        r=s.H; t2=W("a2","United",-.10); eat=HT[-1]; near=eat-.9<t<eat; xe,y,R=s.stage(c,t,r,area=False); k=sum(z<=t for z in HT); u=1+.20*math.sin(PI*min(1.,(t-t2)/.25)) if t>t2 else 1.
        big(c,"THIS YOUTUBE CHANNEL IS BIGGER THAN",900,58,54,t,-1.,b,"#FFFFFF",out=12); c.save(); c.translate(900,160); c.scale(u,u); text(c,"YOUR COUNTRY?" if t<t2 else "THE UNITED STATES",0,42,118 if t<t2 else 100,GOLD,1,900,out=20); c.restore()
        u=pop(t,.35,.2,.15); u>0 and (c.save(),c.translate(900,250),c.scale(u,u),rr(c,-250,-27,500,54,27,"#0A1030",.80),text(c,"533 MILLION SUBSCRIBERS",0,12,33,"#FFFFFF",1,800),c.restore())
        s.dash(c,t,195,list(zip(HT,HK_)),tt="EATEN BY ONE YOUTUBE CHANNEL",names=0.); s.crew(c,t,gk_=dict(mood=-.6,shock=.5 if t>1. else .8))
    # --- 2 the rule ---------------------------------------------------------------------------------------------------------------
    def do_title(s,c,t,a,b):
        q=W("a4","Eleven",-.12)
        if t<q: s.rule(c,t,a,q)
        else: s.eleven(c,t,q,b)
        s.talk(c,t)
    def rule(s,c,t,a,b):
        rays(c,t,960,470,"#1B2A78","#22358F"); big(c,"THE RULE",960,84,96,t,W("a3","rule",-.1),b,GOLD,out=16); R=118.
        for j,(x0,col,tx,sub) in enumerate(((70,RED,"EATEN","the crowd is bigger"),(985,GREEN,"SAVED","the country is bigger"))):
            u=pop(t,a+.25+.28*j,.25,.12)
            if u<=0: continue
            w,h=865.,560.; c.save(); c.translate(x0+w/2,160+h/2); c.scale(u,u); c.translate(-w/2,-h/2); rr(c,0,0,w,h,36,"#0B1238",.92); rr(c,0,0,w,h,36,col,1,6); g=430.; c.drawLine(40,g,w-40,g,P("#FFFFFF",.35,4)); P_=1.7; v=((t-a)%P_)/P_
            if j==0:
                hit=.52; x=170+ (ease(v/hit) if v<hit else 1)*330; r0=R*RK["is"]/RT[4]; m=ease(v/.3)*(1-ease((v-hit+.05)/.05)) if v<hit else 0.; gone=v>=hit; ky=R/100
                def prey(g_,x=x): z=max(0.,(v-hit+.16)/.16); k=1-.35*z; (not gone and z>0) and ball(g_,IX9["is"],(640+(x+45-640)*z-x)/ky,(g-r0+(-20)*z-(g-R))/ky,r0*k/ky,t,fear=1.,mood=-1,look=(-1,.2))
                if not gone and v<hit-.16: ball(c,IX9["is"],640,g-r0,r0,t,fear=.9,mood=-1,look=(-1,.3))
                thing(c,4,x,g-R,R,t,m=m,prey=prey)
                if gone: [crumb18(c,x+70+260*k_*(v-hit)*2.2,g-R-120*z_*math.sin((v-hit)*6)+500*(v-hit)**2,6+5*z_,("#FFFFFF","#02529C","#DC1E35")[i%3],i*40+t*300) for i,(k_,z_) in enumerate(rnd(77,10,(-.6,1),(.2,1)))]
            else:
                hit=.48; x=150+(ease(v/hit) if v<hit else 1-.28*ease((v-hit)/.3))*138; r1=R*RK["nz"]/RT[4]; ball(c,IX9["nz"],602+(9*math.exp(-8*(v-hit))*math.sin((v-hit)*50) if v>hit else 0),g-r1,r1,t,mood=1.,look=(-1,.3),say=.4*(v>hit)*(v<.8)); thing(c,4,x,g-R,R,t,m=ease(v/.3)*.8 if v<hit-.04 else 0.,sx=1-.14*math.exp(-9*(v-hit))*math.cos(28*(v-hit)) if v>hit else 1.)
                0<=v-hit<.28 and s.pow_(c,x+R+6,g-R*.95,(v-hit)/.28,.8)
            text(c,tx,w/2,h-62,76,col,1,900); text(c,sub,w/2,h-22,32,"#C9D2FF",1,800); c.restore()
    def eleven(s,c,t,a,b):
        rays(c,t,960,760,"#2B1459","#341C6C"); c.drawRect(skia.Rect.MakeLTRB(0,760,1920,1080),lg(0,760,0,1080,"#4C2C8F","#1B0F3D")); t2=W("a4","Every",-.1); t3=W("a4","Who",-.1); big(c,"11 ROUNDS",960,96,112,t,a+.05,t3,"#FFFFFF",out=18); big(c,"EVERY ROUND, A BIGGER CROWD",960,196,58,t,t2,t3,GOLD,out=12); big(c,"WHO SURVIVES?",960,130,140,t,t3,b,GOLD,out=22)
        X=[]; x=0.; RS_=[26+7.2*i+.30*i*i for i in range(11)]
        for i,R in enumerate(RS_): x+=R*1.03+(RS_[i-1]*1.03 if i else 0); X.append(x)
        k=(1850-RS_[0]-RS_[-1])/(X[-1]-X[0])
        for i in reversed(range(11)):
            z=t-a-.10-.11*i
            if z<0: continue
            R=RS_[i]*min(1.,k); y=760-R-560*max(0.,1-z/.25)**2-(.35*R*abs(math.sin((t-t3)*7-i*.5)) if t>t3 else 0); xx=35+RS_[0]+(X[i]-X[0])*k; sil(c,i,xx,y,R,t,1.,True,"#0D1030"); text(c,str(i+1),xx,800,26,GOLD,1,900)
    # --- 3 the row ------------------------------------------------------------------------------------------------------------------
    def do_line(s,c,t,a,b):
        t1=W("b2","So",-.15); t2=W("b3","Find",-.15)
        if t<t1: s.gather(c,t,a,t1)
        elif t<t2: s.maps(c,t,t1,t2)
        else: s.find(c,t,t2,b)
        s.talk(c,t,gk_=dict(cheer=.7) if t2<t<W("b3","I take") else {})
    def gather(s,c,t,a,b):
        """people run together and become three balls; one dot = one million people"""
        draw(c,0,(t-a)*40,t); tm=W("b1","More",-.1); big(c,"195 COUNTRIES, TURNED INTO BALLS",960,66,64,t,a+.1,b,"#FFFFFF",out=13); big(c,"MORE PEOPLE = BIGGER BALL",960,158,72,t,tm,b,GOLD,out=15); u=pop(t,a+.5,.25,.1); u>0 and (rr(c,1480,232,420,54,27,"#0A1030",.78*min(1.,u)),c.drawCircle(1512,259,9,P("#FFC83D",min(1.,u))),text(c,"= 1 MILLION PEOPLE",1704,271,32,"#FFFFFF",min(1.,u),800))
        for j,(q,x) in enumerate((("it",330),("eg",820),("us",1420))):
            n=round(AREA[q]/1e6); k=205/math.sqrt(AREA["us"]/1e6); K=cols(q); T0=a+.30+.16*j; L=rnd(1990+j,n,(0,1),(0,1),(.5,1.)); got=0; fl=[]
            for i,(p,w,v) in enumerate(L):
                ta=T0+.55+2.6*(i/n)**.85; z=(t-(ta-.75*v))/(.75*v)
                if z>=1: got+=1
                elif z>0: fl.append((p,w,z,i))
            r=k*math.sqrt(max(.01,got)); y=G-r
            for p,w,z,i in fl: sx_=x+(-1 if p<.5 else 1)*(620+500*w); sy_=-60+900*((w*7.31)%1); e_=ease(z); X=sx_+(x-sx_)*e_+36*math.sin(z*9+i)*(1-z); Y=min(G-6.,sy_+(y-sy_)*e_+30*math.cos(z*7+i)*(1-z)); c.drawCircle(X,Y,7.5,P(K[i%len(K)])); c.drawCircle(X,Y,7.5,P("#0A1030",.35,1.5))
            if r>7: ball(c,IX9[q],x,y+1.5*math.sin(t*30)*(got<n),r,t,mood=1.,look=(.3*math.sin(t*2+j),-.2)); text(c,f"{got} MILLION",x,G+34,min(34.,2.3*r/6),"#FFFFFF",1,900,out=6); got==n and s.label(c,q,x,G,r,1.,area=False)
    def maps(s,c,t,a,b):
        """three countries as large as their land, then as large as their people"""
        draw(c,0,(t-a)*30+900,t); Rg=930.; tm=W("b2","Mongolia",-.2); tb=W("b2","Bangladesh",-.2); tr=W("b2","Russia",-.2); k=186/RK["bd"]
        for j,(q,x,t0) in enumerate((("mn",300,tm+.10),("ru",930,tb-.35),("bd",1560,tb-.05))):
            i=IX9[q]; u=ease((t-a-.05-.07*j)/.3); v=ease((t-t0)/.62); r=RK[q]*k
            if u<=0: continue
            _,w,h,_,_=s.cutout(i,Rg); ym=470.; yb=G-r
            if v<1: c.save(); c.translate(x,ym+(yb-ym)*v); c.rotate(360*v*v); s.drawcut(c,i,Rg,0,0,(1-v)*u+.02,1.); c.restore(); v<=0 and text(c,NM18[q],x,ym+h/2+54,40,"#FFFFFF",u,900,out=8)
            if v>.25: z=ease((v-.25)/.75); ball(c,i,x,yb-60*math.sin(PI*min(1,z)),max(3.,r*z),t,roll=9*(1-v),mood=1.,look=(0,-.2))
            if v>=1: z=min(1.,(t-t0-.62)*5); text(c,NM18[q],x,G-2*r-18,40,"#FFFFFF",z,900,out=8); text(c,short(AREA[q]),x,G+38,36,GOLD,z,900,out=7)
        big(c,"HUGE LAND, TINY BALL!",960,92,84,t,tm,tb,"#FFFFFF",out=15); big(c,"BANGLADESH > RUSSIA",960,92,90,t,tr,b,GOLD,out=16)
    def find(s,c,t,a,b):
        rays(c,t,960,500,"#0E1A52","#122163"); big(c,"FIND YOUR COUNTRY",960,46,62,t,a+.05,b,GOLD,out=13); big(c,"SAY IT OUT LOUD!",1210,966,84,t,Z_("b3")+.32,b,"#FFFFFF",out=16,rot=-3); pk=W("b3","Iceland")
        for m,i in enumerate(ALPH9):
            cc,rw=m%13,m//13; x=78+cc*146.5; y=112+rw*48.; u=pop(t,a+.02*rw+.006*cc,.18,.2)
            if u<=0: continue
            q=CC9[i]; me=q=="is" and t>pk; me and rr(c,x-70,y-23,142,46,10,GOLD,.9); cardf(c,q,x-44,y,48*u,1.,sh=False,h=34*u); nm=SHORT9.get(NM9[i],NM9[i]); z=min(18.,86/(tw(nm,100,700)/100)); text(c,nm,x-14+min(86.,tw(nm,z,700))/2,y+6,z,"#15204A" if me else "#FFFFFF",u,700)
