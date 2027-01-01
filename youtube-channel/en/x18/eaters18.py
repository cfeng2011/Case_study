"""x18, the fourteen hungry things: every one is a ball with a mouth like a pair of scissors, two eyes and something on its head. Coordinates inside a ball: middle 0,0, radius 100, y down; the mouth opens to the right.
thing(c,n,x,y,R,t,m,...) draws number n (0…13); prey=function is drawn between the tongue and the jaws"""
import sys,os; H_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H_]+[H_+"/../"+q for q in("b3","sim","x07","x09","x06")]
import words
from kit import *
from fabric import mixk
def el(c,x,y,rx,ry,col,a=1.,w=0): c.drawOval(skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry),P(col,a,w))
def pol(c,pts,col,a=1.,w=0): c.drawPath(skia.Path().addPoly([skia.Point(*p) for p in pts],True),P(col,a,w))
def ln(c,x0,y0,x1,y1,col,w=3.,a=1.): c.drawLine(x0,y0,x1,y1,P(col,a,w))
def qd(c,pts,col,w=3.,a=1.): z=skia.Path().moveTo(*pts[0]); [z.quadTo(*pts[i],*pts[i+1]) for i in range(1,len(pts)-1,2)]; c.drawPath(z,P(col,a,w))
def box(c,x,y,w,h,col,a=1.,r=0.): c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r,P(col,a))
def lg(x0,y0,x1,y1,*cols): return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(x0,y0),(x1,y1)],[C4(k) for k in cols]))
def rg_(x,y,r,*cols): return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((x,y),r,[C4(k) for k in cols]))
def at(w,r=100.): return r*math.sin(w*DEG),-r*math.cos(w*DEG)                     # w = degrees from the top, clockwise
_CJ={}
def cjk(c,s_,x,y,sz,col,a=1.,w=800):
    """Chinese and Japanese characters (Poppins has none)"""
    if w not in _CJ:
        V=skia.FontArguments.VariationPosition; q=skia.FontArguments(); q.setVariationDesignPosition(V(V.Coordinates([V.Coordinate(int.from_bytes(b"wght","big"),float(w))]))); _CJ[w]=skia.Typeface.MakeFromFile(os.environ.get("SC_FONT") or "/tmp/claude-0/s/791909806012/scratchpad/fonts/sc.ttf").makeClone(q)
    f=skia.Font(_CJ[w],sz); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); X=x-f.measureText(s_)/2; c.drawString(s_,X,y,f,P(col,a,sz*.075)); c.drawString(s_,X,y,f,P(col,a))
_RD={}
def rnd(k,n,*lohi):
    """n times the same random numbers in every picture"""
    if (k,n) not in _RD: g=np.random.default_rng(k); _RD[k,n]=[tuple(float(g.uniform(a,b)) for a,b in lohi) for _ in range(n)]
    return _RD[k,n]
# --- small guests --------------------------------------------------------------------------------------------------------------
def tree(c,x,y,h,t=0.,col="#2FA04A"):
    c.save(); c.translate(x,y); c.rotate(1.5*math.sin(t*1.3+x)); box(c,-h*.06,-h*.42,h*.12,h*.46,"#7A4A26",1,h*.03)
    for X,Y,r,k in((-.20,-.55,.25,-.15),(.20,-.57,.25,-.06),(0,-.78,.28,.06),(0,-.56,.24,.12)): c.drawCircle(X*h,Y*h,r*h,P(mixk(col,"#FFFFFF" if k>0 else "#06301A",abs(k))))
    c.restore()
def plane(c,x,y,sz,rot=0.,flip=1,t=0.):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(sz*flip,sz); pol(c,[(-.10,0),(-.42,.46),(-.28,.46),(.18,0)],"#B9C6DA"); box(c,-.62,-.11,1.16,.22,"#FFFFFF",1,.11); pol(c,[(-.60,-.03),(-.80,-.36),(-.62,-.36),(-.40,-.05)],"#4D94FF"); pol(c,[(-.06,0),(-.30,-.40),(-.18,-.40),(.18,-.02)],"#DDE5F2"); [c.drawCircle(-.28+.16*i,-.03,.030,P("#4D94FF")) for i in range(5)]
    c.drawCircle(.42,-.03,.05,P("#26324E")); (t*2)%1<.25 and c.drawCircle(-.36,.47,.07,P("#FF4D5E")); c.restore()
def penguin(c,x,y,h,t=0.,ph=0.,flip=1,say=0.,a=1.):
    """feet at x,y"""
    c.save(); c.translate(x,y); c.rotate(4*math.sin(t*2.6+ph)); c.scale(h*flip,h); [el(c,sg*.12,-.02,.11,.035,"#FF9A3C") for sg in(-1,1)]; fl=.5+.5*math.sin(t*5+ph)
    for sg in(-1,1): c.save(); c.translate(sg*.24,-.60); c.rotate(-sg*(18+34*fl)); el(c,0,.19,.065,.21,"#1B2238"); c.restore()
    el(c,0,-.40,.27,.38,"#20283F"); el(c,.01,-.34,.195,.30,"#FFFFFF"); c.drawCircle(0,-.80,.20,P("#20283F")); [el(c,sg*.075,-.78,.085,.10,"#FFFFFF") for sg in(-1,1)]; [c.drawCircle(sg*.07,-.79,.032,P("#10131F")) for sg in(-1,1)]
    pol(c,[(-.06,-.73),(.06,-.73),(0,-.64-.05*say)],"#FFB03A"); c.restore()
