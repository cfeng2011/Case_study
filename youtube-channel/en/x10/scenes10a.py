"""x10, part 3a: opening, rules, round 1 (islands), round 2 (Canada, Hans Island, the USA)"""
from show10 import *
BIGBOB=dict(x=1590.,y=300.,R=118.); TO=(1590.,300.+.06*118.)
R2O=wave(2,1)+wave(2,2)+wave(2,3)
# --- opening: a small world of its own in which only the first rule counts ------------------------------------------------
DO=np.full(N9,1e9); _a=W("o1","deleted",.16); _q=[i for i in range(N9) if N0[i]<2 and CC9[i]!="ca"]; _rg=np.random.default_rng(3); [DO.__setitem__(i,_a+.9*_rg.random()) for i in _q]; DO[IX9["ca"]]=W("o2","Gone",.14); DO[IX9["us"]]=W("o3","Gone",.14)
V["usa"]=Glide([(-.5,-60,30,620),(W("o1","country"),-86,40,760),(AT["o2"],-97,52,830),(AT["o3"]-.2,-97,50,830),(W("o3","USA"),-99,43,900),(Z_("o3")+.3,-97,40,880),(Z_("o4"),-80,30,640)],.30)
# --- opening: everything in five seconds ------------------------------------------------------------------------------------
DW=np.full(N9,1e9); _t0,_t1=W("o5","One country",-.1),Z_("o5")+.1; _L=[]
for k,w,o in neigh.WAVES: _L+=[IX9[c] for c in _rg.permutation(o)]
for n,i in enumerate(_L): DW[i]=_t0+(_t1-_t0)*(n/194)**.80
V["find"]=Glide([(st("find")[0]-.5,-70,28,470),(_t0,-40,24,470),(_t0+(_t1-_t0)*.5,60,22,470),(_t1+.6,200,18,470)],.35)
ZH=IX9["ch"]; DH=np.full(N9,1e9); DH[ZH]=W("r5","gone",.05)
V["how"]=Glide([(st("how")[0]-.5,9.4,47.0,2600),(W("r4","Your neighbors"),9.3,46.9,4300),(Z_("r5"),9.3,47.0,4500)],.3)
V["picks"]=Glide([(st("picks")[0]-.3,10.5,51.,1900),(AT["r7"]-.35,10.5,51.,2150),(AT["r7"]+.35,62,41,1750),(Z_("r9")+1,63,41.3,1900)],.28)
V["ones"]=Glide([(st("ones")[0]-.4,0,44,900),(W("b2","Portugal"),-3,43,1150),(W("b2","Denmark"),8,54,1350),(W("b2","Ireland"),-3,54,1450),(W("b2","Gone",.5,2),-1,53,1450),(W("b3","Vatican",.1),11.5,43.2,2500),(W("b3","both"),12,42.8,2900),(W("b3","And Les",.15),24,-25,1150),(Z_("b3")+.2,25,-28,1250),(AT["b4"]+.2,-80,38,760),(AT["b5"]+.5,-95,52,830)],.20)
V["chain"]=Glide([(st("chain")[0]-.5,-96,52,820),(AT["b9"],-98,45,860),(W("b9","And it goes"),-100,40,840),(W("b9","Indonesia",-.15),120,0,900),(W("b9","Gone",.2),118,-2,1000),(W("b9","Malaysia",.1),108,4,1250),(Z_("b9")+.9,90,18,520)],.20)
def strip(c,t,t0,t1,tx,x,y,sz=60,col="#FFFFFF",bg="#0B1130",w=900):
    """a strip of words that jumps in"""
    if t0<=t<t1: k=pop(t,t0,.2,.2); c.save(); c.translate(x,y); c.scale(k,k); tag(c,tx,0,0,sz,col,min(1.,(t1-t)/.15),bg,w); c.restore()
