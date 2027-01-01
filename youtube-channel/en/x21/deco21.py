"""x21, the small things that make every box a place of its own: a cowboy hat for Texas, snow and a snowball fight in Greenland, a robot on Mars, waves and bubbles in the oceans"""
from boxes21 import *
def mixd(a,b,u): A,B=hx(a),hx(b); return "#%02X%02X%02X"%tuple(round(x+(y-x)*u) for x,y in zip(A,B))
def rnk(j,n=4): return np.random.default_rng(4000+j).random(n)
def hat21(c,x,y,w,rot=-8.,col="#A8652F"):
    """a cowboy hat, x,y = the middle of its brim"""
    dk=mixd(col,"#000000",.30); hi=mixd(col,"#FFFFFF",.28); c.save(); c.translate(x,y); c.rotate(rot); c.scale(w,w)
    c.drawPath(skia.Path().moveTo(-.62,-.06).quadTo(-.36,.20,0,.16).quadTo(.36,.20,.62,-.06).quadTo(.34,.04,0,.02).quadTo(-.34,.04,-.62,-.06).close(),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(0,0,0,.35),MaskFilter=blur(.03)))
    c.drawPath(skia.Path().moveTo(-.62,-.10).quadTo(-.36,.16,0,.12).quadTo(.36,.16,.62,-.10).quadTo(.34,.02,0,.0).quadTo(-.34,.02,-.62,-.10).close(),P(dk)); c.drawPath(skia.Path().moveTo(-.31,.07).quadTo(-.33,-.36,-.17,-.40).quadTo(-.08,-.41,0,-.33).quadTo(.08,-.41,.17,-.40).quadTo(.33,-.36,.31,.07).quadTo(0,.14,-.31,.07).close(),lin_(-.3,-.4,.3,.1,(hi,col)))
    c.drawPath(skia.Path().moveTo(-.315,.0).quadTo(0,.09,.315,.0),P("#3E2412",1,.075)); z=skia.Path()
    for i in range(10): r=.05 if i%2==0 else .021; w_=-PI/2+PI*i/5; (z.moveTo if i==0 else z.lineTo)(r*math.cos(w_),.045+r*math.sin(w_))
    z.close(); c.drawPath(z,P("#FFD54A")); c.drawPath(skia.Path().moveTo(-.60,-.11).quadTo(-.34,.10,0,.065).quadTo(.34,.10,.60,-.11),P(hi,1,.025)); c.restore()
def snow21(c,t,x0=404.,x1=1560.,n=90,a=.9):
    """flakes that sink slowly, in front of the box"""
    for j in range(n): g=rnk(j); v=70+110*g[0]; r=1.6+4.2*g[1]**2; x=x0+(g[2]*(x1-x0)+26*math.sin(t*(.6+g[3])+7*g[0]))%(x1-x0); y=(g[3]*1080+v*t)%1120-20; c.drawCircle(x,y,r,P("#FFFFFF",a*(.45+.5*g[1])))
def snowballs(c,t,t0,B,n=16):
    """Gut and Math throw snowballs at each other and at the box"""
    for j in range(n):
        g=rnk(70+j); q=t-t0-.085*j
        if not 0<=q<.95: continue
        L=j%2; x0,y0=(130.,930.) if L else (330.,930.); x1,y1=B.at[0]+(g[0]-.5)*B.bb.width()*.8,B.at[1]+(g[1]-.6)*B.bb.height()*.8; d=.42; u=q/d
        if u<1: x=x0+(x1-x0)*u; y=y0+(y1-y0)*u-240*math.sin(PI*u); r=20+10*g[2]; c.drawCircle(x+4,y+7,r,P("#0B2A44",.35)); c.drawCircle(x,y,r,P("#FFFFFF")); c.drawCircle(x+r*.25,y+r*.25,r*.72,P("#DCEEFB")); c.drawCircle(x-r*.15,y-r*.2,r*.62,P("#FFFFFF"))
        else:
            v=(q-d)/.5; a=max(0.,1-v)
            for i in range(9): w=i*PI*2/9+g[3]*3; k=26+120*out21(v); c.drawCircle(x1+k*math.cos(w),y1+k*math.sin(w)+60*v*v,(15-8*v)*(.7+.5*rnk(i+j)[0]),P("#FFFFFF",a))
            c.drawCircle(x1,y1,30+26*v,P("#FFFFFF",.8*a))
