"""x11, part 3a: opening, rules, the first meters, the Caspian Sea, all the ice"""
from show11 import *
V["nl"]=Glide([(-.5,9,49.5,2100),(W("o1","underwater"),6.2,52.2,5200),(W("o2","The Neth",.3),5.4,52.35,9300),(W("o2","Gone",.35),5.4,52.35,9800),(W("o2","Denmark",.35),10.4,56.05,7200),(W("o2","Gone",.35,1),10.4,56.05,7600),(W("o2","Germany",.4),10.4,51.0,4300),(W("o2","Gone",.35,2),10.4,51.0,4600),(AT["o3"]+.35,8,50,2300),(Z_("o4"),4,48,1500)],.22)
_wa,_wb=st("world"); V["world"]=Glide([(_wa-.6,10,46,1100),(_wa+.5,30,24,470),(W("o5","only one"),-58,10,470),(W("o5","So find",-.1),-75,12,470),(W("o5","So find",.3),-70,14,480),(_wb+.5,10,22,500)],.30)
V["how"]=Glide([(st("how")[0]-.3,10,40,900),(W("r3","This is the real"),-4,52.5,1500),(W("r3","More than"),-7.7,53.45,9800),(Z_("r3")+.5,-7.9,53.45,11600)],.35)
V["low"]=Glide([(AT["a2"]-.9,80,15,900),(W("a2","Bangla"),90.3,23.5,2300),(W("a2","Thirteen",.25),103.8,1.4,3600),(W("a2","Qatar",.1),51.3,25.3,3000),(W("a2","Denmark",.1),10.5,56,3300),(Z_("a2")+.25,12,55,2400),(W("a3","The Caspian"),51.0,42.2,3000),(W("a3","At twenty"),48.4,43.9,3500),(W("a3","finds"),47.6,44.2,3700),(Z_("a3"),49.6,43.3,3400),(Z_("a4")+1.,50.4,43.0,3150)],.24)
V["ice"]=Glide([(st("ice")[0]-.5,12,47,900),(W("a7","Vatican",.2),12.3,42.5,1100),(W("a7","Estonia",.2),24,55,1000),(W("a7","Cuba",.2),-78,24,900),(Z_("a7"),-60,20,520),(AT["a8"],-45,-40,500),(AT["a9"],-20,-62,500),(Z_("a10")+.5,40,-50,500)],.30)
def strip(c,t,t0,t1,tx,x,y,sz=60,col="#FFFFFF",bg="#0B1130",w=900):
    """a strip of words that jumps in"""
    if t0<=t<t1: k=pop(t,t0,.2,.2); c.save(); c.translate(x,y); c.scale(k,k); tag(c,tx,0,0,sz,col,min(1.,(t1-t)/.15),bg,w); c.restore()
def palm(c,x,y,k,t,a=1.):
    c.save(); c.translate(x,y); c.scale(k,k); s_=6*math.sin(t*1.7+x); p=skia.Path().moveTo(-9,0).cubicTo(-4,-50,2+s_*.4,-90,14+s_,-128).lineTo(24+s_,-126).cubicTo(14+s_*.4,-88,8,-48,9,0).close(); c.drawPath(p,P("#8A5A30",a)); c.translate(19+s_,-128)
    for j,(w,l) in enumerate(((-172,78),(-140,70),(-95,58),(-45,70),(-8,80),(22,62),(160,60))):
        c.save(); c.rotate(w+3*math.sin(t*2+j)); q=skia.Path().moveTo(0,0).quadTo(l*.5,-17,l,10).quadTo(l*.5,9,0,0).close(); c.drawPath(q,P(("#1E9E5A","#27B867","#178A4C")[j%3],a)); c.restore()
    [c.drawCircle(X,Y,7,P("#6B4320",a)) for X,Y in((-5,6),(7,7))]; c.restore()
def mill(c,x,y,k,t,a=1.):
    c.save(); c.translate(x,y); c.scale(k,k); c.drawPath(skia.Path().moveTo(-26,0).lineTo(-16,-88).lineTo(16,-88).lineTo(26,0).close(),P("#B5654A",a)); c.drawPath(skia.Path().moveTo(-19,-88).quadTo(0,-122,19,-88).close(),P("#3A4468",a)); rr(c,-7,-24,14,24,3,"#FFF7E0",a); c.translate(0,-94); c.rotate(t*70)
    for _ in range(4): c.rotate(90); c.drawLine(0,0,0,-66,P("#F4F8FF",a,5)); rr(c,2,-64,15,46,2,"#FFFFFF",.92*a); rr(c,2,-64,15,46,2,"#8FA2C8",.9*a,1.6)
    c.drawCircle(0,0,6,P("#15204A",a)); c.restore()
