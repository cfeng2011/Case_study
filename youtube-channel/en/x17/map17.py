"""x17, the stage: a blue tablecloth with stars, a white plate, the map of the USA made of 50 cookies, the camera over the table, Bob who eats, crumbs, small drawings"""
import sys,os; H_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H_]+[H_+"/../"+q for q in("b3","sim","x07","x09","x06")]
import words
from kit import *
from fabric import labf,bubf,wrapf,mixk,Fab
import fabric as FAB, rules17 as RU, cookie17 as CO
WX=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work")+"/x17/"; G17=CO.J; O17=json.load(open(HK+"/over17.json")); R17=json.load(open(HK+"/rules17.json")); NM17=RU.NAME; PL=json.load(open(WX+"cookies/places.json")); EAT={k:tuple(v) for k,v in T_["EAT"].items()}; K4=CO.COL4; ALL=sorted(G17,key=lambda c:NM17[c])
NAVY="#0E1A4A"; CREAM="#FBF7EE"; CHOC="#5A2A12"; WHEN,OUT,HITS=RU.WHEN,RU.OUT,RU.HITS
RULE=["NO NEIGHBORS","MORE COWS THAN PEOPLE","SMALLER THAN ONE LAKE","CHOCOLATE RIVER","LOWER THAN ONE TOWER","THE FIRST THIRTEEN","ENDS WITH AN A","ROUTE 66","TOUCHES THE OCEAN"]; RCOL=["#8C7BFF","#FF8A3C","#3FA9FF","#9A5A2E","#B7C0D8","#FF5A6E","#FFC83D","#39D98A","#F4F8FF"]
TOPV=(455.,310.,1.34,0.,752.,606.); TABV=(455.,330.,1.28,52.,930.,742.)
_CK={}; _PA={}
def ck(c,big=False):
    if (c,big) not in _CK: _CK[c,big]=skia.Image.open(WX+("big/" if big is True else "cookies/")+c+".png").makeRasterImage().withDefaultMipmaps()
    return _CK[c,big]
def pa(c):
    if c not in _PA: _PA[c]=CO.path(c)
    return _PA[c]
def pole(c): return G17[c]["pole"][1:]
def ctr(c): x0,y0,x1,y1=PL[c]["box"]; return (x0+x1)/2,(y0+y1)/2
def dim(c): x0,y0,x1,y1=PL[c]["box"]; return x1-x0-2*CO.PAD,y1-y0-2*CO.PAD
def homog(v,D=1700.):
    """the plane of the table seen by the camera v=(x,y in the middle, points per map unit, tilt, where the middle is on the screen)"""
    cx,cy,z,ti,sx,sy=v; s,k=math.sin(ti*DEG),math.cos(ti*DEG); p=-z*s/D; w0=1-cy*p; return skia.Matrix.MakeAll(z,sx*p,-cx*z+sx*w0,0,sy*p+z*k,sy*w0-cy*z*k,0,p,w0)
def see(v,x,y,D=1700.):
    """map -> screen; also points per map unit at that place"""
    cx,cy,z,ti,sx,sy=v; w=1-(y-cy)*z*math.sin(ti*DEG)/D; return sx+(x-cx)*z/w,sy+(y-cy)*z*math.cos(ti*DEG)/w,z/w
def mixv(a,b,u): return tuple([a[i]+(b[i]-a[i])*u if i!=2 else math.exp(math.log(a[2])+(math.log(b[2])-math.log(a[2]))*u) for i in range(6)])
def keyed(K,t,f):
    """K: [(second, value, how long the way there takes)]; eased from one to the next"""
    i=0
    while i+1<len(K) and K[i+1][0]<=t: i+=1
    t0,b,d=K[i]
    if i==0 or d<=0 or t>=t0+d: return b
    return f(keyed(K[:i],t0,f),b,ease((t-t0)/d))
mix3=lambda a,b,u: tuple(x+(y-x)*u for x,y in zip(a,b))
def star(c,x,y,r,col,a=1.,rot=0.,inner=.40):
    z=skia.Path()
    for i in range(10): w=rot+i*PI/5-PI/2; q=r*(1 if i%2==0 else inner); (z.lineTo if i else z.moveTo)(x+q*math.cos(w),y+q*math.sin(w))
    z.close(); c.drawPath(z,P(col,a) if isinstance(col,str) else col)
