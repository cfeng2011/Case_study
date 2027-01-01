"""x06, the two who bet against each other: GUT (orange, fuzzy, loud) and MATH (a blue calculator with glasses). Also the crown, the confetti and the speech bubble."""
from space import *
def lin(x0,y0,x1,y1,st,a=1.): return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(x0,y0),(x1,y1)],[C4(k,a) for k,_ in st],[p for _,p in st]))
def limb(c,x0,y0,x1,y1,x2,y2,w,col,a=1.,edge="#000000"): p=skia.Path().moveTo(x0,y0).quadTo(x1,y1,x2,y2); c.drawPath(p,P(edge,.35*a,w+.022)); c.drawPath(p,P(col,a,w))
def fc(c,x,y,R,**k): c.save(); c.scale(.01,.01); face(c,x*100,y*100,R*100,**k); c.restore()
def tx_(c,q,x,y,sz,col): c.save(); c.scale(.01,.01); text(c,q,x*100,y*100,sz*100,col,1,800); c.restore()
def gut(c,x,y,h,t,say=0.,mood=1.,brow=0.,look=(0,0),arms=0.,jump=0.,shock=0.,cheer=0.):
    """feet at x,y; h high"""
    c.save(); c.translate(x,y-h*jump); b=math.sin(t*5.2)*.012; c.scale(h*(1+b),h*(1-b)); c.rotate(2.2*math.sin(t*2.6))
    for sg in(-1,1): c.drawOval(skia.Rect.MakeXYWH(sg*.15-.085,-.075,.17,.085),P("#8E2F12"))
    aw=.10*math.sin(t*9)*max(cheer,.15)
    for sg in(-1,1): e_=max(arms,cheer); limb(c,sg*.36,-.42,sg*(.56),-.40-.18*e_,sg*(.52+.05*e_)+aw*sg,-.20-.68*e_,.085,"#E8632A"); c.drawCircle(sg*(.52+.05*e_)+aw*sg,-.20-.68*e_,.062,P("#FFB04A"))
    R=.40; cy=-.46; n=46; z=skia.Path()
    for i in range(n*2+1): w=i*PI/n; r=R*(1.045 if i%2 else .955)+.006*math.sin(t*3+i*1.3); (z.lineTo if i else z.moveTo)(r*math.sin(w),cy-r*math.cos(w))
    z.close(); c.drawPath(z,skia.Paint(AntiAlias=True,Shader=rad(-.12,cy-.16,.66,(("#FFC15E",1,0),("#FB8A34",1,.45),("#E4572A",1,.80),("#B93A1C",1,1)))))
    for i,(dx,l) in enumerate(((-.07,.12),(0,.17),(.07,.12))): c.drawPath(skia.Path().moveTo(dx*.5-.028,cy-R*.94).quadTo(dx*1.1,cy-R-l,dx*2.2,cy-R-l*.9).quadTo(dx*1.2+.03,cy-R-l*.3,dx*.5+.028,cy-R*.94).close(),P("#E4572A"))
    c.drawOval(skia.Rect.MakeXYWH(-.20,-.34,.40,.27),P("#FFD08A",.55)); [c.drawLine(-.018,-.205+s_*.018,.018,-.205-s_*.018,P("#B9461F",.9,.011)) for s_ in(-1,1)]
    fc(c,0,cy-.055,.395,look=look,mood=mood,say=say,big=1.14+.28*shock,blink=1. if (t+.7)%3.1<.11 and not shock else 0.,sep=.40); k=.395
    for sg in(-1,1): c.save(); c.translate(sg*.155,cy-.055-.145-.05*shock-.02*max(0,say)); c.rotate(math.degrees(-brow*sg*.36)); c.drawLine(-.062,0,.062,0,P("#5E1D0A",1,.036)); c.restore()
    c.restore()
def mth(c,x,y,h,t,say=0.,mood=.7,look=(0,0),arms=0.,jump=0.,shock=0.,cheer=0.,point=0.):
    c.save(); c.translate(x,y-h*jump); b=math.sin(t*4.1+1)*.008; c.scale(h*(1+b),h*(1-b)); c.rotate(1.4*math.sin(t*2.1+1))
    for sg in(-1,1): c.drawRoundRect(skia.Rect.MakeXYWH(sg*.14-.07,-.07,.14,.075),.03,.03,P("#14306E"))
    e_=max(arms,cheer); limb(c,-.32,-.40,-.50,-.36-.16*e_,-.46-.04*e_,-.20-.62*e_,.060,"#2F6BE0"); c.drawCircle(-.46-.04*e_,-.20-.62*e_,.048,P("#BFE0FF")); q=max(point,e_); limb(c,.32,-.40,.50,-.38-.12*q,.47+.09*q,-.20-.55*q,.060,"#2F6BE0"); c.drawCircle(.47+.09*q,-.20-.55*q,.048,P("#BFE0FF"))
    if point>.3 and not cheer: c.drawLine(.47+.09*q,-.20-.55*q,.47+.13*q,-.30-.57*q,P("#BFE0FF",1,.034))
    r=skia.Rect.MakeXYWH(-.33,-.90,.66,.85); c.drawRoundRect(r,.11,.11,lin(-.33,-.9,.33,-.05,(("#7CC8FF",0),("#3F86F0",.45),("#2450C0",1)))); c.drawRoundRect(r,.11,.11,P("#0B1E55",.55,.016)); c.drawRoundRect(skia.Rect.MakeXYWH(-.27,-.845,.54,.43),.07,.07,lin(0,-.85,0,-.42,(("#EAF6FF",0),("#C3DEFA",1)))); c.drawRoundRect(skia.Rect.MakeXYWH(-.27,-.845,.54,.43),.07,.07,P("#0B1E55",.45,.012))
    for i,(tx,col) in enumerate((("+","#FFC83D"),("–","#FFC83D"),("×","#FFC83D"),("=","#FF7A5C"))): X=-.205+.137*i; c.drawRoundRect(skia.Rect.MakeXYWH(X-.055,-.355,.11,.105),.03,.03,P(col)); tx_(c,tx,X,-.268,.10,"#15204A")
    for i in range(4): X=-.205+.137*i; c.drawRoundRect(skia.Rect.MakeXYWH(X-.055,-.225,.11,.085),.03,.03,P("#DCEBFF")); tx_(c,str((7,3,1,9)[i]),X,-.155,.075,"#15204A")
    fc(c,0,-.625,.31,look=look,mood=mood,say=say,big=1.02+.3*shock,blink=1. if (t+1.9)%3.7<.11 and not shock else 0.,sep=.42)
    for sg in(-1,1): c.drawCircle(sg*.126,-.655,.083,P("#15204A",1,.020)); c.drawCircle(sg*.126,-.655,.083,P("#FFFFFF",.10))
    c.drawLine(-.043,-.66,.043,-.66,P("#15204A",1,.020)); c.drawLine(0,-.90,0,-.965,P("#14306E",1,.022)); c.drawCircle(0,-.985,.036,P("#FFC83D" if (t*2)%1<.5 or say<.05 else "#FF7A5C")); c.restore()