def bear(c,x,y,h,t=0.,hat=True):
    """a polar bear that sits, paws at x,y"""
    c.save(); c.translate(x,y); c.scale(h,h); b=.01*math.sin(t*2); W1="#FFFFFF"; W2="#DCE8F5"; el(c,0,-.28,.36,.30,W2); el(c,0,-.30,.33,.29,W1); [el(c,sg*.24,-.04,.13,.075,W2) for sg in(-1,1)]; [el(c,sg*.19,-.33+b,.085,.16,W2) for sg in(-1,1)]
    [c.drawCircle(sg*.17,-.86+b,.075,P(W2)) for sg in(-1,1)]; el(c,0,-.70+b,.245,.215,W1); el(c,0,-.62+b,.115,.085,W2); el(c,0,-.66+b,.045,.032,"#1A2238"); [c.drawCircle(sg*.095,-.745+b,.027,P("#1A2238")) for sg in(-1,1)]; c.drawArc(skia.Rect.MakeLTRB(-.05,-.64+b,.05,-.575+b),10,160,False,P("#1A2238",1,.014))
    if hat: el(c,0,-.875+b,.31,.045,"#8A6234"); pol(c,[(-.17,-.88+b),(-.11,-1.07+b),(0,-1.02+b),(.11,-1.07+b),(.17,-.88+b)],"#A87B45"); box(c,-.17,-.925+b,.34,.045,"#4E3620")
    c.restore()
def parrot(c,x,y,h,t=0.,say=0.):
    """a red macaw, feet at x,y"""
    c.save(); c.translate(x,y); c.rotate(3*math.sin(t*2)); c.scale(h,h); pol(c,[(-.10,-.20),(-.34,.34),(-.16,.30),(.02,-.10)],"#2E6BE6"); pol(c,[(-.06,-.18),(-.20,.36),(-.06,.28),(.06,-.10)],"#E8323C"); el(c,0,-.34,.20,.30,"#E8323C"); el(c,-.10,-.32,.13,.24,"#FFC83D"); el(c,-.14,-.25,.11,.20,"#2E6BE6"); c.drawCircle(.05,-.70,.185,P("#F04450")); el(c,.12,-.69,.10,.095,"#FFFFFF"); c.drawCircle(.12,-.715,.035,P("#141826")); o=.10*say
    c.drawPath(skia.Path().moveTo(.19,-.80-o*.3).quadTo(.40,-.78-o,.34,-.56-o*.4).quadTo(.27,-.66,.18,-.66).close(),P("#F4E7CF")); c.drawPath(skia.Path().moveTo(.17,-.64+o*.3).quadTo(.27,-.62+o,.25,-.54+o).quadTo(.18,-.53+o,.14,-.58).close(),P("#2A2A33")); [ln(c,sg*.06,-.06,sg*.06,.0,"#55504A",.03) for sg in(-1,1)]; c.restore()
def camel(c,x,y,h,t=0.):
    c.save(); c.translate(x,y); c.scale(h,h); K="#C98F4E"; D_="#A87238"; [box(c,X-.035,-.42,.07,.42,D_ if i%2 else K,1,.03) for i,X in enumerate((-.34,-.24,.16,.26))]; el(c,-.04,-.55,.40,.17,K); el(c,-.18,-.72,.13,.15,K); el(c,.12,-.72,.13,.15,K); c.drawPath(skia.Path().moveTo(.28,-.56).quadTo(.50,-.50,.48,-.86),P(K,1,.13)); el(c,.57,-.89+.01*math.sin(t*3),.14,.075,K); c.drawCircle(.52,-.915,.022,P("#1B1410")); ln(c,.60,-.855,.68,-.865,"#6B4420",.015); ln(c,.47,-.95,.45,-1.01,K,.035); c.restore()
def cow18(c,x,y,h,t=0.,flip=1):
    c.save(); c.translate(x,y); c.scale(h*flip,h); [box(c,X-.045,-.30,.09,.30,"#F3EEE6",1,.03) for X in(-.36,-.20,.16,.30)]; c.drawRoundRect(skia.Rect.MakeXYWH(-.50,-.74,.94,.50),.20,.20,P("#FFFFFF")); el(c,-.20,-.58,.15,.11,"#2B2226"); el(c,.16,-.44,.13,.09,"#2B2226"); c.save(); c.translate(.52,-.74); c.rotate(4*math.sin(t*3+x)); [qd(c,[(sg*.10,-.14),(sg*.17,-.30),(sg*.10,-.30)],"#E8D9B8",.045) for sg in(-1,1)]; box(c,-.15,-.18,.30,.38,"#FFFFFF",1,.13); box(c,-.14,.05,.28,.17,"#FFB3BE",1,.08); [c.drawCircle(sg*.07,-.05,.035,P("#15101A")) for sg in(-1,1)]; c.restore(); c.restore()