def cloth(c,m0=1.):
    """the tablecloth in map units"""
    if "cl" not in _CK:
        q=surf(512,512); g=q.getCanvas(); g.clear(C4("#15246A")); 
        for i in range(2):
            for j in range(2): star(g,128+256*i,64+128*(i%2)+256*j,30,"#2C43A6",1,.1*(i-j))
        _CK["cl"]=q.makeImageSnapshot().withDefaultMipmaps()
    m=skia.Matrix(); m.setScale(.22,.22); c.drawRect(skia.Rect.MakeLTRB(-2600,-175,3600,1400),skia.Paint(AntiAlias=True,Shader=_CK["cl"].makeShader(skia.TileMode.kRepeat,skia.TileMode.kRepeat,SP,m)))
PX0,PY0,PX1,PY1=-100.,-34.,1012.,654.
def plate(c):
    """a white plate with a red stripe"""
    r=skia.Rect.MakeLTRB(PX0,PY0,PX1,PY1); c.drawRoundRect(skia.Rect.MakeLTRB(PX0+3,PY0+11,PX1+9,PY1+19),96,96,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.01,.02,.10,.55),MaskFilter=blur(9))); c.drawRoundRect(r,92,92,P("#D9DEEE")); k=lambda d: (skia.Rect.MakeLTRB(PX0+d,PY0+d,PX1-d,PY1-d),92-d,92-d); c.drawRoundRect(*k(1.5),P("#FFFFFF")); c.drawRoundRect(*k(9),P("#E8414F",1,4.2)); c.drawRoundRect(*k(16),P("#3A57C9",1,1.8)); c.drawRoundRect(*k(25),P("#D5D0C4",1,2.2)); c.drawRoundRect(*k(26),P(CREAM))
    for i,col in enumerate(("#E9E2D2","#F1ECDF","#F7F2E7")): c.drawRoundRect(*k(27+2.5*i),P(col,.8,2.6))
def crumb(c,x,y,r,col,rot): c.save(); c.translate(x,y); c.rotate(rot); c.drawRoundRect(skia.Rect.MakeXYWH(-r,-.7*r,2*r,1.4*r),.45*r,.45*r,P(col)); c.restore()
def cow(c,x,y,h,t=0.,a=1.,flip=1,say=0.,ph=0.,hat=False):
    """a cow from the side, feet at x,y"""
    c.save(); c.translate(x,y); c.scale(h*flip,h); b=.02*math.sin(t*6+ph); a<1 and c.saveLayerAlpha(None,int(255*a))
    for X in(-.36,-.22,.16,.30): c.drawRoundRect(skia.Rect.MakeXYWH(X-.045,-.30,.09,.27),.03,.03,P("#F3EEE6")); c.drawRoundRect(skia.Rect.MakeXYWH(X-.05,-.07,.10,.07),.02,.02,P("#3A2A28"))
    c.drawPath(skia.Path().moveTo(-.47,-.66).quadTo(-.60,-.58,-.56,-.34+b),P("#E9E2D8",1,.03)); c.drawCircle(-.56,-.32+b,.035,P("#3A2A28")); c.drawOval(skia.Rect.MakeXYWH(-.14,-.30,.20,.14),P("#FFB3BE")); body=skia.Path().addRoundRect(skia.Rect.MakeXYWH(-.50,-.74+b*.4,.94,.50),.20,.20); c.drawPath(body,P("#FFFFFF")); c.save(); c.clipPath(body,skia.ClipOp.kIntersect,True); [c.drawOval(skia.Rect.MakeXYWH(*q),P("#2B2226")) for q in((-.44,-.80,.34,.30),(-.02,-.60,.26,.34),(.24,-.80,.20,.22),(-.34,-.36,.20,.20))]; c.restore(); c.drawPath(body,P("#2B2226",.55,.014))
    c.save(); c.translate(.52,-.74+b); c.rotate(4*math.sin(t*3+ph)); [c.drawPath(skia.Path().moveTo(sg*.10,-.14).quadTo(sg*.17,-.30,sg*.10,-.30),P("#E8D9B8",1,.045)) for sg in(-1,1)]; [c.drawOval(skia.Rect.MakeXYWH(sg*.21-.085,-.14,.17,.085),P("#2B2226" if sg<0 else "#FFFFFF")) for sg in(-1,1)]; c.drawRoundRect(skia.Rect.MakeXYWH(-.155,-.20,.31,.33),.12,.12,P("#FFFFFF")); c.drawOval(skia.Rect.MakeXYWH(-.155,-.20,.17,.22),P("#2B2226")); c.drawRoundRect(skia.Rect.MakeXYWH(-.17,-.02,.34,.20),.10,.10,P("#FFB3BE")); [c.drawOval(skia.Rect.MakeXYWH(sg*.07-.02,.03,.04,.05),P("#9C4A5A")) for sg in(-1,1)]
    say>.05 and c.drawOval(skia.Rect.MakeXYWH(-.07,.11,.14,.03+.09*say),P("#7A2438")); [(c.drawCircle(sg*.075,-.085,.045,P("#FFFFFF")),c.drawCircle(sg*.075+.008,-.08,.028,P("#15101A"))) for sg in(-1,1)]; c.restore(); a<1 and c.restore(); c.restore()