def bubble(c,tx,x,y,sz=40,a=1.,g=1.,side=1,col="#15204A",bg="#FFFFFF"):
    """speech bubble, the tip at x,y; side 1: the bubble lies to the right"""
    if g<=0 or a<=0: return
    L=tx.split("|"); w=max(tw(q,sz,800) for q in L)+sz*1.1; h=sz*1.22*len(L)+sz*.55; c.save(); c.translate(x,y); c.scale(g,g); X=-sz*1.3 if side>0 else -w+sz*1.3; Y=-h-sz*.5; c.drawRoundRect(skia.Rect.MakeXYWH(X,Y,w,h),sz*.55,sz*.55,P(bg,a)); c.drawPath(skia.Path().moveTo(-sz*.34,-sz*.55).lineTo(0,0).lineTo(sz*.34,-sz*.55).close(),P(bg,a)); [text(c,q,X+w/2,Y+sz*1.10+i*sz*1.22,sz,col,a,800) for i,q in enumerate(L)]; c.restore()
def crown(c,x,y,w,a=1.,rot=0.):
    """a crown, its lower edge at x,y; w wide"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(w,w); z=skia.Path().moveTo(-.5,0).lineTo(-.56,-.46).lineTo(-.26,-.20).lineTo(0,-.62).lineTo(.26,-.20).lineTo(.56,-.46).lineTo(.5,0).close(); c.drawPath(z,lin(0,-.6,0,0,(("#FFF0A0",0),("#FFC83D",.5),("#E8912A",1)),a)); c.drawPath(z,P("#8A4B10",.8*a,.022)); c.drawRoundRect(skia.Rect.MakeXYWH(-.5,-.13,1.,.13),.04,.04,P("#F2A62E",a)); [c.drawCircle(X,Y,.055,P(k,a)) for X,Y,k in((-.56,-.48,"#FF5A5F"),(0,-.66,"#7FE3FF"),(.56,-.48,"#FF5A5F"),(-.25,-.065,"#7FE3FF"),(0,-.065,"#FF5A5F"),(.25,-.065,"#7FE3FF"))]; c.restore()
def confetti(c,t,t0,a=1.,seed=3,n=150):
    u=t-t0
    if u<0 or u>6: return
    rg=np.random.default_rng(seed)
    for i in range(n):
        x0,v,w,ph,sz=rg.uniform(-60,1980),rg.uniform(190,420),rg.uniform(1.5,4),rg.uniform(0,6.28),rg.uniform(9,19); y=-40-rg.uniform(0,420)+v*u; x=x0+46*math.sin(u*w+ph)
        if -30<y<1110: c.save(); c.translate(x,y); c.rotate(u*w*70+ph*57); c.scale(1,abs(math.cos(u*w*1.3+ph))*.9+.1); c.drawRect(skia.Rect.MakeXYWH(-sz/2,-sz*.3,sz,sz*.6),P(("#FFC83D","#FF5A5F","#7FE3FF","#66E08A","#FF7AB8","#FFFFFF")[i%6],a*min(1,(6-u)))); c.restore()
if __name__=="__main__":
    q=surf(1900,760); c=q.getCanvas(); c.clear(0xFF101A46)
    for i,k in enumerate((dict(),dict(say=.9,arms=1.,brow=.0,look=(.8,.2)),dict(say=.5,mood=-1.,brow=1.,shock=1.),dict(cheer=1.,say=.8),dict(mood=-.6,brow=-.9,look=(.9,0)))): gut(c,190+380*i,370,330,.4+i*.63,**k); k.pop("brow",0); mth(c,190+380*i,745,330,.4+i*.63,**dict(k,point=1. if i==1 else 0.,arms=0.))
    crown(c,1720,90,120); bubble(c,"ITALY!",330,80,40); q.makeImageSnapshot().save("/tmp/claude-0/s/791909806012/scratchpad/work/x06/cast.png",skia.kPNG)
