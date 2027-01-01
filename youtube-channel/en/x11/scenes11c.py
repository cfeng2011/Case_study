"""x11, part 3c: the last countries, why Everest doesn't help, the winner, the last piece of land in the world, all numbers, Bob drinks the ocean"""
from scenes11b import *
T1=lambda k,w,o=-.05,n=0: W(k,w,o,n)
def butt(col,w,a=1.):
    """a line with straight ends"""
    p=P(col,a,w); p.setStrokeCap(skia.Paint.kButt_Cap); return p
V["ls"]=Glide([(st("lesotho")[0]-.6,62,8,760),(T1("e1","little"),29.6,-27.,5200),(T1("e1","One thousand"),28.25,-29.55,15000),(Z_("e1")+.6,28.25,-29.6,16400)],.30)
V["np"]=Glide([(st("nepal")[0]-.6,80.5,26.,3300),(AT["e2"]+.5,84.1,28.2,6700),(T1("e4","Mount"),84.1,28.2,6900),(Z_("e4")+.3,84.6,28.1,7400)],.28)
V["rw"]=Glide([(st("rwanda")[0]-.6,30.2,-3.4,6200),(AT["f1"]+.5,29.95,-3.2,10500),(T1("f1","And Rwanda",.2),29.95,-2.25,13500),(Z_("f1")+.5,29.95,-2.1,15000)],.28)
V["tj"]=Glide([(st("win")[0]-.6,73.5,37.6,3600),(AT["f8"],71.2,38.55,7000),(Z_("f10")+1,71.1,38.5,7600)],.35)
V["town"]=Glide([(st("town")[0]-.6,-48,-4,640),(AT["g2"]+.1,-62,-12,1000),(T1("g2","in Peru",.3),-69.6,-14.3,5200),(Z_("g2")+.5,-69.45,-14.55,6200)],.34)
SIX=("am","ad","ls","kg","bt","tj"); HG=[(0,"#3F8F52"),(900,"#62A84E"),(1700,"#B9B95C"),(2900,"#B88A55"),(4200,"#8B7368"),(5000,"#A9A3A8"),(5600,"#FFFFFF"),(9000,"#FFFFFF")]
def hcol(m):
    for (a,p),(b,q) in zip(HG,HG[1:]):
        if m<=b: return lerpc(p,q,(m-a)/(b-a))
    return "#FFFFFF"
def lerpc(a,b,u): return "#"+"".join("%02X"%int(int(a[i:i+2],16)+(int(b[i:i+2],16)-int(a[i:i+2],16))*max(0,min(1,u))) for i in(1,3,5))
def count(c,t,x,y,r,A):
    """3, 2, 1"""
    a,b=A
    if not a-.05<=t<b: return
    n=math.ceil(b-t); u=1-((b-t)%1.); z=1+.22*math.exp(-u*9); c.drawCircle(x,y,r,P("#0A1030",.95)); c.drawCircle(x,y,r,P("#8FA2FF",.5,8)); c.drawArc(skia.Rect.MakeLTRB(x-r,y-r,x+r,y+r),-90,360*(b-t)/(b-a),False,P(GOLD,1,13)); c.save(); c.translate(x,y); c.scale(z,z); text(c,str(min(3,max(1,n))),0,r*.36,r*1.02,"#FFFFFF",1,900); c.restore()
def tophat(c,x,y,w,rot=0.):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(w/100,w/100); c.drawOval(skia.Rect.MakeLTRB(-62,-12,62,12),P("#FFFFFF",.9)); c.drawOval(skia.Rect.MakeLTRB(-58,-9,58,9),P("#12162E")); p=skia.Path().moveTo(-36,-3).lineTo(-41,-74).quadTo(0,-88,41,-74).lineTo(36,-3).close(); c.drawPath(p,P("#FFFFFF",.9,8)); c.drawPath(p,P("#1B2140")); c.drawPath(skia.Path().moveTo(-37.2,-20).lineTo(-36,-3).quadTo(0,5,36,-3).lineTo(37.2,-20).quadTo(0,-12,-37.2,-20).close(),P(RED)); c.drawPath(skia.Path().moveTo(-29,-70).lineTo(-26,-24),P("#FFFFFF",.35,7)); c.restore()
def rider(c,x,y,r,j,t,mood=.5,rich=False):
    """somebody on the bus"""
    sk=("#F2BF92","#8D5A3A","#FFD9B8","#C98A5C","#6B4230","#E8B184","#F7CFA4","#A66E48")[j%8]; hr=("#3A2A20","#1A1420","#B8763A","#5A3A28","#111018","#D9A441","#7A3A20","#2A2030")[j%8]; sh=("#FF7AB8","#39D98A","#7FD0F5","#FF8A3C","#B98CFF","#FFC83D","#5AC8C8","#FF6B6B")[(j*3+1)%8]; y+=2.5*math.sin(t*7+j*1.9)
    rr(c,x-r*1.02,y+r*.80,r*2.04,r*1.6,r*.55,"#1B2140" if rich else sh); rich and (c.drawPath(skia.Path().moveTo(x-r*.34,y+r*.85).lineTo(x,y+r*1.5).lineTo(x+r*.34,y+r*.85).close(),P("#FFFFFF")),c.drawCircle(x,y+r*1.15,r*.14,P(RED))); c.drawCircle(x,y,r,P(sk))
    if not rich: p=skia.Path(); p.addArc(skia.Rect.MakeLTRB(x-r*1.06,y-r*1.08,x+r*1.06,y+r*1.04),188+(j%3)*4,164-(j%3)*8); p.close(); c.drawPath(p,P(hr)); (j%2) and (c.drawCircle(x-r*.95,y+r*.1,r*.28,P(hr)),c.drawCircle(x+r*.95,y+r*.1,r*.28,P(hr)))
    OR.face(c,x,y+r*.12,r*.92,look=(.3*math.sin(t*.7+j),.1),mood=mood,blink=(t*.9+j*.37)%4<.12)
    if rich: tophat(c,x+r*.05,y-r*.74,r*1.9,5); c.drawCircle(x+r*.40,y-r*.02,r*.36,P(GOLD,1,r*.10)); c.drawLine(x+r*.66,y+r*.25,x+r*.78,y+r*.9,P(GOLD,1,r*.05))