def folk(c,x,y,h,i=0,t=0.,a=1.):
    """a small person, feet at x,y"""
    col=("#FF5F8A","#FFB81F","#1FBF9C","#5B82FF","#B06CFF","#FF8A3C")[i%6]; sk=("#F6C9A0","#8A5636","#D99A6C","#5E3A24")[(i*7)%4]; c.save(); c.translate(x,y-abs(math.sin(t*5+i*1.7))*.05*h); c.scale(h,h); [c.drawLine(sg*.08,-.28,sg*.10,-.03,P("#27335F",a,.10)) for sg in(-1,1)]; c.drawRoundRect(skia.Rect.MakeXYWH(-.17,-.66,.34,.42),.12,.12,P(col,a)); [c.drawLine(sg*.17,-.58,sg*(.27+.03*math.sin(t*6+i)),-.36,P(col,a,.085)) for sg in(-1,1)]; c.drawCircle(0,-.82,.17,P(sk,a)); c.drawArc(skia.Rect.MakeXYWH(-.18,-1.01,.36,.36),180,180,True,P(("#3A2418","#15101A","#C98A2E","#7A3A1C")[(i*5)%4],a)); [c.drawCircle(sg*.06,-.81,.022,P("#15101A",a)) for sg in(-1,1)]; c.restore()
def shield66(c,x,y,h,a=1.,tx="66"):
    c.save(); c.translate(x,y); c.scale(h,h); z=skia.Path().moveTo(-.34,-.46).quadTo(-.17,-.38,0,-.48).quadTo(.17,-.38,.34,-.46).lineTo(.44,-.34).quadTo(.34,-.16,.44,.02).quadTo(.42,.34,0,.50).quadTo(-.42,.34,-.44,.02).quadTo(-.34,-.16,-.44,-.34).close(); c.drawPath(z,P("#15101A",a,.10)); c.drawPath(z,P("#FFFFFF",a)); c.drawPath(z,P("#15101A",a,.030)); c.drawLine(-.37,-.14,.37,-.14,P("#15101A",a,.03)); c.scale(.01,.01); text(c,"ROUTE",0,-20,18,"#15101A",a,900); text(c,tx,0,31,44,"#15101A",a,900); c.restore()
