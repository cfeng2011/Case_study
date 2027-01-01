"""x12, part 1: the arena (crowd, ropes, spotlights), the golden scale with two glass jars, the scoreboard, the microphone, Bob's gloves, names that fall with the balls"""
import sys,os; H12=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H12,H12+"/../b3",H12+"/../sim",H12+"/../x04",H12+"/../x06"]
import words; from kit import *
from sim12 import *; from check12 import P as POP,N as NAME,IND,ORDER,CUM,RANK,EU,AM,AF,OC,NA,SA,PLUS,BIG7,TEAMS
CCI={c:i for i,c in enumerate(CC9)}; ORA="#FF9A3C"; BLU="#58A6FF"; RI=205.; K1=RI/IND**.5; RI2=134.; K2=RI2/IND**.5; PW=1280
rad1=lambda c: max(7.,K1*POP[c]**.5); rad2=lambda c: max(5.5,K2*POP[c]**.5); upn=lambda c: UP9[CCI[c]]; U12=lambda c: {"us":"USA","gb":"UK","ae":"UAE"}.get(c,UP9[CCI[c]])
def mix_(a,b,u): A=[int(a[i:i+2],16) for i in(1,3,5)]; B=[int(b[i:i+2],16) for i in(1,3,5)]; return "#%02X%02X%02X"%tuple(int(round(x+(y-x)*u)) for x,y in zip(A,B))
def arena(c,w=1920,h=1080,seed=4):
    """the hall, drawn once"""
    g=np.random.default_rng(seed); c.drawRect(skia.Rect.MakeWH(w,h),lin(0,0,0,900,(("#0B0826",0),("#24145C",.45),("#3A1F74",.72),("#1A0F40",1))))
    for x,y,r,k,a in((960,560,900,"#6A3BD0",.50),(300,620,620,"#C2562A",.26),(1620,620,620,"#2A62D0",.34)): c.drawRect(skia.Rect.MakeWH(w,h),skia.Paint(Shader=rad(x,y,r,((k,a,0),(k,a*.4,.5),(k,0,1)))))
    for j,y in enumerate(range(440,900,46)):      # the crowd
        q=j/10; z=15+17*q; n=int(1920/(z*2.05))
        for i in range(n+2):
            x=(i+.5*(j%2))*z*2.05+g.uniform(-4,4); d=g.uniform(-5,5); k=mix_("#33206E","#150B36",q); k=mix_(k,("#FF9A3C","#58A6FF")[x>960],g.uniform(0,.10)*(1-q)); c.drawCircle(x,y+d,z*.56,P(k)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-z*.92,y+d+z*.48,z*1.84,z*2.6),z*.7,z*.7),P(k)); g.random()<.10 and (c.drawLine(x+z*.7,y+d+z*.7,x+z*.9,y+d-z*.9,P(k,1,z*.34)),c.drawCircle(x+z*.9,y+d-z*1.05,z*.22,P(k)))
    c.drawRect(skia.Rect.MakeWH(w,h),skia.Paint(Shader=rad(960,600,1250,(("#0B0626",.0,0),("#0B0626",.18,.55),("#0B0626",.72,1)))))
    for i in range(7): x=90+i*290; c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-34,-10,68,40),8,8),P("#0A0820")); c.drawCircle(x,32,17,P("#FFF4D0",.9))
    c.drawRect(skia.Rect.MakeXYWH(0,0,w,14),P("#070518"))
def floor12(c):
    """ropes, posts and the canvas of the ring"""
    for y,k in((652,"#E8485A"),(722,"#F4F6FF"),(792,"#3F7CF0")):
        p=skia.Path().moveTo(66,y).quadTo(960,y+15,1854,y); c.drawPath(p,P("#0A0620",.7,15)); c.drawPath(p,P(mix_(k,"#160C3A",.18),1,10)); q=skia.Path().moveTo(66,y-3).quadTo(960,y+12,1854,y-3); c.drawPath(q,P("#FFFFFF",.35,2.5))
    p=skia.Path().moveTo(40,858).lineTo(1880,858).lineTo(2200,1090).lineTo(-280,1090).close(); c.drawPath(p,lin(0,858,0,1080,(("#7D8BD6",0),("#AEB9F2",.35),("#8E9AE0",1)))); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True)
    for X,k in((380,ORA),(1540,BLU)): c.save(); c.translate(X,968); c.scale(1,.30); c.drawCircle(0,0,330,skia.Paint(AntiAlias=True,Shader=rad(0,0,330,((k,.60,0),(k,.30,.6),(k,0,1))))); c.restore()
    c.save(); c.translate(960,985); c.scale(1,.34); c.drawCircle(0,0,310,P("#FFFFFF",.28,14)); c.drawCircle(0,0,262,P("#FFFFFF",.14)); c.restore(); c.restore(); c.drawLine(-280,858,2200,858,P("#DDE4FF",.8,5))
    for x,k in((66,ORA),(1854,BLU)): rr(c,x-17,600,34,262,9,"#1B1440"); rr(c,x-26,626,52,196,16,k); rr(c,x-18,634,12,180,6,"#FFFFFF",.35)
