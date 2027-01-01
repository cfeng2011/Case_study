"""x11, part 3b: the ice cube from Jupiter, up to the top of the Eiffel Tower, up to the top of the Burj Khalifa"""
from scenes11a import *
import worlds
TWN=("ie","be","id","gb","pl","ua","fr","de","ru","au","br","eg","jp","ar","bo"); KE=2.2; KB=.885; BIG6=("ru","au","br","eg","jp","ar"); BUR6=("it","ca","us","pe","no","es"); BUN=("it","ca","us","pe","no","es"); HI4=("mx","za","ch","zm")
V["tower"]=Glide([(st("tower")[0]-.5,-25,42,500),(W("c1","Three hundred"),-20,48,560),(AT["c2"]-.1,-8,53,1500),(W("c2","Ireland",.25),-7.8,53.3,2300),(W("c2","Belgium",.15),4.6,50.6,2600),(W("c2","Indonesia",.5),3.5,50.9,2450),(W("c2","The United",.4),-2.5,54.2,2150),(W("c2","higher"),-2.5,54.2,2100),(W("c2","Poland",.1),19,52,2200),(W("c2","Ukraine",.15),31,48.8,2100),(Z_("c2")+.1,24,48.5,1700),(AT["c3"]+.3,3.2,46.6,2700),(W("c4","Gone"),2.8,46.7,3000),(W("c5","Germany",.1),10.2,51,2900),(W("c5","And then",.3),40,55,1100)],.24)
V["half"]=Glide([(st("half")[0]-.5,10,20,470),(Z_("c6")+1,110,12,470)],.3)
V["bo"]=Glide([(st("bolivia")[0]-.4,-58,-14,1100),(AT["c9"]+.6,-63.6,-15.6,2700),(AT["c10"]+.3,-65.5,-16.3,3300),(W("c10","But most"),-62.5,-15.5,2800),(Z_("c10")+.5,-62.5,-15.2,2600)],.28)
V["burj"]=Glide([(st("burj")[0]-.5,-50,-5,620),(AT["d2"],10,30,520)],.3)
V["b2"]=Glide([(st("burj2")[0]-.5,20,15,480),(Z_("d5")+1,70,15,480)],.3)
V["china"]=Glide([(st("china")[0]-.5,26,-10,820),(W("d12","longer"),27.5,-14,1000),(W("d12","even China"),103,35,820),(Z_("d12")+.6,95,32,640)],.3)
class SceneB(SceneA):
    # --- Europa ------------------------------------------------------------------------------------------------------
    def europa(s,c,x,y,R,t,cut=0.,a=1.): OR.globe(c,OR.load(WT+"w_europa.png"),x,y,R,t*.12,.18,0.,OR.load(WT+"h_europa.png"),.10,1.05,.25,al=a); cut>0 and s.wedge(c,x,y,R,cut)
    def wedge(s,c,x,y,R,u):
        """a piece is cut out: ice, water, rock"""
        w=118*u; p=skia.Path().moveTo(x,y); p.arcTo(skia.Rect.MakeLTRB(x-R,y-R,x+R,y+R),-62-w/2+30,w,False); p.close(); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); c.drawCircle(x,y,R*1.01,P("#F4FBFF")); c.drawCircle(x,y,R*.955,skia.Paint(AntiAlias=True,Shader=rad(x,y,R*.955,(("#0B3E8C",1,.80),("#1C6FC4",1,.90),("#4FB7EE",1,1))))); c.drawCircle(x,y,R*.84,skia.Paint(AntiAlias=True,Shader=rad(x,y,R*.84,(("#FFB060",1,0),("#C9682E",1,.30),("#7A4A34",1,.42),("#5A3A30",1,1)))))
        for i in range(40): rg=np.random.default_rng(i+3); w_=rg.uniform(-2.9,1.); r=rg.uniform(.34,.80)*R; c.drawCircle(x+r*math.cos(w_),y+r*math.sin(w_),rg.uniform(3,10),P("#3A2420",.35))
        c.restore(); c.drawPath(p,P("#FFFFFF",.9,4))
    def tongs(s,c,x0,y0,x,y,R,o=1.):
        """kitchen tongs from x0,y0 around a ball at x,y"""
        g=math.atan2(y-y0,x-x0); L=math.hypot(x-x0,y-y0); c.save(); c.translate(x0,y0); c.rotate(math.degrees(g)); q=R*(1.02+.5*(1-o))
        for sg in(-1,1): p=skia.Path().moveTo(0,0).cubicTo(L*.35,sg*q*.5,L*.55,sg*q*1.5,L-R*.1,sg*q*1.06).quadTo(L+R*.5,sg*q*.95,L+R*.62,sg*q*.60); c.drawPath(p,P("#2A3352",1,34)); c.drawPath(p,P("#C9D4EE",1,22)); c.drawPath(p,P("#FFFFFF",.8,6))
        c.drawCircle(0,0,26,P("#2A3352")); c.drawCircle(0,0,17,P("#AEBBD9")); c.restore()
    def do_moon(s,c,t,a,b,al_):
        k="b1"; jx=1560+14*math.sin(t*.3); backdrop_planet(c,"jupiter",jx,470,540,.95,.10); tb=AT["b2"]-.25; u=ease((t-tb)/.7); td=Z_("b3")+.02; f=max(0.,t-td); ts=td+.50; cut=ease((t-W(k,"under",-.1))/.5)*(1-ease((t-tb)/.35)); ex,ey,er=620+(960-620)*u,560+(330-560)*u,285+(150-285)*u; ey+=0 if t<td else min(1.,(f/.5)**2)*640
        if t>tb:      # the Earth with its sea below
            R=1500; y0=1080+1500-190*ease((t-tb)/.6); s.world(c,t,turn(ll(-28,18)),960,y0,R,65.2,glow=.6)
        if t<ts: s.europa(c,ex,ey,er*min(1.05,pop(t,a+.05,.35,.12)),t,cut)
        if cut>.5:
            for tx,(r,w),(X,Y),col in(("ICE",(.978,-60),(1010,250),"#F4FBFF"),("WATER",(.90,-32),(1040,390),"#7FD0F5"),("ROCK",(.62,-8),(1050,540),"#E8B48A")): X0,Y0=ex+er*r*math.cos(w*DEG),ey+er*r*math.sin(w*DEG); q=ease((cut-.5)*2); c.drawLine(X0,Y0,X0+(X-60-X0)*q,Y0+(Y-Y0)*q,P("#0A1030",q,9)); c.drawLine(X0,Y0,X0+(X-60-X0)*q,Y0+(Y-Y0)*q,P(col,q,4)); text(c,tx,X-46,Y+18,54,col,q,900,"l",out=10)
        z0=W(k,"twice",-.05)
        if z0<=t<tb:
            for X,r,tx,n,d in((1010,92,"ALL OUR OCEANS","1x",.35),(1330,92*2**(1/3),"EUROPA","2x",0.)): z=pop(t,z0+d*0+(.0 if n=="2x" else .30),.22,.3); z>0 and (c.save(),c.translate(X,850),c.scale(z,z),c.drawCircle(0,0,r,skia.Paint(AntiAlias=True,Shader=rad(-r*.3,-r*.35,r*1.35,(("#D9F4FF",1,0),("#4FB7EE",1,.4),("#0B3E8C",1,1))))),c.drawCircle(0,0,r,P("#E8FAFF",.9,4)),text(c,n,0,r*.30,r*.84,"#FFFFFF",1,900,out=10),text(c,tx,0,r+50,38,"#FFFFFF",1,900,out=8),c.restore())
        big(c,"EUROPA, A MOON OF JUPITER",640,86,78,t,W(k,"Europa",-.05),W(k,"It's covered",-.05),"#FFFFFF",out=12); big(c,"COVERED IN ICE",640,86,92,t,W(k,"It's covered",-.03),W(k,"And under",-.05),"#BFE6FF",out=12); big(c,"PROBABLY TWICE AS MUCH WATER",640,86,70,t,z0,tb,GOLD,out=12)
        if t>tb-.1:
            bx=1560+(2300-1560)*(1-ease((t-tb+.1)/.5)); by=250.; o=1. if t<td else max(0.,1-f*6); s.tongs(c,bx-120,by+40,min(ex,1200),min(ey,330.) if t>=td else ey,er,o) if t<ts else None; bob(c,bx,by,118,t,look=(-.8,-.5),say=lips(t,"B"),brow=.8,lid=.05); hat(c,bx+12,by-118*.98,148,6+3*math.sin(t*2)); s.bubb(c,t,"B",bx-200,262.,50,14,-1); y=1075+440*(1-ease((t-AT["b3"]+.25)/.3)); t>AT["b3"]-.3 and (gut(c,260,y,420,t,say=lips(t,"G"),shock=1.,mood=-1.,brow=1.,look=(.9,.9),arms=1.),s.bubb(c,t,"G",380.,640.,54,14))
        if t>=ts:
            v=t-ts
            for j in range(70): rg=np.random.default_rng(j+70); w=rg.uniform(.08*PI,.92*PI); q=rg.uniform(500,1500); X,Y=960+q*v*math.cos(w),960-q*v*math.sin(w)+1000*v*v; c.drawCircle(X,Y,rg.uniform(6,34)*(1-.3*v),P(("#E8FAFF","#7FD0F5","#3FA9E8")[j%3],.95))
            water(c,-20,1940,960-1060*ease(v/max(.3,b-ts-.02)),1090,t*1.6,.97,26.); big(c,"SPLASH!",960,420,230,t,ts+.05,b+1,"#FFFFFF",out=26,rot=-5)
    # --- the Eiffel Tower ------------------------------------------------------------------------------------------------
    def side(s,c,t,lev,K=KE,dx=0.,**k):
        if dx>640: return None
        c.save(); c.translate(dx,0); Y=s.gauge(c,t,lev,K,k.pop("named",TWN),**k); c.restore(); return Y
    def do_tower(s,c,t,a,b,al_):
        cam=V["tower"]; M,R=cam.M(t),cam.R(t); lev=LG(t); O=[i for i in ORD if a-1<DG[i]<b+1]; loud=("ie","be","gb","pl","ua"); s.world(c,t,M,GX,GY,R,lev); t0=W("c1","So let",-.05); bb=W("c2","That's just",-.05); be=W("c2","Poland",-.1); s.pops(c,t,cam,loud=loud,who=[i for i in range(N9) if CC9[i]!="id"]); s.names(c,t,[i for i in O if CC9[i]!="id"],cam,loud=loud,key="tower",x1=1240.)
        if t>=t0:
            u=ease((t-t0)/.5); Y=s.side(c,t,lev,dx=640*(1-u),tw_=("eiffel","ben") if bb<=t<be else ("eiffel",),others=not bb<=t<be); big(c,"330 m",1634+62,Y(330)+6,46,t,W("c1","Three hundred",-.05),b,GOLD,out=8,al_="l")
            if bb<=t<be: text(c,"BIG BEN 96 m",1790,Y(0)+22,26,GOLD,1,900,out=6)
        i0,ti,te=IX9["id"],W("c2","Indonesia",-.08),W("c2","The United",.45)
        if ti<=t<te: z=pop(t,ti,.22,.15)*min(1.,(te-t)/.14); c.save(); c.translate(920,420); c.scale(z,z); panel(c,-330,-180,660,350,1.,28,ba=.92,edge=GOLD); s.cell(c,t,i0,0,-50,600,200,lev,1.,sz=40.); s.gone_stamp(c,t,i0,0,-50,54.); c.restore(); s.fly(c,t,i0,920,370)
        low(c,"NOW IT GETS SERIOUS",t,W("c1","Now"),t0,"#FFFFFF"); low(c,"THE EIFFEL TOWER",t,W("c1","the Eiffel",-.05),AT["c2"]-.1); s.bob_(c,t); s.hud(c,t,lev); s.duo(c,t); s.says(c,t)
        v=t-a
        if v<.7: water(c,-20,1940,-60+1200*ease(v/.7),1090,t*1.6,.97*(1-.3*v),26.) if 0 else c.drawRect(skia.Rect.MakeWH(1920,1080),P("#3FA9E8",.95*(1-ease(v/.5))))
    def card_(s,c,t,i,lev,t0,T,t1,x=967.,y=112.,stampy=272.):
        """name, flag and bar of one country next to the level, the stamp when it goes"""
        if not t0<=t<t1: return
        z=pop(t,t0,.2,.15); c.save(); c.translate(x,y); c.scale(z,z); panel(c,-294,-86,588,196,1.,26,ba=.90); chip(c,i,-234,-26,40); f=fit(UP9[i],60,900,420); text(c,UP9[i],-180,-4,f,"#FFFFFF",1,900,"l"); bar(c,-264,40,410,40,share(i,lev) if t<T else max(.5,share(i,lev)),t,1.,t>=T); c.restore(); stamp(c,f"GONE AT {nr(i)}",x,stampy,58,t,T+.02,t1)
    def do_france(s,c,t,a,b,al_):
        cam=V["tower"]; M,R=cam.M(t),cam.R(t); lev=LG(t); O=[i for i in ORD if a-1<DG[i]<b+1]; fr=IX9["fr"]; s.world(c,t,M,GX,GY,R,lev); Y=s.side(c,t,lev); T=float(DG[fr]); s.pops(c,t,cam,loud=("fr",)); s.names(c,t,[i for i in O if i!=fr],cam,key="fra",x1=1240.); m0=W("c3","Mont",-.05); z=pop(t,m0,.22,.4)
        if z>0: x,y,_=spot(M,GX,GY,R,ll(6.865,45.833)); c.save(); c.translate(x,y); c.scale(z,z); c.drawPath(skia.Path().moveTo(-58,0).lineTo(0,-104).lineTo(58,0).close(),P("#5E6984")); c.drawPath(skia.Path().moveTo(-24,-61).lineTo(0,-104).lineTo(24,-61).lineTo(10,-72).lineTo(0,-57).lineTo(-11,-72).close(),P("#FFFFFF")); c.drawPath(skia.Path().moveTo(-58,0).lineTo(0,-104).lineTo(58,0).close(),P("#FFFFFF",1,5)); text(c,"MONT BLANC",0,48,42,"#FFFFFF",1,900,out=9); text(c,"4,806 m",0,92,40,GOLD,1,900,out=8); c.restore()
        s.card_(c,t,fr,lev,W("c4","And half",-.1),T,b); h0=W("c4","That's only",-.05); h1=T
        if t>=h0: q=pop(t,h0,.2,.4); c.save(); c.translate(1724,Y(172)-64); c.scale(q,q); text(c,"THE MIDDLE",0,0,38,GOLD,1,900,out=8); c.restore(); arrow(c,1690,Y(172)-54,1652,Y(172)-8,GOLD,6)
        s.bob_(c,t); s.hud(c,t,lev); s.duo(c,t); s.says(c,t)
    def grid(s,c,t,codes,lev,t0,box=(22,236,1236,690),cols=3,sz=36.,fly=True,a=1.,hi=None):
        """some countries next to each other in the same sea"""
        n=len(codes); r=math.ceil(n/cols); w=box[2]/cols; h=box[3]/r
        for j,q in enumerate(codes):
            i=IX9[q]; x=box[0]+w*(j%cols+.5); y=box[1]+h*(j//cols)+(h-sz*2.45)/2; z=min(1.,max(0.,(t-t0-.05*j)/.18))
            if z<=0: continue
            hi==q and rr(c,x-w*.48,y-(h-sz*2.45)/2+2,w*.96,h-6,24,GOLD,.9,5); s.cell(c,t,i,x,y,w*.90,h-sz*2.75,lev,a*z,sz=sz)
        for j,q in enumerate(codes):
            i=IX9[q]; x=box[0]+w*(j%cols+.5); y=box[1]+h*(j//cols)+(h-sz*2.45)/2; s.gone_stamp(c,t,i,x,y+8,min(52.,w*.10)); fly and s.fly(c,t,i,x,y-20)
    def do_big(s,c,t,a,b,al_):
        lev=LG(t); t0=W("c5","And then",-.05); O=[i for i in ORD if a-1<DG[i]<b+1]
        if t<t0+.25: cam=V["tower"]; M,R=cam.M(t),cam.R(t); s.world(c,t,M,GX,GY,R,lev,a=1-ease((t-t0)/.25)); s.pops(c,t,cam,loud=("de",)); s.names(c,t,[i for i in O if DG[i]<t0],cam,loud=("de",),key="ger",x1=1240.)
        s.side(c,t,lev); t>=t0 and (s.grid(c,t,BIG6,lev,t0),low(c,"THE BIGGEST COUNTRY IN THE WORLD",t,W("c5","the biggest",-.05),W("c5","at two",-.05),sz=54.,y=990.)); s.bob_(c,t); s.hud(c,t,lev); s.duo(c,t,104.,262.,1074.,172.,False)
    def do_half(s,c,t,a,b,al_):
        cam=V["half"]; M,R=cam.M(t),cam.R(t); lev=LG(t); k="c6"; s.world(c,t,M,GX,GY+10,R,lev); Y=s.side(c,t,lev); h0=W(k,"Half",-.05); d0=W(k,"And the top",-.05)
        big(c,"STOP!",GX,560,250,t,a+.02,W(k,"Two hundred",-.05),RED,out=26,rot=-5); big(c,"98 GONE",GX,520,190,t,W(k,"number",-.05),d0,RED,out=22); big(c,"97 LEFT",GX,720,150,t,h0,d0,"#FFFFFF",out=18); low(c,"HALF OF ALL COUNTRIES",t,h0,d0,y=985.); low(c,"THE TOP IS STILL DRY!",t,d0,b,y=985.)
        if t>=d0: q=pop(t,d0,.25,.3); c.save(); c.translate(1600,Y(314)); c.scale(q,q); arrow(c,-120,0,0,0,GOLD,11); text(c,"DRY!",-136,20,58,GOLD,1,900,"r",out=10); c.restore()
        s.bob_(c,t); s.hud(c,t,lev); s.duo(c,t)
    def cutpic(s,codes,w=330,h=250):
        R_=[s.fitcut(IX9[k],w,h) for k in codes]; return lambda c,t,j,f: s.drawcut(c,IX9[codes[j]],R_[j],0,-14,1.,f)
    def quiz_tower(s,c,t,a,b): s.quiz(c,t,a,b,"c7",[("WHO GOES UNDER BEFORE","And one"),("THE TOP OF THE TOWER?","to the top")],("ITALY","CANADA","BOLIVIA"),("A: Italy","B: Canada","Or C"),2,"tower","c8",pic=s.cutpic(("it","ca","bo"))); s.duo(c,t,1510.,1750.,1060.,260.); s.bob_(c,t,x=1640.,y=250.,R=96.,eat=False)
    def do_bolivia(s,c,t,a,b,al_):
        cam=V["bo"]; M,R=cam.M(t),cam.R(t); lev=LG(t); O=[i for i in ORD if a-1<DG[i]<b+1]; bo=IX9["bo"]; T=float(DG[bo]); s.world(c,t,M,GX,GY,R,lev); s.side(c,t,lev); s.pops(c,t,cam,loud=("bo",)); s.names(c,t,[i for i in O if i!=bo],cam,key="bol",x1=1240.); z=pop(t,W("c10","Its",-.05),.22,.4); w=W("c10","lowland",-.05)
        if z>0: x,y,_=spot(M,GX,GY,R,ll(-68.13,-16.5)); ringmark(c,x,y,22*z,t,GOLD); c.save(); c.translate(x-10,y-64); c.scale(z,z); text(c,"LA PAZ",0,-40,50,"#FFFFFF",1,900,out=10); text(c,"3,600 m",0,6,46,GOLD,1,900,out=9); c.restore()
        x,y,_=spot(M,GX,GY,R,ll(-61.9,-18.0)); big(c,"LOWLAND + JUNGLE",x,y,58,t,w,T,"#FFFFFF",out=11); s.card_(c,t,bo,lev,W("c10","But most",-.1),T,b); s.bob_(c,t); s.hud(c,t,lev); s.duo(c,t); s.says(c,t)
    # --- the Burj Khalifa ----------------------------------------------------------------------------------------------------
    def do_burj(s,c,t,a,b,al_):
        lev=LG(t); t1=W("d1","Next one",-.05); t2=W("d1","Eight",-.05); t3=AT["d2"]-.15; u=ease((t-t1)/.7); K=math.exp(math.log(KE)+(math.log(KB)-math.log(KE))*u); O=[i for i in ORD if a-1<DG[i]<b+1]
        if t<t3+.2: cam=V["burj"]; M,R=cam.M(t),cam.R(t); s.world(c,t,M,GX,GY,R,lev,a=1-ease((t-t3)/.2)); s.pops(c,t,cam,who=[i for i in O if DG[i]<t3]); s.names(c,t,[i for i in O if DG[i]<t3-.5],cam,key="bu",x1=1240.)
        if u<1: Y=s.side(c,t,lev,K,named=TWN if u<=0 else (),others=u<=0,tw_=("eiffel","burj") if 0 else ("eiffel",) if u<=0 else ("small",),marks=50 if u<.5 else 100)
        else: Y=s.side(c,t,lev,K,named=BUN,tw_=("small","burj"),marks=100)
        if 0<u<1: c.save(); c.clipRect(skia.Rect.MakeLTRB(1276,262,1904,1056)); c.translate(1634,1030+900*(1-ease((t-t1-.15)/.55))); c.scale(K,K); burj(c); c.restore()
        big(c,"GOODBYE, EIFFEL TOWER!",690,500,88,t,a+.05,t1,GOLD,out=14,rot=-3); low(c,"BURJ KHALIFA",t,W("d1","the Burj",-.05),t3); big(c,"828 m",1634+40,Y(828)+14,46,t,t2,b,GOLD,out=8,al_="l"); t>=t3 and s.grid(c,t,BUR6,lev,t3,hi="no" if t>=AT["d3"]-.05 else None); s.bob_(c,t); s.hud(c,t,lev)
        if t<t3: s.duo(c,t)
        else: s.duo(c,t,104.,262.,1074.,172.,False); s.says(c,t,150.,860.,40,24)
    def do_spain(s,c,t,a,b,al_):
        lev=LG(t); s.side(c,t,lev,KB,named=BUN,tw_=("small","burj"),marks=100)
        for j,q in enumerate(("no","es")):
            x=330.+640*j; z=pop(t,a+.04*j,.22,.12); c.save(); c.translate(x,560); c.scale(z,z); panel(c,-300,-300,600,630,1.,32,edge=GOLD if j else "#8FA2FF"); c.restore(); z>.5 and s.cell(c,t,IX9[q],x,490,540,390,lev,min(1.,z),sz=54.,barw=330.); s.gone_stamp(c,t,IX9[q],x,500,60.); s.fly(c,t,IX9[q],x,460)
        low(c,"+220 m",t,W("d4","two hundred",-.05),b+.1,GREEN,y=985.) if 0 else None; s.bob_(c,t); s.hud(c,t,lev); s.duo(c,t,104.,262.,1074.,160.,False)
    def do_burj2(s,c,t,a,b,al_):
        cam=V["b2"]; M,R=cam.M(t),cam.R(t); lev=LG(t); k="d5"; n0=W(k,"Only",-.05); O=[i for i in ORD if a-1<DG[i]<b+1]; u=ease((t-n0)/.4); s.world(c,t,M,GX,GY,R,lev,a=1-.78*u); Y=s.side(c,t,lev,KB,named=BUN,tw_=("small","burj"),marks=100); s.pops(c,t,cam); u<.1 and s.names(c,t,[i for i in O if DG[i]<n0-.4],cam,key="b2",x1=1240.); low(c,"THERE GOES THE BURJ KHALIFA!",t,W(k,"And there",-.05),n0,sz=70.)
        if t>=n0:
            A=[i for i in ORD if DG[i]>Z_(k)+.3]; G=s.places("thirty",lambda: rows(sorted(A,key=lambda i:NM9[i]),40,350,1262,860,kmax=4,fmax=46.,rf=.62)); big(c,f"{len(A)} LEFT",660,292,110,t,n0,col=GOLD,out=14)
            for j,i in enumerate(sorted(A,key=lambda i:NM9[i])): x,y,r,tx_,by,f=G[i]; z=pop(t,n0+.05+.012*j,.2,.25); z>0 and (small(c,i,x,y,r*z,.05*math.sin(t*1.3+i)),text(c,UP9[i],tx_,by,f*min(1.,z),"#FFFFFF",1,800,"l",out=5))
        s.bob_(c,t); s.hud(c,t,lev); s.duo(c,t,104.,262.,1074.,170.,False)
    def quiz_burj(s,c,t,a,b): s.quiz(c,t,a,b,"d6",[("WHO STAYS DRY","Who stays"),("THE LONGEST?","the longest")],("SWITZERLAND","MEXICO","ZAMBIA"),("A: Switz","B: Mexico","Or C"),2,"burj","d7",pic=s.cutpic(("ch","mx","zm"))); s.duo(c,t,1510.,1750.,1060.,260.); s.says(c,t,1540.,700.,40,14,-1); s.bob_(c,t,x=1640.,y=250.,R=96.,eat=False)
    def do_high(s,c,t,a,b,al_):
        lev=LG(t); s.grid(c,t,HI4,lev,a,(22,236,1256,640),2,46.); s.ticker(c,t); s.hud(c,t,lev); T=float(DG[IX9["ch"]]); s.bob_(c,t); s.bubb(c,t,"B",1560.,170.,54,12,-1); s.duo(c,t,104.,262.,1074.,172.,False)
    def do_blob(s,c,t,a,b,al_):
        """a cut through the Earth: the hot blob below Africa"""
        k="d11"; cx,cy,R=960.,770.,500.; tb=W(k,"there's a giant",-.05); tp=W(k,"and it pushes",-.05); u=ease((t-tb)/.8); v=ease((t-tp)/.8); z=pop(t,a,.3,.06); c.save(); c.translate(cx,cy); c.scale(z,z); cmb=.546*R; lift=(18+44*v)
        def crust(r,ex=0.):
            p=skia.Path(); n=220
            for i in range(n+1): w=-PI/2+2*PI*i/n; d=math.degrees((w+PI/2+PI)%(2*PI)-PI); h=lift*.5*(math.tanh((d+27)/2.2)-math.tanh((d-22)/2.2)); q=r+h+ex+2.2*math.sin(w*41)*(abs(d)<29); (p.lineTo if i else p.moveTo)(q*math.cos(w),q*math.sin(w))
            p.close(); return p
        c.drawCircle(0,0,R+20,skia.Paint(AntiAlias=True,Shader=rad(0,0,R+20,(("#1C5FA8",1,.9),("#3FA9E8",1,1))))); c.drawCircle(0,0,R+20,P("#E8FAFF",.9,4)); q=crust(R); c.drawPath(q,P("#4E9E5A")); c.drawPath(crust(R-9),P("#7A5A3A")); c.drawCircle(0,0,R-18,skia.Paint(AntiAlias=True,Shader=rad(0,0,R-18,(("#C9402A",1,.5),("#8E2A22",1,.75),("#5A1E22",1,1)))))
        rg=np.random.default_rng(5)
        for i in range(70): w=rg.uniform(0,2*PI); r=rg.uniform(.60,.93)*R; c.drawArc(skia.Rect.MakeXYWH(r*math.cos(w)-40,r*math.sin(w)-20,80,40),rg.uniform(0,360),120,False,P("#FF8A5C",.13,5))
        if u>0:      # the blob
            p=skia.Path(); n=60; H=(.24+.03*math.sin(t*1.6))*R*u
            for i in range(n+1): g=-34+68*i/n; e=math.cos(g/34*PI/2)**.7 if abs(g)<34 else 0.; r=cmb-6+H*e*(1+.10*math.sin(g*.23+t*1.9)); w=(g-90)*DEG; (p.lineTo if i else p.moveTo)(r*math.cos(w),r*math.sin(w))
            for i in range(n+1): g=34-68*i/n; w=(g-90)*DEG; p.lineTo((cmb-10)*math.cos(w),(cmb-10)*math.sin(w))
            p.close(); m=blurp("#FFB03A",.75*u,26,18); c.drawPath(p,m); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=rad(0,-cmb,.36*R,(("#FFF3B0",1,0),("#FFB03A",1,.45),("#FF5A2E",1,1)))))
        c.drawCircle(0,0,cmb,skia.Paint(AntiAlias=True,Shader=rad(0,0,cmb,(("#FFFBE0",1,0),("#FFE27A",1,.36),("#FFB03A",1,.40),("#F2801E",1,1))))); 
        if v>0:
            for j,g in enumerate((-15,0,15)): w=(g-90)*DEG; q_=(t*1.1+j*.2)%1; r0=cmb+.27*R+12+26*q_; r1=min(R-34,r0+80); arrow(c,r0*math.cos(w),r0*math.sin(w),r1*math.cos(w),r1*math.sin(w),"#FFFFFF",11,min(1.,v*2)*(1-.5*q_))
        for j,cc in enumerate(("ao","na","zm","bw","zw","za")): g=-20+j*7.6; w=(g-90)*DEG; r=R+lift+30; ball(c,IX9[cc],r*math.cos(w),r*math.sin(w),29,t,1.,True,mood=.9,look=(0,.2)); 
        text(c,"CORE",0,20,64,"#8A3A0A",1,900); c.restore()
        for tx,(X,Y),(X1,Y1),T,col in(("HOT BLOB",(1560,520),(1060,450),tb+.15,"#FFB03A"),("SOUTHERN AFRICA",(1530,330),(1180,262),a+.2,"#FFFFFF"),("SEA LEVEL",(360,360),(600,392),a+.35,"#7FD0F5")):
            q=pop(t,T,.22,.25)
            if q>0: c.drawLine(X+(-10 if X<960 else -170 if "BLOB" in tx else -240)*1.,Y,X1,Y1,P("#0A1030",1,10)); c.drawLine(X+(-10 if X<960 else -170 if "BLOB" in tx else -240)*1.,Y,X1,Y1,P(col,1,5)); c.save(); c.translate(X,Y); c.scale(q,q); tag(c,tx,0,0,54 if "BLOB" in tx else 44,col,1.,w=900); c.restore()
        big(c,"IT PUSHES THE LAND UP!",960,74,92,t,tp,b,GOLD,out=14); big(c,"ONE HUGE, HIGH PLATEAU",960,74,84,t,W(k,"one huge",-.05),W(k,"Scientists",-.05),"#FFFFFF",out=14); text(c,"a leading idea, not to scale",1500,1050,30,"#C9D4FF",.9,600); s.duo(c,t,1e4,190.,1070.,230.,False)
    def do_china(s,c,t,a,b,al_):
        cam=V["china"]; M,R=cam.M(t),cam.R(t); lev=LG(t); O=[i for i in ORD if a-1<DG[i]<b+1]; loud=("zm","cn"); s.world(c,t,M,GX,GY,R,lev); s.ticker(c,t); s.pops(c,t,cam,loud=loud); s.names(c,t,O,cam,loud=loud,key="china"); low(c,"ONLY 12 LEFT",t,W("d12","Only",-.05),b,y=985.,sz=100.); s.bob_(c,t); s.hud(c,t,lev); s.duo(c,t); s.says(c,t)
