"""Tilt the board until even the triangle rolls: 180 degrees divided by the number of sides."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
from tumble import *
COL={0:"#F2404F",12:"#FF8A1E",8:"#FFC21A",6:"#2FC48D",4:"#5A9BFF",3:"#B47BFF"}
class S117(Real):
    THINK=.05; SUBT="c0"; SUBD=1.0; HOLD={"q":6.4,"b":1.1,"c":2.1,"w":1.9}
    BEATS=dict(tilts=("q","The board"),steep=("q","How steep"),come=("b","Come on"),c0=("c","Sixty"),rule=("w","Here's"),div=("w","divided"),mid_=("w","Then the"),over=("w","and over"))
    def runs(s):
        if "_rr" not in s.__dict__: q=lambda k,d=0.: s.b.get(k,d); T=plan(q); U=[Tumble(n,T) for n in N]; s._rr=(T,U,clock(q,U[5].go))
        return s._rr
    def icon(s,c,n,x,y,r,a):
        p=skia.Path(); k=n or 60; [(p.moveTo if i==0 else p.lineTo)(x+r*math.cos(math.pi/2+math.pi/k+i*math.tau/k),y+r*math.sin(math.pi/2+math.pi/k+i*math.tau/k)) for i in range(k)]; p.close(); c.drawPath(p,skia.Paint(Color4f=C4("#05080F",a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=12,StrokeJoin=skia.Paint.kRound_Join)); c.drawPath(p,skia.Paint(Color4f=C4(COL[n],a),AntiAlias=True))
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; T,U,CK=s.runs(); u=CK(t); z=sm(t,s.mid_-.75,.6)*(1-sm(t,s.over+.5,.6))
        a=e(t,-1,.25)*(1-sm(t,3.35,.2)); s.title(c,["How steep until even","the *triangle* rolls?"],185,104,a)
        g=pop(t,3.5,.3)*(1-sm(t,s.c0-.05,.1)); s.title(c,[f"*{math.degrees(T(u)):.0f}°*"],225,190,min(1,g),max(.01,g))
        g=pop(t,s.c0,.3)*(1-sm(t,s.rule-.1,.15)); s.title(c,["Triangle: *60°!*"],215,140,min(1,g),max(.01,g))
        g=pop(t,s.rule,.3)*(1-sm(t,s.mid_-.55,.15)); s.title(c,["Tipping angle:","*180° ÷ sides*"],185,118,min(1,g),max(.01,g))
        g=pop(t,s.mid_,.3); s.title(c,["When the middle passes","*the front corner*"],185,98,min(1,g),max(.01,g))
        W_=150; x0=(1080-5*W_-5*16)/2
        for i,(n,q) in enumerate(zip(N,U)):      # one card per shape: unknown, then its angle
            g=pop(t,.25+.07*i,.25)*(1-z); x=x0+i*(W_+16)
            if g<=0: continue
            on=t>=q.go; m=pop(t,q.go,.25); c.save(); c.translate(x,545); k=g*(1+.16*math.sin(min(1,max(0,(t-q.go)/.35))*math.pi)); c.scale(k,k); R_=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W_/2,-80,W_,160),26,26); c.drawRRect(R_,skia.Paint(Color4f=C4("#0B1226",.86*min(1,g)),AntiAlias=True)); c.drawRRect(R_,skia.Paint(Color4f=C4("#35D07F" if on else "#5B6B8C",min(1,g)),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=5)); s.icon(c,n,0,-30 if n!=3 else -24,31 if n!=3 else 38,min(1,g)); text(c,(f"{180/n:g}°" if n else "0°") if on else "?",0,58,42,YEL if on else "#8FA0C4",min(1,g),900); c.restore()
        a=z*(1-sm(t,s.over+.25,.2)); x,y=A("tc"); u_,v=A("tv"); kx,ky=A("tk")
        if a>.02: P_=skia.Paint(Color4f=C4("#FFFFFF",.95*a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=8,StrokeCap=skia.Paint.kRound_Cap); P_.setPathEffect(skia.DashPathEffect.Make([20,20],0)); c.drawLine(x,y,u_,v,P_); [c.drawCircle(X,Y,r_,skia.Paint(Color4f=C4(cc,a),AntiAlias=True)) for X,Y,r_,cc in((x,y,24,"#05080F"),(x,y,17,YEL),(kx,ky,24,"#05080F"),(kx,ky,17,"#FF3B4E"))]
    def sounds(s):
        T,U,CK=s.runs(); o=[(.10+.14*i,"wood",230.+35*i,.50,.4-.16*i) for i in range(6)]; cut=s.mid_-.75
        for i,(n,q) in enumerate(zip(N,U)):
            p=.5-.18*i; o.append((q.go,"mar",note(4+2*i),.34,p)); L_=q.hit if len(q.hit)<60 else q.hit[::2]
            for h,v in q.hit:
                if h<cut: o.append((h,"wood",{0:150.,12:520.,8:430.,6:350.,4:270.,3:200.}[n],min(.6,.05+(.05 if n==12 else .09 if n==8 else .11)*v),p))
            if q.end and q.end<cut: o.append((q.end,"thud",150.,.45,.4))
        r=U[5]; t2=[t for t in np.arange(s.mid_,s.b["total"],1/120)]
        for h,v in r.hit:
            f=next((t for t in t2 if CK(t)>=h),None); f and o.append((f,"wood",200.,.5,0.))
        o+=[(s.rule,"mar",note(12),.3,0.),(s.over+.15,"mar",note(9),.35,0.)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.mid_-.75,"whoosh"),(1.1,"whoosh")]
if __name__=="__main__": S117(D).cli()
