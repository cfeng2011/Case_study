"""x07, part 4a: opening, the maps, the road, the crowns, the bathroom"""
from show7 import *
EARTH=load(H7+"/../b3/tex/earth.png")
def path_(K):
    """camera over the map: [(second, longitude, latitude, zoom)]"""
    T=[k[0] for k in K]; XY=[ee(k[1],k[2]) for k in K]; Z=[math.log(k[3]) for k in K]
    def f(t):
        if t<=T[0]: return float(XY[0][0]),float(XY[0][1]),math.exp(Z[0])
        for i in range(len(T)-1):
            if t<T[i+1]: u=(t-T[i])/(T[i+1]-T[i]); u=u*u*u*(u*(6*u-15)+10); return float(XY[i][0]+(XY[i+1][0]-XY[i][0])*u),float(XY[i][1]+(XY[i+1][1]-XY[i][1])*u),math.exp(Z[i]+(Z[i+1]-Z[i])*u)
        return float(XY[-1][0]),float(XY[-1][1]),math.exp(Z[-1])
    return f
def car(c,x,y,d,col,s_=1.,a=1.):
    """a car from above, driving to the right (d 1) or to the left (d −1)"""
    c.save(); c.translate(x,y); c.scale(d*s_,s_); c.drawRoundRect(skia.Rect.MakeXYWH(-62,-27,128,58),20,20,P("#000000",.30*a)); [c.drawRoundRect(skia.Rect.MakeXYWH(X,Y,26,9),3,3,P("#0B0E1A",a)) for X in(-44,20) for Y in(-34,25)]; c.drawRoundRect(skia.Rect.MakeXYWH(-64,-29,128,58),20,20,P(col,a)); c.drawRoundRect(skia.Rect.MakeXYWH(-34,-22,66,44),12,12,P("#1B2440",a)); c.drawRoundRect(skia.Rect.MakeXYWH(-22,-21,36,42),8,8,P(col,a)); c.drawRoundRect(skia.Rect.MakeXYWH(-22,-21,36,42),8,8,P("#FFFFFF",.18*a)); [c.drawCircle(60,Y,5.5,P("#FFF3B0",a)) for Y in(-17,17)]; [c.drawCircle(-60,Y,4.5,P("#FF4D5E",a)) for Y in(-18,18)]; c.restore()