def cash(c,x,y,k,n=3):
    for i in range(n): rr(c,x-34*k,y-16*k*(i+1),68*k,14*k,3*k,"#2FA866"); rr(c,x-34*k,y-16*k*(i+1),68*k,14*k,3*k,"#CFF5DD",1,2*k); c.drawCircle(x,y-16*k*(i+1)+7*k,4.4*k,P("#CFF5DD"))
def halfcrown(c,x,y,w,side,rot=0.):
    c.save(); c.translate(x,y); c.rotate(rot); c.translate(-side*w*.25,0); c.clipRect(skia.Rect.MakeLTRB(-w if side<0 else 0,-w*1.2,0 if side<0 else w,w*.6)); crown(c,0,0,w); c.restore()
def whale(c,x,y,k,t,a=1.):
    """a whale on dry land"""
    c.save(); c.translate(x,y); c.scale(k,k); c.rotate(2.5*math.sin(t*3)); p=skia.Path().moveTo(-96,6).cubicTo(-90,-62,-20,-74,38,-44).cubicTo(66,-30,84,-22,104,-48).cubicTo(96,-60,100,-76,120,-88).cubicTo(126,-74,130,-68,142,-66).cubicTo(150,-76,164,-78,176,-72).cubicTo(170,-52,154,-42,134,-40).cubicTo(124,10,76,40,14,42).cubicTo(-50,46,-94,36,-96,6).close(); c.drawPath(p,P("#FFFFFF",a,9)); c.drawPath(p,P("#3F7FD0",a)); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); c.drawOval(skia.Rect.MakeLTRB(-110,10,60,90),P("#CFE6FF",a)); c.restore(); c.drawCircle(-52,-8,12,P("#FFFFFF",a)); c.drawCircle(-49,-5,6.5,P("#10162E",a)); c.drawPath(skia.Path().moveTo(-90,16).quadTo(-66,8,-40,20),P("#16305E",a,4)); c.restore()