def cowboyhat(c,x,y,w,rot=-8.,col="#9A5F2C"):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(w,w); c.drawPath(skia.Path().moveTo(-.62,-.10).quadTo(-.36,.16,0,.12).quadTo(.36,.16,.62,-.10).quadTo(.34,.02,0,.0).quadTo(-.34,.02,-.62,-.10).close(),P(mixk(col,"#000000",.25))); c.drawPath(skia.Path().moveTo(-.31,.07).quadTo(-.33,-.36,-.17,-.40).quadTo(-.08,-.41,0,-.33).quadTo(.08,-.41,.17,-.40).quadTo(.33,-.36,.31,.07).quadTo(0,.14,-.31,.07).close(),lg(-.3,-.4,.3,.1,mixk(col,"#FFFFFF",.25),col)); c.drawPath(skia.Path().moveTo(-.315,.0).quadTo(0,.09,.315,.0),P("#3E2412",1,.075)); c.drawPath(skia.Path().moveTo(-.60,-.11).quadTo(-.34,.10,0,.065).quadTo(.34,.10,.60,-.11),P(mixk(col,"#FFFFFF",.30),1,.025)); c.restore()
# --- skins (drawn inside the circle) and what stands behind the head or in front of it -----------------------------------------------
def skin(c,n,t):
    full=skia.Rect.MakeLTRB(-104,-104,104,104)
    if n==0:       # Central Park
        c.drawRect(full,lg(-60,-90,50,100,"#8BE06A","#3FAE4C","#237A3A")); [el(c,x,y,rx,ry,"#A5EE7E",.35) for x,y,rx,ry in((-40,-30,34,18),(30,40,40,20),(-20,70,30,14))]; qd(c,[(-110,10),(-50,-10),(-30,40),(-10,90),(70,70),(110,86)],"#E9D9AE",7); qd(c,[(-60,-90),(-70,-20),(-30,40)],"#E9D9AE",6); el(c,-58,40,26,15,"#F2E7C4"); el(c,-58,40,23,12.5,"#4FB4F0"); el(c,-63,36,9,3,"#FFFFFF",.6)
        for x,y,r in rnd(11,34,(-98,98),(-96,98),(5,9)): math.hypot(x+58,y-40)>32 and (c.drawCircle(x+1.5,y+2.5,r,P("#14592B",.6)),c.drawCircle(x,y,r,P("#2C9446")),c.drawCircle(x-r*.3,y-r*.3,r*.45,P("#6CCB5E",.8)))
    elif n==1:     # the theme park
        c.drawRect(full,lg(0,-100,0,100,"#FF8BD0","#C061F2","#6B3FD6"))
        for i in range(12): pol(c,[(0,-112),at(-90+15*i,260),at(-90+15*i+7.5,260)] if False else [(0,-110),(-150+27*i,110),(-136+27*i,110)],"#FFFFFF",.16)
        for i in range(15): w=i*24; x,y=at(w,86); c.drawCircle(x,y,4.6,P("#FFF3B0" if (i+int(t*4))%3 else "#FFC83D")); c.drawCircle(x,y,9,P("#FFF3B0",.25 if (i+int(t*4))%3 else .5))
        [star_(c,x,y,r,"#FFE27A",.9) for x,y,r in((-60,-20,9),(-34,58,7),(-70,40,6),(20,76,8),(62,58,6))]
    elif n==2:     # the seagrass
        c.drawRect(full,lg(0,-100,0,100,"#58E0B0","#18A58A","#0B5F6B"))
        for x,h,w_,ph in rnd(23,34,(-96,96),(40,110),(4,8),(0,6.3)): b=8*math.sin(t*1.5+ph); qd(c,[(x,104),(x+b*.3,104-h*.5),(x+b,104-h)],"#8CF0B0" if w_>6 else "#0E7E66",w_,.55)
    elif n==3:     # the airport
        c.drawRect(full,lg(-60,-90,60,100,"#9CC58A","#6FA472","#3E7356"))
        for w,y in((-16,40),(-16,-28)):
            c.save(); c.rotate(w); box(c,-130,y-11,260,22,"#3A4256"); box(c,-130,y-12.5,260,2,"#FFFFFF",.9); box(c,-130,y+10.5,260,2,"#FFFFFF",.9); [box(c,-120+22*i,y-1.4,12,2.8,"#FFFFFF") for i in range(12)]; [box(c,-84,y-8+4*i,13,2.2,"#FFFFFF") for i in range(5)]; c.restore()
        c.save(); c.rotate(74); box(c,-120,20,240,9,"#59627A"); ln(c,-120,24.5,120,24.5,"#FFD23D",1.3); c.restore(); box(c,-66,62,50,20,"#8B95AB",1,4); [plane(c,-56+17*i,71,9,-90) for i in range(3)]
        for i in range(9): x,y=-86+22*i,8+(-86+22*i)*-.287; c.drawCircle(x,y,2.4,P("#FFD23D" if (i-int(t*9))%9<3 else "#7B5D10"))
    elif n==4:     # the ranch
        c.drawRect(full,lg(-40,-90,40,100,"#F1C77A","#D69A4C","#9C5D28")); [qd(c,[(-110,y),(0,y-16),(110,y)],"#B8792F",3,.5) for y in range(-70,120,17)]
        for x,y,r in rnd(41,16,(-90,90),(-50,90),(3,7)): [ln(c,x,y,x+d,y-r*1.6,"#6F8F3A",1.8) for d in(-3,0,3)]
        [ln(c,-112,y,112,y+6,"#FFFFFF",4.5) for y in(58,70)]; [ln(c,x,48,x,82,"#FFFFFF",5.5) for x in range(-96,110,24)]
    elif n==5:     # the iceberg
        c.drawRect(full,lg(-50,-100,50,100,"#F4FCFF","#A9DDF6","#4A9BD4")); 
        for pts,col,a in(([(-100,-20),(-40,-50),(-10,20),(-60,60)],"#FFFFFF",.55),([(-10,20),(40,-10),(60,60),(0,90)],"#CFF0FF",.6),([(-60,60),(-10,20),(0,90),(-40,104)],"#7CC3EA",.5),([(40,-10),(110,-30),(104,50),(60,60)],"#8FD0F2",.55),([(-40,-50),(20,-80),(40,-10),(-10,20)],"#DDF6FF",.5)): pol(c,pts,col,a)
        qd(c,[(-86,6),(-60,20),(-52,46),(-44,60),(-30,70)],"#3D86BE",2.2,.7); qd(c,[(16,46),(28,60),(24,84)],"#3D86BE",2,.6); c.drawPath(skia.Path().moveTo(-110,-60).quadTo(-88,-30,-70,-58).quadTo(-56,-34,-38,-62).quadTo(-20,-44,-4,-72).quadTo(30,-52,52,-70).quadTo(80,-56,110,-70).lineTo(110,-120).lineTo(-110,-120).close(),P("#FFFFFF"))
    elif n==6:     # the city
        c.drawRect(full,lg(0,-100,0,100,"#4A3C9E","#2A2568","#151338"))
        for i,(h,k) in enumerate(rnd(61,11,(60,170),(0,1))):
            x=-104+19*i; box(c,x,104-h,17.5,h,"#1D2152" if i%2 else "#262A66")
            for j in range(int(h/11)):
                for q in range(2): z=(i*7+j*5+q*3)%8; z<5 and box(c,x+3+7*q,104-h+6+11*j,4.6,5.5,("#FFE08A","#FFC04D","#8BE4FF","#FF9AD2","#FFE08A")[z],.95 if (int(t*1.3)+i+j)%9 else .2)
        box(c,-110,44,220,5,"#9AA4C8"); [box(c,x,49,4,60,"#7C86AE") for x in range(-90,110,45)]; x=(t*46)%330-190
        for i in range(3): box(c,x+36*i,28,34,16,"#F4F7FF",1,5); box(c,x+36*i+4,32,26,5.5,"#4FB4F0"); box(c,x+36*i,39,34,2.5,"#FF4D5E")
    elif n==7:     # Texas
        box(c,-104,-104,66,208,"#1F3F8F"); box(c,-38,-104,150,104,"#FFFFFF"); box(c,-38,0,150,104,"#D2303F"); star_(c,-70,4,23,"#FFFFFF")
    elif n==8:     # the national park
        c.drawRect(full,lg(0,-100,0,100,"#8FD8FF","#CBEFFF","#FFFFFF"))
        for pts,col in(([(-110,60),(-62,-34),(-20,60)],"#5E7FA8"),([(-50,70),(12,-62),(74,70)],"#46668F"),([(30,70),(78,-26),(120,70)],"#5E7FA8")): pol(c,pts,col); (x0,y0),(x1,y1),(x2,y2)=pts; k=.38; pol(c,[(x1,y1),(x1+(x0-x1)*k,y1+(y0-y1)*k),(x1+(x0-x1)*k*.45,y1+(y0-y1)*k*.85),(x1,y1+(y2-y1)*k*1.15),(x1+(x2-x1)*k*.45,y1+(y2-y1)*k*.8),(x1+(x2-x1)*k,y1+(y2-y1)*k)],"#FFFFFF")
        c.drawPath(skia.Path().moveTo(-110,50).quadTo(-50,36,0,54).quadTo(50,70,110,50).lineTo(110,110).lineTo(-110,110).close(),P("#FFFFFF")); c.drawPath(skia.Path().moveTo(-110,74).quadTo(-40,62,10,80).quadTo(60,92,110,76).lineTo(110,110).lineTo(-110,110).close(),P("#DCEBFA")); [c.drawCircle(x,(y+t*14*v)%210-105,1.9,P("#FFFFFF",.9)) for x,y,v in rnd(83,26,(-98,98),(0,210),(.6,1.5))]
    elif n==9:     # Greenland: its flag
        box(c,-104,-104,208,104,"#FFFFFF"); box(c,-104,0,208,104,"#D3203B"); c.drawArc(skia.Rect.MakeLTRB(-88,-58,28,58),180,180,True,P("#D3203B")); c.drawArc(skia.Rect.MakeLTRB(-88,-58,28,58),0,180,True,P("#FFFFFF"))
    elif n==10:    # the Amazon
        c.drawRect(full,lg(-30,-100,30,100,"#3FBF5B","#157A3C","#0A4A2C"))
        for x,y,r,k in rnd(103,70,(-100,100),(-92,104),(11,21),(0,1)): col=mixk("#1F9E4A","#7EE06A",k); c.drawCircle(x+1.5,y+3.5,r,P("#073A22",.45)); c.drawCircle(x,y,r,P(mixk(col,"#05341F",.25))); c.drawCircle(x-r*.15,y-r*.2,r*.74,P(col,.9))
        for i,(x,y) in enumerate(rnd(107,9,(-90,90),(-40,92))): [c.drawCircle(x+4.6*math.cos(q*1.2566),y+4.6*math.sin(q*1.2566),3.3,P(("#FF5A8A","#FFC83D","#FF8A3C")[i%3])) for q in range(5)]; c.drawCircle(x,y,2.4,P("#FFF6C0"))
        qd(c,[(-110,26),(-50,6),(-20,44),(10,84),(40,104)],"#4FC3F7",8,.9); qd(c,[(-110,24),(-50,4),(-20,42),(10,82),(40,102)],"#B9ECFF",2,.8)
    elif n==11:    # the Sahara
        c.drawRect(full,lg(0,-100,0,100,"#FFE08A","#F7B84B","#D98324"))
        for y,am,ph,col in((-34,14,.4,"#F2B04A"),(-4,16,2.1,"#E69C37"),(28,15,3.9,"#F0AC46"),(60,13,5.2,"#D98A2B")):
            z=skia.Path().moveTo(-110,120); [z.lineTo(x,y+am*math.sin(x*.035+ph)+5*math.sin(x*.08+ph*2)) for x in range(-110,114,6)]; z.lineTo(110,120); z.close(); c.drawPath(z,P(col)); z2=skia.Path(); [(z2.lineTo if x>-110 else z2.moveTo)(x,y+am*math.sin(x*.035+ph)+5*math.sin(x*.08+ph*2)) for x in range(-110,114,6)]; c.drawPath(z2,P("#FFE9AE",.75,2.4))
        for x,y,l in rnd(113,14,(-90,70),(-20,90),(10,26)): qd(c,[(x,y),(x+l*.5,y-3),(x+l,y)],"#B96E1E",1.6,.45)
    elif n==12:    # Antarctica
        c.drawRect(full,lg(-40,-100,40,100,"#FFFFFF","#DDF1FF","#8CC7F0")); [pol(c,p,k,a) for p,k,a in(([(-104,10),(-50,-16),(-20,34),(-70,70)],"#FFFFFF",.9),([(-20,34),(40,12),(66,70),(6,100)],"#C4E6FB",.8),([(40,12),(110,-6),(104,60),(66,70)],"#FFFFFF",.8),([(-70,70),(-20,34),(6,100),(-40,110)],"#A7D6F5",.7))]
        qd(c,[(-94,-20),(-66,0),(-50,-16),(-34,-28),(-10,-24)],"#5FA9DC",2.2,.6); qd(c,[(-20,34),(-10,56),(6,60),(18,74),(6,100)],"#5FA9DC",2.2,.6)
    elif n==13:    # Pluto
        c.drawRect(full,lg(-60,-90,50,100,"#F6E3C4","#D8B58C","#9A6E4C")); c.drawPath(skia.Path().moveTo(-110,20).quadTo(-70,4,-40,24).quadTo(-26,40,-40,58).quadTo(-70,80,-110,74).close(),P("#7A4E36",.9)); el(c,-20,-66,40,15,"#FFEFD6",.6); [(el(c,x,y,r,r*.8,"#A97E5A",.55),el(c,x+r*.2,y+r*.2,r*.7,r*.55,"#E9CFA8",.6)) for x,y,r in((-66,-26,9),(-30,-14,6),(76,-62,7),(-10,80,8),(-58,82,6),(-84,-4,5))]
        heart_(c,24,52,37,"#FFF8EA")