def out21(u): return 1-(1-min(1.,max(0.,u)))**3
def robot21(c,x,y,h,t,say=0.,wave=0.,a=1.):
    """a little rover on six wheels: x,y = on the ground, h = its height"""
    c.save(); c.translate(x,y+.012*h*math.sin(t*5)); c.scale(h,h); E="#2A2F45"; W="#F2F4FA"; G="#B9C0D4"; O="#FF8A3D"
    def rb(x,y,w,h_,r,col,st=0): c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h_),r,r,P(col,1,st) if st else P(col))
    c.drawOval(skia.Rect.MakeLTRB(-.62,-.07,.62,.07),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.05,0,0,.5),MaskFilter=blur(.03)))
    c.drawLine(-.44,-.17,.44,-.17,P(E,1,.05)); c.drawLine(-.20,-.34,-.44,-.14,P(E,1,.045)); c.drawLine(.20,-.34,.44,-.14,P(E,1,.045))
    for X in(-.44,0.,.44):
        c.drawCircle(X,-.115,.125,P("#171B2C")); c.drawCircle(X,-.115,.070,P(G)); c.save(); c.translate(X,-.115); c.rotate(t*40); [c.drawLine(0,0,.068*math.cos(i*PI/3),.068*math.sin(i*PI/3),P(E,1,.018)) for i in range(6)]; c.restore()
    rb(-.37,-.50,.74,.27,.06,W); rb(-.37,-.50,.74,.27,.06,E,.022); rb(-.37,-.33,.74,.06,.02,O); rb(-.50,-.58,1.0,.075,.02,"#27408F"); [c.drawLine(-.50+.125*i,-.58,-.50+.125*i,-.505,P("#7FA4FF",1,.010)) for i in range(1,8)]; rb(-.50,-.58,1.0,.075,.02,E,.018)
    c.drawLine(.30,-.58,.37,-.80,P(E,1,.020)); c.drawCircle(.37,-.82,.032,P("#FF3B4E" if int(t*3)%2 else "#7A1020"))      # the antenna blinks
    w=.9*wave*math.sin(t*9); c.save(); c.translate(-.36,-.42); c.rotate(-38-26*w); c.drawLine(0,0,-.27,0,P(E,1,.055)); c.drawLine(0,0,-.27,0,P(G,1,.030)); [c.drawLine(-.27,0,-.36,s_*.055,P(E,1,.035)) for s_ in(-1,1)]; c.restore()
    tl=6*math.sin(t*1.7); c.save(); c.translate(0,-.57); c.rotate(tl); c.drawLine(0,0,0,-.14,P(E,1,.060)); rb(-.235,-.42,.47,.30,.085,W); rb(-.235,-.42,.47,.30,.085,E,.022); lk=.35*math.sin(t*.9)
    bl=(t+.3)%2.9<.11
    for sg in(-1,1):
        X=sg*.112; c.drawCircle(X,-.295,.092,P("#10152C")); 
        if bl: c.drawLine(X-.055,-.295,X+.055,-.295,P("#6FE3FF",1,.025))
        else: c.drawCircle(X,-.295,.068,P("#39B7F2")); c.drawCircle(X+.030*lk,-.310,.036,P("#0A1030")); c.drawCircle(X-.022,-.322,.019,P("#FFFFFF"))
    n=7
    for i in range(n): q=.012+.040*say*(.35+.65*abs(math.sin(t*23+i*1.9))); X=-.105+.21*i/(n-1); c.drawLine(X,-.168-q,X,-.168+q,P(O if say>.05 else E,1,.020))
    c.restore(); c.restore()
def wave21(c,t,t0,T=1.45,col=("#8FE9F7","#1B87B8"),hi=250.):
    """the water comes up over the whole picture in two rows of waves that run to the right, and goes down again"""
    u=(t-t0)/T
    if not 0<=u<=1: return
    lift=math.sin(PI*min(1.,u*1.05))**.75; base=1230-(1230-hi)*lift
    def crest(x,k): w=(x-760*t*(1+.25*k))/(300.-40*k)+1.7*k; f=w%(2*PI)/(2*PI); return base+70*k-(118-26*k)*math.sin(PI*f**.62)**1.7+9*math.sin(x*.03+t*8)
    for k,a,cl in((1,.42,col[1]),(0,.46,col[0])):
        z=skia.Path().moveTo(-20,1100)
        for x in range(-20,1961,12): z.lineTo(x,min(1100.,crest(x,k)))
        z.lineTo(1940,1100); z.close(); c.drawPath(z,lin_(0,base-120,0,base+760,(mixd(cl,"#FFFFFF",.35),cl),a) if "a" in lin_.__code__.co_varnames else P(cl,a)); e=skia.Path(); e.moveTo(-20,crest(-20,k)); [e.lineTo(x,crest(x,k)) for x in range(-8,1961,12)]; c.drawPath(e,P("#FFFFFF",.95 if k==0 else .5,15 if k==0 else 9))
    for j in range(90):
        g=rnk(300+j); x=(g[0]*1960+900*t*(.9+.2*g[1]))%1960-20; y=crest(x,0); c.drawCircle(x,y-58*abs(math.sin(t*6+6*g[1]))*g[2]+10,3+12*g[3]**2,P("#FFFFFF",.85))
def bubbles21(c,t,B,x,n=46,a=.55):
    """bubbles that rise in the water, only inside the box and only while it is not full"""
    c.save(); c.clipPath(B.path,skia.ClipOp.kIntersect,True)
    for j in range(n): g=rnk(150+j); r=4+15*g[1]**2; h=B.bb.height(); y=B.bb.bottom()-((g[2]*h+(46+90*g[0])*t)%h); X=B.bb.left()+g[3]*B.bb.width()+12*math.sin(t*2+9*g[0]); c.drawCircle(X,y,r,P("#DFF6FF",a*.9,2.4)); c.drawCircle(X-r*.35,y-r*.35,r*.22,P("#FFFFFF",a))
    c.restore()