def duck(c,x,y,k,t,a=1.):
    """a rubber duck on the water"""
    c.save(); c.translate(x,y+4*math.sin(t*2.4)); c.rotate(5*math.sin(t*1.9)); c.scale(k,k); p=skia.Path().moveTo(-62,-8).cubicTo(-80,-44,-60,-52,-48,-34).cubicTo(-22,-40,2,-36,14,-40).lineTo(50,-34).cubicTo(70,6,40,34,-4,34).cubicTo(-40,34,-58,16,-62,-8).close(); c.drawPath(p,P("#FFC83D",a)); c.drawPath(p,P("#C98A10",.9*a,4)); c.drawCircle(28,-58,33,P("#FFD75E",a)); c.drawCircle(28,-58,33,P("#C98A10",.9*a,4)); c.drawPath(skia.Path().moveTo(54,-64).quadTo(86,-62,82,-48).quadTo(66,-42,54,-46).close(),P("#FF7A2E",a)); c.drawCircle(38,-66,6.5,P("#15204A",a)); c.drawCircle(40,-68,2.2,P("#FFFFFF",a)); c.drawPath(skia.Path().moveTo(-34,-4).quadTo(-12,22,18,-2).quadTo(-8,-12,-34,-4).close(),P("#F2B21E",a)); c.drawPath(skia.Path().moveTo(-34,-4).quadTo(-12,22,18,-2).quadTo(-8,-12,-34,-4).close(),P("#C98A10",.9*a,3)); c.restore()
