"""small drawings for the boards of x16: calendar, Napoleon, coin with a thought, stadium, jumbo jet, bus, classroom, trophy"""
from base16 import *; import bob as BOBM
def calendar(c,x,y,w,year,k=1.,rot=-4.):
    """an old calendar with a year"""
    if k<=0: return
    h=w*.78; c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); rr(c,-w/2+8,-h/2+14,w,h,26,"#02040F",.5); rr(c,-w/2,-h/2,w,h,26,"#FFF7E2",1); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),26,26),skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h*.26),P("#E2364A")); c.restore(); [ (c.drawCircle(sg*w*.28,-h*.37,w*.028,P("#7A1422")), rr(c,sg*w*.28-w*.016,-h*.60,w*.032,h*.24,w*.016,"#C9CEDB",1)) for sg in(-1,1)]; text(c,"LIKE IN THE YEAR",0,-h*.315,w*.066,"#FFFFFF",1,900); f=fit(year,w*.40,900,w*.88); text(c,year,0,h*.13+f*.36,f,"#2A1A3A",1,900); c.restore()
def napoleon(c,x,y,w,t,up=0.,say=0.):
    """the French flag with a big black hat; feet at y"""
    from base15g import guest; guest(c,"fr",x,y,w,t,dance=.10,look=(.2+.5*math.sin(t*.8),0),lid=.34,blink=True,up=up); h=w*.575*2; c.save(); c.translate(x,y-w*1.30); c.rotate(3*math.sin(t*1.6)); q=w*.62; p=skia.Path().moveTo(-q,q*.30).quadTo(-q*.72,-q*.12,-q*.46,-q*.38).quadTo(0,-q*.88,q*.46,-q*.38).quadTo(q*.72,-q*.12,q,q*.30).quadTo(0,-q*.06,-q,q*.30).close(); c.drawPath(p,P("#02040F",.6,w*.05)); c.drawPath(p,P("#1C1D33")); e=skia.Path().moveTo(-q,q*.30).quadTo(0,-q*.06,q,q*.30); c.drawPath(e,P("#E8B93C",1,w*.030)); [c.drawCircle(q*.02,-q*.30,q*r,P(k)) for r,k in((.17,"#D9303E"),(.115,"#FFFFFF"),(.062,"#2B4BD0"))]; c.restore()
def thinkcoin(c,x,y,R,t):
    """a coin that remembers nothing"""
    c.save(); c.translate(x,y+8*math.sin(t*1.9)); c.drawCircle(0,0,R,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(-R,-R),(R,R)],[C4("#FFF3B8"),C4("#FFC83D"),C4("#C47F12"),C4("#FFD86A")],[0,.35,.75,1]))); c.drawCircle(0,0,R*.86,P("#A86A10",1,R*.05)); [ (c.drawOval(skia.Rect.MakeLTRB(sg*R*.32-R*.23,-R*.46,sg*R*.32+R*.23,R*.10),P("#FFFFFF")),c.drawCircle(sg*R*.32+R*.10*math.sin(t*.9),-R*.24-R*.06,R*.105,P("#2A1602"))) for sg in(-1,1)]; c.drawPath(skia.Path().moveTo(-R*.24,R*.46).quadTo(0,R*.34+R*.05*math.sin(t*2),R*.24,R*.46),P("#6B3E06",1,R*.07)); c.restore()
    for i,(dx,dy,r) in enumerate(((.95,-.80,.10),(1.22,-1.08,.15))): c.drawCircle(x+dx*R,y+dy*R+5*math.sin(t*2+i),r*R,P("#FFFFFF"))
    c.save(); c.translate(x+1.72*R,y-1.62*R+6*math.sin(t*1.7)); [c.drawCircle(a*R,b*R,q*R,P("#FFFFFF")) for a,b,q in((-.42,.10,.40),(0,-.14,.50),(.44,.10,.40),(0,.20,.40))]; text(c,"?",0,R*.28,R*.86,"#15204A",1,900); c.restore()
