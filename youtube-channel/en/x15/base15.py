"""x15, base: Bob's flag party. The guests (a flag with eyes on top, arms, sneakers; they dance, turn around, do a handstand, lie down, fall through the floor), the wall of lights that compares two flags dot by dot, the dance floor (from the front and from above), DJ Bob, who leaves when"""
import sys,os; H15=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H15,H15+"/../b3",H15+"/../sim",H15+"/../x04",H15+"/../x06"]
import words; from kit import *; from fabric import *; import fabric as FAB, twins as TW
TWN=json.load(open(H15+"/twins.json")); BEAT=.5; W15=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work")+"/x15/"; OUT={n:(a,b) for n,a,b in T_["OUT"]}; ALL=TW.ALL; G_=TW.G; PCT={q:TWN[q]["dots"]*100/ALL for q in CC9}
DISCO=("#FF2E88","#FF8A1F","#FFD22E","#2EE6A6","#2EC4FF","#8A5BFF"); PINK="#FF4FA0"
def qz(q): return "npc" if q=="np" else q      # from the second minute on Nepal has its tablecloth
# --- the dots ---------------------------------------------------------------------------------------------------------------
_RGB=None
def rgbs():
    """the color of every dot of every flag (195,120,120,3)"""
    global _RGB
    if _RGB is None:
        f=W15+"rgb.npy"
        if not os.path.exists(f):
            A=np.zeros((N9,G_,G_,3),np.uint8); os.makedirs(W15,exist_ok=True)
            for i,q in enumerate(CC9): im=picf(qz(q)).toarray(colorType=skia.kRGBA_8888_ColorType); h,w=im.shape[:2]; y=((np.arange(G_)+.5)/G_*h).astype(int); x=((np.arange(G_)+.5)/G_*w).astype(int); A[i]=im[y][:,x][...,:3]; FAB._PI.pop(qz(q),None)
            np.save(f,A)
        _RGB=np.load(f)
    return _RGB
def turn_rgb(a,way): return np.stack([TW.TURN[way](a[...,j]) for j in range(3)],-1)
class Duel:
    """flag a and flag b turned the given way, dot by dot"""
    def __init__(s,a,b,way=None):
        N=dots15(); i,j=IX9[a],IX9[b]; s.a,s.b=a,b
        if way is None: way=max(TW.WAYS,key=lambda k:((N[i]==TW.TURN[k](N[j])).sum(),-TW.WAYS.index(k)))
        s.way=way; s.same=N[i]==TW.TURN[way](N[j]); s.n=int(s.same.sum()); s.pct=100*s.n/ALL; s.A=rgbs()[i].astype(np.float32); s.B=turn_rgb(rgbs()[j],way).astype(np.float32); s.im={}
    def image(s,u,v=0.):
        """u 0…1 how far the scan has come; before it both flags lie on top of each other; v: dark dots glimmer"""
        k=(int(round(u*G_)),int(v*12)%12 if v else 0)
        if k not in s.im:
            p=.5*s.A+.5*s.B; c=k[0]; z=np.where(s.same[...,None],np.minimum(255,s.A*1.06+12),np.float32([26,22,52])); p[:,:c]=z[:,:c]
            if 0<c<G_: p[:,c-1]=255
            q=np.full((G_,G_,4),255,np.uint8); q[...,:3]=p; s.im[k]=skia.Image.fromarray(q.copy(),skia.kRGBA_8888_ColorType); len(s.im)>40 and s.im.pop(next(iter(s.im)))
        return s.im[k]
    def count(s,u): return int(s.same[:,:int(round(u*G_))].sum())
_DT=None
def dots15():
    global _DT
    if _DT is None: _DT=np.load(H15+"/dots.npz")["N"].astype(int); z=_DT[IX9["np"]]; z[z==7]=0
    return _DT