def shade(c,t,a,b): v=fade(t,a,b); v>0 and c.drawRect(skia.Rect.MakeWH(1920,300),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,300)],[C4("#070B22",.92*v),C4("#070B22",.80*v),C4("#070B22",0.)],[0.,.6,1.])))
def hem(c,a=1.,y=880): c.drawRect(skia.Rect.MakeLTRB(26,y,1432,1060),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,y),(0,y+110)],[C4("#070B22",0.),C4("#070B22",.86*a)],[0.,1.])))
class SceneA:
    def ready(s):
        s.cam1=path_([(st("map","r1")[0],12,14,1.),(AT["a4"]-.25,12,14,1.),(AT["a4"]+.95,62,44,3.0),(AT["a5"]-.20,62,44,3.0),(AT["a5"]+1.10,-63,-18,3.3)]); s.cam2=path_([(0,12,14,1.)]); s.cam5=path_([(st("map","r5")[0],12,20,1.25),(st("map","r5")[0]+.9,13,50.5,4.1)]); s.hot={}
        for n,key,dt in((1,"r1",1.7),(2,"r2",1.3),(5,"r5",1.1)):
            a=st("map",key)[0]; L=sorted(GONE[n-1],key=lambda i:WLD.cen[CC[i]][0]); s.hot[n]={i:a+.25+dt*j/len(L) for j,i in enumerate(L)}
        rg=np.random.default_rng(5); k=np.arange(N_); s.sw=(430+2.35*k+rg.uniform(-16,16,N_),k*2.399963,rg.uniform(.8,1.15,N_)); s.t3=[(W("o2","You have no",-.1),W("o2","Eaten",.18),"at","sea","NO SEA?"),(W("o2","You drive",-.1),W("o2","Eaten",.18,1),"gb","left","ON THE LEFT?"),(W("o2","You have a",-.1),W("o2","Eaten",.18,2),"us","star","A STAR?")]; super().ready() if hasattr(super(),"ready") else None
    # --- opening: all planets circle around Bob
    def swirl(s,c,t,front,k=1.,cx=960.,cy=500.,skip=()):
        r,a0,z=s.sw; an=a0+t*(150/r)**1.5*3.2; x=cx+r*k*np.cos(an); d=np.sin(an); y=cy+r*k*d*.40+26*np.sin(a0*3)
        for i in np.argsort(d):
            if (d[i]>0)!=front or i in skip: continue
            R=(25+12*d[i])*z[i]*k
            if -60<x[i]<1980 and -60<y[i]<1140: small(c,int(i),float(x[i]),float(y[i]),float(R),.10*math.sin(t+i),1.,.62+.38*float((d[i]+1)/2))
    def bigbob(s,c,t,x,y,R,g=None,**k): d=dict(look=(.1*math.sin(t*1.1),.05),say=lips(t,"B"),gulp=0. if g is None else g,brow=.35,tools=1.,lid=.06,big=1.05); d.update(k); bob(c,x,y,R,t,**d)
    def do_hungry(s,c,t,a,b,al_): R=250+40*float(sm(t,0,1.5)); s.swirl(c,t+4,False); s.bigbob(c,t,960,470,R); s.swirl(c,t+4,True)
    def do_bites(s,c,t,a,b,al_):
        g=0.; act=next((q for q in s.t3 if q[0]<=t<q[1]+.45),None)
        for q in s.t3: u=t-q[1]; g=max(g,float(sm(u,-.50,.28))*(1-float(sm(u,-.02,.14))))
        sh=next((9*math.exp(-8*(t-q[1]))*math.sin((t-q[1])*60) for q in s.t3 if 0<t-q[1]<.5),0.); c.save(); c.translate(0,sh); s.swirl(c,t+4,False,skip=tuple(IX[q[2]] for q in s.t3)); m=float(sm(t,s.t3[0][0]-.1,.5)); X,Y,R=960+300*m,470+10*m,290-30*m; s.bigbob(c,t,X,Y,R,g,look=(-.9*m+.1*math.sin(t),-.15*m),brow=.35+.4*g); s.swirl(c,t+4,True,skip=tuple(IX[q[2]] for q in s.t3))
        big(c,"BOB",400,250,150,t,W("o2","Bob",.0),W("o2","nine",-.35),GOLD,rot=-4); big(c,"A BLACK HOLE",430,400,70,t,W("o2","a black",-.02),W("o2","nine",-.35),"#FFFFFF",rot=-3); big(c,"9 RULES",430,330,170,t,W("o2","nine",-.02),s.t3[0][0]-.02,ORG,rot=-4)
        for t0,t1,k,ic,tx in s.t3:
            if not t0<=t<t1+.05: continue
            u=float(sm(t,t0,.35)); w=max(0.,min(1.,(t-t1+.42)/.42)); w2=w**2.2; x0,y0=430,640; x=x0+(X-x0)*w2; y=y0+(Y+30-y0)*w2-60*math.sin(w*PI); th=math.atan2(Y+30-y0,X-x0); z=max(0.,(w-.2)/.8); s_=1+2.8*z*z; c.save(); c.translate(x+(1-u)*-700,y); c.rotate(math.degrees(th)); c.scale(s_,1/s_**.6); c.rotate(-math.degrees(th)); r=185*(1-.66*z**1.5); s.ball(c,IX[k],0,0,r,t,1.,1,fear=float(sm(t,t0+.35,.3)),look=(.9,.3)); c.restore()
            if w<.05: big(c,tx,430,250,112,t,t0+.1,t1-.30,"#FFFFFF",rot=-3); rr(c,150,358,0,0,1,INK,0)
        for t0,t1,k,ic,tx in s.t3: big(c,"EATEN!",430,560,150,t,t1+.02,t1+.62,RED,rot=-6)
        c.restore()
    def do_tour(s,c,t,a,b,al_):
        """the camera flies along the alphabet, then shows everybody"""
        t1=W("o3","So find",-.15); t2=W("o3","Now",-.15); u=float(np.clip((t-a)/(t1-a),0,1)); z0=3.05; e=float(sm(t,t1,t2+.35-t1)); z=math.exp(math.log(z0)*(1-e)+math.log(1.045)*e); q=u*3.999; row=int(q); f=q-row; f=f*f*(3-2*f); xa=430 if row%2==0 else 1030; xb=1030 if row%2==0 else 430; x=xa+(xb-xa)*f; y=Y0+110+(Y1-Y0-220)*(row+float(sm(f,.75,.25)))/3.6; x=x*(1-e)+729*e; y=y*(1-e)+(595+0)*e; c.save(); c.translate(960,540+52*e); c.scale(z,z); c.translate(-x,-y)
        for i in ABC:
            X,Y=POS[0][i]; R,f_=LAY[0][1],LAY[0][2]
            if abs(X-x)<960/z+60 and abs(Y-y)<560/z+60: s.ball(c,i,X,Y,R,t,1.,face_=z>2.2,mood=.8,look=(.4*math.sin(t+i),.1)); s.lbl(c,i,X,Y,R,f_,1.,w=R*2.28)
        c.restore(); shade(c,t,a,t1); big(c,"195 COUNTRIES",960,120,120,t,a+.15,W("o3","Nine",-.05),GOLD); big(c,"9 RULES",960,120,120,t,W("o3","Nine"),W("o3","And only",-.05),CYAN); big(c,"ONLY 1 SURVIVES",960,120,120,t,W("o3","And only"),t1-.02,ORG); big(c,"FIND YOUR COUNTRY!",960,58,84,t,t1+.1,b,GOLD)
        if t>t2+.3: v=1-min(1.,(t-t2-.3)/(b-t2-.3)); rr(c,560,1046,800,14,7,"#FFFFFF",.18); rr(c,560,1046,800*v,14,7,GOLD,1.)
    # --- maps -------------------------------------------------------------------------
    def frame_(s,c,a=1.): c.save(); r=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(26,118,1432,1060),26,26); c.clipRRect(r,skia.ClipOp.kIntersect,True); c.drawPaint(P("#0A1A48",.78*a))
    def frame2(s,c,a=1.): c.restore(); c.drawRoundRect(skia.Rect.MakeLTRB(26,118,1432,1060),26,26,P("#8FA2FF",.45*a,2.5))
    def st_map(s,c,t,n,a,b,al_):
        cam=(*{1:s.cam1,2:s.cam2,5:s.cam5}[n](t),{1:620.,2:620.,5:600.}[n]); H=s.hot[n]; s.frame_(c,al_); dead={CC[i] for i in range(N_) if DEAD[i]<t}; hot={CC[i]:max(0.,min(1.,(t-q)/.25)) for i,q in H.items()}; glow={}
        if n==2: glow={k:float(sm(t,W("b4",w),.2)) for k,w in(("in","India"),("pk","Pakistan"),("id","Indonesia"),("gb","the United"),("jp","Japan"))}
        if n==5: glow={"me":float(sm(t,a,.2))*(1-float(sm(t,AT["e5"],.2))),"bg":float(sm(t,W("e5","Bulgaria"),.2))}
        WLD.draw(c,cam,dead,hot,t,al_,glow); k=sum(q<=t for q in H.values()); L=lambda lo,la,tx,t0,dx=0,dy=0,sz=34,col="#FFFFFF",t1=1e9: (lambda p: big_tag(c,tx,p[0]+dx,p[1]+dy,sz,t,t0,t1,col,al_))(WLD.ll(cam,lo,la))
        if n==1:
            if t<AT["a4"]: big(c,str(k),240,905,150,t,a+.2,AT["a4"]-.1,RED); big(c,"COUNTRIES",430,880,50,t,a+.2,AT["a4"]-.1,al_="l"); big(c,"WITHOUT A SEA",430,940,50,t,a+.2,AT["a4"]-.1,al_="l")
            L(68,49,"KAZAKHSTAN",W("a4","Kazakhstan"),t1=AT["a5"]-.1,sz=46); L(51.2,41.5,"THE CASPIAN SEA|IS A LAKE",W("a4","Caspian",-.1),dx=-40,dy=215,t1=AT["a5"]-.1,col=CYAN)
            if W("a4","Caspian")<t<AT["a5"]-.1: p=WLD.ll(cam,51.2,41.8); arrow(c,p[0]-40,p[1]+150,p[0],p[1]+14,CYAN,7,fade(t,W("a4","Caspian"),AT["a5"]-.1))
            L(-64.5,-17.5,"BOLIVIA",W("a5","Bolivia"),dx=150,dy=52,sz=46); q=W("a5","navy",-.1)
            if t>q: p=WLD.ll(cam,-69.3,-15.8); g=min(1.,(t-q)/.25); boat(c,p[0],p[1],46*g,t); arrow(c,p[0]-210,p[1]+170,p[0]-24,p[1]+28,CYAN,7,al_); big_tag(c,"THE BOLIVIAN NAVY|5,000 SAILORS",p[0]-210,p[1]+235,40,t,W("a5","Five",-.1),1e9,CYAN,al_)
        if n==2:
            for lo,la,tx,w in((79,21,"INDIA","India"),(66,31,"PAKISTAN","Pakistan"),(117,-6,"INDONESIA","Indonesia"),(-6,57,"UNITED KINGDOM","the United"),(141,38,"JAPAN","Japan")): L(lo,la,tx,W("b4",w),sz=30)
            hem(c,al_); big(c,"MORE THAN 1 IN 3 PEOPLE",729,992,72,t,a+.15,b,GOLD)
        if n==5:
            q=WLD.ll(cam,19.3,42.8); u=fade(t,a+.15,AT["e5"]-.05); u>0 and (c.drawCircle(q[0],q[1],34+4*math.sin(t*6),P(GOLD,u,6)),arrow(c,q[0]-190,q[1]+150,q[0]-34,q[1]+30,GOLD,8,u)); L(19.3,42.8,"MONTENEGRO",a+.1,dx=-230,dy=185,t1=AT["e5"]-.05,sz=46,col=GOLD); q=WLD.ll(cam,25.2,42.7); u=fade(t,W("e5","Bulgaria"),b); u>0 and arrow(c,q[0]+170,q[1]-170,q[0]+22,q[1]-22,GOLD,8,u); L(25.2,42.7,"BULGARIA|SINCE JANUARY 1, 2026",W("e5","Bulgaria"),dx=190,dy=-225,sz=42,col=GOLD); hem(c,al_,910); big(c,f"{k} EURO COUNTRIES STILL IN THE GAME",729,1012,46,t,a+.2,b,"#FFFFFF")
        s.frame2(c,al_)
    # --- a whole country changes sides -----------------------------------------------
    def st_road(s,c,t,n,a,b,al_):
        t2=AT["b8"]-.12; sw=t>=t2; k="se" if sw else "ws"; ts=W("b8","everybody",.15) if sw else W("b6","switched",-.1); u=float(sm(t,ts,.9)); s.frame_(c,al_); c.drawPaint(P("#2C6B4A" if sw else "#1F7A68",.9*al_)); [c.drawCircle(60+((i*173)%1400),150+((i*97)%900),16+((i*31)%22),P("#175240" if i%2 else "#3D8F63",.55*al_)) for i in range(46) if not 420<150+((i*97)%900)<870]
        y=640.; h=150.; c.drawRect(skia.Rect.MakeLTRB(0,y-h-22,1460,y+h+22),P("#E9E2CF",.8*al_)); c.drawRect(skia.Rect.MakeLTRB(0,y-h,1460,y+h),P("#343B52",al_)); [c.drawRect(skia.Rect.MakeXYWH(-40+i*110,y-5,62,10),P("#FFFFFF",.9*al_)) for i in range(15)]
        v=250*(1-.0*u); cols=("#FF6A5E","#FFC83D","#6FA8FF","#FFFFFF","#FF8AD0","#8BE28B"); # right-hand traffic seen from above: to the right = lower lane
        low=1. if (not sw) else -1.; low=low*(1-2*u); hold=max(0.,1-abs((t-ts-.45)/.75)); tt=(t-a)-.55*(float(sm(t,ts-.25,.35))+float(sm(t,ts+.55,.4)))*.5
        for d in(1,-1):
            for j in range(4): x=((j*420+d*v*tt+(90 if d>0 else 300))%1680)-110; car(c,x,y+d*low*75,d,cols[(j+(3 if d<0 else 0))%6],1.12,al_)
        for d in(1,-1): Y=y+d*low*75; arrow(c,729-70*d-420*d,Y,729+70*d-420*d,Y,GOLD,9,.0)
        nm,day,c0,c1=("SWEDEN","SUNDAY, SEPTEMBER 3, 1967","4:59 AM","5:00 AM") if sw else ("SAMOA","MONDAY, SEPTEMBER 7, 2009","5:59 AM","6:00 AM"); t0=t2 if sw else a; panel(c,60,146,1000,210,al_,26); g=min(1.,(t-t0)/.3); s.ball(c,IX[k],170,250,80*g,t,al_,1,mood=.8 if sw or t<W("b7","And then") else -1.,fear=0. if sw or t<W("b7","And then") else 1.); text(c,nm,280,238,76,"#FFFFFF",al_,900,"l"); text(c,day,282,306,40,GOLD,al_,800,"l"); panel(c,1090,146,310,210,al_,26); ck=c1 if t>=ts else c0; pu=1+.25*math.exp(-6*max(0,t-ts))*(t>=ts); c.save(); c.translate(1245,272); c.scale(pu,pu); text(c,ck,0,0,62,CYAN if t>=ts else "#FFFFFF",al_,900); c.restore()
        side="RIGHT" if (low>0) else "LEFT"; big(c,"DRIVING ON THE "+side,729,930,84,t,max(t0,ts+.45 if t>=ts+.45 else t0),b,GOLD if side=="RIGHT" else ORG)
        if not sw and W("b6","cheaper",-.2)<t<AT["b7"]+2.: big(c,"CHEAPER CARS!",729,440,64,t,W("b6","cheaper",-.2),AT["b7"]+1.6,GREEN)
        if sw: big(c,"SURVIVES!",729,414,76,t,W("b8","survives",-.05),b,GREEN,rot=-2)
        s.frame2(c,al_)
    # --- one head, fifteen crowns ------------------------------------------------------
    def st_crowns(s,c,t,n,a,b,al_):
        K="ca gb au jm nz ag bs bz gd pg kn lc vc sb tv".split(); tk={"ca":a+.05,"gb":W("c3","the United"),"au":W("c3","Australia"),"jm":W("c3","Jamaica")}; t1=W("c3","eleven"); [tk.__setitem__(k,t1+.09*j) for j,k in enumerate(K[4:])]; tb=AT["c4"]-.1
        if t<tb:
            s.ball(c,IX["ca"],729,360,150*min(1.,(t-a+.15)/.25),t,al_,1,mood=.9); drop=min(1.,max(0.,(t-a-.25)/.35)); crown(c,729,228-240*(1-drop)**2,190,al_*min(1,drop*3),0); big(c,"KING CHARLES III",729,590,64,t,W("c3","Charles",-.05),tb,GOLD)
            for j,k in enumerate(K[1:]): x=729+(j%7-3)*190; y=760+(j//7)*190; u=min(1.,max(0.,(t-tk[k])/.2)); u and (s.ball(c,IX[k],x,y,62*u*(1+.25*math.sin(u*PI)),t,al_*(.55 if DEAD[IX[k]]<t else 1.)),crown(c,x,y-50,72*u,al_),text(c,SN[IX[k]],x,y+92,fit(SN[IX[k]],24,800,180),"#FFFFFF",al_,800))
            big(c,f"{sum(t>=q for q in tk.values())}",1290,360,170,t,W("c3","That's"),tb,GOLD); big(c,"CROWNS",1290,470,46,t,W("c3","That's"),tb)
        else:
            u=min(1.,(t-tb)/.25); R=230*u; td=W("c5","king",-.1); s.ball(c,IX["be"],729,600,R,t,al_,1,mood=.9 if t<td else -.4,fear=float(sm(t,td+.5,.3))); text(c,"BELGIUM",729,930,90,"#FFFFFF",al_,900); drop=min(1.,max(0.,(t-td)/.3)); drop and crown(c,729,398-420*(1-drop)**2,290,al_,0)
    # --- two metres ----------------------------------------------------------------------
    def do_size(s,c,t,a,b,al_):
        tw_=AT["c11"]-.1; tq=W("c9","all of them",-.05); tb=W("c9","black hole",-.1); s.topline(c,t)
        if t<tw_:
            m=float(np.clip((t-tq)/(tb+.25-tq),0,1)); m3=m**3; X,Y=729,560; R=29.
            for j in range(107):
                q,w=divmod(j,14); x=150+w*89; y=215+q*88; u=min(1.,max(0.,(t-a-.10-j*.012)/.18)); g=m3*(1+.0*j); ang=2.4*m3; dx,dy=(x-X)*(1-g),(y-Y)*(1-g); x,y=X+dx*math.cos(ang)-dy*math.sin(ang),Y+dx*math.sin(ang)+dy*math.cos(ang); r=R*u*(1-.72*m3)
                if r>1 and m<1: globe(c,EARTH,x,y,r,lon=t*.6+j*.5,tilt=.3,vn=.3,air=(.35,.6,1.,.5),al=al_)
            big(c,"107 EARTHS",729,1010,84,t,a+.3,tb,"#FFFFFF")
            if t>tb: u=min(1.,(t-tb)/.35); s.drawbob(c,t,X,Y,120*u*(1+.2*math.sin(u*PI)),look=(.5,.1)); big(c,"2 METERS WIDE",729,930,100,t,W("c9","two",-.05),tw_,GOLD); arrow2(c,X-120,Y+178,X+120,Y+178,GOLD,7,float(sm(t,W("c9","two"),.2)))
        else:
            s.frame_(c,al_); [c.drawRect(skia.Rect.MakeXYWH(26+i*94,118+j*94,90,90),P("#BFE3F2" if (i+j)%2 else "#CFEBF6",al_)) for i in range(15) for j in range(7)]; c.drawRect(skia.Rect.MakeLTRB(26,776,1432,1060),P("#7C93B8",al_)); [c.drawLine(26+i*200-60,1060,160+i*180,776,P("#6A80A4",al_,4)) for i in range(8)]; u=min(1.,(t-tw_)/.35); R=180.; X,Y=640,600+900*(1-u)**2; s.drawbob(c,t,X,Y,R,look=(.6,.1),glow=.6,say=lips(t,"B"),brow=-.2 if t<AT["c12"] else .5)
            z=skia.Path().moveTo(300,690).lineTo(980,690).quadTo(960,930,880,940).lineTo(400,940).quadTo(320,930,300,690).close(); c.drawPath(z,lin(0,690,0,940,(("#FFFFFF",0),("#D5E2F0",1)),al_)); c.drawRoundRect(skia.Rect.MakeLTRB(276,668,1004,716),24,24,P("#F4FAFF",al_)); c.drawRoundRect(skia.Rect.MakeLTRB(276,668,1004,716),24,24,P("#9DB3CF",al_,3)); [c.drawCircle(x,946,16,P("#C9A24A",al_)) for x in(440,840)]; duck(c,900,664+4*math.sin(t*3),74,al_)
            for i in range(9): x=330+i*78; y=672-10*abs(math.sin(i*2.1))-3*math.sin(t*2+i); c.drawCircle(x,y,26+((i*7)%14),P("#FFFFFF",.92*al_)); c.drawCircle(x-8,y-8,7,P("#CFEBF6",al_))
            arrow2(c,X-R,Y-200,X+R,Y-200,RED,8,al_); big(c,"2 METERS",X,Y-250,70,t,tw_+.15,b,RED); s.frame2(c,al_)
            if t>AT["c12"]: big(c,"DENSE!",1170,330,92,t,W("c12","dense",-.05),b,ORG,rot=5)
        s.column(c,t) if t<tb or t>=tw_ and False else s.duo(c,t); s.says(c,t)
def arrow2(c,x0,y0,x1,y1,col,w,a): arrow(c,(x0+x1)/2,y0,x1,y1,col,w,a); arrow(c,(x0+x1)/2,y0,x0,y1,col,w,a)
def big_tag(c,tx,x,y,sz,t,t0,t1,col="#FFFFFF",a=1.):
    if not t0<=t<t1: return
    u=min(1.,(t-t0)/.2); k=u*(1+.25*math.sin(u*PI)); c.save(); c.translate(x,y); c.scale(k,k); tag(c,tx,0,0,sz,col,a*min(1.,(t1-t)/.15),w=900); c.restore()
def boat(c,x,y,h,t,a=1.):
    c.save(); c.translate(x,y+2*math.sin(t*3)); c.rotate(3*math.sin(t*2.2)); c.scale(h/46,h/46); c.drawPath(skia.Path().moveTo(-38,4).lineTo(40,4).lineTo(28,24).lineTo(-28,24).close(),P("#E9EEF8",a)); c.drawRect(skia.Rect.MakeXYWH(-38,4,78,6),P("#D94040",a)); c.drawRect(skia.Rect.MakeXYWH(-14,-14,26,18),P("#B9C6DE",a)); c.drawLine(0,-14,0,-40,P("#F4F8FF",a,3)); c.drawRect(skia.Rect.MakeXYWH(1,-40,20,13),P("#D52B1E",a)); c.drawRect(skia.Rect.MakeXYWH(1,-35.6,20,4.4),P("#F9E300",a)); c.drawRect(skia.Rect.MakeXYWH(1,-31.2,20,4.2),P("#007A33",a)); c.restore()
def duck(c,x,y,h,a=1.): c.save(); c.translate(x,y); c.scale(h/74,h/74); c.drawOval(skia.Rect.MakeXYWH(-38,-34,70,40),P("#FFD23F",a)); c.drawCircle(-24,-48,22,P("#FFD23F",a)); c.drawPath(skia.Path().moveTo(-44,-50).lineTo(-62,-43).lineTo(-43,-38).close(),P("#FF8A3C",a)); c.drawCircle(-30,-53,4.2,P("#15204A",a)); c.drawPath(skia.Path().moveTo(20,-26).quadTo(44,-44,38,-16).close(),P("#FFD23F",a)); c.drawOval(skia.Rect.MakeXYWH(-14,-28,32,20),P("#F2B92B",a)); c.restore()