def star_(c,x,y,r,col,a=1.,rot=0.,inner=.40):
    z=skia.Path()
    for i in range(10): w=rot+i*PI/5-PI/2; q=r*(1 if i%2==0 else inner); (z.lineTo if i else z.moveTo)(x+q*math.cos(w),y+q*math.sin(w))
    z.close(); c.drawPath(z,P(col,a))
def heart_(c,x,y,r,col,a=1.): c.drawPath(skia.Path().moveTo(x,y+r*.85).cubicTo(x-r*1.5,y-r*.2,x-r*.75,y-r*1.15,x,y-r*.35).cubicTo(x+r*.75,y-r*1.15,x+r*1.5,y-r*.2,x,y+r*.85).close(),P(col,a))
def behind(c,n,t,say=0.):
    """what grows on the back of the head"""
    if n==0: [tree(c,*at(w,96),h,t) for w,h in((-58,50),(-36,64),(-12,56),(14,46))]; x,y=at(-74,98); ln(c,x,y,x,y-50,"#39415C",3.5); c.drawCircle(x,y-54,6,P("#FFF1B8")); c.drawCircle(x,y-54,13,P("#FFF1B8",.3))
    elif n==1:
        for w,h,bw,col in((-44,60,17,"#FFE3F4"),(-30,82,20,"#FFFFFF"),(-14,104,24,"#FFE3F4"),(4,78,20,"#FFFFFF"),(18,56,16,"#FFE3F4")):
            x,y=at(w,92); box(c,x-bw/2,y-h,bw,h+14,col); [box(c,x-bw/2+k*bw/3,y-h-5,bw/3-1.5,6,col) for k in range(3)]; pol(c,[(x-bw*.62,y-h-4),(x+bw*.62,y-h-4),(x,y-h-4-bw*1.6)],"#3D7BFF"); f=3*math.sin(t*6+x); tp=y-h-4-bw*1.6; ln(c,x,tp,x,tp-11,"#FFFFFF",1.6); pol(c,[(x,tp-11),(x+12,tp-8+f*.5),(x,tp-4)],"#FFC83D"); box(c,x-3,y-h+14,6,11,"#7A3FD0",1,3)
        q=skia.Path().moveTo(-128,40).cubicTo(-150,-60,-120,-120,-92,-96).cubicTo(-70,-74,-112,-54,-114,-84).cubicTo(-116,-134,-60,-132,-40,-100); c.drawPath(q,P("#FFC83D",1,6)); c.drawPath(q,P("#E8414F",1,2.2))
    elif n==2:
        for i,(w,h,ph,bw) in enumerate(rnd(29,40,(-86,62),(46,104),(0,6.3),(5,10))): x,y=at(w,92); b=16*math.sin(t*1.6+ph+x*.02); dx,dy=x*.35,-h; qd(c,[(x,y+8),(x+dx*.3-b*.4,y+dy*.55),(x+dx+b,y+dy)],("#1FAE7C","#4BD69A","#0F8468","#7CEBB0")[i%4],bw)
    elif n==3:
        x,y=at(-34,92); pol(c,[(x-9,y+10),(x+9,y+10),(x+7,y-56),(x-7,y-56)],"#E7ECF6"); pol(c,[(x-19,y-76),(x+19,y-76),(x+13,y-54),(x-13,y-54)],"#4FB4F0"); [ln(c,x+d,y-75,x+d*.7,y-55,"#DFF3FF",1.6) for d in(-9,0,9)]; box(c,x-21,y-82,42,7,"#FFFFFF",1,2); ln(c,x,y-82,x,y-100,"#9AA4BC",2.4); (t*1.6)%1<.4 and (c.drawCircle(x,y-101,4,P("#FF4D5E")),c.drawCircle(x,y-101,9,P("#FF4D5E",.35))); X,Y=at(-64,97); ln(c,X,Y+6,X,Y-26,"#C9D2E4",4); c.save(); c.translate(X,Y-30); c.scale(math.cos(t*3.),1); c.drawArc(skia.Rect.MakeLTRB(-17,-13,17,13),100,160,False,P("#FFFFFF",1,5)); c.restore(); X,Y=at(8,94); box(c,X-32,Y-20,64,26,"#DDE5F2",1,5); [box(c,X-26+13*i,Y-14,9,8,"#4FB4F0",1,2) for i in range(4)]
    elif n==4: cow18(c,*at(-62,96),44,t,-1); cow18(c,*at(52,97),38,t+2)
    elif n==5:
        pol(c,[(-76,-60),(-60,-112),(-44,-96),(-26,-140),(-6,-104),(12,-118),(34,-90)],"#E8F8FF"); pol(c,[(-60,-112),(-44,-96),(-52,-60),(-70,-66)],"#B7E2F8"); pol(c,[(-26,-140),(-6,-104),(-16,-80),(-34,-90)],"#B7E2F8"); penguin(c,46,-88,50,t,0.)
    elif n==6:
        for i,(w,h,bw) in enumerate(((-66,54,18),(-52,84,20),(-38,66,16),(-25,112,20),(-10,92,18),(4,126,22),(20,82,18),(34,60,16))):
            x,y=at(w,90); col=("#3A3F8F","#2B2F74","#4B51A8")[i%3]; box(c,x-bw/2,y-h,bw,h+16,col); i in(3,5) and (ln(c,x,y-h,x,y-h-18,"#C9D2FF",2),(t*1.3+i*.3)%1<.5 and c.drawCircle(x,y-h-18,3.2,P("#FF4D5E")))
            for j in range(int(h/10)): [((i*5+j*3+q)%7<5) and box(c,x-bw/2+3+q*(bw-7)/2,y-h+5+10*j,(bw-7)/2-1.6,5,("#FFE08A","#8BE4FF","#FFC04D","#FF9AD2","#FFE08A")[(i+j+q)%5],.95) for q in range(2)]
        [ln(c,-104,y,-84,y+5,"#9AA4C8",4) for y in(-92,-46)]; box(c,-143,-106,40,80,"#FFE08A",1,8); box(c,-140,-103,34,74,"#E8202F",1,6); [cjk(c,q,-123,y,30,"#FFF1B8",1.) for q,y in(("重",-74),("庆",-40))]
    elif n==8: bear(c,-34,-90,86,t); pol(c,[(28,-94),(36,-140),(44,-92)],"#2F7D5B"); pol(c,[(44,-88),(54,-126),(63,-82)],"#3A9A70")
    elif n==9:
        for w,col,s_ in((-60,"#F2C230",1.),(-36,"#3D7BD9",1.1),(38,"#3FAE6A",.9)): c.save(); c.translate(*at(w,94)); c.rotate(w*.55); c.scale(s_,s_); box(c,-15,-26,30,30,col); pol(c,[(-20,-24),(0,-44),(20,-24)],"#3A2F3A"); pol(c,[(-20,-24),(0,-44),(20,-24),(14,-25),(0,-37),(-14,-25)],"#FFFFFF"); box(c,-5,-16,10,10,"#FFF6CC"); c.restore()
    elif n==10:
        for w,l in((-70,64),(-50,78),(-28,70),(30,58),(46,66)): x,y=at(w,90); c.save(); c.translate(x,y); c.rotate(w*.8+4*math.sin(t*1.2+w)); c.drawPath(skia.Path().moveTo(0,8).quadTo(-l*.28,-l*.5,0,-l).quadTo(l*.28,-l*.5,0,8).close(),P("#2FB257" if w%4 else "#1D8A45")); ln(c,0,6,0,-l*.9,"#9CF0A0",1.8); c.restore()
        parrot(c,2,-92,74,t,say)
    elif n==11:
        camel(c,-44,-86,74,t); x,y=at(36,94); qd(c,[(x,y+6),(x-4,y-26),(x+5,y-50)],"#8A5A2C",6); [c.drawPath(skia.Path().moveTo(x+5,y-50).quadTo(x+5+26*math.cos(a_),y-66+20*math.sin(a_),x+5+42*math.cos(a_),y-44+34*math.sin(a_)+2*math.sin(t*2+a_)),P("#2F9A4A",1,5)) for a_ in(-.2,.55,2.6,3.4,-1.2)]
    elif n==12: [penguin(c,*at(w,97+7*max(0,math.sin(t*6+ph))),h,t,ph,fl,say) for w,h,ph,fl in((-64,46,0,1),(-44,56,1.3,1),(-20,64,2.6,1),(4,54,3.9,-1),(56,42,5.2,-1))]