# --- a guest ----------------------------------------------------------------------------------------------------------------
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
def drop15(c,t,t0,x,y,w,draw,depth=1.55,ow=1.12):
    """the floor opens under a guest at t0: draw(dy) draws the guest dy lower. Returns True while something is to be seen"""
    u=t-t0
    if u<-.02: draw(0.); return True
    o=min(1.,max(0.,u/.10)) if u<.62 else max(0.,1-(u-.62)/.16); hw,hh=w*.5*ow,w*.115
    if o>0:
        q=skia.Path().moveTo(x-hw*.90,y-hh).lineTo(x+hw*.90,y-hh).lineTo(x+hw,y+hh).lineTo(x-hw,y+hh).close(); c.save(); c.clipPath(q,skia.ClipOp.kIntersect,True); c.translate(x,0); c.scale(max(.02,o),1); c.translate(-x,0); c.drawRect(skia.Rect.MakeLTRB(x-hw,y-hh,x+hw,y+hh),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,y-hh),(0,y+hh)],[C4("#2A0E4E"),C4("#02010C")]))); c.restore()
        for sg in(-1,1): e0=x+sg*hw*o; c.drawPath(skia.Path().moveTo(x+sg*hw*.90,y-hh).lineTo(x+sg*hw,y+hh).lineTo(x+sg*(hw+.05*w*o),y+hh+.10*w*o).lineTo(x+sg*(hw*.90+.05*w*o),y-hh+.07*w*o).close(),P("#FF4D5E",.9*o)) if o>.1 else None
        c.drawPath(q,P("#FFD22E",o,.010*w))
    if 0<=u<.55:
        d=w*.10*min(1.,u/.08)+w*6.2*max(0.,u-.06)**2; c.save(); c.clipRect(skia.Rect.MakeLTRB(x-w*1.6,-400,x+w*1.6,y+hh*.55),skia.ClipOp.kIntersect,True); draw(d); c.restore(); return True
    return u<.8
# --- the club ---------------------------------------------------------------------------------------------------------------
def beat_(t,k=6.): return math.exp(-k*((t%BEAT)/BEAT))
def dance_floor(c,t,y0=640.,y1=1100.,n=14,m=7,a=1.,seed=0,hush=0.,cx=960.,x0=150.,x1=-340.):
    """the tiles in front, in perspective; hush 0…1: the lights go out because the music stops"""
    b=int(t/BEAT); u=(t%BEAT)/BEAT; g=(.34+.40*math.exp(-3.2*u))*(1-.72*hush)
    def pt(i,j): v=j/m; z=1/(1+1.9*(1-v)); z0,z1=1/2.9,1.; f=(z-z0)/(z1-z0); w0,w1=(1920-2*x0),(1920-2*x1); return cx+(i/n-.5)*(w0+(w1-w0)*f),y0+(y1-y0)*f
    for j in range(m):
        for i in range(n):
            h=(i*7+j*13+b*(3+((i+j)%2)*2)+seed)*2654435761%4294967296/4294967296; k=DISCO[int(h*6)%6]; lum=g*(.55+.75*((h*37)%1)); p=[pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1)]; z=skia.Path().moveTo(*p[0]); [z.lineTo(*q) for q in p[1:]]; z.close(); c.drawPath(z,P(mixk("#140A34",k,min(1.,lum)),a))
    for i in range(n+1): c.drawLine(*pt(i,0),*pt(i,m),P("#0A0620",.9*a,3.))
    for j in range(m+1): c.drawLine(*pt(0,j),*pt(n,j),P("#0A0620",.9*a,1.5+2.5*j/m))
    c.drawRect(skia.Rect.MakeLTRB(0,y0-2,1920,y1),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,y0),(0,y1)],[C4("#0B0524",.75*a),C4("#0B0524",.10*a),C4("#0B0524",.30*a)],[0,.45,1])))
def beams(c,t,a=1.,y=-40.,hush=0.):
    """moving spotlights"""
    for i in range(6):
        k=DISCO[(i*2+int(t/2))%6]; x=160+320*i; an=.42*math.sin(t*.9+i*1.9)+.16*math.sin(t*1.7+i); L_=1250; w=.085; p=skia.Path().moveTo(x-8,y).lineTo(x+8,y).lineTo(x+math.tan(an+w)*L_,y+L_).lineTo(x+math.tan(an-w)*L_,y+L_).close(); f=.15*a*(1-.85*hush)*(.6+.6*beat_(t,3)); c.drawPath(p,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeLinear([(0,y),(0,y+L_)],[C4(k,f*1.7),C4(k,f*.5),C4(k,0)],[0,.45,1.])))