class SceneA(Show10):
    def do_usa(s,c,t,a,b,al_):
        cam=V["usa"]; M,R=cam.M(t),cam.R(t); cn=count(t,DO); cx,cy=700.,600.; s.world(c,t,M,cx,cy,R,s.ground(t,DO,2,1.,cn)); s.badges(c,t,M,cx,cy,R,2,DO,cn,rmax=62.,floor={"ca":62.,"us":62.,"mx":30.},clip=(20,150,1262,1060)); O=[IX9["ca"],IX9["us"]]; s.eat(c,t,cam,cx,cy,DO,key="usa",to=TO,end=60.); s.bob_(c,t,DO,**BIGBOB); s.tags(c,t,O,cam,cx,cy,loud=("ca","us"),D=DO,tofly=False,f1=74.)
        t1=AT["o2"]-.05; big(c,"FEWER THAN 2 NEIGHBORS?",690,74,84,t,W("o1","fewer",-.05),t1,"#FFFFFF",out=12); big(c,"DELETED!",690,190,128,t,W("o1","deleted",-.03),t1,RED,out=16,rot=-3)
        strip(c,t,W("o2","only",-.05),AT["o3"]-.1,"CANADA: ONLY 1",690,70,64); strip(c,t,W("o3","only",-.05),AT["o4"]-.1,"USA: ONLY 1 LEFT",690,70,64)
        u=t-AT["o4"]+.25
        if u>0: y=1075+420*(1-ease(u/.28)); s.duo(c,t,250.,1e4,y,430.,False,dict(shock=1.,mood=-1.,brow=1.,look=(.9,.5),arms=1.)); s.says(c,t,380.,640.,54,16)
        t<.5 and c.drawRect(skia.Rect.MakeWH(1920,1080),P("#02030C",1-t/.5))
    def do_find(s,c,t,a,b,al_):
        q=W("o6","One hundred",-.25)
        if t<q:
            cam=V["find"]; M,R=cam.M(t),cam.R(t); cx,cy=690.,590.; cn=count(t,DW); s.world(c,t,M,cx,cy,R,s.ground(t,DW)); s.eat(c,t,cam,cx,cy,DW,key="find",to=TO,end=42.,slab=.6); s.bob_(c,t,DW,**BIGBOB,tools=.0); big(c,"CHAIN REACTION!",960,90,118,t,W("o5","chain",-.05),q,GOLD,out=14); L=int((DW>t).sum()); z=1+.05*math.sin(t*40)*(0<t-_t0<_t1-_t0); c.save(); c.translate(1590,720); c.scale(z,z); text(c,str(L),0,60,190,GOLD,1,900,out=14); text(c,"LEFT",0,140,70,"#FFFFFF",1,800,out=8); c.restore(); return
        K=ALPH9; G=s.places("wall",lambda: rows(K,20,150,1900,1066,kmax=8,fmax=60.,rf=.62,extra=1.25)); big(c,"HOW MANY NEIGHBORS DO YOU HAVE?",960,76,92,t,q+.02,col=GOLD)
        for i in K: x,y,R,tx_,by,f=G[i]; z=pop(t,q+.05+.35*(x/1920)+.10*(y/1080),.2,.25); z>0 and (small(c,i,x,y,R*z,.05*math.sin(t*1.3+i)),text(c,UP9[i],tx_,by,f*min(1.,z),"#FFFFFF",1,800,"l"),badge(c,tx_+tw(UP9[i],f,800)+f*.72,y,f*.50*min(1.,z),int(N0[i]),3 if N0[i]!=3 else 3))
    def fog(s,c,t,x,y,R,a=1.):
        """a planet that nobody may see yet"""
        for i in range(44):
            rg=np.random.default_rng(i+40); w=rg.uniform(0,2*PI)+t*rg.uniform(-.5,.5); r=R*rg.uniform(.10,1.05); q=R*rg.uniform(.40,.78); X,Y=x+r*math.cos(w),y+r*.82*math.sin(w); col=("#B86BFF","#FF7AD1","#6A7BFF","#FFB36B")[i%4]; c.drawCircle(X,Y,q,skia.Paint(AntiAlias=True,Shader=rad(X,Y,q,((col,.58*a,0),(col,.26*a,.55),(col,0,1)))))
        z=1+.06*math.sin(t*5); text(c,"?",x,y+.34*R*z*1.2,R*1.15*z,"#FFFFFF",a,900,out=R*.07)
    def do_tease(s,c,t,a,b,al_):
        u=t-a; s.fog(c,t,960,540+10*math.sin(t*2),330*pop(t,a,.3,.15)); big(c,"A VERY STRANGE PLANET",960,92,92,t,W("o7","a very",-.05),b,"#FFFFFF",out=10); big(c,"NOBODY GETS DELETED HERE",960,990,80,t,W("o7","where",-.05),b,GREEN,out=10)
    # --- rules ------------------------------------------------------------------------------------------------
    def do_bob(s,c,t,a,b,al_):
        q=ease((t-AT["r3"]+.1)/.3); z=pop(t,a+.02,.3,.2); bob(c,1190,400,190*z,t,look=(-.8,-.3) if talking(t,"G") else (-.3,-.1),say=lips(t,"B"),brow=.6*q,lid=.10,tools=q,gulp=.9*bump(t-Z_("r3")-.12,.2,.3)); (badge(c,1560,120,62*pop(t,W("r1","zero",-.05),.2),0,1),big(c,"NEIGHBORS",1740,120,44,t,W("r1","zero",-.02),b,"#FFFFFF",out=8))
        s.duo(c,t,330.,1e4,1070.,520.,False,dict(look=(.9,.6))); s.says(c,t,500.,560.,58,16)
        for w,tx,y,col in(("everybody","EVERYBODY NEEDS NEIGHBORS",842,"#FFFFFF"),("Too few","TOO FEW? YOU'RE LUNCH!",962,RED)): big(c,tx,1230,y,74,t,W("r3",w,-.05),b,col,out=10)
    def do_how(s,c,t,a,b,al_):
        k="r4"; t1=W(k,"Bridges",-.12); t2=W(k,"In round one",-.12); t3=AT["r5"]-.12
        if t<t1 or t>=t3:
            cam=V["how"]; M,R=cam.M(t),cam.R(t); D=DH; cn=count(t,D); nb=NBI[ZH]; g=s.ground(t,D); n0=W(k,"the countries",-.05); n1=W(k,"on land",.15); seen=[i for j,i in enumerate(nb) if t>=n0+(n1-n0)*j/4]; e=ease((t-a)/.4)
            keep=[ZH]+(seen if t<t1 else nb); g.dim(.62*e,keep); s.world(c,t,M,GX+250,GY+30,R,g); cx,cy=GX+250,GY+30
            if t<t1:
                x,y,_=spot(M,cx,cy,R,LP_[ZH]); text(c,"SWITZERLAND",x-10,y+14,38,"#FFFFFF",1,900,out=9)
                for j,i in enumerate(seen): T=n0+(n1-n0)*j/4; x,y,_=spot(M,cx,cy,R,LP_[i]); dx,dy={"li":(80,-176)}.get(CC9[i],(0,0)); x,y=min(max(x+dx,90),1830),min(max(y+dy,250),1000); z=pop(t,T,.2,.4); dx and c.drawLine(x,y,x-dx,y-dy,P("#FFFFFF",.9,4)); badge(c,x,y,46*z,j+1,0); text(c,UP9[i],x,y+84,34,"#FFFFFF",min(1.,z),900,out=8)
                big(c,"NEIGHBORS TOUCH YOU ON LAND",960,80,88,t,W(k,"Your neighbors",-.05),t1,GOLD,out=12)
            else:
                s.badges(c,t,M,cx,cy,R,2,D,cn,rmax=56.,only=set(nb)|{ZH},floor={"li":26.}); s.eat(c,t,cam,cx,cy,D,key="how",to=(1690.,170.),end=40.); s.bob_(c,t,D,x=1690.,y=170.,R=80.)
                for i in nb: x,y,_=spot(M,cx,cy,R,LP_[i]); text(c,UP9[i],min(max(x,120),1800),min(max(y+92,120),1040),32,"#FFFFFF",1,900,out=8)
                big(c,"ONE GONE = ONE LESS FOR ALL ITS NEIGHBORS",800,86,62,t,W("r5","all its",-.05),b,GOLD,out=10)
                if t>W("r5","And then"): x,y,_=spot(M,cx,cy,R,LP_[IX9["li"]]); ringmark(c,x,y,54,t,RED); big(c,"NEXT?",x+150,y-96,64,t,W("r5","they might",-.05),b,RED,out=10)
            return
        if t<t2:      # the tunnel
            z=pop(t,t1,.22,.15); c.save(); c.translate(960,560); c.scale(z,z); RU=s.fitcut(IX9["gb"],640,640); gb,fr=IX9["gb"],IX9["fr"]; M1=turn(ll(.3,49.6)); R1=4300.; key="tun"
            def pic(): q=surf(1920*2,1400*2); g=q.getCanvas(); g.clear(skia.ColorTRANSPARENT); g.scale(2,2); s.G.paint(g,960,700,R1,M1,Ground().only([gb,fr]),rim=0.,glow=0.,lum=1.12); return q.makeImageSnapshot().withDefaultMipmaps()
            im=s.places(key,pic); c.drawImageRect(im,skia.Rect.MakeXYWH(-960,-700,1920,1400),SP); A=spot(M1,0,0,R1,ll(1.15,51.1)); B=spot(M1,0,0,R1,ll(1.85,50.9)); ux,uy=B[0]-A[0],B[1]-A[1]; m=math.hypot(ux,uy); ux/=m; uy/=m; X,Y=(A[0]+B[0])/2,(A[1]+B[1])/2; c.drawCircle(X,Y,78,P("#FFFFFF",.16)); c.drawLine(A[0]-ux*26,A[1]-uy*26,B[0]+ux*26,B[1]+uy*26,P("#0A1030",1,26)); pa=P(GOLD,1,14); pa.setPathEffect(skia.DashPathEffect.Make([14,18],-t*60)); c.drawLine(A[0]-ux*20,A[1]-uy*20,B[0]+ux*20,B[1]+uy*20,pa); c.restore(); q=pop(t,W(k,"don't",-.05),.2,.5); q>0 and cross(c,960+X,560+Y,64*q,1.,20.)
            strip(c,t,t1+.1,t2,"TUNNEL",960+X+230,560+Y-70,46,GOLD); big(c,"BRIDGES AND TUNNELS DON'T COUNT",960,90,84,t,t1+.05,t2,"#FFFFFF",out=12); return
        T=[t2+.10,W(k,"In round two",-.05),W(k,"And so",-.05),W(k,"And so",.16),W(k,"And so",.38)]; big(c,"EVERY ROUND, YOU NEED ONE MORE",960,130,92,t,t2+.05,t3,"#FFFFFF",out=12)
        for j in range(5):
            z=pop(t,T[j],.22,.3); X=222+345*j
            if z<=0: continue
            c.save(); c.translate(X,560); c.scale(z,z); panel(c,-150,-220,300,440,1.,34); text(c,"ROUND",0,-138,52,"#C9D4FF",1,800); text(c,str(j+1),0,-44,100,"#FFFFFF",1,900); badge(c,0,100,82,j+1,j+1); c.restore()
        big(c,"…",1832,560,90,t,T[4]+.2,t3)
    def do_picks(s,c,t,a,b,al_):
        cam=V["picks"]; M,R=cam.M(t),cam.R(t); de,uz=IX9["de"],IX9["uz"]; cn=count(t); g=Ground(); q=t>=AT["r7"]-.1; i=uz if q else de; e=ease((t-(AT["r7"]-.05 if q else a))/.35); g.dim(.60*e,[i]+NBI[i]); s.world(c,t,M,GX+60,GY-120,R,g); x,y,z=spot(M,GX+60,GY-120,R,LP_[i]); z>.1 and text(c,UP9[i],x,y+16,56,"#FFFFFF",1,900,out=11)
        s.card(c,t,de,1290,40,600,780,W("r6","Germany",-.05),AT["r7"]-.10,k=3,show=(W("r6","It has",-.1),Z_("r6")-.15),sub="GUT'S PICK"); s.card(c,t,uz,1290,40,600,640,W("r7","Uzbek",-.05),b+.2,k=3,show=(W("r8","That",-.1),Z_("r8")-.1),sub="MATH'S PICK"); s.duo(c,t,170.,440.,1072.,300.); s.says(c,t,250.,690.,46,16)
    # --- round 1 --------------------------------------------------------------------------------------------------
    def do_quiz(s,c,t,a,b,al_):
        n=next(k for k,v in T_["SHOTS_"].items() if v[0]<=t<v[1]) if "SHOTS_" in T_ else next(n for n,x,y in T_["SHOTS"] if x<=t<y); getattr(s,"quiz_"+n)(c,t,a,b)
    def callout(s,c,t,k,n):
        """Bob calls out the round"""
        a=AT[k]-.10; b=Z_(k)+.25
        if not a<=t<b: return
        u=min(1.,(b-t)/.2); c.drawRect(skia.Rect.MakeWH(1920,1080),P("#050818",.62*u)); bob(c,960,400,210*pop(t,a,.25,.2),t,look=(0,0),say=lips(t,"B"),brow=.7,lid=.06,al=u); big(c,f"ROUND {n}",960,800,190,t,a+.05,b,GOLD,out=18); big(c,f"YOU NEED {n} NEIGHBOR"+("S" if n>1 else ""),960,960,92,t,W(k,"You need",-.05),b,"#FFFFFF",out=12)
    def quiz_r1(s,c,t,a,b):
        q=AT["a2"]-.1
        if t>=q:
            R_={j:s.fitcut(IX9[k],330,250) for j,k in enumerate(("jp","cu","gb"))}
            def pic(c,t,j,f): s.drawcut(c,IX9[("jp","cu","gb")[j]],R_[j],0,-10,1.,f)
            s.quiz(c,t,q,b,"a2",[("WHO SURVIVES","Bad news"),("ROUND 1?","survives")],("JAPAN","CUBA","UNITED KINGDOM"),("A: Japan","B: Cuba","Or C"),2,"r1","a3",pic=pic); s.duo(c,t,1510.,1750.,1060.,260.); s.bob_(c,t,x=1640.,y=250.,R=100.)
            n=W("a3","Northern",-.1)
            if t>=n: s.ulster(c,t,n)
        s.callout(c,t,"a1",1)
    def ulster(s,c,t,n):
        """the only land border of the United Kingdom"""
        z=pop(t,n,.25,.12); gb,ie=IX9["gb"],IX9["ie"]; M=turn(ll(-6.9,54.15)); R=6800.; X,Y,r=725.,600.,430.
        c.save(); c.translate(X,Y); c.scale(z,z); c.drawCircle(0,0,r+12,P("#FFFFFF")); c.clipPath(skia.Path().addCircle(0,0,r),skia.ClipOp.kIntersect,True); s.world(c,t,M,0,0,R,Ground(),glow=0.,rim=0.); e=ease((t-W("a3","touches",-.1))/.5)
        if "ulster" not in s.lay:
            p=[PTS[OFF[j]:OFF[j+1]] for j in np.flatnonzero(WHO==gb)]; q=np.concatenate([PTS[OFF[j]:OFF[j+1]] for j in np.flatnonzero(WHO==ie)]); from_=[]
            for P_ in p: d=(P_@q.T).max(1); k=d>1-2e-10; from_+=[(P_[j],P_[j+1]) for j in range(len(P_)-1) if k[j] and k[j+1]]
            s.lay["ulster"]=from_
        for u,v in s.lay["ulster"]: A=spot(M,0,0,R,u); B=spot(M,0,0,R,v); c.drawLine(A[0],A[1],B[0],B[1],P("#FFF3C0",.55*e,22)); 
        for u,v in s.lay["ulster"]: A=spot(M,0,0,R,u); B=spot(M,0,0,R,v); c.drawLine(A[0],A[1],B[0],B[1],P(GOLD,e,9))
        x,y,_=spot(M,0,0,R,ll(-6.7,54.75)); text(c,"NORTHERN IRELAND",x+20,y,46,"#FFFFFF",1,900,out=10); text(c,"(UNITED KINGDOM)",x+20,y+46,34,"#FFFFFF",1,800,out=8); x,y,_=spot(M,0,0,R,ll(-7.6,53.2)); e>0 and text(c,"IRELAND",x,y,60,"#FFFFFF",e,900,out=12); c.restore()
    def do_isles(s,c,t,a,b,al_):
        O=s.order("r1",wave(1,1)); M,R=s.fall(c,t,V["isles"],O,"THE ISLANDS",[x[1] for x in NAMED]+["au"],k=1,floor={c_:22. for c_ in("jp","ph","lk","mg","is","cu","nz","au")})
    # --- round 2 --------------------------------------------------------------------------------------------------
    def do_ones(s,c,t,a,b,al_): s.fall(c,t,V["ones"],s.order("r2",R2O),"ROUND 2",("pt","dk","ie","gb","va","sm","ls","mc"),floor={"pt":20.,"ie":22.,"gb":22.,"dk":22.,"es":24.,"de":24.,"sm":16.,"ls":20.,"za":24.,"it":24.,"ca":46.,"us":46.}); s.callout(c,t,"b1",2)
    def do_canada(s,c,t,a,b,al_):
        V_=V["ones"]; s.fall(c,t,V_,s.order("r2",R2O),"ROUND 2",floor={"ca":46.,"us":46.})
    def do_hans(s,c,t,a,b,al_): s.hans(c,t,a,b)
    def do_chain(s,c,t,a,b,al_): s.fall(c,t,V["chain"],s.order("r2",R2O),"ROUND 2",("ca","us","id","tl","pg","my"),floor={"ca":46.,"us":46.,"id":26.,"my":22.,"pg":24.})
    def rock(s,c,x,y,k,t):
        """Hans Island: a bare rock between Canada and Greenland; its outline is only a sketch"""
        o=[(-300,60),(-262,-10),(-205,-62),(-150,-86),(-86,-118),(-10,-132),(64,-124),(132,-96),(196,-70),(250,-22),(292,34),(300,76),(250,112),(150,132),(20,142),(-120,138),(-230,112)]; c.save(); c.translate(x,y); c.scale(k,k)
        for r,a_ in((1.16,.20),(1.08,.35)): c.save(); c.scale(r,r*.98); c.drawPath(_smooth(o),P("#BFE6FF",a_)); c.restore()
        c.drawPath(_smooth([(X,Y+26) for X,Y in o]),P("#2C2A35")); p=_smooth(o); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,-130),(0,140)],[0xFFC9B9A4,0xFF9C8878,0xFF6F6058],[0,.5,1]))); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); rg=np.random.default_rng(6)
        for _ in range(150): X,Y,r=rg.uniform(-300,300),rg.uniform(-135,140),rg.uniform(3,17); c.drawOval(skia.Rect.MakeXYWH(X,Y,r*2.2,r),P(("#FFFFFF","#5E5048","#E8DCCB")[int(rg.integers(3))],rg.uniform(.10,.34)))
        for X,Y,r in((-180,-40,60),(120,-60,70),(-40,70,54),(210,50,40)): c.drawOval(skia.Rect.MakeXYWH(X-r,Y-r*.35,2*r,r*.7),P("#F4FAFF",.72))
        c.restore(); c.drawPath(p,P("#3A322E",.8,5)); c.restore()
    def flagpole(s,c,x,y,im,t,h=250.,w=170.,z=1.):
        """a flag in the wind; its foot at x,y"""
        if z<=0: return
        c.save(); c.translate(x,y); c.scale(z,z); c.drawLine(0,0,0,-h,P("#F4F8FF",1,9)); c.drawCircle(0,-h,9,P(GOLD)); iw,ih=im.width(),im.height(); H=w*min(.70,ih/iw); n=24
        for j in range(n):
            u=j/n; dy=7*math.sin(u*7-t*6)*u; sh=1-.16*max(0.,math.cos(u*7-t*6))*u; c.drawImageRect(im,skia.Rect.MakeXYWH(iw*u,0,iw/n,ih),skia.Rect.MakeXYWH(4+w*u,-h+6+dy,w/n+.8,H),SP,skia.Paint(ColorFilter=skia.ColorFilters.Blend(skia.Color4f(sh,sh,sh,1.).toColor(),skia.BlendMode.kModulate)),skia.Canvas.kFast_SrcRectConstraint)
        c.restore()
    def bottle(s,c,x,y,h,col,lab,z=1.):
        if z<=0: return
        c.save(); c.translate(x,y); c.scale(h*z,h*z); k=skia.Path(); k.addRoundRect(skia.Rect.MakeXYWH(-.17,-.62,.34,.62),.07,.07); k.addRoundRect(skia.Rect.MakeXYWH(-.065,-.98,.13,.45),.03,.03); k.setFillType(skia.PathFillType.kWinding); c.drawPath(k,P(col)); c.drawRoundRect(skia.Rect.MakeXYWH(-.075,-1.02,.15,.10),.03,.03,P("#E9C46A")); c.drawRoundRect(skia.Rect.MakeXYWH(-.15,-.44,.30,.28),.03,.03,P("#FFF7E0")); c.scale(.01,.01); text(c,lab,0,-27,7.6,"#15204A",1,900); c.restore()
    def hans(s,c,t,a,b):
        k="b6"; gl=s.places("gl",lambda: skia.Image.open(H10+"/art/gl.png")); dk=fl9(IX9["dk"]); ca=fl9(IX9["ca"]); t1=W(k,"Hans",-.05); t2=AT["b7"]-.12; t3=W("b7","If it did",-.12)
        cam=s.places("hc",lambda: Glide([(a-.3,-95,55,830),(a+1.3,-68,77,2600),(a+2.4,-66.4,80.6,11500)],.22)); z=ease((t-a-1.55)/.55)
        if z<1: M,R=cam.M(t),cam.R(t); s.world(c,t,M,960,540,R,s.ground(t,None),glow=.6); x,y,zz=spot(M,960,540,R,ll(-66.45,80.83)); t>a+.4 and ringmark(c,x,y,30,t); t>a+.4 and text(c,"HANS ISLAND",x+54,y+14,52,GOLD,1,900,"l",out=10)
        if z>0:
            c.save(); w=960+30; c.clipPath(skia.Path().addCircle(960,540,1180*z),skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeWH(1920,1080),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,1080)],[0xFF0E3A66,0xFF2A7FB0,0xFF1B5D8C],[0,.55,1]))); rg=np.random.default_rng(12)
            for i in range(34): X,Y,r=(rg.uniform(-100,2020)+t*rg.uniform(4,14))%2120-100,rg.uniform(60,1060),rg.uniform(18,74); abs(X-960)+abs(Y-600)*1.4>640 and (c.drawOval(skia.Rect.MakeXYWH(X-r,Y-r*.30+5,2*r,r*.66),P("#0A3258",.5)),c.drawOval(skia.Rect.MakeXYWH(X-r,Y-r*.34,2*r,r*.66),P("#F2FAFF",.92)))
            s.rock(c,960,620,2.05,t); g=ease((t-W(k,"That's a real",-.2))/.5); p=skia.Path().moveTo(946,340).lineTo(968,430).lineTo(930,520).lineTo(958,610).lineTo(934,700).lineTo(962,800).lineTo(950,906); pm=skia.PathMeasure(p,False); q=skia.Path(); g>0 and pm.getSegment(0,pm.getLength()*g,q,True); g>0 and (c.drawPath(q,P("#0A1030",.6,20)),c.drawPath(q,P(GOLD,1,10)))
            s.flagpole(c,690,640,ca,t,290,210,pop(t,W(k,"One part",-.05),.25)); s.flagpole(c,1180,640,gl,t,290,210,pop(t,W(k,"the other",-.05),.25)); q=pop(t,W(k,"the other",.35),.25); s.bottle(c,800,720,150,"#8A4B1E","WHISKY",q); s.bottle(c,1120,720,150,"#2E7D5B","SNAPS",q)
            big(c,"CANADA",610,860,78,t,W(k,"Canada",-.05),b,"#FFFFFF",out=12); big(c,"GREENLAND",1330,860,78,t,W(k,"Greenland",-.05),b,"#FFFFFF",out=12); big(c,"HANS ISLAND, ABOUT 1.3 km WIDE",960,70,62,t,a+2.3,t2,GOLD,out=10); g>.9 and strip(c,t,W(k,"That's a real",.1),t2,"A REAL LAND BORDER",960,985,56,GOLD); c.restore()
        if t>=t2:
            e=ease((t-t2)/.25); c.drawRect(skia.Rect.MakeWH(1920,1080),P("#050818",.72*e))
            if t<t3:
                y=500
                for X,im,nm,T in((520,gl,"GREENLAND",t2+.05),(1400,dk,"DENMARK",W("b7","Denmark",-.1))): z=pop(t,T,.22); z>0 and (c.save(),c.translate(X,y),c.scale(z,z),chip(c,0,0,0,170,1.,"#FFFFFF",im),text(c,nm,0,262,74,"#FFFFFF",1,900,out=8),c.restore())
                z=pop(t,W("b7","doesn't",-.05),.22); z>0 and (c.save(),c.translate(960,y),c.scale(z,z),c.drawLine(-95,-34,95,-34,P("#FFFFFF",1,26)),c.drawLine(-95,34,95,34,P("#FFFFFF",1,26)),c.drawLine(-62,104,62,-104,P(RED,1,26)),c.restore()); big(c,"GREENLAND GOVERNS ITSELF",960,120,86,t,W("b7","governs",-.05),t3,GOLD,out=12)
            else:
                big(c,"WITH HANS ISLAND:",960,130,88,t,t3+.05,b,"#FFFFFF",out=12)
                for X,q,T in((560,"ca",W("b7","save Canada",-.05)),(1360,"us",W("b7","even the USA",-.05))):
                    z=pop(t,T,.22)
                    if z>0: c.save(); c.translate(X,500); c.scale(z,z); chip(c,IX9[q],0,0,170,1.,GREEN); badge(c,140,-130,62,2,1); text(c,("CANADA","USA")[q=="us"],0,262,80,"#FFFFFF",1,900,out=8); c.restore()
                big(c,"SAVED… FOR EXACTLY ONE ROUND",960,930,92,t,W("b7","For exactly",-.05),b,GOLD,out=12,rot=-2)
        x0=min(1.,ease((t-a)/.3)); s.duo(c,t,112.,306.,1070.,206.,True) if t<t2 else None
def _smooth(o):
    """a closed curve through points"""
    n=len(o); p=skia.Path(); m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2); p.moveTo(*m(o[-1],o[0]))
    for i in range(n): p.quadTo(*o[i],*m(o[i],o[(i+1)%n]))
    p.close(); return p