def glass(c,x,y,w,h,fill=.72,t=0.,front=False,a=1.):
    """a glass of milk, its foot at x,y; front: only what lies in front of a cookie that is inside"""
    z=skia.Path().moveTo(x-w/2,y-h).lineTo(x-w*.40,y).lineTo(x+w*.40,y).lineTo(x+w/2,y-h).close(); yl=y-h*fill+3*math.sin(t*4); q=lambda Y: w*(.40+.10*(y-Y)/h); m=skia.Path().moveTo(x-q(yl),yl); [m.lineTo(x-q(yl)+2*q(yl)*i/20,yl+4*math.sin(i*.9+t*5)) for i in range(21)]; m.lineTo(x+w*.385,y-8).lineTo(x-w*.385,y-8).close()
    if not front: c.drawOval(skia.Rect.MakeXYWH(x-w*.52,y-16,w*1.1,34),P("#050A24",.45*a)); c.drawPath(z,P("#BFE0FF",.20*a)); c.drawOval(skia.Rect.MakeXYWH(x-w/2,y-h-14,w,28),P("#FFFFFF",.75*a,4)); c.drawPath(m,P("#FFFFFF",.97*a)); return
    c.drawPath(m,P("#FFFFFF",.93*a)); c.drawPath(z,P("#FFFFFF",.85*a,5)); c.drawLine(x-w*.36,y-h*.9,x-w*.31,y-h*.16,P("#FFFFFF",.8*a,10)); c.drawArc(skia.Rect.MakeXYWH(x-w/2,y-h-14,w,28),0,180,False,P("#FFFFFF",.95*a,5))
def badge(c,r,x,y,R,a=1.,t=0.):
    """a small round picture for every rule 1…9"""
    c.save(); c.translate(x,y); c.scale(R,R); c.drawCircle(0,.06,1.04,P("#03061C",.45*a)); c.drawCircle(0,0,1.,P(("#5A48D6","#E8702A","#1F7FE0","#F0D9B8","#6F7EA8","#D93A50","#FFC22E","#1FA870","#3E86E8")[r-1],a)); c.drawCircle(0,0,1.,P("#FFFFFF",a,.10))
    if r==1: c.drawRoundRect(skia.Rect.MakeXYWH(-.34,-.30,.68,.60),.14,.14,P("#FFFFFF",a)); [c.drawCircle(sg*.13,-.04,.07,P("#2A2060",a)) for sg in(-1,1)]; c.drawPath(skia.Path().moveTo(-.14,.18).quadTo(0,.06,.14,.18),P("#2A2060",a,.06))
    elif r==2: cow(c,-.02,.62,1.18,0.,a)
    elif r==3: c.drawPath(skia.Path().moveTo(0,-.66).cubicTo(.20,-.25,.50,.0,.50,.26).cubicTo(.50,.56,.26,.72,0,.72).cubicTo(-.26,.72,-.50,.56,-.50,.26).cubicTo(-.50,0,-.20,-.25,0,-.66).close(),P("#FFFFFF",a)); c.drawArc(skia.Rect.MakeXYWH(-.30,-.02,.60,.60),60,70,False,P("#1F7FE0",a,.09))
    elif r==4: z=skia.Path().moveTo(-.30,-.80).cubicTo(.35,-.45,-.45,-.05,.05,.25).cubicTo(.35,.45,.05,.70,.30,.86); c.drawPath(z,P(CHOC,a,.34)); c.drawPath(skia.Path().moveTo(-.34,-.74).cubicTo(.28,-.45,-.52,-.05,-.02,.25),P("#A4622F",a,.06))
    elif r==5: c.drawPath(skia.Path().moveTo(0,-.84).lineTo(.07,-.40).lineTo(.16,-.36).lineTo(.18,.05).lineTo(.28,.10).lineTo(.30,.66).lineTo(-.30,.66).lineTo(-.28,-.02).lineTo(-.18,-.08).lineTo(-.15,-.46).lineTo(-.07,-.50).close(),P("#FFFFFF",a)); c.drawLine(-.55,.66,.55,.66,P("#FFFFFF",a,.08))
    elif r==6: star(c,0,.03,.62,"#FFFFFF",a); c.scale(.01,.01); text(c,"13",0,18,38,"#D93A50",a,900)
    elif r==7: c.scale(.01,.01); text(c,"A",0,46,128,"#FFFFFF",a,900,out=6)
    elif r==8: shield66(c,0,.02,1.36,a)
    elif r==9: c.scale(.01,.01); glass(c,0,62,86,120,.62,0.,False,a); c.drawPath(skia.Path().moveTo(-43,-58).lineTo(-34,62).lineTo(34,62).lineTo(43,-58),P("#FFFFFF",a,6))
    c.restore()