def mirrorball(c,x,y,R,t):
    c.drawLine(x,-10,x,y-R,P("#8F96C8",.9,4.)); c.save(); c.clipPath(skia.Path().addCircle(x,y,R),skia.ClipOp.kIntersect,True); c.drawCircle(x,y,R,skia.Paint(AntiAlias=True,Shader=rad(x-R*.35,y-R*.4,R*1.6,(("#F4F7FF",1,0),("#8C98D8",1,.45),("#2A2560",1,1))))); n=9
    for j in range(-n,n):
        la0,la1=j/n*PI/2,(j+1)/n*PI/2; y0,y1=y+R*math.sin(la0),y+R*math.sin(la1); cr=math.cos((la0+la1)/2); m=max(4,int(22*cr))
        for i in range(m):
            lo=(i/m*2*PI+t*.55)%(2*PI)
            if math.cos(lo)>0: h=((i*31+j*17+int(t*7+i))%23)/23; X=x+R*cr*math.sin(lo); w=R*cr*2*PI/m*.44*math.cos(lo); c.drawRect(skia.Rect.MakeLTRB(X-w,y0+1,X+w,y1-1),P("#FFFFFF" if h>.86 else DISCO[int(h*97)%6] if h>.66 else "#C9D2FF",.95 if h>.86 else .28+.3*h))
    c.restore(); c.drawCircle(x,y,R,P("#D5DCFF",.5,2.))
def led_mask(g,w,h,n=G_,m=G_):
    p=P("#04020E",1.,max(.9,w/n*.16)); [g.drawLine(i*w/n,0,i*w/n,h,p) for i in range(n+1)]; p=P("#04020E",1.,max(.9,h/m*.16)); [g.drawLine(0,j*h/m,w,j*h/m,p) for j in range(m+1)]
_PX={}
def visuals(t,mode=0,hush=0.,w=40,h=30):
    """what the wall of lights shows while nobody is tested: rings, waves or bars in the rhythm"""
    y,x=np.mgrid[0:h,0:w].astype(np.float32); u=(x-w/2+.5)/w*2; v=(y-h/2+.5)/h*1.5; b=beat_(t,3.)
    if mode==0: f=np.hypot(u,v)*5-t*2.0; z=(np.floor(f)%6+6)%6; l=(.30+.5*b)*(1-np.abs((f%1)-.5))*1.1
    elif mode==1: f=u*3+np.sin(v*4+t*2)*.8+t*1.0; z=(np.floor(f)%6+6)%6; l=(.25+.45*b)*(.55+.45*np.sin(f*2*PI))+.1
    else: hh=(.25+.65*np.abs(np.sin(x*1.7+np.floor(t/BEAT)*2.1))*(.45+.55*b)); z=(x//4)%6; l=np.where((h-1-y)/h<hh,.75,.05)
    K=np.array([[int(k[i:i+2],16) for i in(1,3,5)] for k in DISCO],np.float32); p=K[z.astype(int)]*np.clip(l,0,1)[...,None]*(1-.85*hush); q=np.full((h,w,4),255,np.uint8); q[...,:3]=np.clip(p,0,255); return skia.Image.fromarray(q.copy(),skia.kRGBA_8888_ColorType)
NEAR=skia.SamplingOptions(skia.FilterMode.kNearest)
# --- who is out when ----------------------------------------------------------------------------------------------------------
OVER=lambda z:[i for i in ALPH9 if PCT[CC9[i]]>=z]; RD={r:[i for i in ALPH9 if TWN[CC9[i]]["round"]==r] for r in(1,2,3,4)}; assert [len(RD[r]) for r in(1,2,3,4)]==[30,3,1,8] and len(OVER(95))==42,([len(RD[r]) for r in(1,2,3,4)],len(OVER(95)))