def front(c,n,t):
    """what it wears"""
    if n==3:
        for i,(rx,ry,v,ph) in enumerate(((150,46,.9,0),(138,60,-.75,2.4))): w=t*v+ph; X,Y=rx*math.cos(w),-16+ry*math.sin(w); math.sin(w)>-.2 and plane(c,X,Y,30,0 if v else 0,-1 if math.sin(w)*v>0 else 1,t+i)
    elif n==4: cowboyhat(c,16,-84,150,-9)
    elif n==7: cowboyhat(c,14,-82,186,-8,"#E9E2D2")
    elif n==9: c.drawPath(skia.Path().moveTo(-34,-80).quadTo(-20,-152,24,-146).quadTo(74,-138,78,-74).quadTo(24,-98,-34,-80).close(),P("#3D7BD9")); qd(c,[(-38,-76),(22,-104),(82,-70)],"#FFFFFF",15); [qd(c,[(-24,-100+i*-16),(24,-124+i*-10),(70,-96-i*15)],"#FFC83D",5) for i in range(2)]; c.drawCircle(25,-151,13,P("#FFFFFF")); [c.drawCircle(25+9*math.cos(i),-151+9*math.sin(i),5,P("#EAF2FF")) for i in range(7)]
    elif n==12:
        c.save(); c.clipPath(skia.Path().addCircle(0,0,100),skia.ClipOp.kIntersect,True); qd(c,[(-112,40),(-24,108),(84,74)],"#C92F3E",19); qd(c,[(-112,37),(-24,105),(84,71)],"#F0505C",13); [ln(c,x,y,x+5,y+13,"#FFFFFF",4) for x,y in((-78,55),(-54,68),(-26,77),(4,79),(32,76))]; c.restore(); qd(c,[(-84,54),(-106,62),(-112,86)],"#C92F3E",17); qd(c,[(-84,53),(-105,61),(-111,85)],"#F0505C",11); [ln(c,-118+6*i,90,-119+6*i,99,"#F0505C",3.4) for i in range(3)]