ISL=("mv","tv","ki","mh","bs","nl")
class SceneA(Show11):
    # --- opening ------------------------------------------------------------------------------------------------
    def do_nl(s,c,t,a,b,al_):
        cam=V["nl"]; M,R=cam.M(t),cam.R(t); lev=LO(t); TO=(1610.,300.); s.world(c,t,M,960,600,R,lev,D=DO); loud=("nl","dk","de"); O=[IX9[q] for q in loud]
        k="o2"; W_=[(W(k,w,-.05),W(k,"Gone",.02,j),i) for j,(w,i) in enumerate(zip(("The Neth","Denmark","Germany"),O))]; t1=AT["o2"]-.05
        big(c,"THE SEA IS RISING",730,92,112,t,W("o1","The sea",-.05),W("o1","And if",-.1),"#FFFFFF",out=14); big(c,"HALF OF YOUR COUNTRY UNDERWATER?",715,80,69,t,W("o1","And if",-.05),t1,"#FFFFFF",out=12); big(c,"DELETED!",730,196,140,t,W("o1","deleted",-.03),t1,RED,out=16,rot=-3)
        for j,(t0,T,i) in enumerate(W_):
            e=W_[j+1][0] if j<2 else AT["o3"]-.05
            if not t0<=t<e: continue
            v=share(i,lev) if t<T else .5; x0=730; z=pop(t,t0,.2,.15); c.save(); c.translate(x0,104); c.scale(z,z); panel(c,-400,-84,800,180,1.,30,ba=.88); chip(c,i,-322,-20,44); f=fit(UP9[i],66,900,560); text(c,UP9[i],-262,4,f,"#FFFFFF",1,900,"l"); bar(c,-360,38,560,38,v,t,1.,t>=T); c.restore(); stamp(c,f"GONE AT {nr(i)}",730,266,64,t,T+.02,e)
        s.pops(c,t,cam,960,600,DO,(1560.,290.),loud,who=O,rl=70.)
        q=t-AT["o3"]+.3
        if q>0: u=ease(q/.35); y=1075+460*(1-u); gut(c,300,y,470,t,say=lips(t,"G"),shock=1.,mood=-1.,brow=1.,look=(.9,.5),arms=1.); s.bubb(c,t,"G",430.,600.,56,16)
        tx=1500+500*(1-ease((t-AT["o3"]+.5)/.4)); q>-.5 and tap(c,1490+tx-1500,430,1.35,t,1.,1100.); s.bob_(c,t,DO,x=1600.,y=210.,R=104.,eat=True) if 1 else None; s.bubb(c,t,"B",1420.,180.,62,12,-1)
        L=f"{lev:,.0f} m" if lev>=10 else f"{lev:.1f} m"; t>.5 and t<AT["o3"] and (panel(c,40,880,430,160,ease((t-.5)/.3),28),text(c,"SEA LEVEL",70,930,36,"#BFE6FF",ease((t-.5)/.3),800,"l"),text(c,L,70,1016,84,"#FFFFFF",ease((t-.5)/.3),900,"l"))
    def do_world(s,c,t,a,b,al_):
        cam=V["world"]; M,R=cam.M(t),cam.R(t); k="o5"; w=W(k,"And it",-.05); f=W(k,"So find",-.10); back=t>=f; lev=LO(t) if not back else float(np.expm1(np.log(3291.)*(1-ease((t-f)/.75)))); cx,cy=640.,590.; s.world(c,t,M,cx,cy,R,lev,D=DO if not back else np.full(N9,1e9)); back or s.pops(c,t,cam,cx,cy,DO,(1560.,290.),rmin=20,rmax=34,rl=40); s.bob_(c,t,DO,x=1560.,y=260.,R=112.,brow=.4 if not back else -.5); L=max(1,int((DO>t).sum())) if not back else N9; u=t-float(np.sort(DO)[max(0,N9-L-1)]); z=1+.10*math.exp(-u*9) if not back else 1+.25*math.exp(-(t-f)*6)
        if t<w or back: c.save(); c.translate(1560,660); c.scale(z,z); text(c,str(L),0,70,250,GOLD if not back else GREEN,1,900,out=18); c.restore(); text(c,"LEFT" if L>1 and not back else "COUNTRIES" if back else "SURVIVES",1560,830,90 if not back else 76,"#FFFFFF",1,900,out=10)
        else:
            q=pop(t,w,.25,.2); c.save(); c.translate(1560,800); c.scale(q,q); m=skia.Path().moveTo(-270,150).lineTo(-120,-60).lineTo(-70,-10).lineTo(30,-210).lineTo(120,-40).lineTo(160,-80).lineTo(290,150).close(); c.drawPath(m,lin(0,-210,0,150,(("#8C97B8",0),("#4A5678",1)))); c.drawPath(skia.Path().moveTo(-28,-94).lineTo(30,-210).lineTo(86,-104).lineTo(58,-124).lineTo(34,-90).lineTo(4,-122).close(),P("#FFFFFF")); c.drawPath(m,P("#E8EEFC",1,6)); text(c,"HIGHEST MOUNTAIN",0,206,48,"#FFFFFF",1,900,out=8); c.restore(); e=pop(t,W(k,"not the one",.1),.2,.5); e>0 and cross(c,1560,770,150*e,1.,34.)
        s.hud(c,t,max(0.,lev),L=L,only=True); big(c,"195 COUNTRIES",960,86,104,t,a+.05,W(k,"The sea",-.05),"#FFFFFF",out=14); big(c,"1 SURVIVES",960,86,104,t,W(k,"only one",-.05),f,GOLD,out=14); big(c,"FIND YOUR COUNTRY!",1000,985,110,t,f,b,GREEN,out=14)
    # --- the rules ------------------------------------------------------------------------------------------------
    def do_soup(s,c,t,a,b,al_):
        g2=AT["r2"]-.1; z=pop(t,a+.02,.3,.12); cam=turn(ll(10+14*(t-a),22)); cx,py=1130.,640.; bob(c,cx,330,134*z,t,look=(-.4,-.7) if t<g2 else (-.9,-.3),say=lips(t,"B"),brow=.5,lid=.10); hat(c,cx+14,330-134*.98,158*z,5+3*math.sin(t*2)); u=ease((t-W("r1","Just",-.25))/.35); on=u*(t<b-.2)
        def body(g): r=216; y=py-4+5*math.sin(t*2.2); s.G.paint(g,cx,y,r,cam,Ground(),level=min(60.,1+30*max(0,t-W("r1","Just"))),t=t,glow=.3); g.drawOval(skia.Rect.MakeXYWH(cx-r*1.12,y+14,2.24*r,r*.42),P("#4FB7EE",.35)); [drops(g,cx+X,y-60,(t*1.1+j*.37)%1.,.5,int(t*1.1+j*.37)+j,6) for j,X in enumerate((-150,140))]
        pot(c,cx,py,860,360,t,body); steam(c,cx,py-60,640,t); on>.02 and tap(c,cx+340,330,.95*u,t,on,py+16); s.bubb(c,t,"B",cx-245,262.,54,15,-1); gut(c,300,1072,480,t,say=lips(t,"G"),shock=.9*(t>g2),mood=-1. if t>g2 else .6,brow=.9*(t>g2),look=(.9,.4),arms=1.*(t>g2)); s.bubb(c,t,"G",430.,580.,54,14)
        big(c,"WORLD SOUP",cx,1025,104,t,W("r1","World",-.05),b,GOLD,out=14)
    def do_how(s,c,t,a,b,al_):
        k="r3"; cam=V["how"]; M,R=cam.M(t),cam.R(t); ie=IX9["ie"]; t1=W(k,"More than",-.05); t2=W(k,"We let",-.05); t3=W(k,"As soon",-.05); th=W(k,"is underwater",.1); dk=AT["r4"]-.12; lev=0. if t<t2 else float(np.interp(t,[t2,t2+.5,th],[0.,8.,LV[ie]])) if t<th else LV[ie]+3*(t-th); cx,cy=690.,560.; g=Ground(); g.dim(.66*ease((t-a-.5)/.8),[ie])
        if t>=th: g.st[ie+1,:4]=[float(np.interp(t-th,EMB[:,0],EMB[:,j+1]))*(.7 if j==3 else 1.) for j in range(4)]
        if t<dk:
            s.world(c,t,M,cx,cy,R,lev,g); pts=s.places("dots",s.dots)
            e=ease((t-t1)/.5)
            if e>0:
                q=pts[0]@M.T; h=pts[1]; n=len(h); r=.00115*R
                for j in range(n):
                    z=min(1.,max(0.,(t-t1)*2.2-j/n)); 
                    if z<=0: continue
                    wet=h[j]<lev; X,Y=cx+R*q[j,0],cy-R*q[j,1]; c.drawCircle(X,Y,r*z*1.25,P("#0A1030",.8)); c.drawCircle(X,Y,r*z,P("#4FB7EE" if wet else "#FFC83D",1.))
            wetn=int((pts[1]<lev).sum()); n=len(pts[1]); big(c,"REAL HEIGHTS OF THE WHOLE EARTH",960,70,76,t,W(k,"This is the real",-.05),t1,"#FFFFFF",out=12); big(c,"2,100,000,000 POINTS",960,70,92,t,t1,t2,GOLD,out=12); v=share(ie,lev); z=ease((t-t2)/.25)
            if z>0:
                X0=1400.; panel(c,X0,210,490,650,z,30,ba=.88); chip(c,ie,X0+76,290,44,z); text(c,"IRELAND",X0+136,314,66,"#FFFFFF",z,900,"l"); text(c,f"{v*100:.0f}%",X0+245,500,170,"#7FD0F5" if t<th else RED,z,900); text(c,"UNDERWATER",X0+245,566,48,"#FFFFFF",z,800); bar(c,X0+40,620,410,56,v,t,z,t>=th,False); text(c,"HALF",X0+245,740,40,GOLD,z,900); text(c,f"SEA LEVEL {lev:.0f} m",X0+245,820,48,"#BFE6FF",z,800)
            stamp(c,"OUT!",1645,960,110,t,th+.05); t>=t3 and big(c,"HALF UNDERWATER = OUT",800,980,84,t,t3,dk,GOLD,out=12); s.duo(c,t,1e4,160.,1070.,210.,False,a=1.) if t<t3 else None
        else: s.dike(c,t,dk,b)
    def dots(s):
        """some of the points of Ireland: where they are and how high the land is there"""
        ie=IX9["ie"]; h=np.load(W11_+"p_ie_h0.npy",mmap_mode="r"); d=np.load(W11_+"p_ie_id0.npy",mmap_mode="r"); H,W_=h.shape; st_=46; o=[]; z=[]
        for j,y in enumerate(range(20,H,st_)):
            for x in range(20+(j%2)*38,W_,int(st_*1.66)):
                if d[y,x]==ie+1: o.append(ll(-11.5+(x+.5)/240,56-(y+.5)/240)); z.append(float(h[y,x]))
        return np.array(o),np.array(z)
    def dike(s,c,t,t0,b):
        """a wall against the sea, seen from the side"""
        u=t-t0; n=W("r4","walls",-.1); ov=ease((t-W("r4","don't",-.15))/.6); base=900.; top=430.; yw=640-240*ease(u/1.3)-26*ov; c.drawRect(skia.Rect.MakeWH(1920,1080),grad0((0,0),(0,1080),("#0E2A5E","#3A7FC4","#9AD3F5"))); [cloud(c,(X+t*22)%2200-140,Y,r,.55) for X,Y,r in((420,330,1.),(1120,300,.8),(1760,360,1.1))]
        c.drawRect(skia.Rect.MakeLTRB(0,base,1920,1080),P("#3F8F4F")); c.drawRect(skia.Rect.MakeLTRB(0,base,1920,base+14),P("#63C070")); fl=ov*190; x0,x1=800,960; water(c,-20,x0+40,yw,base+4,t,.96,9.,back=False); w=skia.Path().moveTo(x0-60,base+6).lineTo(x0,top).lineTo(x1,top).lineTo(x1+60,base+6).close(); mill(c,1690,base+6,2.2,t); fl>2 and water(c,x1+14,1940,base-fl,base+3,t,.90,8.,back=False); c.drawPath(w,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(x0-60,0),(x1+60,0)],[C4("#8C97AE"),C4("#C9D2E4"),C4("#77829B")]))); c.save(); c.clipPath(w,skia.ClipOp.kIntersect,True)
        for r in range(9): [c.drawRect(skia.Rect.MakeXYWH(x0-70+(j*74)+(r%2)*37,top+r*54,72,52),P("#5E6984",.9,3)) for j in range(5)]
        c.restore(); c.drawPath(w,P("#3A4468",1,7))
        if ov>.05:      # over the top
            p=skia.Path().moveTo(x0-10,yw+6).cubicTo(x0+40,top-34*ov-12,x1+10,top-30*ov-12,x1+46,top+60); p.cubicTo(x1+90,top+170,x1+96,base-120,x1+100,base-fl+10).lineTo(x1+20,base-fl+10).cubicTo(x1+20,base-150,x1+16,top+90,x1-16,top+16).lineTo(x0-10,top+16).close(); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,top-40),(0,base)],[C4("#BDEBFF"),C4("#2F8FD6")]))); [drops(c,x1+70,base-fl,(t*1.6+j*.25)%1.,.8,int(t*1.6+j*.25)*4+j,8) for j in range(3)]
        R=120; X=1290; Y=base-R+8-(fl*.55); ball(c,IX9["nl"],X,Y,R,t,1.,True,mood=.9 if ov<.1 else -.4,fear=0. if ov<.15 else 1.,look=(-.7,.2),roll=.10*math.sin(t*3)*ov); big(c,"WALLS DON'T HELP",960,110,118,t,W("r4","walls",-.05),b,"#FFFFFF",out=16); big(c,"LAND LOWER THAN THE SEA COUNTS AS UNDERWATER",960,218,46,t,W("r4","walls",.35),b,GOLD,out=9)
    def do_picks(s,c,t,a,b,al_):
        P_=(("np","r5","GUT","HAS MOUNT EVEREST",W("r5","Nepal",-.08),W("r5","It's got",-.05)),("bt","r6","MATH","HIGHEST ON MANY LISTS",W("r6","Bhutan",-.08),W("r6","On many",-.05)),("tj","r7","BOB","THE ROOF OF THE WORLD",W("r7","Taji",-.08),W("r9","They",-.05)))
        for j,(q,k,who,why,T,T2) in enumerate(P_):
            z=pop(t,T,.25,.14); x=330.+630*j; i=IX9[q]; ac=(t<AT["r6"]-.05,AT["r6"]-.05<=t<AT["r7"]-.05,t>=AT["r7"]-.05)[j]
            if z<=0: q=pop(t,a+.06+.07*j,.25,.12); c.save(); c.translate(x,352); c.scale(q,q); panel(c,-298,-322,596,664,.55,34,edge=(ORG,BLUE,GOLD)[j],ba=.90); text(c,who+"'S PICK",0,-232,64,"#FFFFFF",.8,900); text(c,"?",0,110,300,(ORG,BLUE,GOLD)[j],.55,900); c.restore()
            if z>0:
                c.save(); c.translate(x,352); c.scale(z*(1.03 if ac else 1.),z*(1.03 if ac else 1.)); panel(c,-298,-322,596,664,1.,34,edge=(ORG,BLUE,GOLD)[j],ba=.90); text(c,UP9[i],0,-232,fit(UP9[i],82,900,540),"#FFFFFF",1,900); R,M=s.cell(c,t,i,0,-20,500,300,0.,1.,1e9,False)
                if j==0 and t>T2: X,Y,_=spot(M,0,-20,R,ll(86.925,27.988)); zz=pop(t,T2,.2,.4); c.save(); c.translate(X,Y-4); c.scale(zz,zz); c.drawPath(skia.Path().moveTo(-46,0).lineTo(0,-84).lineTo(46,0).close(),P("#5E6984")); c.drawPath(skia.Path().moveTo(-19,-49).lineTo(0,-84).lineTo(19,-49).lineTo(8,-58).lineTo(0,-46).lineTo(-9,-58).close(),P("#FFFFFF")); c.drawPath(skia.Path().moveTo(-46,0).lineTo(0,-84).lineTo(46,0).close(),P("#FFFFFF",1,5)); c.restore()
                t>T2 and text(c,why,0,262,fit(why,48,900,540),GOLD,min(1.,(t-T2)/.15),900); c.restore()
        gl,ml,bl=lips(t,"G"),lips(t,"M"),lips(t,"B"); gut(c,330,1074,300,t,say=gl,look=(.5,.6),arms=.8*(gl>.2),shock=.8*(AT["r8"]-.05<t<Z_("r8")+.2)); mth(c,960,1074,300,t,say=ml,look=(0,.6),point=.8*(ml>.2)); zb=pop(t,a+.1,.25,.15); bob(c,1590,930,86*zb,t,look=(-.3,.5),say=bl,brow=.5,lid=.08); hat(c,1600,930-86*.98,110*zb,6+3*math.sin(t*2)); s.bubb(c,t,"G",470.,830.,44,12)
    # --- the first meters ------------------------------------------------------------------------------------------
    def do_islands(s,c,t,a,b,al_):
        q0=AT["a2"]-.35
        if t>=q0:
            cam=V["low"]; M,R=cam.M(t),cam.R(t); lev=LG(t); s.world(c,t,M,GX,GY,R,lev); loud=("bd","sg","qa","dk"); O=[i for i in ORD if q0-1<DG[i]<b+1]; s.ticker(c,t); s.pops(c,t,cam,loud=loud); s.names(c,t,O,cam,loud=loud,key="low"); s.bob_(c,t); s.hud(c,t,lev); s.duo(c,t); s.says(c,t); return
        lev=LG(t); K=250.; base=1080.; yl=lambda m: 850-(m-1.0)*K; c.drawRect(skia.Rect.MakeWH(1920,1080),grad0((0,0),(0,1080),("#123A78","#3F8FD2","#BDE6FA"))); c.drawCircle(1180,150,74,P("#FFF3B0",.95)); c.drawCircle(1180,150,108,P("#FFF3B0",.25)); [cloud(c,(X+t*16)%2300-180,Y,r,.75) for X,Y,r in((760,150,.9),(1400,330,.8),(200,360,.7),(2000,300,1.))]; yw=yl(lev); c.drawRect(skia.Rect.MakeLTRB(0,yw,1920,1080),P("#1C5FA8"))
        for j,q in enumerate(ISL):
            i=IX9[q]; x=170.+316*j; T=float(DG[i]); ys=yl(LV[i]); h=150.; top=ys-h*.5; out=t>=T; p=skia.Path().moveTo(x-270,base+90).cubicTo(x-182,ys+190,x-148,ys-2,x-104,top+18).quadTo(x,top-26,x+104,top+18).cubicTo(x+148,ys-2,x+182,ys+190,x+270,base+90).close(); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,top),(0,top+420)],[C4("#FFE9AE"),C4("#E8C27A"),C4("#9A7448")]))); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); c.drawPath(skia.Path().moveTo(x-160,top-30).lineTo(x+160,top-30).lineTo(x+160,top+22).quadTo(x,top+50,x-160,top+22).close(),P("#58B868")); c.restore()
            palm(c,x+76,top+12,1.35,t) if q!="nl" else mill(c,x+72,top+10,1.5,t)
            if not out: ball(c,i,x-38,top-60,70,t,1.,True,mood=.8-1.3*max(0.,1-(LV[i]-lev)*4),fear=max(0.,1-(LV[i]-lev)*5) if lev>LV[i]-.2 else 0.,look=(.2,-.7))
        water(c,-20,1940,yw,1090,t,.74,8.)
        [fish(c,(X0+t*v)%2200-140 if v>0 else 2060-((X0-t*v)%2200),Y,k,t,col,1 if v>0 else -1,.95) for X0,v,Y,k,col in((300,90,1010,.9,"#FF8A3C"),(1300,70,960,.7,"#FFC83D"),(500,-80,1046,.8,"#FF7AB8"))]
        for j,q in enumerate(ISL):
            i=IX9[q]; x=170.+316*j; T=float(DG[i]); ys=yl(LV[i]); zz=pop(t,a+.1+.05*j,.2,.2); f=fit(UP9[i],40,900,300); text(c,UP9[i],x,ys-318,f,"#FFFFFF" if t<T else "#FF9AA4",min(1.,zz),900,out=9); s.fly(c,t,i,x-38,ys-130,70,T,(BOBX,BOBY)); stamp(c,"GONE!",x,ys+66,50,t,T+.05,rot=-7)
        s.bob_(c,t); s.hud(c,t,lev)
    def do_caspian(s,c,t,a,b,al_):
        cam=V["low"]; M,R=cam.M(t),cam.R(t); lev=LG(t); k="a3"; s.world(c,t,M,GX,GY,R,lev); O=[i for i in ORD if a-1<DG[i]<b+1]; f0=W(k,"finds"); u=ease((t-W(k,"the ocean finds",-.2))/.7); pt=[spot(M,GX,GY,R,ll(lo,la))[:2] for lo,la in((38.6,46.9),(40.3,47.1),(41.9,46.6),(43.4,46.1),(45.2,45.5),(46.6,44.9))]
        x,y,_=spot(M,GX,GY,R,ll(50.6,41.4)); w=W(k,"The Caspian",-.05); big(c,"CASPIAN SEA",x,y,66,t,w,b,"#FFFFFF",out=12); low(c,"THE BIGGEST LAKE IN THE WORLD",t,W(k,"the biggest",-.05),W(k,"And it's",-.05),GOLD); low(c,"28 m LOWER THAN THE OCEAN",t,W(k,"lower",-.05),W(k,"At twenty",-.05),GOLD)
        if u>0 and t<Z_("a4"):
            p=skia.Path().moveTo(*pt[0]); [p.quadTo(*pt[j],(pt[j][0]+pt[j+1][0])/2,(pt[j][1]+pt[j+1][1])/2) for j in range(1,5)]; p.lineTo(*pt[5]); pm=skia.PathMeasure(p,False); q=skia.Path(); pm.getSegment(0,pm.getLength()*u,q,True); c.drawPath(q,P("#0A1030",.7,26)); c.drawPath(q,P("#BDEBFF",1,15)); e,tn=pm.getPosTan(pm.getLength()*u) if hasattr(pm,"getPosTan") else (skia.Point(*pt[5]),skia.Point(1,.4)); g=math.atan2(tn.y(),tn.x()); h=34; c.drawPath(skia.Path().moveTo(e.x()+h*math.cos(g),e.y()+h*math.sin(g)).lineTo(e.x()+h*math.cos(g+2.3),e.y()+h*math.sin(g+2.3)).lineTo(e.x()+h*math.cos(g-2.3),e.y()+h*math.sin(g-2.3)).close(),P("#BDEBFF"))
        x,y,_=spot(M,GX,GY,R,ll(36.9,46.0)); big(c,"OCEAN",max(150,x),y,56,t,W(k,"the ocean finds",-.1),b,"#BDEBFF",out=10); low(c,"+27 m: THE WAY IN",t,W(k,"finds",-.05),AT["a4"]-.1,GREEN); z=pop(t,AT["a4"]-.1,.3,.25); x,y,_=spot(M,GX,GY,R,ll(50.9,43.0)); z>0 and duck(c,x,y,1.05*z,t); low(c,"ONE BIG BATHTUB",t,W("a4","one big",-.05),b,GOLD); s.ticker(c,t); s.pops(c,t,cam); s.names(c,t,O,cam,key="low"); s.bob_(c,t); s.hud(c,t,lev); s.duo(c,t); s.says(c,t)
    def do_quiz(s,c,t,a,b,al_): n=next(n for n,x,y in T_["SHOTS"] if x<=t<y); getattr(s,"quiz_"+n)(c,t,a,b)
    def quiz_low(s,c,t,a,b):
        def pic(c,t,j,f):
            """a house, a tower block, the tallest kind of skyscraper, each up to the top in water"""
            w=(150,96,70)[j]; h=(64,150,214)[j]; x,y=0,128; lv=min(1.,max(0.,(t-W("a5",("A: six","B: sixty","Or C")[j]))/.8)); rr(c,-172,-112,344,250,16,"#0E1A44",.9*f); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-172,-112,344,250),16,16),skia.ClipOp.kIntersect,True); rr(c,-w/2,y-h,w,h,4,("#D98A5A","#9FB3DD","#C9D9F4")[j],f); j==0 and c.drawPath(skia.Path().moveTo(-90,y-h).lineTo(0,y-h-50).lineTo(90,y-h).close(),P("#A8432E",f)); nx,ny=((3,1),(4,8),(4,14))[j]
            for X in range(nx):
                for Y in range(ny): rr(c,-w/2+w*(X+.25)/nx,y-h+h*(Y+.25)/ny,w*.5/nx,h*.5/ny,1.5,"#FFF3B0" if (X*7+Y*3)%4 else "#3A4468",.95*f)
            hh=(h+(50 if j==0 else 0))*lv; water(c,-180,180,y-hh,150,t,.66*f,4.); c.restore()
        s.quiz(c,t,a,b,"a5",[("ALL THE ICE ON EARTH MELTS","All the ice"),("HOW HIGH DOES THE SEA RISE?","How high")],("6 m","65 m","650 m"),("A: six","B: sixty","Or C"),1,"low","a6",pic=pic); s.melt(c,t); s.duo(c,t,1510.,1750.,1060.,260.); s.bob_(c,t,x=1640.,y=250.,R=96.,eat=False)
    def melt(s,c,t):
        """Greenland, Antarctica and the glaciers become smaller and smaller until only water is left"""
        k="a5"; t1=W(k,"How high",-.15); t2=W(k,"A: six",-.12)
        for j,(nm,w,sc,sh) in enumerate((("GREENLAND","Greenland",.92,((-96,0),(-84,-96),(-40,-190),(8,-214),(58,-150),(92,-70),(104,0))),("ANTARCTICA","Antarctica",1.12,((-150,0),(-140,-84),(-70,-132),(-16,-196),(34,-150),(98,-170),(146,-72),(156,0))),("GLACIERS","every glacier",.80,((-112,0),(-70,-90),(-46,-62),(0,-206),(40,-110),(70,-140),(116,0))))):
            t0=W(k,w,-.05); u=pop(t,t0,.24,.2); v=1-ease((t-t2+.2)/.2)
            if u<=0 or v<=0: continue
            q=min(1.,max(0.,(t-t0-.5)/max(.6,t2-.5-t0-.5))); X=311+j*424; Y=806.; g=1.3*sc*u*(1-.97*ease(q)); c.save(); c.translate(X,Y); pw=(70+120*ease(q))*u*v; c.drawOval(skia.Rect.MakeLTRB(-pw,-16*u,pw,20*u),P("#3FA9F5",.95*v)); c.drawOval(skia.Rect.MakeLTRB(-pw*.72,-9*u,pw*.60,8*u),P("#9BD9FF",.7*v)); c.save(); c.scale(g*(1+.25*q),g); p=skia.Path(); p.addPoly([skia.Point(*z) for z in sh],True); c.drawPath(p,P("#FFFFFF",v,12)); c.drawPath(p,lin(0,-214,0,0,(("#FFFFFF",0),("#D8F1FF",.45),("#8CCBF2",1)))); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); m=max(sh,key=lambda z:-z[1]); d=skia.Path(); d.addPoly([skia.Point(*m),skia.Point(m[0]+26,-120),skia.Point(m[0]-6,-60),skia.Point(m[0]+34,10),skia.Point(200,10),skia.Point(200,-230)],True); c.drawPath(d,P("#5FB2E8",.38*v)); c.restore(); c.restore()
            for i in range(3):
                z=(t*1.5+i/3+j*.21)%1; 0<q<.95 and c.drawCircle((-52,8,60)[i]*g,-70*g*(1-z)**.5*(1-z),9*(1-.5*z),P("#7CC8FF",v*(1-z*.4)))
            c.restore(); text(c,nm,X,Y+78,fit(nm,46,900,350),"#FFFFFF",u*v,900)
    def do_ice(s,c,t,a,b,al_):
        cam=V["ice"]; M,R=cam.M(t),cam.R(t); lev=LG(t); s.world(c,t,M,GX,GY,R,lev); O=[i for i in ORD if a-1<DG[i]<b+1]; loud=("va","ee","cu"); k="a9"; q=t>=W(k,"About",-.1); q or s.ticker(c,t); s.pops(c,t,cam,loud=loud); s.names(c,t,O,cam,loud=loud,key="ice"); s.hud(c,t,lev)
        if q:
            z=pop(t,W(k,"About",-.1),.25,.12); x0,y0,w,h=1290.,330.,604.,520.; c.save(); c.translate(x0+w/2,y0+h/2); c.scale(z,z); panel(c,-w/2,-h/2,w,h,1.,28,ba=.90); text(c,"ABOUT 1 IN 3 PEOPLE",0,-190,50,"#FFFFFF",1,900); text(c,"LIVES LOWER THAN 100 m",0,-138,42,GOLD,1,900); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),28,28),skia.ClipOp.kIntersect,True); u=ease((t-W(k,"lives lower",-.05))/.5); sh=skia.Path().moveTo(-310,270).lineTo(-310,150).cubicTo(-170,150,-120,140,-70,60).cubicTo(-30,0,60,10,320,0).lineTo(320,270).close(); c.drawPath(sh,lin(0,0,0,270,(("#63C070",0),("#3F8F4F",.3),("#2C5F3A",1)))); cols=("#FFC83D","#39D98A","#FF7AB8")
            for j,(X,Y) in enumerate(((-205,150),(70,12),(215,4))): yy=Y-58-(0 if j else 16*u*math.sin(t*3)); c.drawCircle(X,yy,46,P(cols[j])); face(c,X,yy,46,mood=.8 if j else .8-1.7*u,say=0. if j else .6*u,brow=0. if j else u,big=1.1); c.drawRoundRect(skia.Rect.MakeXYWH(X-34,yy+44,68,44),18,18,P(cols[j]))
            water(c,-320,-70,190-120*u,280,t,.72,5.) if u>0 else None; c.restore(); c.restore()
        low(c,"NO MORE ICE",t,W(k,"But there's",-.05),AT["a10"]-.1,"#FFFFFF",y=925.); low(c,"THE SEA STOPS HERE: 65 m",t,W(k,"this is where",-.05),AT["a10"]-.1,GOLD,y=1018.,sz=64.)
        if t>=AT["a10"]-.15: u=min(1.,(t-AT["a10"]+.15)/.2); c.drawRect(skia.Rect.MakeWH(1920,1080),P("#050818",.60*u)); z=pop(t,AT["a10"]-.12,.25,.2); bob(c,960,520,210*z,t,look=(0,0),say=lips(t,"B"),brow=.8,lid=.14); hat(c,980,520-206*z,262*z,6+3*math.sin(t*2)); s.bubb(c,t,"B",1290.,420.,84,12)
        else: s.bob_(c,t); s.duo(c,t); s.says(c,t)
W11_=WD+"/x11/"
def grad0(p,q,cols): return skia.Paint(Shader=skia.GradientShader.MakeLinear([p,q],[C4(k) for k in cols]))
