"""a flag with eyes on top, arms and sneakers (copied from x15/base15.py): guest()"""
from kit import *; from fabric import *
BEAT=.5
def hop(t): return abs(math.sin(PI*t/BEAT))
def guest(c,q,x,y,w,t,dance=1.,turn=0.,rot=0.,look=(0,0),fear=0.,lid=.12,brow=0.,up=0.,wave=0.,al=1.,sh=True,blink=True,ph=0.,bent=0.,shock=0.,rise=0.):
    """a flag as a party guest: feet at x,y, flag w wide. turn 0…1 from the front to the back; rot degrees around its middle (180 = handstand); up: arms in the air; fear 0…1"""
    if al<=0 or w<4: return
    h=w*.75; L=.20*w; tt=t+ph*BEAT; j=hop(tt)*dance; sq=1-.035*(1-j)*dance; sw=math.sin(PI*tt/BEAT)*dance; W_=w; k=w/440
    if sh: c.drawOval(skia.Rect.MakeXYWH(x-w*.44*(1-.12*j),y-w*.030,w*.88*(1-.12*j),w*.085),skia.Paint(Color4f=skia.Color4f(0,0,.04,.55*al),AntiAlias=True,MaskFilter=blur(max(1.,w*.018))))
    c.save(); al<1 and c.saveLayerAlpha(None,int(255*al)); cy=-L-h/2; c.translate(x,y-j*w*.075-rise)
    if rot: z=abs(math.sin(math.radians(rot))); u=abs(rot)/180. if abs(rot)>90 else 0.; c.translate(0,cy-(.10*w*math.sin(math.radians(min(90,abs(rot))))) if abs(rot)<=90 else cy-.02*w); c.rotate(rot); c.translate(0,-cy)
    c.rotate(1.6*sw); co=math.cos(PI*turn); fl_=max(.03,abs(co))*(1 if co>=0 else -1); INK_="#0A0A24"; LIMB="#F2F4FF"; sg_=1 if co>=0 else -1
    def limb_(p): c.drawPath(p,P(INK_,1,.060*w)); c.drawPath(p,P(LIMB,1,.036*w))
    for s_ in(-1,1):      # legs and sneakers
        li=max(0.,math.sin(PI*tt/BEAT+(0 if s_<0 else PI)))*.085*w*dance; X=s_*.17*w*max(.35,abs(co)); p=skia.Path().moveTo(X,-L*1.12).lineTo(X+s_*.012*w,-.045*w-li); limb_(p); S_=skia.Rect.MakeXYWH(X-.075*w+s_*.030*w,-.075*w-li,.150*w,.078*w); c.drawRoundRect(S_,.036*w,.036*w,P(INK_,1)); c.drawRoundRect(skia.Rect.MakeLTRB(S_.left()+.010*w,S_.top()+.010*w,S_.right()-.010*w,S_.bottom()-.018*w),.03*w,.03*w,P("#FF4D5E" if sg_>0 else "#C93A4A",1))
    for s_ in(-1,1):      # arms
        a0=s_*w*.5*max(.10,abs(co)); q_=max(up,wave if s_>0 else 0.); sw2=math.sin(2*PI*(tt/(2*BEAT)+(.5 if s_>0 else 0)))*dance; hx=a0+s_*(.15-.02*q_)*w+.02*w*math.sin(t*23+s_)*fear; hy=cy+(.13-.42*q_)*w-.13*w*max(0,sw2)+.035*w*math.sin(t*9+s_)*wave*(s_>0); ex,ey=a0+s_*(.15+.03*q_)*w,cy+(.10-.10*q_)*w; p=skia.Path().moveTo(a0-s_*.02*w,cy+.02*w).quadTo(ex,ey,hx,hy); limb_(p); c.drawCircle(hx,hy,.046*w,P(INK_)); c.drawCircle(hx,hy,.034*w,P("#FFFFFF"))
    c.save(); c.translate(0,cy+h/2); c.scale(fl_,sq); c.translate(0,-h/2); r=skia.Rect.MakeLTRB(-w/2,-h/2,w/2,h/2); ce=w*.045; rr(c,-w/2-.014*w,-h/2-.014*w,w+.028*w,h+.028*w,ce*1.25,INK_,1); N_=q!="np"; c.save(); c.clipRRect(skia.RRect.MakeRectXY(r,ce,ce),skia.ClipOp.kIntersect,True); N_ or c.drawColor(C4("#1C1846")); c.drawImageRect(tilef(q) if w*abs(c.getTotalMatrix().getScaleY() or 1)<760 else picf(q),r,SP); f=.10+.06*sw; c.drawRect(r,skia.Paint(Shader=skia.GradientShader.MakeLinear([(-w/2,-h/2),(w/2,h/2)],[C4("#FFFFFF",f),C4("#FFFFFF",0),C4("#000018",.20)],[0,.45,1]))); c.restore(); c.restore()
    # the eyes sit on the upper edge
    R=.108*w; ey=cy-h/2*sq-.030*w; bl=1. if blink and (t+ph*3.1+x*.013)%3.3<.11 and fear<.3 else 0.; lid_=max(lid*(1-fear),bl); big=1+.24*fear+.16*shock
    for s_ in(-1,1):
        X=s_*.135*w*max(.30,abs(co)); rx=R*big*max(.45,abs(co)); ry=R*big; c.drawOval(skia.Rect.MakeLTRB(X-rx-.012*w,ey-ry-.012*w,X+rx+.012*w,ey+ry+.012*w),P(INK_)); c.drawOval(skia.Rect.MakeLTRB(X-rx,ey-ry,X+rx,ey+ry),P("#FFFFFF" if sg_>0 else "#D5D9F2"))
        if sg_>0:
            dx,dy=look[0]*.42*rx+.0,look[1]*.42*ry; pr=R*(.46-.14*fear-.08*shock); c.drawOval(skia.Rect.MakeLTRB(X+dx-pr*rx/ry/1.0,ey+dy-pr,X+dx+pr*rx/ry/1.0,ey+dy+pr),P("#0A0A1E")); c.drawCircle(X+dx-pr*.3,ey+dy-pr*.35,pr*.34,P("#FFFFFF"))
            if lid_>.01: c.save(); c.clipPath(skia.Path().addOval(skia.Rect.MakeLTRB(X-rx,ey-ry,X+rx,ey+ry)),skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeLTRB(X-rx,ey-ry,X+rx,ey-ry+2*ry*lid_),P("#4A3FA0")); c.drawLine(X-rx,ey-ry+2*ry*lid_,X+rx,ey-ry+2*ry*lid_,P(INK_,1,.012*w)); c.restore()
            if abs(brow)>.02 or fear>.2: b_=brow if abs(brow)>.02 else -fear; c.save(); c.translate(X,ey-ry*1.34-.02*w*fear); c.rotate(s_*b_*-20); c.drawLine(-rx*.72,0,rx*.72,0,P(INK_,1,.040*w)); c.drawLine(-rx*.66,0,rx*.66,0,P("#FFFFFF",1,.018*w)); c.restore()
    al<1 and c.restore(); c.restore()