def departures():
    """when every state leaves the plate, and how long its way takes"""
    o={}
    for r,z in zip(RU.ORDER,OUT):
        a,b=EAT[r]; L=sorted(z,key=lambda c:-pole(c)[0]+.3*pole(c)[1]); n=len(L); [o.__setitem__(c,(a+(b-a-.72)*(i/(n-1) if n>1 else 0.),.72)) for i,c in enumerate(L)]
    a,b=EAT["alone"]; o["HI"]=(b-.62,.60); o["AK"]=(a,b-a-.55)
    for c,n in(("AZ",0),("NV",1),("CA",2)): o[c]=(W("i4","ah!",-.16,n),.62)
    a,b=EAT["r66"]; o["NM"]=(a,.72); o["TX"]=(a+.95,b-a-.95); a,b=EAT["final"]; o["CO"]=(a,b-a); return o
DEP=departures(); BITES={"AK":3,"TX":4,"CO":4}; ARR={c:a+d for c,(a,d) in DEP.items()}; gone=lambda c,t: c in ARR and t>=ARR[c]-.01; LEFT17=lambda t: 50-sum(t>=a-.02 for a in ARR.values())
TAGS=dict(VT=(852,70),NH=(893,40),MA=(962,152),RI=(962,180),CT=(944,207),NJ=(925,232),DE=(912,259),MD=(905,286),HI=(300,546))
class Map17(Fab):
    """everything that lies on the table; a scene gives the camera and what is special"""
    CAM=[]; BOBS=[]
    def setup(s): super().setup(); s.order=sorted(G17,key=lambda c:G17[c]["pole"][2])
    def cam(s,t): return keyed(s.CAM,t,mixv) if s.CAM else TOPV
    def bobat(s,t): return keyed(s.BOBS,t,mix3) if s.BOBS else (1690.,268.,104.)
    def night(s,c,t):
        """behind the table: evening sky, a string of little flags"""
        s.sky(c,t)
        for i in range(25):
            x=-20+82*i; y=46+44*math.sin((x+20)/2000*PI*4)**2+3*math.sin(t*2+i); y2=46+44*math.sin((x+102)/2000*PI*4)**2+3*math.sin(t*2+i+1); c.drawLine(x,y,x+82,y2,P("#E9E2D2",.8,3)); w=8*math.sin(t*3+i*1.3); c.drawPath(skia.Path().moveTo(x+12,y+2).lineTo(x+70,(y+y2)/2+6).lineTo(x+41+w,(y+y2)/2+66).close(),P(("#E8414F","#FFFFFF","#4D7BFF")[i%3]))
    def table(s,c,t,v=None,hide=(),ghosts=True,tags=True,lift={},tint=None,over=None,under=None,only=None,codes=None):
        """cloth, plate and all cookies that are still there. lift: code -> height; tint: code -> (color, strength); under/over: drawn on the plate before/after the cookies (in map units)"""
        v=v or s.cam(t); M=homog(v); v[3]>1 and s.night(c,t); c.save(); c.concat(M); cloth(c); plate(c); c.restore(); tl=math.sin(v[3]*DEG); c.save(); c.concat(M)
        for q in s.order:
            if ghosts and (gone(q,t) or t>=DEP.get(q,(1e9,))[0]) and q not in hide: c.drawPath(pa(q),P("#E3DBC9",.75)); c.drawPath(pa(q),P("#CDBFA6",1,1.3)); s.scraps(c,q)
        under and under(c); c.restore()
        for q in s.order:
            if q in hide or t>=DEP.get(q,(1e9,))[0] or (only is not None and q not in only): continue
            s.cookie(c,q,v,lift.get(q,0.),tint.get(q) if tint else None,tl)
        c.save(); c.concat(M); over and over(c); tags and s.tags(c,t,hide); c.restore()
    def scraps(s,c,q):
        rg=np.random.default_rng(sum(map(ord,q))); d,x,y=G17[q]["pole"]
        for i in range(3 if d>12 else 1): w,r=rg.uniform(0,6.28),d*rg.uniform(.1,.9); crumb(c,x+r*math.cos(w),y+r*math.sin(w),rg.uniform(1.,2.2),("#C98E4C",K4[G17[q]["col"]],"#DDA25C")[i%3],rg.uniform(0,180))
    def cookie(s,c,q,v,h=0.,tint=None,tl=0.,k=1.,dx=0.,dy=0.,rot=0.,a=1.,big=False):
        """one cookie in its place; h: how high it floats (map units)"""
        x0,y0,x1,y1=PL[q]["box"]; im=ck(q,big); r=skia.Rect.MakeLTRB(x0,y0,x1,y1); X,Y=ctr(q); c.save(); c.concat(homog(v)); pr=skia.Paint(AntiAlias=True,ColorFilter=skia.ColorFilters.Blend(C4("#1A0E22"),skia.BlendMode.kSrcIn),Alphaf=.30*a); hh=h+1.6
        c.save(); c.translate(X+dx+hh*.45,Y+dy+hh*.75); c.rotate(rot); c.scale(k,k); c.translate(-X,-Y)
        if h>3: pr.setMaskFilter(blur(1.)); pr.setImageFilter(skia.ImageFilters.Blur(min(6,h*.16),min(6,h*.16)))
        c.drawImageRect(im,r,SP,pr); c.restore(); c.restore(); n=int(2+3*tl) if tl>.15 else 0; w=list(v)
        for i in range(n,-1,-1):
            z=(h+(n-i)*1.15/max(1,n)*2.)*tl if tl>.15 else h*.0; w[5]=v[5]-z*v[2]; c.save(); c.concat(homog(tuple(w))); c.translate(X+dx,Y+dy-(h*.5 if tl<=.15 else 0)); c.rotate(rot); c.scale(k*(1+.0016*h),k*(1+.0016*h)); c.translate(-X,-Y); p=skia.Paint(AntiAlias=True,Alphaf=a)
            if i: p.setColorFilter(skia.ColorFilters.Blend(C4("#8E5426"),skia.BlendMode.kSrcIn))
            elif tint: p.setColorFilter(skia.ColorFilters.Blend(C4(tint[0],tint[1]),skia.BlendMode.kSrcATop))
            c.drawImageRect(im,r,SP,p); c.restore()
    def tags(s,c,t,hide=()):
        """the letters of the smallest states stand beside them"""
        for q,(x,y) in TAGS.items():
            if t>=DEP.get(q,(1e9,))[0] or q in hide: continue
            a,b=pole(q) if q!="HI" else (300,566); col=mixk(K4[G17[q]["col"]],"#1A1030",.25); c.drawLine(a,b,x,y-(0 if q in("VT","NH","HI") else 1),P("#7A6A58",.9,1.3)); w=tw(q,17,900)+10; rr(c,x-w/2,y-11,w,22,8,col,1); text(c,q,x,y+6.2,17,"#FFFFFF",1,900)
    # --- eating ---------------------------------------------------------------------------------------------------------------
    def mouth(s,t): x,y,R=s.bobat(t); return x,y+.30*R
    def gulp(s,t):
        g=0.
        for c,(a,d) in DEP.items():
            if a<=t<a+d+.10:
                if c in BITES: n=BITES[c]; u=(t-a)/d*n; g=max(g,1.1*(math.sin(min(1.,(u%1)*1.25)*PI)**.6 if u<n else 0.))
                else: g=max(g,1.1*ease((t-a)/(.45*d))*(1-ease((t-a-d)/.10)))
        return g
    def chew(s,t):
        L=[t-a for a in ARR.values() if 0<=t-a<.55]; return .34*abs(math.sin(min(L)*17))*(1-min(L)/.55) if L else 0.
    def bites(s,t):
        """all moments at which the teeth close: (second, state, part of it that is gone)"""
        if "bt" not in s.lay: s.lay["bt"]=sorted((a+d*(i+.80)/BITES[c],c,(i+1)/BITES[c]) if c in BITES else (a+d,c,1.) for c,(a,d) in DEP.items() for i in range(BITES.get(c,1)))
        return s.lay["bt"]
    def flying(s,c,t,v=None):
        """cookies on their way into Bob's mouth, and the crumbs"""
        v=v or s.cam(t); mx,my=s.mouth(t); R=s.bobat(t)[2]
        for q in s.order:
            if q not in DEP or q in BITES: continue
            a,d=DEP[q]
            if not a<=t<a+d: continue
            s.fly(c,q,(t-a)/d,see(v,*ctr(q)),(mx,my),R)
        for a,q,p in s.bites(t):
            u=t-a
            if 0<=u<.75: s.crumbs(c,q,u,mx,my,R,18 if q not in BITES else 30)
    def fly(s,c,q,u,p0,p1,R,big=False,k1=.16):
        x0,y0,z=p0; x1,y1=p1; w,h=dim(q); k=z; e=u**1.7; hx,hy=(x0+x1)/2,min(y0,y1)-60-.12*abs(x1-x0); X=(1-e)**2*x0+2*(1-e)*e*hx+e*e*x1; Y=(1-e)**2*y0+2*(1-e)*e*hy+e*e*y1; end=min(1.,1.25*R/(max(w,h)*z)); g=(1+.35*math.sin(min(1.,u*2.2)*PI/2)*(1-e))*(1+(end-1)*ease(min(1.,u*1.15)))*(1 if u<.86 else 1-(u-.86)/.14*(1-k1)); vx,vy=x1-hx,y1-hy; w_=math.atan2(vy,vx); st_=max(0.,u-.55)*1.3; rot=(hash(q)%2*2-1)*0+(1 if ord(q[0])%2 else -1)*130*e
        s.sprite(c,q,X,Y,k*g,rot,w_,st_,big)
    def sprite(s,c,q,X,Y,k,rot=0.,dirn=0.,stretch=0.,big=False,a=1.,clip=None):
        """a cookie freely on the screen: middle X,Y; k points per map unit"""
        if k<=.001 or a<=0: return
        x0,y0,x1,y1=PL[q]["box"]; cx,cy=ctr(q); im=ck(q,big); r=skia.Rect.MakeLTRB(x0-cx,y0-cy,x1-cx,y1-cy); c.save(); c.translate(X,Y)
        if stretch>0: c.rotate(math.degrees(dirn)); c.scale(1+stretch,1/(1+.6*stretch)); c.rotate(-math.degrees(dirn))
        c.rotate(rot); c.scale(k,k); clip and c.clipPath(clip,skia.ClipOp.kDifference,True); c.save(); c.translate(3.5/k*1.2,6/k*1.2); c.drawImageRect(im,r,SP,skia.Paint(AntiAlias=True,ColorFilter=skia.ColorFilters.Blend(C4("#0A0618"),skia.BlendMode.kSrcIn),Alphaf=.35*a)); c.restore(); c.drawImageRect(im,r,SP,skia.Paint(AntiAlias=True,Alphaf=a)); c.restore()
    def bite(s,q,p,side=1):
        """what is missing after the share p (0…1) has been bitten off, coming from the right (side 1): a path in the cookie's own units"""
        w,h=dim(q); x=w/2-p*w; r=max(h,w)*.62; n=11; z=skia.Path(); cx=x+r
        for i in range(n*6+1): th=PI/2+PI*i/(n*6); q_=r*(1-.055*abs(math.sin(i*PI/6))); X,Y=cx+q_*math.cos(th),q_*math.sin(th); (z.lineTo if i else z.moveTo)(side*X,Y)
        z.lineTo(side*(w*3),-r).lineTo(side*(w*3),r).close(); return z
    def crumbs(s,c,q,u,x,y,R,n=18):
        rg=np.random.default_rng(sum(map(ord,q))*7); al=max(0.,1-(u/.75)**2)
        for i in range(n): w,sp,r=rg.uniform(-2.9,.3),rg.uniform(2.,7.)*R,rg.uniform(.045,.115)*R; X=x+sp*math.cos(w)*u; Y=y+sp*math.sin(w)*u*.8+1500*u*u*.55; c.save(); c.translate(X,Y); c.rotate(u*rg.uniform(-900,900)); c.drawRoundRect(skia.Rect.MakeXYWH(-r,-.7*r,2*r,1.4*r),.4*r,.4*r,P((K4[G17[q]["col"]],"#DDA25C","#B9763A","#FFFDF6")[i%4],al)); c.restore()
    # --- people and words -----------------------------------------------------------------------------------------------------
    def bobx(s,c,t,**k):
        x,y,R=s.bobat(t); b=lips(t,"B"); g=s.gulp(t); kw=dict(look=(-.8,-.4) if x>1200 else (0,-.45),say=max(b,s.chew(t)),gulp=g if b<.05 else 0.,brow=.5 if g>.1 else .25,lid=.10); kw.update(k); bob(c,x,y+5*math.sin(t*1.7),R,t,**kw)
    def crew(s,c,t,gk_={},mk_={},only="",h=238.,y=1062.,gx=1588.,mx=1802.,keys=(),bub=True):
        """Gut and Math at the lower right; what Gut and Bob say stands in a bubble"""
        G,M=lips(t,"G"),lips(t,"M"); gk=dict(say=G,mood=1.,look=(-.8,.4),arms=.55*(G>.25)); gk.update(gk_); only!="M" and gut(c,gx,y,h*(1+.03*(G>.05)),t,**gk); mk=dict(say=M,mood=.8,look=(-.7,.4),point=.8*(M>.2 and t%4.2<2.4)); mk.update(mk_); only!="G" and mth(c,mx,y,h*(1+.03*(M>.05)),t,**mk); q=talking(t,"G",.02,.30); bub and s.sayf(c,t,"G",1700 if q and len(dict(words.lines_())[q])>12 else gx+30,gx+8,y-h-16,34,17,keys,x0=1500,x1=1908)
    def count(s,c,t,x=1690.,y=532.,k=1.):
        """how many states are left"""
        n=LEFT17(t); L=[t-a for a in ARR.values() if 0<=t-a<.25]; e=1+.16*(1-min(L)/.25) if L else 1.; c.save(); c.translate(x,y); c.scale(k,k); rr(c,-176,-50,352,112,30,"#070D2C",.86); rr(c,-176,-50,352,112,30,"#FFFFFF",.35,2.5); text(c,"STATES",-22,-2,33,"#C9D4FF",1,900,"r"); text(c,"LEFT",-22,36,33,"#C9D4FF",1,900,"r"); c.save(); c.translate(70,8); c.scale(e,e); text(c,str(n),0,34,98,GOLD if L else "#FFFFFF",1,900); c.restore(); c.restore()
    def head(s,c,t,n,a,x=752.,y=72.,tx=None,sub=None):
        """the strip with the rule, at the top of the map"""
        k=pop(t,a,.24,.15)
        if k<=0: return
        tx=tx or RULE[n-1]; sz=fit(tx,58,900,1060); w=tw(tx,sz,900); W_=w+250; c.save(); c.translate(x,y); c.scale(k,k); rr(c,-W_/2+5,-50+8,W_,100,50,"#02040F",.45); rr(c,-W_/2,-50,W_,100,50,"#FFFFFF",1); rr(c,-W_/2+5,-45,W_-10,90,45,"#17235F",1); badge(c,n,-W_/2+62,0,55,1.,t); text(c,tx,62,sz*.36,sz,"#FFFFFF",1,900); c.restore()
    def rulecard(s,c,t,a,b,n,l1,l2,key,w1,w2,y=690.):
        """Bob calls out a new rule: number, two lines that come with his words"""
        u=min(1.,max(0.,(b-t)/.16)); big(c,f"RULE {n}",960,y-4,150,t,a+.02,b,GOLD,900,.20,out=20)
        for tx,w,Y,f in((l1,w1,y+132,104),(l2,w2,y+252,104)): tx and big(c,tx,960,Y,fit(tx,f,900,1500),t,W(key,w,-.05),b,"#FFFFFF",900,.18,out=17)