def bulb(c,x,y,r,k,a=1.): c.drawCircle(x,y,r*3,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=rad(x,y,r*3,((k,.5*a,0),(k,0,1))))); c.drawCircle(x,y,r,P("#FFFFFF",a))
def cone(c,x0,y0,x1,w,k,a):
    """a spotlight from above"""
    p=skia.Path().moveTo(x0-16,y0).lineTo(x0+16,y0).lineTo(x1+w,1000).lineTo(x1-w,1000).close(); q=lin(x0,y0,x1,1000,((k,0),(k,.5),(k,1))); q=skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeLinear([(x0,y0),(x1,1000)],[C4(k,a),C4(k,a*.35),C4(k,0)],[0,.5,1])); q.setMaskFilter(blur(14)); c.drawPath(p,q)
GOLDS=(("#FFF2B0",0),("#FFC93A",.35),("#E08A12",.75),("#A85A06",1))
def chain(c,x0,y0,x1,y1,w=9.):
    n=max(2,int(math.hypot(x1-x0,y1-y0)/17)); c.drawLine(x0,y0,x1,y1,P("#5A3206",.9,w+4)); c.drawLine(x0,y0,x1,y1,P("#FFC93A",1,w*.72))
    for i in range(n): u=(i+.5)/n; x,y=x0+(x1-x0)*u,y0+(y1-y0)*u; c.drawCircle(x,y,w*.72,P("#FFE58A")); c.drawCircle(x,y,w*.34,P("#8A4E08"))
def jarpath(x,y,B=BB,H=HH,g=0.): p=skia.Path().moveTo(x-B-g,y-H); p.lineTo(x-B-g,y); p.arcTo(skia.Rect.MakeLTRB(x-B-g,y-B-g,x+B+g,y+B+g),180,-180,False); p.lineTo(x+B+g,y-H); return p
def jar(c,x,y,k,front,op=0.,B=BB,H=HH):
    """a glass jar; op: how far the flaps at the bottom are open"""
    if not front: q=jarpath(x,y,B,H); q.close(); op<.05 and c.drawPath(q,lin(x-B,0,x+B,0,(("#BFD8FF",0),("#8FB2FF",.5),("#BFD8FF",1)),.16) if 0 else skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(x-B,0),(x+B,0)],[C4("#DCEBFF",.26),C4("#9DBBFF",.10),C4("#DCEBFF",.22)],[0,.5,1]))); return
    for z in(-1,1):
        c.save(); op>0 and (c.translate(x+z*B,y),c.rotate(-z*82*op),c.translate(-x-z*B,-y)); q=skia.Path(); q.arcTo(skia.Rect.MakeLTRB(x-B-6,y-B-6,x+B+6,y+B+6),90,-90 if z>0 else 90,True); c.drawPath(q,P("#EAF3FF",.80,11)); c.drawPath(q,P(k,.55,4)); c.restore(); c.drawLine(x+z*(B+6),y,x+z*(B+6),y-H,P("#EAF3FF",.80,11)); c.drawLine(x+z*(B+6),y,x+z*(B+6),y-H,P(k,.55,4))
    rr(c,x-B-22,y-H-13,2*B+44,24,12,"#7A4A08"); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-B-20,y-H-11,2*B+40,20),10,10),lin(0,y-H-11,0,y-H+9,GOLDS))
    op<.05 and (c.drawArc(skia.Rect.MakeLTRB(x-B+20,y-B+20,x+B-20,y+B-20),118,44,False,P("#FFFFFF",.50,12)),c.drawLine(x-B+20,y-8,x-B+20,y-H+44,P("#FFFFFF",.42,12)),c.drawLine(x+B-26,y-H+40,x+B-26,y-40,P("#FFFFFF",.22,7)))
