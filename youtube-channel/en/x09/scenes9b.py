"""x09, part 4: the rubber band, Kiribati, the other side of the world, lines 4 to 10, a thousand lines in a few seconds"""
from scenes9a import *
NEVER=json.load(open(H9+"/never.json")) if os.path.exists(H9+"/never.json") else {}
WHY9=[("it",("sm","va")),("za",("ls","sz")),("in",("np","bt")),("cn",("bt",)),("ua",("md",)),("cd",("rw","bi")),("sa",("qa","bh")),("sn",("gm",)),("my",("bn","sg")),("es",("ad",)),("ch",("li",)),("br",("ph","bn")),("id",("gy",)),("ml",("fj",)),("ne",("ws",)),("pe",("sg",)),("ec",("sg",))]
def spring(t,t0,d=.55):
    """0 -> 1 like a rubber band that snaps to its place"""
    u=(t-t0)/d
    return 0. if u<=0 else 1-math.exp(-5.5*u)*math.cos(11*u)
class SceneB(SceneA):
    # --- the rubber band --------------------------------------------------------------------------------
    def quiz_q2(s,c,t,a,b):
        cl,tr=IX9["cl"],IX9["tr"]
        def pic(c,t,j,f):
            if j<2: i=(cl,tr)[j]; s.drawcut(c,i,420,0,-38,1.,f) if j else s.drawcut(c,i,420,0,-34,.96,f)
            else: text(c,"=",0,20,220,GOLD,f,900)
        s.quiz(c,t,a,b,"e1",[("SAME SIZE. WHICH ONE","Look at"),("GETS HIT MORE OFTEN?","Which one")],("CHILE","TÜRKIYE","SAME"),("A: Chile","B: Tür","Or C"),0,"q2","e2",pic=pic)
    def bands(s,c,t,i,x,y,R,t0,u=1.,col=ORG,w=9.,pulse=0.,a=1.):
        """a rubber band snaps around a country; u = 1 around it; gives its points"""
        im,W_,H_,M,p=s.cutout(i,R); h=band9(i)@M.T; X,Y=x+h[:,0]*R,y-h[:,1]*R; k=spring(t,t0); r=max(W_,H_)*.5+70; g=np.arctan2(Y-y,X-x); k=max(0.,k); X2,Y2=x+r*np.cos(g),y+r*np.sin(g); X,Y=X2+(X-X2)*k,Y2+(Y-Y2)*k; q=skia.Path(); q.addPoly([skia.Point(float(m),float(n)) for m,n in zip(X,Y)],True); z=min(1.,max(0.,(t-t0+.25)/.2))*a
        if z>0: c.drawPath(q,P("#2A1206",.55*z,w+6)); c.drawPath(q,P(col,z,w+pulse)); c.drawPath(q,P("#FFE0B8",.65*z,max(1.5,(w+pulse)*.25)))
        return X,Y
    def do_band(s,c,t,a,b,al_):
        cl,tr=IX9["cl"],IX9["tr"]; R=1120.; X1,X2,Y=400.,1000.,545.; te=W("e4","Put a",-.05); tl=W("e4","The longer",-.05); pl=5*abs(math.sin((t-tl)*7))*math.exp(-(t-tl)*1.1) if t>tl else 0.; z=pop(t,a,.3,.15)
        s.drawcut(c,cl,R,X1,Y,min(z,1.05)); s.drawcut(c,tr,R,X2,Y,min(z,1.05)); t2=W("e4","The laser",-.05)
        for i,x,n,km in((cl,X1,"CHILE","756,102 km²"),(tr,X2,"TÜRKIYE","783,562 km²")): text(c,n,x+(185 if i==cl else 0),(930 if i==cl else 760),70,"#FFFFFF",1,900,out=10); q=pop(t,AT["e3"]+.1); q>0 and text(c,km,x+(185 if i==cl else 0),(990 if i==cl else 820),50,GOLD,min(1.,q)*(1 if t<te+.6 else .55),800,out=8)
        big(c,"SIZE DOESN'T MATTER",725,95,100,t,t2,te,RED,out=12); big(c,"THE RUBBER BAND RULE",725,95,96,t,te,tl,ORG,out=12); big(c,"LONGER BAND = MORE HITS",725,95,92,t,tl,b,GREEN,out=12)
        if t>te-.3:
            s.bands(c,t,cl,X1,Y,R,W("e4","rubber",.05),pulse=pl); s.bands(c,t,tr,X2,Y,R,W("e4","rubber",.30),pulse=pl); q=pop(t,tl+.2); q>0 and (tag(c,"8,979 km",X1+215,420,66,ORG,min(1.,q),w=900),tag(c,"4,123 km",X2,340,66,ORG,min(1.,q),w=900))
        s.column(c,t); s.says(c,t,1508.,742.,40,17,-1)
    def do_ruler(s,c,t,a,b,al_):
        """the equator as a bar; the bands are cut open and laid along it"""
        cl,tr=IX9["cl"],IX9["tr"]; k="e5"; t1=W(k,"Divide",-.1); t2=W(k,"and you",-.1); t3=W(k,"Türkiye",-.1); t4=W(k,"Chile",-.1); X0,W_=110.,1080.; KM=W_/40030.; big(c,"NOW IT GETS COOL",725,540,140,t,a,t1,GOLD,out=14)
        if t<t1: s.column(c,t); return
        big(c,"RUBBER BAND",725,92,88,t,t1,b,ORG,out=10); big(c,"÷ EQUATOR = CHANCE",725,192,88,t,W(k,"by the",-.1),b,"#FFFFFF",out=10)
        for i,y,tt,km,n,res,nm in((tr,470.,t3,4123.,10,"1 IN 10","TÜRKIYE"),(cl,820.,t4,8979.,5,"OVER 1 IN 5","CHILE")):
            z=pop(t,t1+.1+.2*(i==cl),.3,.15); rs=330.; yy=y-90; im,w,h,M,p=s.cutout(i,1120.); sc=min(190/h,260/w); s.drawcut(c,i,1120.,210,yy,sc*min(1.05,z)); text(c,nm,390,yy+6,70,"#FFFFFF",min(1.,z),900,"l",out=8); q=pop(t,tt); text(c,f"{km:,.0f} km",390,yy+66,48,ORG,min(1.,z),800,"l",out=7); q>0 and text(c,res,1375,yy+42,(150 if len(res)<8 else 118)*min(1.1,q),GREEN,1,900,"r",out=12)
            qe=float(sm(t,W(k,"by the",-.2),.6)); rr(c,X0,y+34,W_*qe,48,12,"#3A6BFF",1.); qe>0 and text(c,"EQUATOR: 40,030 km",X0+W_*qe/2,y+71,37,"#FFFFFF",qe,800); u=float(sm(t,t1+.45,.8)); H=band9(i)@M.T; r=sc*1120.; X,Y=210+H[:,0]*r,yy-H[:,1]*r; e=np.concatenate([[0],np.cumsum(np.hypot(np.diff(X),np.diff(Y)))]); e/=e[-1]; L=km*KM; cnt=1 if t<tt else min(n,1+int((t-tt)/(.9/n)))
            for j in range(cnt):
                v=u if j==0 else 1.; Xj,Yj=X+(X0+(j+e)*L-X)*v,Y+(y+12-Y)*v; v2=1. if j==0 else pop(t,tt+j*.9/n,.15,.5); q_=skia.Path(); q_.addPoly([skia.Point(float(m),float(n_)) for m,n_ in zip(Xj,Yj)],v<.02); col=(ORG,"#FFB35C")[j%2]; c.drawPath(q_,P("#2A1206",.6,20*v+8)); c.drawPath(q_,P(col,min(1.,v2),(16*v+5)))
                if v>.99: c.drawLine(X0+(j+1)*L,y-4,X0+(j+1)*L,y+30,P("#FFFFFF",.9,4))
        s.column(c,t); s.says(c,t,1508.,742.,40,17,-1)
    # --- line 4 --------------------------------------------------------------------------------------------
    def cut_l4(s,c,t,a,b):
        cut,M,R=s.line(c,t,"l4",3,(0,1,2)); i=IX9["cl"]; h=cut.hit[i]; z=pop(t,h+.15)
        if z>0: im,w,h2,M2,p=s.cutout(i,1120.); H=band9(i); L=[spot(M,GX,GY,R,v) for v in H]; q=skia.Path(); q.addPoly([skia.Point(float(x),float(y)) for x,y,_ in L],True); c.drawPath(q,P("#2A1206",.5*min(1.,z),14)); c.drawPath(q,P(ORG,min(1.,z),8+6*max(0.,1-(t-h-.15)*2)))
        s.duo(c,t); s.says(c,t,430.,790.,46,18,1); s.call(c,t,"f1",4)
    # --- line 5: Kiribati ------------------------------------------------------------------------------------
    def cut_l5(s,c,t,a,b):
        cut,M,R=s.line(c,t,"l5",4,(0,1,2,3)); i=IX9["ki"]; h=cut.hit[i]
        if t>AT["g3"]-.1:
            for j,p in enumerate(s.places("ki",lambda: isles(i))): x,y,z=spot(M,GX,GY,R,p); z>.05 and ringmark(c,x,y,15,t+j*.1,GOLD if t<h else RED,1.,3.2)
        if t>=h: big(c,"KIRIBATI",GX,150,170,t,h,b,RED,out=16); k=max(0.,1-(t-h)*3); k>0 and c.drawRect(skia.Rect.MakeWH(1920,1080),P("#FF2030",.28*k))
        s.duo(c,t,gk_=dict(shock=.9*(h<t<h+1.2)) if t>h-.1 else {}); s.says(c,t,430.,790.,44,32 if talking(t,"G",.02,.3)=="g3" else 18,1); s.call(c,t,"g1",5)
    def do_dots(s,c,t,a,b,al_):
        ki,ch,ph=IX9["ki"],IX9["ch"],IX9["ph"]; k="g5"; t1=W(k,"It's",-.05); t2=W(k,"Switz",-.05); t3=W(k,"But",-.05); t6=AT["g6"]-.1; t7=W("g6","The Phil",-.05); v=s.places("vd",lambda: View([(a,-172,-1,760),(t6,-170,-2,800),(t7+.2,122.5,12.3,1500),(b,122.5,12.3,1800)])); M,R=v.M(t),v.R(t); g=s.ground(t); cx=690.; s.world(c,t,M,cx,GY,R,g,range(5))
        if t<t6+.6:
            for j,p in enumerate(s.places("ki",lambda: isles(ki))): x,y,z=spot(M,cx,GY,R,p); z>.05 and ringmark(c,x,y,16*pop(t,a+.03*j)*(1+.4*max(0.,1-abs(t-t1-.03*j)*5)),t+j*.1,GOLD,1.,3.4)
            big(c,"33 ISLANDS",cx,110,130,t,t1,t2,GOLD,out=14)
            if t>=t2-.05:
                z=pop(t,t2); panel(c,110,690,1160,350,min(1.,z)); A=[(ch,"SWITZERLAND","41,284 km²","2.2%",350),(ki,"KIRIBATI","811 km²","2.1%",960)]
                for i,n,km,p_,x in A: ball(c,i,x-190,790,62*min(1.05,z),t,1.,1); text(c,n,x-110,780,fit(n,48,900,380),"#FFFFFF",1,900,"l"); text(c,km,x-110,832,44,"#C9D4FF",1,800,"l")
                q=pop(t,t3); [text(c,p_,x-20,980,130*min(1.08,q),GREEN,1,900) for *_,p_,x in A] if q>0 else text(c,"50 TIMES BIGGER!",690,960,92*pop(t,W(k,"fifty",-.05)),GOLD,1,900); q>0 and text(c,"CHANCE PER LINE",690,1024,32,"#C9D4FF",1,800)
        else:
            z=pop(t,t7); ball(c,ph,300,190,100*min(1.05,z),t,1.,1,mood=1.); text(c,"NEW PICK:",430,160,56,"#FFFFFF",min(1.,z),900,"l",out=10); text(c,"PHILIPPINES",430,250,96,GOLD,min(1.,z),900,"l",out=12); tn=W("g7","The Phil",-.05); q=pop(t,W("g7","more",-.05)); rg=np.random.default_rng(4); n=min(7641,int(7641*max(0.,(t-tn)/(Z_("g7")-tn)))) if t>tn else 0; n and big(c,f"{n:,} ISLANDS",cx,980,120,t,tn,b,RED if n>=7000 else "#FFFFFF",out=14)
        s.column(c,t); s.says(c,t,1508.,742.,40,17,-1)
    # --- the other side of the world ---------------------------------------------------------------------
    def quiz_q3(s,c,t,a,b):
        L=[IX9[q] for q in("id","vn","br")]
        def pic(c,t,j,f): ball(c,L[j],0,-30,112,t,f,1,mood=.8)
        s.quiz(c,t,a,b,"h1",[("EVERY LINE THROUGH","Every line"),("THE PHILIPPINES","the Phil"),("ALSO HITS...?","also hits")],("INDONESIA","VIETNAM","BRAZIL"),("A: Indonesia","B: Vietnam","Or C"),2,"q3","h2",pic=pic)
    def do_through(s,c,t,a,b,al_):
        """the Earth made of glass: the Philippines in front, Brazil behind"""
        ph,br=IX9["ph"],IX9["br"]; t1=W("h4","Look",-.05); t2=W("h4","Brazil is",-.05); t3=W("h4","And a",-.05); t5=AT["h5"]-.05; cx,cy,R=690.,560.,470.; lon=122-36*float(sm(t,t1,1.2))+9*math.sin(max(0.,t-t1)*.45); M=turn(ll(lon,14)); u=float(sm(t,t1,.7)); both=[ph,br]; p0=ll(122.5,12.3); q0=-p0
        if u>0: s.G.paint(c,cx,cy,R,M,Ground().only([br],.30,0.),side=-1,rim=0.,glow=.9,lum=1.15); c.drawCircle(cx,cy,R,P("#1B3FA8",.34*u)); c.drawCircle(cx,cy,R,P("#BFE2FF",.9*u,3))
        g=Ground()
        if u>0: g.st[:,4]=1-u; g.st[0,4]=1-u; g.st[ph+1,4]=1.; k=np.ones(256,bool); k[[0,ph+1]]=False; g.st[k,4]=1-u*.83
        g.dim(.55*(1-u) if t<t1 else 0.,[ph]); s.G.paint(c,cx,cy,R,M,g,rim=.75,glow=1.-u)
        x0,y0,z0=spot(M,cx,cy,R,p0); x1,y1,z1=spot(M,cx,cy,R,q0)
        if t>=t3-.3:      # straight lines through the one and through the other
            e=s.places("gc",lambda: [thru(122.5,12.3,w) for w in (12,58,104,150)])
            for j,n in enumerate(e):
                v=float(sm(t,t3+.45*j,.9)); L=s.places(("gl",j),lambda n=n: Line(n,(122.5,12.3))); 
                if v<=0: continue
                for s_ in(1,-1): f=PI*v*s_; A,B=(0.,f) if s_>0 else (f,0.); c.drawPath(trace(M,cx,cy,R,L,A,B,False),P("#FF8A7A",.45,4.)); p=trace(M,cx,cy,R,L,A,B); c.drawPath(p,blurp(HOT,.5,16,6)); c.drawPath(p,P("#FFE0C8",1,5.))
        v=float(sm(t,t1+.55,.5))
        if v>0: c.drawLine(x0,y0,x0+(x1-x0)*v,y0+(y1-y0)*v,P("#0A1030",.6,15)); c.drawLine(x0,y0,x0+(x1-x0)*v,y0+(y1-y0)*v,P(GOLD,1,8)); c.drawCircle(cx+(x0+x1)/2-cx,(y0+y1)/2,9,P("#FFFFFF",v))
        z=pop(t,a); c.drawCircle(x0,y0,14,P("#FFFFFF",min(1.,z))); ball(c,ph,x0+118,y0-95,70*min(1.05,z),t,1.,1); tag(c,"PHILIPPINES",x0+118,y0-205,52,"#FFFFFF",min(1.,z),w=900); q=pop(t,t2 if t2>t1 else t1+.9)
        if q>0: c.drawCircle(x1,y1,14,P("#FFFFFF")); ball(c,br,x1-118,y1+70,70*min(1.05,q),t,1.,1,fear=.9*(t>t5)); tag(c,"BRAZIL",x1-118,y1+180,52,"#FFFFFF",1.,w=900)
        big(c,"LOOK THROUGH THE EARTH!",690,64,84,t,t1,t2,GOLD,out=12); big(c,"EXACTLY OPPOSITE",690,64,92,t,t2,t3,GOLD,out=12); big(c,"THROUGH ONE = THROUGH BOTH",690,64,78,t,t3,t5,CYAN,out=12); big(c,"BRAZIL CAN NEVER WIN",690,64,92,t,t5,b,RED,out=12); s.column(c,t); s.says(c,t,1508.,742.,40,17,-1)
    def do_never(s,c,t,a,b,al_):
        big(c,"17 COUNTRIES CAN NEVER WIN",725,80,82,t,a+.05,b,RED,out=12); t1=W("h6","Italy",-.05); n=len(WHY9)
        for j,(x,(big_,sm_)) in enumerate(((divmod(j,6),q) for j,q in enumerate(WHY9))):
            X,Y=70+x[0]*437,150+x[1]*152; z=pop(t,a+.15+.05*j,.2,.3); i=IX9[big_]; it=big_=="it"; hi=it and t>=t1
            if z<=0: continue
            c.save(); c.translate(X+211,Y+68); k=min(z,1.1)*(1+.05*hi*abs(math.sin((t-t1)*5))); c.scale(k,k); rr(c,-211,-66,422,132,22,"#8E1026" if hi else "#141C4A",.92); rr(c,-211,-66,422,132,22,GOLD if hi else "#8FA2FF",.9 if hi else .5,4 if hi else 2); ball(c,i,-158,0,40,t,1.,1,fear=.5+.5*hi); f=fit(UP9[i],38,900,285); text(c,UP9[i],-104,-12,f,"#FFFFFF",1,900,"l"); text(c,"HIDES" if 0 else "WITH",-104,40,24,"#C9D4FF",1,800,"l"); x2=-34.
            for q in sm_: chip(c,IX9[q],x2+22,32,21); x2+=52
            len(sm_)==1 and text(c,UP9[IX9[sm_[0]]],x2+8,42,fit(UP9[IX9[sm_[0]]],28,800,150),"#FFE9B0",1,800,"l"); c.restore()
        s.column(c,t); s.says(c,t,1508.,742.,40,17,-1)
    # --- line 6 --------------------------------------------------------------------------------------------
    def cut_l6(s,c,t,a,b):
        cut,M,R=s.line(c,t,"l6",5,(0,1,2,3,4)); ph,br=IX9["ph"],IX9["br"]; h=cut.hit[ph]; h2=cut.hit[br]; big(c,"PHILIPPINES",790,130,112,t,h,AT["i5"]-.1,RED,out=16); k=max(0.,1-(t-h)*3) if t>h else 0.; k>0 and c.drawRect(skia.Rect.MakeWH(1920,1080),P("#FF2030",.25*k)); big(c,"EXACTLY OPPOSITE: BRAZIL",800,110,62,t,h2,b,RED,out=14); s.duo(c,t,gk_=dict(shock=.9*(h<t<h+1.)) if t>h-.1 else dict(brow=.9,mood=-.3) if t>AT["i2"] else {}); s.says(c,t,430.,790.,46,24,1); s.call(c,t,"i1",6)
    def do_newpick(s,c,t,a,b,al_):
        nr=IX9["nr"]; t1=W("i6","Nauru",-.05); t2=W("i6","It's the",-.05); v=s.places("vn",lambda: View([(a,-120,10,620),(t1+.3,166.9,-.5,900),(b,166.9,-.5,1500)])); M,R=v.M(t),v.R(t); cx=690.; s.world(c,t,M,cx,GY,R,s.ground(t),range(6)); x,y,z_=spot(M,cx,GY,R,MID[nr]); big(c,"1 ISLAND. JUST 1!",cx,110,130,t,a+.1,t1,"#FFFFFF",out=14)
        if t>=t1: z=pop(t,t1); ringmark(c,x,y,24,t); c.drawLine(x,y-26,x,y-120*z,P("#FFFFFF",1,6)); ball(c,nr,x,y-190,84*min(1.05,z),t,1.,1,mood=1.); tag(c,"NAURU",cx,105,110,GOLD,min(1.,z),w=900); big(c,"21 km². 1 ISLAND.",cx,930,110,t,t2,b,out=14)
        s.column(c,t); s.says(c,t,1508.,742.,40,17,-1)
    # --- lines 7 to 10 --------------------------------------------------------------------------------------
    def quick(s,c,t,a,b,k,j):
        cut=CUT[k]; v=s.places(("vq",k),lambda: View([(cut.a-.2,cut.view[0]-6,cut.view[1],cut.R(cut.a)*.94),(cut.b+.1,cut.view[0]+8,cut.view[1],cut.R(cut.a)*1.06)])); O=s.order(cut,lambda i: FIRST[i]==j); s.shoot(c,t,cut,s.ground(t),range(j),cam=v); M,R=v.M(t),v.R(t); s.fly=(.30,.26); s.board(c,t,cut,O,f"LINE {j+1}"); s.tags(c,t,cut,O,M,GX,GY,R); s.fly=Show9.fly; s.hud(c,t); s.duo(c,t); big(c,f"LINE {j+1}",GX,540,200,t,AT[k]-.06,AT[k]+.50,out=18)
    def do_cut7(s,c,t,a,b,al_): s.quick(c,t,a,b,"j1",6)
    def do_cut8(s,c,t,a,b,al_): s.quick(c,t,a,b,"j2",7)
    def do_cut9(s,c,t,a,b,al_): s.quick(c,t,a,b,"j3",8)
    def do_cut10(s,c,t,a,b,al_): s.quick(c,t,a,b,"j4",9)
    # --- a thousand lines -------------------------------------------------------------------------------------
    def quiz_q4(s,c,t,a,b): s.quiz(c,t,a,b,"k1",[("HOW MANY LINES UNTIL","How many"),("ONLY 1 IS LEFT?","until")],("50","500","3,500"),("A: fifty","B: five","Or C"),2,"q4","k2")
    def fastgame(s,c,t,a,b,j0,j1,k,title):
        """many lines in a few seconds; the globe turns, the names rain down"""
        cx=700.; M=turn(ll(-30+(38 if j0<50 else 52)*(t-TB["a1"]),16)); R=500.; g=s.ground(t); s.world(c,t,M,cx,GY,R,g); J=np.flatnonzero((TLINE>t-.45)&(TLINE<=t)&(np.arange(1000)>=j0)); tip=None
        old=np.flatnonzero((TLINE<=t-.45)&(np.arange(1000)>=max(0,int(np.searchsorted(TLINE,t))-130))); 
        for j in old[-130:]: c.drawPath(half(M,cx,GY,R,NORM[j]),P(SCAR,.30,1.6))
        for j in J[-26:]:
            q=1-(t-TLINE[j])/.45; p=half(M,cx,GY,R,NORM[j]); c.drawPath(p,blurp(HOT,.55*q,16,6)); c.drawPath(p,P("#FFD0B0",q,2.+4.*q)); tip=(cx+260*math.sin(j*2.1),GY+300*math.cos(j*1.7))
        run=t<TB["b1" if j0<50 else "b2"]; mz=s.bobgun(c,t,tip if run else None,1. if run and tip else 0.); run and tip and beam(c,*mz,*tip,t,11.)
        n=lineno(t); panel(c,LX0,330,626,720); text(c,"LINES",LX0+40,405,46,"#C9D4FF",1,800,"l"); text(c,f"{n:,}",LX0+586,425,118,"#FFFFFF",1,900,"r"); text(c,"LEFT",LX0+40,535,46,"#C9D4FF",1,800,"l"); text(c,f"{left9(t)}",LX0+586,565,140,GOLD,1,900,"r"); c.drawLine(LX0+30,605,LX0+596,605,P("#8FA2FF",.4,2)); L=s.places("lastgone",lambda: sorted([i for i in range(N9) if FIRST[i]>=10 and FIRST[i]<1000],key=lambda i:DG[i])); D_=[i for i in L if DG[i]<=t and DG[i]>TB["a1" if j0<50 else "a2"]-.01]
        if t<AT[k]-.02:
            for m,i in enumerate(D_[::-1][:5]): y=665+78*m; e=math.exp(-(t-DG[i])*9); chip(c,i,LX0+80,y,30*(1+.3*e)); text(c,UP9[i],LX0+130,y+16,fit(UP9[i],46,900,300),"#FFFFFF" if m else GOLD,1-.13*m,900,"l"); text(c,f"LINE {FIRST[i]+1:,}",LX0+598,y+12,32,"#C9D4FF",1-.13*m,800,"r")
        else:
            K=[i for i in ALPH9 if DG[i]>t]; G=s.places(("fl",k),lambda: rows(K,LX0+20,618,LX1-20,1040,kmax=3,fmax=52.,rf=.62))
            for m,i in enumerate(K):
                if i in G: x,y,r,tx_,by,f=G[i]; z=pop(t,AT[k]+.02*m,.2,.3); z>0 and (small(c,i,x,y,r*min(1.1,z)),text(c,UP9[i],tx_,by,f,"#FFFFFF",min(1.,z),800,"l"))
        big(c,title,cx,540,190,t,AT[k]-.03,W(k,"All" if j0<50 else "And",-.05),out=18); s.duo(c,t); s.says(c,t,430.,790.,46,18,1)
    def do_turbo1(s,c,t,a,b,al_):
        s.fastgame(c,t,a,b,10,100,"l1","100 LINES"); big(c,"TURBO!",700,540,240,t,a+.02,a+.80,ORG,rot=-5,out=18); big(c,"ALL THE BIG ONES ARE GONE",700,540,76,t,W("l1","All",-.05),W("l1","Only",-.05),RED,out=14); big(c,"24 SMALL ONES LEFT",700,540,100,t,W("l1","Only",-.05),b,GOLD,out=14)
    def do_turbo2(s,c,t,a,b,al_): s.fastgame(c,t,a,b,100,1000,"l2","1,000 LINES"); big(c,"ONLY 5 LEFT!",700,540,150,t,W("l2","And",-.05),b,GOLD,out=16)