def patternrow(c,t,a,rs,ghost=None,y=-20.,R=54.,gap=124.,t0=None):
    """pairs of results as large coins: rs rounds, ghost: what Gut expects next"""
    n=len(rs)+(1 if ghost else 0); k=min(5,n); 
    for j,r in enumerate(list(rs)+([None] if ghost else [])):
        x=(j%2-.5)*gap*.94+((j//2)-(math.ceil(n/2)-1)/2)*gap*2.02 if n<=6 else 0; yy=y
        if n>6: m=j//2; row=m//3; col=m%3; cnt=min(3,math.ceil(n/2)-row*3); x=(j%2-.5)*gap*.94+(col-(cnt-1)/2)*gap*2.02; yy=y-92+row*190
        if r is not None: u=pop(t,a+.10+.05*j,.18,.3) if t0 is None else pop(t,t0(r),.18,.3); minicoin(c,x,yy,R,COIN[r],1.,u); text(c,str(r),x,yy+R+30,24,"#B9B4F0",min(1.,u),800)
        else: c.drawCircle(x,yy,R*(1+.05*math.sin(t*8)),P(SIDE[ghost],.30)); p=P("#FFFFFF",.9,5.); p.setPathEffect(skia.DashPathEffect.Make([14,10],t*30)); c.drawCircle(x,yy,R,p); text(c,ghost+"?",x,yy+R*.36,R*.95,"#FFFFFF",.95,900)
def stadium(c,x,y,w,t,k=1.):
    """a stadium from above, full of people"""
    if k<=0: return
    c.save(); c.translate(x,y); c.scale(k,k); h=w*.66
    for q,col in((1.,"#05021A"),(.975,"#C9CEDB"),(.94,"#3B3F66")): c.drawOval(skia.Rect.MakeLTRB(-w/2*q,-h/2*q,w/2*q,h/2*q),P(col))
    rg=np.random.default_rng(5); n=2600; a=rg.random(n)*2*PI; r=.575+.345*rg.random(n); X=np.cos(a)*r*w/2; Y=np.sin(a)*r*h/2; C_=["#FFD22E","#FF5A6E","#4D94FF","#39D98A","#FFFFFF","#FF8A3C","#B06CFF"]
    for j,co in enumerate(C_): q=slice(j,None,len(C_)); wv=np.maximum(0,np.sin(a[q]*1.-t*2.4))**6*w*.008; c.drawPoints(skia.Canvas.kPoints_PointMode,[skia.Point(float(u),float(v)) for u,v in zip(X[q],Y[q]-wv)],P(co,1,w*.0092))
    c.drawOval(skia.Rect.MakeLTRB(-w*.27,-h*.27,w*.27,h*.27),P("#1F7A3C")); c.drawRoundRect(skia.Rect.MakeLTRB(-w*.19,-h*.17,w*.19,h*.17),6,6,P("#2FA554")); [c.drawRect(skia.Rect.MakeLTRB(-w*.19+i*w*.38/8,-h*.17,-w*.19+(i+1)*w*.38/8,h*.17),P("#37B560")) for i in range(0,8,2)]; L=P("#FFFFFF",.95,w*.006); c.drawRect(skia.Rect.MakeLTRB(-w*.175,-h*.15,w*.175,h*.15),L); c.drawLine(0,-h*.15,0,h*.15,L); c.drawCircle(0,0,h*.055,L); [c.drawRect(skia.Rect.MakeLTRB(sg*w*.175-(w*.035 if sg>0 else 0),-h*.075,sg*w*.175+(w*.035 if sg<0 else 0),h*.075),L) for sg in(-1,1)]; c.restore()
def jumbo(c,x,y,w,t,k=1.):
    """a jumbo jet from the side; w = its length"""
    if k<=0: return
    c.save(); c.translate(x,y+6*math.sin(t*1.6)); c.rotate(-3+1.2*math.sin(t*1.1)); c.scale(k*w,k*w); E="#02040F"; b=skia.Path().moveTo(-.48,.02).quadTo(-.49,-.03,-.44,-.055).quadTo(-.38,-.12,-.30,-.125).quadTo(-.18,-.125,-.12,-.072).lineTo(.34,-.072).lineTo(.47,-.055).quadTo(.50,-.045,.47,-.03).lineTo(.30,.045).quadTo(.24,.062,.10,.062).lineTo(-.36,.062).quadTo(-.47,.06,-.48,.02).close(); f=skia.Path().moveTo(.30,-.07).lineTo(.43,-.235).lineTo(.495,-.235).lineTo(.455,-.05).close(); wg=skia.Path().moveTo(-.10,.02).lineTo(.14,.20).lineTo(.215,.20).lineTo(.10,.02).close(); tl=skia.Path().moveTo(.34,-.045).lineTo(.47,.02).lineTo(.515,.02).lineTo(.445,-.05).close()
    for p,col in((f,"#E2364A"),(b,"#FFFFFF"),(tl,"#C9CEDB")): c.drawPath(p,P(E,.8,.022)); c.drawPath(p,P(col))
    c.save(); c.clipPath(b,skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeLTRB(-.6,.012,.6,.03),P("#3D8BFF")); c.drawRect(skia.Rect.MakeLTRB(-.6,.03,.6,.1),P("#DDE3F2")); c.restore(); [c.drawRoundRect(skia.Rect.MakeXYWH(-.35+i*.0235,-.035,.0125,.021),.005,.005,P("#2A3A78")) for i in range(28)]; [c.drawRoundRect(skia.Rect.MakeXYWH(-.335+i*.0235,-.098,.0125,.019),.005,.005,P("#2A3A78")) for i in range(7)]; c.drawPath(skia.Path().moveTo(-.455,-.045).lineTo(-.405,-.085).lineTo(-.385,-.06).lineTo(-.44,-.032).close(),P("#2A3A78"))
    for dx in(-.05,.05): rr(c,dx-.045+.04,.085+dx*.5,.10,.045,.022,E,.8); rr(c,dx-.04+.04,.09+dx*.5,.09,.035,.018,"#8FA2C8",1)
    c.drawPath(wg,P(E,.8,.02)); c.drawPath(wg,P("#E6EBF7")); c.restore()
def bus(c,x,y,w,t,k=1.):
    """a yellow bus from the side"""
    if k<=0: return
    c.save(); c.translate(x,y-3*abs(math.sin(t*7))); c.scale(k*w,k*w); rr(c,-.5,-.20,1.,.34,.05,"#02040F",.8); rr(c,-.49,-.19,.98,.32,.045,"#FFC21A",1); c.drawRect(skia.Rect.MakeLTRB(-.49,.02,.49,.045),P("#1B1B2E")); [rr(c,-.455+i*.112,-.15,.095,.125,.015,"#BFE6FF",1) for i in range(8)]; rr(c,.445,-.15,.045,.17,.015,"#BFE6FF",1); [(c.drawCircle(X,.14,.072,P("#14142A")),c.drawCircle(X,.14,.036,P("#C9CEDB"))) for X in(-.30,.30)]; c.restore()
def blackboard(c,x,y,w,h,L,k=1.):
    """a school board with words"""
    if k<=0: return
    c.save(); c.translate(x,y); c.scale(k,k); rr(c,-w/2-12,-h/2-12,w+24,h+24,12,"#8A5A2A",1); rr(c,-w/2,-h/2,w,h,6,"#1E5A48",1); [text(c,tx,0,yy+sz*.36,fit(tx,sz,900,w-40),col,1,900) for tx,sz,col,yy in L]; c.restore()