def frame_(c,th,k0=ORA,k1=BLU):
    """the pillar and the beam"""
    rr(c,PX-26,PY,52,735,16,"#7A4A08"); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(PX-22,PY,44,735),14,14),lin(PX-22,0,PX+22,0,(("#8A5206",0),("#FFD75A",.35),("#FFF2B0",.5),("#E08A12",.75),("#7A4406",1)))); p=skia.Path().moveTo(PX-190,1036).quadTo(PX-170,985,PX-60,975).lineTo(PX+60,975).quadTo(PX+170,985,PX+190,1036).close(); c.drawPath(p,P("#6A3E06",1,10)); c.drawPath(p,lin(0,975,0,1036,GOLDS))
    c.save(); c.translate(PX,PY); c.drawArc(skia.Rect.MakeLTRB(-150,-150,150,150),90-34,68,False,P("#0B0826",.72,40)); c.drawArc(skia.Rect.MakeLTRB(-150,-150,150,150),92,32,False,P(k0,.95,20)); c.drawArc(skia.Rect.MakeLTRB(-150,-150,150,150),56,32,False,P(k1,.95,20)); c.drawLine(0,128,0,172,P("#FFFFFF",1,5)); c.rotate(math.degrees(th))
    c.save(); c.rotate(-2*math.degrees(th)); c.drawPath(skia.Path().moveTo(-13,20).lineTo(0,162).lineTo(13,20).close(),P("#FFFFFF")); c.drawPath(skia.Path().moveTo(-13,20).lineTo(0,162).lineTo(13,20).close(),P("#1A1030",1,3)); c.restore()
    b=skia.Path().moveTo(-LB-22,-9).quadTo(-LB*.5,-20,0,-40).quadTo(LB*.5,-20,LB+22,-9).lineTo(LB+22,11).quadTo(LB*.5,16,0,34).quadTo(-LB*.5,16,-LB-22,11).close(); c.drawPath(b,P("#6A3E06",1,10)); c.drawPath(b,lin(0,-40,0,34,GOLDS)); c.restore()
    for z,k in((-1,k0),(1,k1)): x,y=PX+z*LB*math.cos(th),PY+z*LB*math.sin(th); c.drawCircle(x,y,24,P("#6A3E06")); c.drawCircle(x,y,20,P("#FFD75A")); c.drawCircle(x,y,11,P(k))
    c.drawCircle(PX,PY,52,P("#6A3E06")); c.drawCircle(PX,PY,46,skia.Paint(AntiAlias=True,Shader=rad(PX-14,PY-16,70,(("#FFF2B0",1,0),("#FFC93A",1,.45),("#B86A08",1,1))))); text(c,"=",PX,PY+21,64,"#7A4406",1,900)
LEDB="#090C24"
def led(c,x,y,w,h): rr(c,x-12,y-12,w+24,h+24,26,"#05060F"); rr(c,x-12,y-12,w+24,h+24,26,"#5C68B8",.8,3.); rr(c,x,y,w,h,18,LEDB); 
def num(c,v,x,y,f,k,a=1.): text(c,f"{v:,.0f}",x,y,f,k,a,900)
def mic(c,x,y,g=1.):
    """the microphone that hangs from the ceiling"""
    c.drawLine(x,-20,x,y-46*g,P("#0A0820",1,8)); c.drawLine(x-1.5,-20,x-1.5,y-46*g,P("#6A74B8",.8,2.5)); rr(c,x-25*g,y-50*g,50*g,86*g,24*g,"#0A0820"); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-21*g,y-46*g,42*g,78*g),20*g,20*g),lin(x-21*g,0,x+21*g,0,(("#7F8AA8",0),("#F4F7FF",.4),("#9AA6C6",.7),("#5A6484",1)))); [c.drawLine(x-19*g,y+d*g,x+19*g,y+d*g,P("#2A3350",.75,4*g)) for d in(-26,-13,0,13)]
def bow(c,x,y,g,k="#E8485A"):
    for z in(-1,1): p=skia.Path().moveTo(x,y).lineTo(x+z*34*g,y-19*g).quadTo(x+z*27*g,y,x+z*34*g,y+19*g).close(); c.drawPath(p,P("#5A1020",1,5*g)); c.drawPath(p,P(k))
    c.drawCircle(x,y,9*g,P("#5A1020")); c.drawCircle(x,y,7*g,P("#FF8A98"))