class SceneC(SceneB):
    def head2(s,c,tx,y,sz,t,t0,t1=1e9,col="#FFFFFF",x=1030.,w=1090.): f=fit(tx,sz,900,w); big(c,tx,x,y,f,t,t0,t1,col,out=f*.17)
    def head(s,c,tx,sz,t,t0,t1=1e9,col="#FFFFFF",out=None,x=1124.,w=880.): f=fit(tx,sz,900,w); big(c,tx,x,126,f,t,t0,t1,col,out=f*.17)
    def do_lesotho(s,c,t,a,b,al_):
        cam=V["ls"]; M,R=cam.M(t),cam.R(t); lev=LG(t); s.world(c,t,M,960,560,R,lev); z0=T1("e1","and it"); z1=T1("e1","No other"); i=IX9["ls"]; z=pop(t,T1("e1","Lesotho"),.22,.2); f=1-ease((t-z0)/.3)
        if z>0: x,y,_=spot(M,960,560,R,LP_[i]); c.save(); c.translate(x,y); c.scale(z,z); text(c,"LESOTHO",0,16,84,"#FFFFFF",1,900,out=16); c.restore()
        big(c,"0% UNDERWATER",960,950,120,t,z0,z1,GREEN,out=20); big(c,"THE HIGHEST LOWEST POINT",1060,905,92,t,z1,b+1,"#FFFFFF",out=17); big(c,"IN THE WORLD: 1,400 m",1060,1010,96,t,T1("e1","lowest"),b+1,GOLD,out=17); s.bob_(c,t); s.hud(c,t,lev); s.duo(c,t,104.,262.,1074.,172.,False)
    def everest(s,c,x,y,z,sub="8,849 m"):
        """the little peak with its name"""
        c.save(); c.translate(x,y); c.scale(z,z); c.drawPath(skia.Path().moveTo(-58,0).lineTo(0,-108).lineTo(58,0).close(),P("#5E6984")); c.drawPath(skia.Path().moveTo(-27,-58).lineTo(0,-108).lineTo(27,-58).lineTo(11,-70).lineTo(0,-54).lineTo(-12,-70).close(),P("#FFFFFF")); c.drawPath(skia.Path().moveTo(-58,0).lineTo(0,-108).lineTo(58,0).close(),P("#FFFFFF",1,5)); text(c,"MOUNT EVEREST",0,-164,44,"#FFFFFF",1,900,out=9); text(c,sub,0,-120,42,GOLD,1,900,out=8); c.restore()
    def do_nepal(s,c,t,a,b,al_):
        cam=V["np"]; M,R=cam.M(t),cam.R(t); lev=LG(t); i=IX9["np"]; T=float(DG[i]); cy=590.; s.world(c,t,M,960,cy,R,lev); s.pops(c,t,cam,960,cy,loud=("np",),rl=74.)
        for n,(x,y,r) in enumerate(((560,420,-7),(1330,500,6),(900,690,-3))): big(c,"NEPAL!",x,y,150,t,W("e2","Nepal!",-.04,n),AT["e3"]-.1+.06*n,(GOLD,"#FFFFFF",GOLD)[n],out=22,rot=r)
        s.card_(c,t,i,lev,AT["e3"]-.05,T,b,1010.,130.,292.); m0=T1("e4","Mount"); z=pop(t,m0,.22,.4)
        if z>0: x,y,_=spot(M,960,cy,R,ll(86.925,27.988)); ringmark(c,x,y,18,t,GOLD); s.everest(c,x,y-16,z*1.65); big(c,"STILL DRY!",960,1000,110,t,m0+.35,b+1,GREEN,out=18)
        q=AT["e2"]<=t<AT["e3"]-.1; s.bob_(c,t); s.hud(c,t,lev); s.duo(c,t,gk_=dict(cheer=1.,arms=1.,jump=.16*abs(math.sin((t-AT["e2"])*9.5))) if q else {}); t>=AT["e4"]-.05 and s.says(c,t)
    def do_sort(s,c,t,a,b,al_):
        """all land of Nepal as 512 columns: first a mountain range, then sorted by height"""
        k="e5"; n=512; H=SORT[IX9["np"]]; x0,w,y0,K=150.,3.17,1000.,.0745; t0,t1=T1(k,"sort",.05),T1(k,"The lowest",.25); tl,th,te,tm,tc=T1(k,"The lowest"),T1(k,"the highest"),T1(k,"Up here"),T1(k,"But down"),T1(k,"And only")
        def f(): rg=np.random.default_rng(11); x=np.linspace(0,1,n); q=sum(rg.uniform(.6,1.)/f_**.62*np.sin(2*PI*(f_*x+rg.uniform())) for f_ in(1.3,2.7,5,9,17,31,58,100)); return np.argsort(np.argsort(q+1.6*x))
        rk=s.places("rank",f); pos=np.arange(n); u=np.clip((t-t0-.35*rk/n)/(t1-t0-.35),0,1); u=u*u*(3-2*u); X=pos+(rk-pos)*u; g=ease((t-a)/.35); lev=LG(t); c.drawRect(skia.Rect.MakeWH(1920,1080),P("#060A24",.35)); c.drawRect(skia.Rect.MakeLTRB(x0-30,y0,x0+n*w+30,y0+8),P("#8FA2FF",.9))
        for j in np.argsort(-H[rk]): h=float(H[rk[j]])*K*g; xx=x0+X[j]*w; c.drawRect(skia.Rect.MakeLTRB(xx,y0-h,xx+w+.6,y0),P(hcol(float(H[rk[j]]))))
        mid=x0+n*w/2; Y=lambda m: y0-m*K
        if t>=t1-.2: z=ease((t-t1+.2)/.3); c.drawRect(skia.Rect.MakeLTRB(x0+n*w-5,Y(H[-1]+(8849-H[-1])*z),x0+n*w+1,y0),P("#FFFFFF"))
        if t>=tm:
            r=ease((t-tm)/.9)*1517; c.save(); c.clipRect(skia.Rect.MakeLTRB(x0-30,0,mid,y0)); water(c,x0-30,mid+20,Y(r),y0,t,.72,4.); c.restore(); p=P("#FFFFFF",ease((t-tm-.5)/.3),5); p.setPathEffect(skia.DashPathEffect.Make([16,12],0)); c.drawLine(mid,y0,mid,Y(4300),p)
        for tx,T,x,y,col in(("LOWEST",tl,x0+120,y0+52,"#8BE07A"),("HIGHEST",th,x0+n*w-130,y0+52,"#FFFFFF")): big(c,tx,x,y,50,t,T,col=col,out=9)
        z=pop(t,te,.22,.35)
        if z>0: c.save(); c.translate(1490,300); c.scale(z,z); text(c,"MOUNT EVEREST",0,0,52,"#FFFFFF",1,900,"c",out=10); text(c,"8,849 m",0,52,50,GOLD,1,900,"c",out=9); c.restore(); arrow(c,1650,330,x0+n*w-12,Y(8849)+8,GOLD,9,min(1.,z))
        z=pop(t,tm+.35,.22,.35)
        if z>0: c.save(); c.translate(mid,Y(4300)-76); c.scale(z,z); text(c,"THE MIDDLE",0,0,70,GOLD,1,900,out=12); text(c,"1,517 m",0,62,60,"#FFFFFF",1,900,out=11); c.restore()
        z=pop(t,a-.05,.25,.12); c.save(); c.translate(440,345); c.scale(z,z); s.cell(c,t,IX9["np"],0,0,640,320,ease((t-tm)/.9)*1517,1.,dead=1e9,name=False); c.restore()
        big(c,"ALL OF NEPAL, SORTED BY HEIGHT",960,88,76,t,a+.1,tc,"#FFFFFF",out=13); big(c,"ONLY THE MIDDLE COUNTS!",960,86,92,t,tc,b+1,GOLD,out=16)
    def do_bus(s,c,t,a,b,al_):
        """ten people and a billionaire"""
        k="e6"; n=11; x0,dx=262.,132.; ta,tm,tq=T1(k,"On average"),T1(k,"But the person"),AT["e7"]-.1; u=1-ease((t-tq)/.35); g=ease((t-a+.1)/.55); ox=-1900*(1-g)*(1-g); by=3*math.sin(t*13); c.drawRect(skia.Rect.MakeLTRB(0,0,1920,1080),grad0((0,0),(0,900),("#6FC3F5","#CDEBFF"))); [cloud(c,(x-60*t)%2300-180,y,k_) for x,y,k_ in((200,160,1.),(1000,110,.8),(1700,210,1.1))]; c.drawRect(skia.Rect.MakeLTRB(0,840,1920,1080),P("#3A4468")); c.drawRect(skia.Rect.MakeLTRB(0,826,1920,844),P("#8FD07A"))
        for i in range(12): x=(i*200-760*t)%2400-240; rr(c,x,944,110,14,6,"#FFFFFF",.8)
        for i in range(14): x=(i*190-420*t)%2660-300; c.drawCircle(x,800,64,P("#5DB65A")); c.drawCircle(x+50,812,52,P("#4EA050"))
        c.save(); c.translate(ox,by); rr(c,140,360,1660,470,70,"#FFFFFF"); rr(c,150,370,1640,450,62,"#FFC83D"); rr(c,150,690,1640,130,40,"#F29A1F"); c.drawRect(skia.Rect.MakeLTRB(150,700,1790,722),P("#1B2140")); rr(c,1768,736,34,46,12,"#FFF3B0")
        mid=(n-1)//2
        for j in range(n):
            x=x0+dx*j; rich=j==n-1; rr(c,x-58,420,116,214,24,"#1B2140"); rr(c,x-52,426,104,202,20,"#CDEBFF"); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x-52,380 if rich else 426,x+52,628),20,20),skia.ClipOp.kIntersect,True); rider(c,x,540,40,j,t,.9 if rich else .45,rich); c.restore()
            rich and [cash(c,x-20+40*q,634,.62,5-q) for q in(0,1)]
            T,lab,sz,col=((a+.5+.04*j,"$1 BILLION" if rich else "$50K",25 if rich else 34,"#1B2140"),(ta+.03*j,"$91M",38,"#0A7A45"),(tm,"$1 BILLION" if rich else "$50K",25 if rich else 38 if j==mid else 32,"#C02233" if j==mid else "#1B2140"))[0 if t<ta+.03*j else 1 if t<tm else 2]; z1=pop(t,T,.2,.3); z1>0 and (c.save(),c.translate(x,664),c.scale(z1,z1),text(c,lab,0,12,sz,col,1,900),c.restore())
        for X in(430,1510): c.drawCircle(X,826,76,P("#FFFFFF")); c.drawCircle(X,826,70,P("#1B2140")); c.drawCircle(X,826,36,P("#C9D4EE")); [c.drawLine(X,826,X+34*math.cos(t*9+q*PI/2.5),826+34*math.sin(t*9+q*PI/2.5),P("#6B7697",1,7)) for q in range(5)]
        xm=x0+dx*mid
        if tm<=t: z=pop(t,tm,.22,.3); rr(c,xm-66,412,132,230,28,RED,min(1.,z),9); arrow(c,xm,300,xm,400,RED,14,min(1.,z))
        c.restore(); big(c,"AVERAGE: $91 MILLION EACH!",960,230,100,t,ta,tm,"#FFFFFF",out=18); big(c,"THE PERSON IN THE MIDDLE: $50,000",960,250,84,t,tm,tq,"#FFFFFF",out=16)
        if t>=tq:      # the mountain with the top hat
            v=ease((t-tq)/.3); c.drawRect(skia.Rect.MakeWH(1920,1080),P("#060A24",.62*v)); z=pop(t,tq+.05,.3,.25); c.save(); c.translate(960,1010); c.scale(z*1.28,z*1.28); p=skia.Path().moveTo(-330,0).lineTo(-150,-250).lineTo(-96,-214).lineTo(0,-420).lineTo(92,-232).lineTo(142,-262).lineTo(330,0).close(); c.drawPath(p,P("#FFFFFF",1,14)); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,-420),(0,0)],[C4("#8E99B8"),C4("#4A5578")]))); c.drawPath(skia.Path().moveTo(-62,-287).lineTo(0,-420).lineTo(60,-298).lineTo(30,-318).lineTo(4,-280).lineTo(-26,-316).close(),P("#FFFFFF")); OR.face(c,0,-150,118,look=(.2,0),mood=1.); c.drawCircle(50,-172,44,P(GOLD,1,11)); c.drawLine(84,-142,104,-60,P(GOLD,1,5)); tophat(c,2,-400,150,4); [cash(c,x_,0,1.5,n_) for x_,n_ in((-372,4),(-290,2),(300,3),(386,5))]; c.restore(); big(c,"NEPAL'S BILLIONAIRE",960,118,104,t,tq+.15,col=GOLD,out=18); big(c,"EXACTLY!",1560,420,110,t,AT["e8"]-.02,col=GREEN,out=18,rot=6)
        s.duo(c,t,120.,1800.,1072.,230.,False,dict(mood=.7,brow=.5,look=(.7,-.5)) if t>=tq else dict(mood=-.2,brow=.4,look=(.6,-.6)),dict(cheer=1.) if t>=AT["e8"]-.05 else {})
    # --- the last six ----------------------------------------------------------------------------------------------------
    def inset(s,c,t,i,lev,t0,t1,x,y,w=600.,h=300.):
        if not t0<=t<t1: return
        z=pop(t,t0,.22,.15)*min(1.,(t1-t)/.14); c.save(); c.translate(x,y); c.scale(z,z); panel(c,-w/2-30,-h/2-40,w+60,h+170,1.,28,ba=.92,edge=GOLD); s.cell(c,t,i,0,-10,w,h-20,lev,1.,sz=46.); s.gone_stamp(c,t,i,0,-10,58.); c.restore(); s.fly(c,t,i,x,y-40)
    def do_rwanda(s,c,t,a,b,al_):
        cam=V["rw"]; M,R=cam.M(t),cam.R(t); lev=LG(t); k="f1"; q=T1(k,"It lasted"); s.world(c,t,M,GX+20,GY+20,R,lev); s.ticker(c,t); s.pops(c,t,cam,GX+20,GY+20,loud=("bi","rw"),who=[i for i in range(N9) if CC9[i]!="af"],rl=70.); s.names(c,t,[IX9["bi"],IX9["rw"]],cam,GX+20,GY+20,loud=("bi","rw"),f1=76.,key="rw"); s.inset(c,t,IX9["af"],lev,T1(k,"Afghan"),T1(k,"And Rwanda",.15),720.,500.); big(c,"LAND OF 1,000 HILLS",690,300,74,t,T1(k,"the land"),q,"#FFFFFF",out=13)
        if t>=q:
            z=pop(t,q,.25,.15); c.save(); c.translate(700,650); c.scale(z,z); panel(c,-430,-170,860,340,1.,30,ba=.92,edge=GOLD)
            for j,(cc,y) in enumerate((("np",-80),("rw",80))): i=IX9[cc]; chip(c,i,-350,y,50); text(c,UP9[i],-275,y+20,62,"#FFFFFF" if j else "#FF9AA4",1,900,"l"); text(c,nr(i),392,y+22,70,GOLD if j else "#FF9AA4",1,900,"r")
            c.restore()
        s.bob_(c,t); s.hud(c,t,lev); s.duo(c,t,104.,262.,1074.,172.,False)
    def tags6(s,c,t,box,cols,codes,sz,y_=0.):
        """whose pick is it"""
        w=box[2]/cols; r=math.ceil(len(codes)/cols); h=box[3]/r
        for cc,tx,col,T in(("bt","MATH",BLUE,0.),("tj","BOB","#FF6BB0",0.),("ls","GUT","#FB8A34",W("f3","Lesotho",-.05))):
            if cc not in codes: continue
            j=codes.index(cc); z=pop(t,max(T,W("f2",{"bt":"Bhutan","tj":"Tajik","ls":"Lesotho"}[cc],.15)),.22,.35)
            if z>0: c.save(); c.translate(box[0]+w*(j%cols+1)-96,box[1]+h*(j//cols)+34+y_); c.scale(z,z); f=tw(tx,sz,900)+34; rr(c,-f/2,-sz*.72,f,sz*1.34,sz*.5,col); rr(c,-f/2,-sz*.72,f,sz*1.34,sz*.5,"#FFFFFF",1,3); text(c,tx,0,sz*.33,sz,"#FFFFFF",1,900); c.restore()
    BX6=(300.,236.,1600.,820.)
    def do_six(s,c,t,a,b,al_):
        k="f2"; lev=LG(t); T=[T1(k,w) for w in("Armenia","Andorra","Lesotho","Kyrgyz","Bhutan","Tajik")]; x,y,w,h=s.BX6; w/=3; h/=2; q=T1(k,"Who wins"); s.head(c,"6 COUNTRIES LEFT",110,t,a+.05,q,GOLD,out=18); s.head(c,"WHO WINS?",130,t,q,ask("six")[0]-.05,GOLD,out=20); s.head(c,"PICK ONE, NOW!",100,t,ask("six")[0]-.05,b+1,"#FFFFFF",x=975.,w=600.)
        for j,cc in enumerate(SIX):
            z=pop(t,T[j],.22,.15); i=IX9[cc]; X=x+w*(j%3+.5); Y=y+h*(j//3)
            if z<=0: continue
            panel(c,X-w*.48,Y+4,w*.96,h-12,min(1.,z),26,edge=GOLD if t>=q else "#8FA2FF"); c.save(); c.translate(X,Y+(h-46*2.45)/2); c.scale(z,z); s.cell(c,t,i,0,0,w*.86,h-46*2.9,lev,1.,sz=46.); c.restore()
        s.tags6(c,t,s.BX6,3,SIX,30.); count(c,t,1390,122,88,ask("six")); s.bob_(c,t); s.hud(c,t,lev); s.duo(c,t,92.,226.,1074.,160.,False); t>=AT["f3"]-.05 and s.bubb(c,t,"G",150.,860.,42,12)
    def do_climb(s,c,t,a,b,al_):
        lev=LG(t); x,y,w,h=s.BX6; w/=3; h/=2
        for j,cc in enumerate(SIX): i=IX9[cc]; X=x+w*(j%3+.5); Y=y+h*(j//3); g=t>=DG[i]; panel(c,X-w*.48,Y+4,w*.96,h-12,1.,26,edge=RED if g else GOLD); s.cell(c,t,i,X,Y+(h-46*2.45)/2,w*.86,h-46*2.9,lev,1.,sz=46.)
        s.tags6(c,t,s.BX6,3,SIX,30.)
        for j,cc in enumerate(SIX): i=IX9[cc]; X=x+w*(j%3+.5); Y=y+h*(j//3)+(h-46*2.45)/2; s.gone_stamp(c,t,i,X,Y+6,54.); s.fly(c,t,i,X,Y-20)
        n=int(sum(DG[IX9[q]]>t for q in SIX)); s.head(c,"ARMENIA",110,t,T1("f4","Armenia"),T1("f4","Andorra"),out=18); s.head(c,"HIGHEST COUNTRY IN EUROPE",64,t,T1("f4","the highest"),T1("f4","And...") if "And..." in al("f4")[0] else T1("f4","Lesotho"),out=12); s.head(c,"OH, COME ON!",110,t,AT["f5"]-.03,b+1,"#FB8A34",out=18); s.bob_(c,t); s.hud(c,t,lev); s.duo(c,t,92.,226.,1074.,160.,False)
    def do_three(s,c,t,a,b,al_):
        lev=LG(t); k="f6"; Q=("tj","bt","kg"); T=[T1(k,"Bob's"),T1(k,"My Bhutan"),T1(k,"And Kyrgyz")]; x,y,w,h=300.,250.,1600.,760.; w/=3; s.head(c,"3 LEFT",120,t,a+.03,T1(k,"Two thousand five"),GOLD,out=18); z0=T1(k,"And only"); s.head(c,"28 METERS LATER...",92,t,z0,W(k,"Bhutan",-.05,1),"#FFFFFF",out=16); s.head(c,"OH NO.",110,t,T1(k,"Oh no"),b+1,BLUE,out=18)
        for j,cc in enumerate(Q):
            i=IX9[cc]; X=x+w*(j+.5); z=pop(t,T[j],.22,.12); g=t>=DG[i]
            if z<=0: continue
            panel(c,X-w*.48,y,w*.96,h,min(1.,z),30,edge=RED if g else GOLD); c.save(); c.translate(X,y+300); c.scale(z,z); s.cell(c,t,i,0,0,w*.86,420.,lev,1.,sz=64.,barw=290.); c.restore()
            for tx,col in((("BOB","#FF6BB0"),("MATH",BLUE),(None,0))[j],):
                if tx: f=tw(tx,40,900)+44; rr(c,X-f/2,y-34,f,62,24,col); rr(c,X-f/2,y-34,f,62,24,"#FFFFFF",1,4); text(c,tx,X,y+12,40,"#FFFFFF",1,900)
            s.gone_stamp(c,t,i,X,y+310,60.); s.fly(c,t,i,X,y+260,60.)
        s.bob_(c,t); s.hud(c,t,lev); s.duo(c,t,92.,226.,1074.,160.,False)
    def do_win(s,c,t,a,b,al_):
        cam=V["tj"]; M,R=cam.M(t),cam.R(t); lev=LG(t); i=WIN; cx,cy=800.,610.; s.world(c,t,M,cx,cy,R,lev); t0=AT["f8"]-.05; th=T1("f8","Half of"); tg=AT["f9"]-.1; z=pop(t,t0,.3,.35)
        if z>0: x,y,_=spot(M,cx,cy,R,LP_[i]); ball(c,i,x,y-20,92*z,t,1.,True,mood=1.,look=(.2,-.2)); crown(c,x,y-20-92*z*.86,150*z,1.,5*math.sin(t*3))
        big(c,"TAJIKISTAN WINS!",960,300,150,t,t0,th,GOLD,out=24); big(c,"HALF OF IT IS HIGHER THAN",960,262,74,t,th,tg,"#FFFFFF",out=14); big(c,"3,300 m",960,370,120,t,T1("f8","three thousand"),tg,GOLD,out=20); confetti(c,t,t0) if t>=t0 else None
        u=ease((t-tg)/.45); bx,by,br=BOBX+(1420-BOBX)*u,BOBY+(545-BOBY)*u,BOBR+(180-BOBR)*u; u>0 and c.drawRect(skia.Rect.MakeWH(1920,1080),P("#060A24",.45*u)); s.bob_(c,t,x=bx,y=by,R=br,smile=1.3); u>.5 and crown(c,bx+br*.10,by-br*1.95,br*.9,1.,6*math.sin(t*2.1)+6); s.hud(c,t,lev); s.duo(c,t,112.+310*u,306.+1e4*(u>0),1070.,206.+260*u,u==0,gk_=dict(shock=1.,mood=-.4,look=(.9,-.4)) if u>0 and t<AT["f10"] else {}); big(c,"IT'S THE ROOF.",1420,960,92,t,T1("f10","the roof"),b+1,GOLD,out=16); s.bubb(c,t,"G",660.,560.,56,14); s.bubb(c,t,"B",bx-br*1.25,by-br*.55,56 if u>.5 else 40,14,-1)
    # --- to the very top ---------------------------------------------------------------------------------------------------
    def raft(s,c,t,x,y,k=1.,gk_={}):
        """Gut on the rubber duck, Math in a swimming ring"""
        yy=y+9*math.sin(t*2.); gut(c,x,yy-70*k,210*k,t,say=lips(t,"G"),**{**dict(mood=-.3,brow=.8,look=(.6,-.3),arms=.5),**gk_}); duck(c,x,yy,1.5*k,t); y2=y+10*math.sin(t*2.+1.4); x2=x+250*k; mth(c,x2,y2+34*k,190*k,t,say=lips(t,"M"),look=(.3,0)); c.save(); c.translate(x2,y2-26*k); c.scale(k,k)
        for j in range(12): c.drawArc(skia.Rect.MakeLTRB(-98,-24,98,40),j*30,30.5,False,butt(RED if j%2 else "#FFFFFF",34))
        c.restore()
    def do_town(s,c,t,a,b,al_):
        cam=V["town"]; M,R=cam.M(t),cam.R(t); lev=LG(t); k="g2"; s.world(c,t,M,960,500,R,lev,Ground()); z=pop(t,T1(k,"La Rinc"),.22,.35); s.head2(c,"WHERE DO WE GO?",160,100,t,T1("g1","Where"),AT["g2"]-.05,GOLD); s.head2(c,"HIGHEST TOWN IN THE WORLD",140,80,t,T1(k,"the highest"),T1(k,"And after"),GOLD); s.head2(c,"1 PLACE LEFT...",150,110,t,T1(k,"there's only"),b+1,"#FFFFFF")
        if z>0 and R>1500: x,y,_=spot(M,960,500,R,ll(-69.45,-14.63)); ringmark(c,x,y,24*z,t,GOLD); c.save(); c.translate(x,y-70); c.scale(z,z); text(c,"LA RINCONADA, PERU",0,-50,66,"#FFFFFF",1,900,out=13); text(c,"5,100 m",0,14,62,GOLD,1,900,out=12); c.restore()
        water(c,-20,1940,960,1090,t,.93,11.); s.raft(c,t,210.,1010.,1.,dict(shock=.8) if t<AT["g2"] else {}); water(c,-20,1940,1022,1090,t+2,.90,9.,back=False); t<AT["g2"] and s.bubb(c,t,"G",330.,700.,48,18); s.bob_(c,t); s.hud(c,t,lev,only=True)
    def do_tip(s,c,t,a,b,al_):
        """the last piece of land in the world"""
        k="g5"; hz=640.; c.drawRect(skia.Rect.MakeWH(1920,1080),grad0((0,0),(0,hz),("#123A8C","#3E86D8","#BFE6FF"))); c.drawCircle(1500,250,74,P("#FFF6C8")); c.drawCircle(1500,250,150,P("#FFF6C8",.16)); [cloud(c,(x+14*t)%2300-180,y,k_,.85) for x,y,k_ in((120,470,.9),(820,400,.6),(1650,500,1.1))]; c.drawRect(skia.Rect.MakeLTRB(0,hz,1920,1080),grad0((0,hz),(0,1080),("#4FB0EA","#0B3E8C"))); rg=np.random.default_rng(4)
        for j in range(46): y=hz+8+(j/46)**1.7*430; x=(rg.uniform(0,2100)+20*t*(1 if j%2 else -1))%2100-90; w=14+(y-hz)*.22; c.drawLine(x,y,x+w,y,P("#E8FAFF",.30,2+(y-hz)*.008))
        z=pop(t,a-.25,.5,.05); cx,yw=960.,860.; c.save(); c.translate(cx,yw); c.scale(z,z); top=(0,-420); pr=skia.Path().moveTo(-470,40).lineTo(-330,-96).lineTo(-262,-120).lineTo(-170,-262).lineTo(-118,-290).lineTo(0,-420).lineTo(92,-300).lineTo(150,-282).lineTo(246,-130).lineTo(330,-108).lineTo(470,40).close(); c.drawPath(pr,P("#FFFFFF",1,12)); c.drawPath(pr,P("#55607E")); c.save(); c.clipPath(pr,skia.ClipOp.kIntersect,True); c.drawPath(skia.Path().moveTo(0,-430).lineTo(40,-300).lineTo(10,-180).lineTo(70,-60).lineTo(30,60).lineTo(480,60).lineTo(480,-430).close(),P("#3C4562")); c.drawPath(skia.Path().moveTo(-480,-430).lineTo(480,-430).lineTo(480,-170).lineTo(250,-170).lineTo(206,-118).lineTo(150,-196).lineTo(108,-120).lineTo(52,-214).lineTo(4,-132).lineTo(-52,-226).lineTo(-104,-128).lineTo(-150,-196).lineTo(-214,-110).lineTo(-260,-170).lineTo(-480,-170).close(),P("#F4FAFF")); c.drawPath(skia.Path().moveTo(0,-430).lineTo(40,-300).lineTo(24,-214).lineTo(52,-214).lineTo(108,-120).lineTo(150,-196).lineTo(206,-118).lineTo(260,-180).lineTo(480,-170).lineTo(480,-430).close(),P("#C9DCF4")); c.restore()
        tb=T1(k,"The border"); tc=T1(k,"The other"); ts=T1(k,"So they"); q=ease((t-tb)/.5)
        if q>0: p=P(RED,1,9); p.setPathEffect(skia.DashPathEffect.Make([26,16],0)); c.drawPath(skia.Path().moveTo(0,-424).lineTo(40*q,-424+124*q).lineTo(10+30*(1-q),-424+244*q).lineTo(70*q,-424+364*q).lineTo(40*q,-424+470*q),p)
        c.restore(); n,ch=IX9["np"],IX9["cn"]; tg=AT["g4"]-.05; zn=pop(t,tg,.25,.3); d=ease((t-tc)/.3); sh=ease((t-ts)/.35); hop=10*abs(math.sin((t-tg)*7))*(t<Z_("g4")+.3)
        water(c,-20,1940,yw,1090,t,.90,13.)
        if zn>0: x,y=cx-92*d+14*sh,yw-420-64+46*d-hop; ball(c,n,x,y,84*zn,t,1.,True,mood=1.-1.3*d+.5*sh,look=(.6*d,0),roll=-.10*d); (crown(c,x,y-76*zn,128*zn,1.,4*math.sin(t*4)) if t<ts else halfcrown(c,x,y-74,128,-1,-9))
        if d>0: x,y=cx+92+(300*(1-d))-14*sh,yw-420-64+46+260*(1-d)**2; ball(c,ch,x,y,84,t,1.,True,mood=.6,look=(-.6,0),roll=.10); t>=ts and halfcrown(c,x,y-74,128,1,9)
        s.head2(c,"THE TOP OF MOUNT EVEREST",106,82,t,T1("g3","The top"),T1("g4","Ha"),"#FFFFFF"); s.head2(c,"8,849 m",226,130,t,T1("g3","Eight"),T1("g4","Ha"),GOLD); s.head2(c,"NEPAL WINS AFTER ALL?",116,92,t,T1("g4","So Nepal"),AT["g5"]-.05,GOLD); s.head2(c,"ONLY HALF!",100,120,t,AT["g5"]-.03,tb,"#FFFFFF")
        for tx,x,T,col in(("NEPAL",600,tb+.2,"#FFFFFF"),("CHINA",1330,tc,"#FFFFFF")): big(c,tx,x,760,84,t,T,b+1,col,out=15)
        s.head2(c,"THEY HAVE TO SHARE",100,104,t,ts,b+1,GOLD); s.raft(c,t,210.,1010.,1.,dict(cheer=1.,mood=1.,shock=0.) if tg<=t<AT["g5"] else dict(mood=.6,brow=0.)); water(c,-20,1940,1022,1090,t+2,.90,9.,back=False); AT["g4"]-.05<=t<AT["g5"]-.1 and s.bubb(c,t,"G",330.,700.,46,16); s.bob_(c,t); s.hud(c,t,LG(t),only=True)
    def quiz_tip(s,c,t,a,b):
        def pic(c,t,j,f): r=29*(1,3.3,100)[j]**(1/3); c.drawCircle(0,-10,r,skia.Paint(AntiAlias=True,Shader=rad(-r*.3,-10-r*.35,r*1.35,(("#D9F4FF",1,0),("#4FB7EE",1,.4),("#0B3E8C",1,1))))); c.drawCircle(0,-10,r,P("#E8FAFF",.9,4))
        s.quiz(c,t,a,b,"g6",[("HOW MUCH WATER","How much"),("DO YOU NEED?","for that")],("1x ALL OCEANS","3x ALL OCEANS","100x ALL OCEANS"),("A: as","B: three","Or C"),1,"tip","g7",pic=pic); s.duo(c,t,1510.,1750.,1060.,260.,False); s.bob_(c,t,x=1640.,y=250.,R=96.,eat=False)
    # --- all numbers --------------------------------------------------------------------------------------------------------
    def do_table(s,c,t,a,b,al_):
        c.drawRect(skia.Rect.MakeWH(1920,1080),P("#060A24",.60)); q=T1("h1","Pause"); big(c,"HOW HIGH MUST THE SEA RISE TO SINK HALF OF YOUR COUNTRY?",960,58,50,t,a+.02,col=GOLD,out=8); n=28; w=1888/7; h=(1070-84)/n
        for j,i in enumerate(sorted(range(N9),key=lambda i:SN9[i])):
            x,y=18+w*(j//n),84+h*(j%n+.5); z=min(1.,max(0.,(t-a-.03*(j//n)-.008*(j%n))/.15)); v=LV[i]; col="#FF8A9A" if v<10 else "#FFB36B" if v<100 else "#FFE08A" if v<400 else "#9FE8A8" if v<1000 else "#8FE3FF"
            if z<=0: continue
            i==WIN and rr(c,x-4,y-h*.49,w-8,h*.98,9,"#7A5A10",z); chip(c,i,x+14,y,13.5,z); tx=nr(i); wv=tw(tx,24,900); text(c,UP9[i],x+33,y+8,fit(UP9[i],22.5,800,w-58-wv),"#FFFFFF",z,800,"l"); text(c,tx,x+w-16,y+8.5,24,col,z,900,"r")
    def do_slurp(s,c,t,a,b,al_):
        """Bob drinks the ocean with a straw"""
        t0=Z_("h2")+.05; t1=AT["h3"]-.12; u=min(1.,max(0.,(t-t0)/(t1-t0))); lev=8849*(1-u/.52)**2 if u<.52 else 0.; dr=-11200*((u-.52)/.48)**1.5 if u>=.52 else 0.; cx,cy,R=700.,590.,440.; M=turn(ll(-38+9*min(t,t1)-9*a+2.6*max(0.,t-t1),16)); s.world(c,t,M,cx,cy,R,lev,Ground(),drain=dr); g=u*(1-.0*u); bx,by,br=1500.,455.+30*ease(u),160+38*ease(u); sl=t0<=t<t1; wob=6*math.sin(t*38)*sl
        if t<AT["h3"]+.1:      # the straw
            v=1-ease((t-AT["h3"]+.15)/.2); x0,y0=bx-br*.34,by+br*.40; x1,y1=cx+150,cy-40; p=skia.Path().moveTo(x0,y0).lineTo(x0-120,y0+14).lineTo(x1,y1); c.drawPath(p,P("#1B2140",v,44)); c.drawPath(p,P("#FFFFFF",v,34)); q=butt(RED,34,v); q.setPathEffect(skia.DashPathEffect.Make([26,26],-t*(260 if sl else 0))); c.drawPath(p,q); c.drawOval(skia.Rect.MakeLTRB(x1-40,y1-14,x1+40,y1+18),P("#E8FAFF",.8*v,5)); sl and [c.drawCircle(x1+60*math.cos(j*1.3+t*9),y1+18*math.sin(j*1.3+t*9),7,P("#E8FAFF",.9)) for j in range(6)]
        td=AT["h5"]-.1; s.bob_(c,t,x=bx+wob,y=by+wob*.5,R=br,eat=False,gulp=.35*sl,say=lips(t,"B"),brow=.9*(AT["h3"]-.1<t<AT["h4"]),smile=-.6 if AT["h3"]-.1<t<AT["h4"]-.1 else 1.,look=(-.8,.3) if t<td else (-.5,.1),lid=.0 if sl else .1)
        if t>=AT["h3"]:
            zz=pop(t,AT["h3"]-.05,.3,.3); x,y,_=spot(M,cx,cy,R,ll(-36,30)); whale(c,x,y,.82*zz,t); big(c,"?",x-20,y-92,90,t,AT["h3"]+.4,b+1,GOLD,out=14); [fish(c,cx+X,cy+Y-34*abs(math.sin(t*6+j)),.62*zz,t,col,sg) for j,(X,Y,col,sg) in enumerate(((-120,230,"#FF8A3C",1),(60,290,"#FFC83D",-1)))]
        lv=max(-10935.,lev+dr); y_=26; panel(c,30,y_,430,196,1.,26); text(c,"SEA LEVEL",58,y_+46,34,"#BFE6FF",1,800,"l"); tx=f"{lv:,.0f} m"; text(c,tx,58,y_+130,fit(tx,92,900,374),"#FFFFFF" if lv>=0 else "#FF9AA4",1,900,"l",out=8); text(c,feet(lv),58,y_+177,38,"#E8FAFF",1,800,"l",out=5)
        big(c,"SLUUUUURP!",1420,860,130,t,t0,t1,"#FFFFFF",out=22,rot=-4); big(c,"TOO SALTY.",1480,860,110,t,AT["h3"]-.03,AT["h4"]-.1,GOLD,out=18)
        t<td and s.duo(c,t,130.,1e4,1066.,250.,False,dict(shock=1.,look=(.8,-.4)) if t>=t0 else {}); AT["h4"]-.05<=t<td and s.bubb(c,t,"G",250.,770.,46,16)
        if t>=td:
            z=pop(t,td,.25,.25); c.save(); c.translate(1500,860); c.scale(z,z); pu=1+.04*math.sin(t*7); c.scale(pu,pu); rr(c,-330,-72,660,144,40,"#FFFFFF"); rr(c,-320,-62,640,124,34,"#FF2D46"); text(c,"SUBSCRIBE",0,33,92,"#FFFFFF",1,900); c.restore(); tz=T1("h5","dessert"); z=pop(t,tz,.3,.3); big(c,"WHAT SHOULD BOB EAT NEXT?",1420,1016,56,t,tz+.2,b+1,GOLD,out=11)
            if z>0:      # an ice cream with a moon on top
                c.save(); c.translate(1216,520); c.rotate(-10); c.scale(z,z); p=skia.Path().moveTo(-74,0).lineTo(74,0).lineTo(0,230).close(); c.drawPath(p,P("#FFFFFF",1,12)); c.drawPath(p,P("#D9954A")); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); [c.drawLine(-160+36*j,0,-40+36*j,240,P("#9C6226",1,5)) for j in range(9)]; [c.drawLine(160-36*j,0,40-36*j,240,P("#9C6226",1,5)) for j in range(9)]; c.restore(); s.europa(c,0,-62,98,t); c.drawCircle(8,-172,24,P("#FFFFFF")); c.drawCircle(8,-172,20,P(RED)); c.drawPath(skia.Path().moveTo(10,-190).quadTo(18,-222,44,-230),P("#2E7D3A",1,6)); c.restore()