LOOKS=dict(enumerate([dict(),dict(),dict(lash=1),dict(),dict(brow=.5),dict(lid=.34,ice=1),dict(),dict(brow=.8),dict(),dict(),dict(),dict(shade=1),dict(),dict(big=1.35,cute=1)]))
def wedge(m,lo=1.):
    """the open mouth as a path (to be cut with the circle), and its corner"""
    u=.05+.78*m; d=.03+.46*m*lo; hx,hy=-26+10*min(1.,m),20; a=(hx+260*math.cos(u),hy-260*math.sin(u)); b=(hx+260*math.cos(d),hy+260*math.sin(d)); return skia.Path().moveTo(hx,hy).quadTo(hx+70*math.cos(u*.8),hy-70*math.sin(u*.8)*.94,*a).lineTo(*b).quadTo(hx+70*math.cos(d*.7),hy+70*math.sin(d*.7)*.9,hx,hy).close(),hx,hy,u,d
def thing(c,n,x,y,R,t,m=0.,look=(.8,0.),mood=1.,blink=None,say=0.,sx=1.,sy=1.,rot=0.,prey=None,a=1.,hats=True,fear=0.,real=False):
    """number n with its middle at x,y and radius R; m: 0 closed … 1.2 wide open; sx, sy: squeezed (the feet stay on the ground); prey(c): what is in the mouth, drawn in the same coordinates"""
    if R<2 or a<=0: return
    L=LOOKS[n]; k=R/100; c.save(); a<1 and c.saveLayerAlpha(None,int(255*a)); c.translate(x,y+R); c.scale(k*sx,k*sy); c.translate(0,-100); rot and c.rotate(rot); circ=skia.Path().addCircle(0,0,100); m=max(m,.55*say if n!=10 and n!=12 else 0.); z,hx,hy,u,d=wedge(m)
    hats and R>26 and behind(c,n,t,say)
    if m>.02:      # the throat, the tongue, the food
        c.save(); c.clipPath(circ,skia.ClipOp.kIntersect,True); c.clipPath(z,skia.ClipOp.kIntersect,True); c.drawCircle(0,0,104,rg_(hx+10,hy,150,"#2A0410","#7E1228","#B0263C")); el(c,hx+84,hy+84*math.tan(d)*.72+4,48,17+10*m,"#FF7C8E"); el(c,hx+84,hy+84*math.tan(d)*.72-3,36,6+4*m,"#FFA6B2",.8); c.restore()
    if prey: prey(c)
    c.save(); c.clipPath(circ,skia.ClipOp.kIntersect,True); m>.02 and c.clipPath(z,skia.ClipOp.kDifference,True); skin(c,n,t); c.drawCircle(0,0,101,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((-34,-46),165,[skia.ColorSetARGB(70,255,255,255),skia.ColorSetARGB(0,255,255,255),skia.ColorSetARGB(0,0,0,0),skia.ColorSetARGB(120,4,6,30)],[0.,.30,.62,1.]))); c.restore()
    if m>.02: lip=skia.Op(circ,z,skia.PathOp.kDifference_PathOp); c.drawPath(lip,P("#0B1030",.9,4.2))
    else: c.drawCircle(0,0,100,P("#0B1030",.9,4.2)); qd(c,[(hx+22,hy+6),(hx+62,hy+(26 if mood>0 else -4)),(96,hy-6)],"#0B1030",4.6)
    if m>.10:      # teeth stand on both jaws
        c.save(); c.clipPath(circ,skia.ClipOp.kIntersect,True); q=min(1.,m*1.6)
        for w,sg in((-u,1),(d,-1)):
            for i in range(5): s_=46+19*i; X,Y=hx+s_*math.cos(w),hy+s_*math.sin(w); tx_,ty_=math.cos(w),math.sin(w); nx,ny=-ty_*sg,tx_*sg; h=(21 if L.get("ice") else 15)*q; b=7.6; c.drawPath(skia.Path().moveTo(X-tx_*b,Y-ty_*b).lineTo(X+nx*h,Y+ny*h).lineTo(X+tx_*b,Y+ty_*b).close(),P("#FFFFFF" if not L.get("ice") else "#E4F7FF")); 
        c.restore()
    hats and R>26 and front(c,n,t); eb=L.get("big",1.); up=-5*min(1.,m); e1,e2=(4,-46+up),(45,-43+up)
    if L.get("cute"): e1,e2=(-2,-26+up),(50,-24+up); [el(c,X,Y,13,8,"#FF8FA3",.55) for X,Y in((-30,2+up),(78,0+up))]
    bl=blink if blink is not None else (1. if (t+n*1.3)%3.7<.11 and m<.5 else 0.); lid=L.get("lid",.0)
    if L.get("shade"): [c.drawRoundRect(skia.Rect.MakeXYWH(X-23,Y-15,46,33),12,12,lg(X,Y-15,X,Y+18,"#2B3358","#0A0E24")) for X,Y in(e1,e2)]; ln(c,e1[0]+20,e1[1]-6,e2[0]-20,e2[1]-6,"#0A0E24",6); ln(c,e1[0]-22,e1[1]-7,e1[0]-62,e1[1]-14,"#0A0E24",5); [pol(c,[(X-14,Y+8),(X-4,Y-10),(X+2,Y-10),(X-8,Y+8)],"#FFFFFF",.35) for X,Y in(e1,e2)]
    else:
        for i,(X,Y) in enumerate((e1,e2)):
            r=19*eb*(1+.18*fear); ln_=math.hypot(*look) or 1.; lx,ly=look[0]/max(1.,ln_),-look[1]/max(1.,ln_)
            if bl>.5: qd(c,[(X-r*.8,Y),(X,Y+r*.55),(X+r*.8,Y)],"#0B1030",5); continue
            c.drawCircle(X,Y,r+2.6,P("#0B1030")); c.drawCircle(X,Y,r,P("#FFFFFF")); pr=r*(.52 if not L.get("cute") else .66)*(1-.3*fear); c.drawCircle(X+lx*(r-pr)*.86,Y+ly*(r-pr)*.86,pr,P("#12162E")); c.drawCircle(X+lx*(r-pr)*.86-pr*.30,Y+ly*(r-pr)*.86-pr*.36,pr*.34,P("#FFFFFF")); L.get("cute") and c.drawCircle(X+lx*(r-pr)*.86+pr*.3,Y+ly*(r-pr)*.86+pr*.34,pr*.16,P("#FFFFFF"))
            if lid>0: c.save(); c.clipPath(skia.Path().addCircle(X,Y,r+2.6),skia.ClipOp.kIntersect,True); box(c,X-r-4,Y-r-4,2*r+8,(2*r+4)*lid,"#BFE6F8"); ln(c,X-r-4,Y-r-4+(2*r+4)*lid,X+r+4,Y-r-4+(2*r+4)*lid,"#0B1030",3); c.restore()
            if L.get("lash"): [ln(c,X+r*math.cos(w),Y-r*math.sin(w),X+(r+10)*math.cos(w),Y-(r+10)*math.sin(w),"#0B1030",3) for w in(.9,1.35,1.8,2.25)]
            b=L.get("brow",0.)+(.45 if m>.5 else 0.)-1.1*fear
            if abs(b)>.05 and not L.get("cute"): sg=1 if i==0 else -1; ln(c,X-sg*r*.95,Y-r-7-9*b*.6,X+sg*r*.95,Y-r-7+9*b,"#0B1030",6.5)
    a<1 and c.restore(); c.restore()
if __name__=="__main__":
    q=surf(1920,1300); c=q.getCanvas(); c.clear(C4("#3E6FB8")); t=float(sys.argv[1]) if len(sys.argv)>1 else 1.3
    for n in range(14): x=145+272*(n%7); y=330+640*(n//7); thing(c,n,x,y-130,92,t,0.); thing(c,n,x,y+150,92,t,1.)
    q.makeImageSnapshot().save(os.environ["WORK"]+"/x18/eaters.png",skia.kPNG); print("ok")