def glove(c,x,y,g,z,rot=0.):
    """a red boxing glove; z = side of the thumb"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(g*z,g); p=skia.Path().moveTo(-26,34).cubicTo(-46,6,-44,-40,-8,-46).cubicTo(30,-50,46,-20,36,8).cubicTo(32,22,26,30,22,34).close(); q=skia.Path().moveTo(-30,2).cubicTo(-54,-2,-56,-26,-38,-30).cubicTo(-22,-32,-12,-14,-16,4).close()
    for w in(q,p): c.drawPath(w,P("#4A0814",1,8)); c.drawPath(w,skia.Paint(AntiAlias=True,Shader=rad(-8,-24,78,(("#FF8A8A",1,0),("#E8283E",1,.45),("#9A0E22",1,1)))))
    c.drawPath(skia.Path().moveTo(-30,2).cubicTo(-22,-2,-16,-8,-15,-16),P("#7A0A1C",.9,4)); rr(c,-30,30,56,22,7,"#4A0814"); rr(c,-27,32,50,17,6,"#FFFFFF"); c.restore()
def belt(c,x,y,g,a=1.,rot=0.):
    """the belt of the champion"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(g,g); p=skia.Path().moveTo(-150,-26).quadTo(0,26,150,-26).lineTo(150,22).quadTo(0,76,-150,22).close(); c.drawPath(p,P("#1A0A10",a,12)); c.drawPath(p,P("#7A1626",a)); [rr(c,-118+(0 if z<0 else 190),-20,46,46,12,"#FFC93A",a) for z in(-1,1)]; c.drawOval(skia.Rect.MakeLTRB(-70,-28,70,74),P("#6A3E06",a)); c.drawOval(skia.Rect.MakeLTRB(-63,-22,63,68),lin(0,-22,0,68,GOLDS,a)); c.drawCircle(0,23,31,P("#2A56C8",a)); c.drawOval(skia.Rect.MakeLTRB(-13,-8,13,54),P("#BFE0FF",.8*a,3)); c.drawLine(-31,23,31,23,P("#BFE0FF",.8*a,3)); c.drawCircle(0,23,31,P("#FFF2B0",a,5)); c.restore()
_KB=12.
class Show12(Kit):
    BX,BY,BR=138.,128.,54.
    def setup(s): s._bg=None; lips(0,"M"); s.lay={}; s._ar={}; rg=np.random.default_rng(8); s.stars=[]; s.dust=[(rg.uniform(0,1920),rg.uniform(0,900),rg.uniform(1.,3.2),rg.uniform(.1,.5),rg.uniform(0,6.3)) for _ in range(70)]
    def sky(s,c,t): pass
    def layer(s,c,key,f,pad=0):
        """something that never changes is drawn only once"""
        m=s.m0
        if (key,round(m,3)) not in s._ar: q=surf(int(1920*m),int(1080*m)); g=q.getCanvas(); g.clear(skia.ColorTRANSPARENT); g.scale(m,m); f(g); s._ar[key,round(m,3)]=q.makeImageSnapshot().withDefaultMipmaps()
        im=s._ar[key,round(m,3)]; c.drawImageRect(im,skia.Rect.MakeWH(1920,1080),SP)
    def hall(s,c,t,l0=1.,l1=1.,dim=0.):
        """the arena with moving light; l0, l1: how bright the two corners are"""
        s.layer(c,"hall",arena)
        for i in range(7): bulb(c,90+i*290,32,15,("#FF9A3C","#FFF2D0","#58A6FF")[(i>2)+(i>3)],.55+.35*math.sin(t*2.1+i*1.9))
        for i in range(26):      # cameras flash in the crowd
            u=(t*.35+i*.381966)%1; k=math.floor(t*.35+i*.381966); r=np.random.default_rng(i*971+k*7); x,y=r.uniform(20,1900),r.uniform(470,830); u<.035 and bulb(c,x,y,7,"#FFFFFF",math.sin(u/.035*PI))
        for x0,x1,k,l in((250,430,ORA,l0),(1670,1490,BLU,l1),(700,960+60*math.sin(t*.5),"#FFFFFF",.35),(1220,960-60*math.sin(t*.43),"#FFFFFF",.35)): cone(c,x0,18,x1+16*math.sin(t*.8+x0),250,k,.34*l)
        s.layer(c,"floor",floor12); [c.drawCircle((x+t*9*r)%1920,(y-t*5*r)%900,r,P("#FFE9C0",a*(.5+.5*math.sin(t*1.3+ph)))) for x,y,r,a,ph in s.dust]
        dim>0 and c.drawRect(skia.Rect.MakeWH(1920,1080),P("#050310",dim))
    def see(s,c,z,x,y):
        """the camera: x,y comes to the middle, z times as big"""
        x=min(max(x,960/z),1920-960/z); y=min(max(y,540/z),1080-540/z); c.translate(960,540); c.scale(z,z); c.translate(-x,-y)
    def orb(s,c,cc,x,y,r,t,roll=0.,mood=.8,look=(0,0),fear=0.,say=0.,f=1,a=1.,rim=None,ex=1.,brow=None,lid=0.):
        """a country as a ball"""
        i=CCI[cc]; M_=c.getTotalMatrix(); q=r*math.hypot(M_.getScaleX(),M_.getSkewY())
        if rim: c.drawCircle(x,y,r+max(2.2,r*.07),P(rim,a))
        if q<78: small(c,i,x,y,r,roll,a,ex)
        else: flag(c,fl9(i),x,y,r,roll=roll,yaw=.10*math.sin(t*.7+i),pitch=.14,al=a,vn=.8,ex=ex)
        ph=i*1.7
        if f and q>17: face(c,x,y,r,look=look,mood=mood-1.9*fear,brow=fear*.9 if brow is None else brow,say=max(say,.55*fear),blink=1. if (t+ph)%3.9<.11 and fear<.3 else 0.,big=1.+.28*fear,al=a)
    def rig(s,c,t,sim,front=None,hide=(),faces=1,rims=None,ex=1.,beam=1,fear=None,looks=None,over=None):
        """the scale as the physics says: returns where everybody is {index: (x,y,r)}"""
        th,wl,wr,o0,o1,Q=sim.at(t); J=jars(th); op=[s.flap(sim,t,z) for z in(0,1)]
        for z,(x,y) in zip((-1,1),J):
            ex_,ey=PX+z*LB*math.cos(th),PY+z*LB*math.sin(th); [chain(c,ex_,ey,x+q*(BB+4),y-HH) for q in(-1,1)]
        beam and frame_(c,th); [jar(c,x,y,k,0,op[j]) for j,((x,y),k) in enumerate(zip(J,(ORA,BLU)))]; d=(wr-wl)/max(wl,wr,1.); pos={}; F=fear if fear is not None else (lambda i,c_: max(0.,min(1.,(d if sim.side[i]==0 else -d)*2.2)) if c_ in("in","cn") else 0.)
        for i in range(len(sim.c)):
            x,y,an=Q[i]
            if x!=x or i in hide or y>1500: continue
            x,y=float(x),float(y); r=float(sim.r[i]); pos[i]=(x,y,r); cc=sim.c[i]; tx=(PX-x)/400 if looks is None else (looks[0]-x)/400; ty=.25 if looks is None else (looks[1]-y)/400; n=max(1.,math.hypot(tx,ty)); s.orb(c,cc,x,y,r,t,float(an),look=(tx/n*.8,ty/n*.8),f=faces,fear=F(i,cc),rim=rims[i] if rims else None,ex=ex)
        over and over(pos)
        [jar(c,x,y,k,1,op[j]) for j,((x,y),k) in enumerate(zip(J,(ORA,BLU)))]; return pos,th,J
    def flap(s,sim,t,z):
        """how far the bottom of the jar is open"""
        for a,b in getattr(sim,"flaps",{}).get(z,()):
            if a-.02<=t<b+.3: return ease((t-a)/.12)*(1-ease((t-b)/.25))
        return 0.
    def board(s,c,t,l,r,lv,rv,pct=True,a=1.,y=0.,lk=ORA,rk=BLU,vs="VS",pv=None,bar=True):
        """the big screen: names, numbers, and how far the right side is"""
        if a<=0: return
        c.save(); c.translate(0,y-240*(1-a)); [c.drawLine(x,-260,x,20,P("#0A0820",1,9)) for x in(640,1280)]; x0,y0,w,h=556.,16.,808.,182.; led(c,x0,y0,w,h); m=x0+w/2; c.drawRect(skia.Rect.MakeXYWH(x0,y0,w/2,h-34),lin(x0,0,m,0,((lk,0),(lk,1)),.10)); c.drawRect(skia.Rect.MakeXYWH(m,y0,w/2,h-34),lin(m,0,x0+w,0,((rk,0),(rk,1)),.10)); W2=w/2-46
        for X,tx,v,k in((x0+(w/2-22)/2,l,lv,lk),(m+22+(w/2-22)/2,r,rv,rk)):
            f=fit(tx,40,900,W2); text(c,tx,X,y0+47,f,k,1,900); v is not None and num(c,v,X,y0+118,fit(f"{v:,.0f}",64,900,W2),"#FFFFFF")
        c.drawCircle(m,y0+72,33,P("#141A48")); c.drawCircle(m,y0+72,33,P("#8FA2FF",.9,3)); text(c,vs,m,y0+84,34,"#FFFFFF",1,900)
        q=(rv or 0)/max(1,lv or 0) if pv is None else pv; X0,Y0,BW=x0+18,y0+h-42,w-36
        if not bar: pass
        elif pct: rr(c,X0,Y0,BW,28,14,"#1B2250"); rr(c,X0,Y0,max(28.,BW*min(1.,q)),28,14,rk if q<1 else GREEN); f=f"{100*q:.0f}%" if q<.995 or q>=1.005 else f"{math.floor(q*1000)/10:.1f}%"; text(c,f,m,Y0+23,26,"#FFFFFF",1,900,out=5)
        else: u=(lv or 0)/max(1,(lv or 0)+(rv or 0)); rr(c,X0,Y0,BW,28,14,rk); c.save(); c.clipRect(skia.Rect.MakeXYWH(X0,Y0,BW*u,28)); rr(c,X0,Y0,BW,28,14,lk); c.restore(); c.drawLine(m,Y0-5,m,Y0+33,P("#FFFFFF",1,4))
        c.restore()
    def pair(s,c,t,xg=800.,xm=1118.,y=1066.,h=232.,bow_=False,lookg=None,lookm=None,say=True,**k):
        """Gut and Math in front of the scale"""
        g,m=lips(t,"G"),lips(t,"M"); gut(c,xg,y,h,t,say=g,mood=k.get("mg",.8),look=lookg or (.5,-.3),arms=k.get("ag",.3*(g>0)),shock=k.get("shock",0.),cheer=k.get("cg",0.),brow=k.get("bg",0.),jump=k.get("jump",0.)); bow_ and bow(c,xg,y-h*.30,h/260.); mth(c,xm,y,h*.94,t,say=m,mood=k.get("mm",.8),look=lookm or (-.5,-.3),arms=k.get("am",.3*(m>0)),point=k.get("point",0.),cheer=k.get("cm",0.)); say and (s.bubb(c,t,"G",xg-100,y-h-58,34,17,1),)
    def bobb(s,c,t,x=None,y=None,R=None,gl=True,sit=0.,**k):
        """Bob with his boxing gloves"""
        x=s.BX if x is None else x; y=s.BY if y is None else y; R=s.BR if R is None else R; b=lips(t,"B"); q=dict(look=(.5,.2),say=b,smile=1.); q.update(k); bob(c,x,y,R,t,**q); u=math.sin(t*3.1)
        if gl: glove(c,x-R*1.55,y+R*(.55-.16*u),R/92,1,-18+6*u); glove(c,x+R*1.55,y+R*(.55+.16*u),R/92,-1,18+6*u)
    def names_(s,c,t,sim,pos,L,sz=46,side=None,life=1.5,nr=False,z=1.):
        """names that fall with their balls: L = [(index, second)]"""
        for i,t0 in L:
            if i not in pos or not t0<=t<t0+life: continue
            x,y,r=pos[i]; u=pop(t,t0,.18,.25)*min(1.,(t0+life-t)/.18); tx=(f"{RANK[sim.c[i]]}  " if nr else "")+U12(sim.c[i]); f=sz/z; w=tw(tx,f,900)*u; X=min(max(x,1480-BB*1.25+w/2),1480+BB*1.45-w/2) if sim.side[i] else x; Y=max(y-r-f*.62,f); c.save(); c.translate(X,Y); c.scale(u,u); text(c,tx,0,f*.35,f,GOLD if nr else "#FFFFFF",1,900,out=f*.24); c.restore()
