"""x20, the building: flags in golden frames (official shapes), nine rooms, the hall with nine doors, hats, the clock, speech at the lower edge.
Needs the pictures of flags20.py in $WORK/x20/fl and times.json"""
import sys,os; HM20=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HM20]+[HM20+"/../"+q for q in("b3","sim","x07","x09","x06")]
import words; from kit import *; from fabric import *
import data20 as D20, random
FLD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work")+"/x20/fl/"; SZ20=json.load(open(D20.H20+"/sizes.json")); FL20=846.; PLN=lambda q: UP9[IX9[q[:2]]]; FULL20=lambda q: {"cg":"REP. OF THE CONGO","cd":"DR CONGO","us":"UNITED STATES","gb":"UNITED KINGDOM"}.get(q[:2],NM9[IX9[q[:2]]].upper())
WALL={1:("#6E2238","#2A0B18"),2:("#99671F","#40260B"),3:("#17646B","#07262B"),4:("#24357F","#0A1031"),5:("#22683F","#0A2618"),6:("#65306F","#240E2D"),7:("#5D6E28","#212A0B"),8:("#1C4798","#081A42"),9:("#35406A","#0E1224"),0:("#1E4560","#08161F")}
_PB20={}
def asp(q): w,h=SZ20[q]; return w/h
def pic20(q):
    if q not in _PB20:
        while len(_PB20)>16: _PB20.pop(next(iter(_PB20)))
        _PB20[q]=skia.Image.open(FLD+q+".png").withDefaultMipmaps()
    return _PB20[q]
def gold(x0,y0,x1,y1,a=1.): return lin(x0,y0,x1,y1,(("#FFF0B8",0),("#E3B04A",.30),("#A9701C",.62),("#F0C766",.85),("#7C4C10",1)),a)
def plate(c,tx,x,y,sz,a=1.,mx=1e9):
    """a small sign of brass"""
    f=fit(tx,sz,800,mx-sz*.9); m=tw(tx,f,800)+sz*.9; h=sz*1.42; r=skia.Rect.MakeXYWH(x-m/2,y-h/2,m,h); c.drawRoundRect(skia.Rect.MakeXYWH(x-m/2+1,y-h/2+2.5,m,h),h*.2,h*.2,P("#02040A",.5*a)); c.drawRoundRect(r,h*.2,h*.2,lin(x-m/2,y-h/2,x+m/2,y+h/2,(("#FBE7A6",0),("#D9AC4C",.5),("#B98428",1)),a)); text(c,tx,x,y+f*.355,f,"#33200A",a,800)
def framef(c,q,x,y,h,name=None,ns=None,a=1.,fl=None,w=None,sh=True,glass=.10,dim=0.):
    """a flag in a golden frame; the middle of the picture at x,y, the picture is h high; fl(c,w,h): draws something else into -w/2…w/2, -h/2…h/2"""
    if a<=0 or h<3: return
    w=w or h*asp(q); f=h*.052+3.2; R=lambda e: skia.Rect.MakeLTRB(x-w/2-e,y-h/2-e,x+w/2+e,y+h/2+e)
    if sh: c.drawRect(skia.Rect.MakeLTRB(x-w/2-f*.6,y-h/2-f*.2,x+w/2+f*1.7,y+h/2+f*2.4),skia.Paint(Color4f=skia.Color4f(0,0,.01,.62*a),AntiAlias=True,MaskFilter=blur(f*.95)))
    c.drawRect(R(f),gold(x-w/2,y-h/2-f,x+w/2,y+h/2+f,a)); c.drawRect(R(f*.60),P("#5E3A0C",.55*a,max(1.,f*.13))); c.drawRect(R(f*.24),P("#3A2206",.85*a)); c.drawRect(R(0),P("#101A36",a))
    if fl: c.save(); c.clipRect(R(0),skia.ClipOp.kIntersect,True); c.translate(x,y); fl(c,w,h); c.restore()
    else: c.drawImageRect(pic20(q),R(0),SP,skia.Paint(AntiAlias=True,Alphaf=a))
    if glass: c.drawRect(R(0),lin(x-w/2,y-h/2,x+w*.30,y+h/2,(("#FFFFFF",0),("#FFFFFF",1)),0.) if False else skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(x-w/2,y-h/2),(x+w*.2,y+h/2)],[skia.Color4f(1,1,1,glass*1.5*a).toColor(),skia.Color4f(1,1,1,0).toColor(),skia.Color4f(1,1,1,glass*.7*a).toColor(),skia.Color4f(1,1,1,0).toColor()],[0,.42,.46,.72])))
    if dim>0: c.drawRect(R(f),P("#04060E",dim*a))
    if name: ns=ns or max(12.,h*.115); plate(c,name,x,y+h/2+f+ns*1.02,ns,a*(1-.75*dim),mx=w+f*2+ns*1.2)
def named(q,h,ns):
    """the full name if it fits below the flag, otherwise the short one"""
    f=FULL20(q); return f if tw(f,ns,800)+ns*.9<=h*asp(q)+2*(h*.052+3.2)+ns*1.2 else PLN(q)
_HG={}
def hang(n):
    """where the flags of room n hang: country -> (x, y, height, size of the name)"""
    if n in _HG: return _HG[n]
    R=D20.rows(n); f_=D20.ROOMS[n][2]; o={}
    if n<8:
        x0,y0,x1,y1=70.,104.,1850.,FL20-34; m=len(R); h=330.
        while 1:
            ns=max(17.,h*.118); fr=h*.052+3.2; gx=h*.13+14; eh=h+2*fr+ns*1.85; gy=8+h*.06
            if m*eh+(m-1)*gy<=y1-y0 and all(sum(asp(q) for q in r)*h+2*fr*len(r)+gx*(len(r)-1)<=x1-x0 for r in R): break
            h-=1.
        g=(y1-y0-m*eh)/(m+1)
        for j,r in enumerate(R):
            y=y0+g+(eh+g)*j+fr+h/2 if g>gy else y0+(y1-y0-m*eh-(m-1)*gy)/2+(eh+gy)*j+fr+h/2; W_=sum(asp(q) for q in r)*h+2*fr*len(r); gg=min((x1-x0-W_)/(len(r)+.6),h*.62); x=960-(W_+gg*(len(r)-1))/2
            for q in r: w=asp(q)*h; o[q]=(x+fr+w/2,y,h,ns); x+=w+2*fr+gg
    else:
        x0,y0,x1,y1=(40.,88.,1880.,908.) if n==8 else (16.,90.,1904.,924.); k=len(R[0]); m=len(R); cw,ch=(x1-x0)/k,(y1-y0)/m
        for j,r in enumerate(R):
            for i,q in enumerate(r): ns=17. if n==8 else 10.5; h=min((cw-(30 if n==8 else 17))/asp(q),ch-(62 if n==8 else 30.)); o[q]=(x0+(i+.5)*cw+((k-len(r))*cw/2),y0+(j+.5)*ch-(ns*.95 if n==8 else ns*.82),h,ns)
    _HG[n]=o; return o
def motif(g,n):
    """a quiet pattern on the wall that fits the room"""
    p=P("#FFFFFF",.050,2.4); q=P("#FFFFFF",.050)
    if n==3: [g.drawLine(x,0,x+1000,1000,p) for x in range(-1000,1960,64)]; return
    if n==6: [g.drawRect(skia.Rect.MakeXYWH(x,0,38,1000),P("#FFFFFF",.028)) for x in range(0,1960,76)]; return
    st_=96 if n!=9 else 80
    for j,y in enumerate(range(20,1000,st_)):
        for x in range(-20,1980,st_*2):
            X=x+(j%2)*st_
            if n in(1,0): g.drawPath(skia.Path().moveTo(X,y-26).lineTo(X+18,y).lineTo(X,y+26).lineTo(X-18,y).close(),p)
            elif n==2: g.drawCircle(X,y,11,p); [g.drawLine(X+17*math.cos(a),y+17*math.sin(a),X+27*math.cos(a),y+27*math.sin(a),p) for a in np.arange(8)*PI/4]
            elif n in(4,8): z=skia.Path(); [(z.lineTo if i else z.moveTo)(X+(22 if i%2==0 else 9)*math.sin(i*PI/5),y-(22 if i%2==0 else 9)*math.cos(i*PI/5)) for i in range(10)]; z.close(); g.drawPath(z,q)
            elif n==5: g.drawRect(skia.Rect.MakeXYWH(X-5,y-22,10,44),q); g.drawRect(skia.Rect.MakeXYWH(X-22,y-5,17,10),q); g.drawRect(skia.Rect.MakeXYWH(X+5,y-5,17,10),q)
            elif n==7: g.drawOval(skia.Rect.MakeXYWH(X-13,y-4,26,20),q); [g.drawCircle(X+a,y+b,5.6,q) for a,b in((-16,-8),(-6,-17),(6,-17),(16,-8))]
            else: g.drawCircle(X,y,20,p); g.drawOval(skia.Rect.MakeXYWH(X-9,y-20,18,40),p); g.drawLine(X-20,y,X+20,y,p)
def wall(g,n,fl,things):
    """wall, things on the wall, floor with their reflection"""
    a,b=WALL[n]; g.drawRect(skia.Rect.MakeWH(1920,1080),skia.Paint(Shader=rad(960,330,1250,((a,1,0),(mixk(a,b,.55),1,.55),(b,1,1))))); motif(g,n); things(g)
    g.drawRect(skia.Rect.MakeXYWH(0,0,1920,76),P(b,.72)); g.drawRect(skia.Rect.MakeXYWH(0,76,1920,7),gold(0,76,0,83)); g.drawRect(skia.Rect.MakeXYWH(0,83,1920,5),P("#000000",.30))
    g.drawRect(skia.Rect.MakeXYWH(0,fl-24,1920,24),lin(0,fl-24,0,fl,(("#5A3820",0),("#2C190C",1)))); g.drawRect(skia.Rect.MakeXYWH(0,fl-26,1920,3),gold(0,fl-26,0,fl-23))
    g.drawRect(skia.Rect.MakeLTRB(0,fl,1920,1080),lin(0,fl,0,1080,(("#6B4428",0),("#4A2C17",.45),("#2B180B",1))))
    g.save(); g.clipRect(skia.Rect.MakeLTRB(0,fl,1920,1080))
    for i in range(-16,17): g.drawLine(960+i*92,fl,960+i*205,1080,P("#1A0D05",.42,2.2))
    y=fl; k=0
    while y<1080:
        d=10+k*7; [g.drawLine(960+(i+.5*(k%2))*(92+113*(y-fl)/(1080-fl)),y,960+(i+.5*(k%2))*(92+113*(y-fl)/(1080-fl)),y+d,P("#1A0D05",.0)) for i in range(1)]; y+=d; k+=1
    im=g.makeImageSnapshot() if hasattr(g,"makeImageSnapshot") else None; g.restore()
    for x in(330,960,1590): g.drawOval(skia.Rect.MakeXYWH(x-330,fl+10,660,(1080-fl)*.72),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeRadial((x,fl+10+(1080-fl)*.36),330,[C4("#FFC98A",.15),C4("#FFC98A",0)],[0,1])))
def vign(c,a=.42): c.drawRect(skia.Rect.MakeWH(1920,1080),skia.Paint(Shader=rad(960,500,1260,(("#000000",0.,0),("#000000",0.,.62),("#000000",a,1)))))
def dark(c,a,spots=(),col=(.01,.012,.04)):
    """everything gets dark except a few round spots (x, y, radius, how bright)"""
    if a<=0: return
    c.saveLayer(skia.Rect.MakeWH(1920,1080),None); c.drawRect(skia.Rect.MakeWH(1920,1080),skia.Paint(Color4f=skia.Color4f(*col,a)))
    for x,y,r,k in spots: c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kDstOut,Shader=skia.GradientShader.MakeRadial((x,y),r,[skia.Color4f(0,0,0,k).toColor(),skia.Color4f(0,0,0,k).toColor(),skia.Color4f(0,0,0,0).toColor()],[0,.72,1])))
    c.restore()
def siren(c,t,a):
    """the alarm: red and blue light goes round"""
    if a<=0: return
    for i,(x,col) in enumerate(((0,"#FF2436"),(1920,"#2A55FF"))): k=max(0.,math.sin(t*9.+i*PI)); c.drawRect(skia.Rect.MakeWH(1920,1080),skia.Paint(BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeRadial((x,120),1500,[C4(col,.50*k*a),C4(col,.14*k*a),C4(col,0)],[0,.45,1])))
def clock20(c,t,t0,t1,X,Y,R):
    """the clock of a room counts seconds"""
    if t<t0-.35 or t>t1+.9: return
    z=min(t1-t0,max(0.,t1-t)); v=z/(t1-t0); d=int(math.ceil(z-1e-4)); k=pop(t,t0-.35,.3,.25); hot=z<=5.; col=RED if hot else GOLD; e=1+(.20 if hot else .07)*math.exp(-7*((t0-t)%1. if False else (t-t0)%1.))*(t0<=t<t1); c.save(); c.translate(X,Y); c.scale(k,k); c.drawCircle(3,6,R*1.16,P("#02040A",.45)); c.drawCircle(0,0,R*1.15,gold(-R,-R,R,R)); c.drawCircle(0,0,R*1.02,P("#0B1230")); c.drawCircle(0,0,R*.86,P("#FFFFFF",.13,R*.15)); c.drawArc(skia.Rect.MakeLTRB(-R*.86,-R*.86,R*.86,R*.86),-90,-360*v,False,P(col,1,R*.15))
    for i in range(12): q=i*PI/6; c.drawCircle(R*.66*math.sin(q),-R*.66*math.cos(q),R*.022,P("#FFFFFF",.35))
    text(c,str(d),0,R*.34*e,R*.94*e,"#FFFFFF" if not hot else "#FFB3BA",1,900); c.restore()
def bubl(c,tx,x,y,sz,a=1.,g=1.,col="#15204A",bg="#FFFFFF",side=1):
    """a speech bubble beside the one who speaks; the tip at x,y points to the left (side 1) or to the right (-1)"""
    if g<=0 or a<=0: return
    L=tx.split("|"); w=max(tw(q,sz,800) for q in L)+sz*1.3; h=sz*1.20*len(L)+sz*.66; c.save(); c.translate(x,y); c.scale(g,g); X=sz*.55 if side>0 else -sz*.55-w; rr(c,X+4,-h/2+7,w,h,sz*.6,"#02040F",.40*a); c.drawPath(skia.Path().moveTo(side*sz*.62,-sz*.42).lineTo(0,0).lineTo(side*sz*.62,sz*.42).close(),P(bg,a)); rr(c,X,-h/2,w,h,sz*.6,bg,a); [text(c,q,X+w/2,-h/2+sz*1.13+i*sz*1.20,sz,col,a,800) for i,q in enumerate(L)]; c.restore()
def bubu(c,tx,x,y,sz,a=1.,g=1.,col="#15204A",bg="#FFFFFF",lim=(20.,1900.)):
    """a speech bubble below the one who speaks; the tip at x,y points up"""
    if g<=0 or a<=0: return
    L=tx.split("|"); w=max(tw(q,sz,800) for q in L)+sz*1.3; h=sz*1.20*len(L)+sz*.66; c.save(); c.translate(x,y); c.scale(g,g); X=min(max(-w/2,lim[0]-x),lim[1]-x-w); Y=sz*.55; rr(c,X+4,Y+7,w,h,sz*.6,"#02040F",.40*a); c.drawPath(skia.Path().moveTo(-sz*.42,sz*.62).lineTo(0,0).lineTo(sz*.42,sz*.62).close(),P(bg,a)); rr(c,X,Y,w,h,sz*.6,bg,a); [text(c,q,X+w/2,Y+sz*1.13+i*sz*1.20,sz,col,a,800) for i,q in enumerate(L)]; c.restore()
BG20=dict(G=("#FFE2BF","#4A1E08"),M=("#DDEBFF","#10235C"),B=("#2A1236","#FFE0B8"))
# --- hats (drawn in the same coordinates as gut and mth)
def cap(c,x,y,h,t,jump=0.):
    """the cap of the guard"""
    c.save(); c.translate(x,y-h*jump); b=math.sin(t*5.2)*.012; c.scale(h*(1+b),h*(1-b)); c.rotate(2.2*math.sin(t*2.6)); z=skia.Path().moveTo(-.235,-.800).cubicTo(-.33,-.97,-.24,-1.04,0,-1.05).cubicTo(.24,-1.04,.33,-.97,.235,-.800).close(); c.drawPath(z,lin(0,-1.05,0,-.8,(("#3E5AA8",0),("#223A7C",1)))); c.drawPath(z,P("#0B1638",.8,.014)); c.drawRect(skia.Rect.MakeLTRB(-.238,-.855,.238,-.795),P("#101B42")); c.drawPath(skia.Path().moveTo(-.235,-.800).quadTo(0,-.700,.235,-.800).quadTo(0,-.765,-.235,-.800).close(),P("#05091A")); c.drawRect(skia.Rect.MakeLTRB(-.238,-.835,.238,-.818),P("#FFC83D"))
    s_=skia.Path(); [(s_.lineTo if i else s_.moveTo)((.062 if i%2==0 else .026)*math.sin(i*PI/5),-.935-(.062 if i%2==0 else .026)*math.cos(i*PI/5)) for i in range(10)]; s_.close(); c.drawPath(s_,P("#FFC83D")); c.restore()
def deer(c,x,y,h,t,jump=0.,a=1.,lift=0.,rot=0.):
    """the hat of a detective; lift: it is taken off"""
    c.save(); c.translate(x,y-h*jump); b=math.sin(t*4.1+1)*.008; c.scale(h*(1+b),h*(1-b)); c.rotate(1.4*math.sin(t*2.1+1)); c.translate(lift*.35,-lift*.45); c.rotate(rot); z=skia.Path().moveTo(-.29,-.885).cubicTo(-.28,-1.10,-.13,-1.15,0,-1.15).cubicTo(.13,-1.15,.28,-1.10,.29,-.885).close(); c.drawPath(z,lin(0,-1.15,0,-.88,(("#F0D9A8",0),("#C79A5C",1)),a)); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); [c.drawLine(u,-1.2,u,-.85,P("#7A5228",.55*a,.012)) for u in np.arange(-.28,.30,.07)]; [c.drawLine(-.4,u,.4,u,P("#7A5228",.50*a,.012)) for u in np.arange(-1.14,-.86,.06)]; c.restore(); c.drawPath(z,P("#3E260F",.9*a,.016))
    for sg in(-1,1): c.drawPath(skia.Path().moveTo(sg*.16,-.90).quadTo(sg*.42,-.93,sg*.47,-.835).quadTo(sg*.33,-.845,sg*.17,-.855).close(),P("#D9B071",a)); c.drawPath(skia.Path().moveTo(sg*.16,-.90).quadTo(sg*.42,-.93,sg*.47,-.835).quadTo(sg*.33,-.845,sg*.17,-.855).close(),P("#3E260F",.9*a,.013)); c.drawPath(skia.Path().moveTo(0,-1.15).lineTo(sg*.075,-1.205).lineTo(sg*.062,-1.12).close(),P("#5E3D1C",a))
    c.restore()
def brush(c,x,y,h,rot=0.,col="#0B57B7",a=1.):
    """a paint brush, the tip at x,y"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(h,h); c.drawRoundRect(skia.Rect.MakeXYWH(-.030,-1.,.060,.66),.03,.03,lin(-.03,0,.03,0,(("#E9B872",0),("#B5793A",1)),a)); c.drawRect(skia.Rect.MakeXYWH(-.052,-.37,.104,.14),lin(-.05,0,.05,0,(("#8C98B4",0),("#F4F8FF",.45),("#A9B5CF",1)),a)); c.drawPath(skia.Path().moveTo(-.052,-.23).cubicTo(-.09,-.12,-.05,-.03,0,0).cubicTo(.05,-.03,.09,-.12,.052,-.23).close(),P(col,a)); c.restore()
def paper(c,x,y,w,h,rot=0.,a=1.,col="#FFF7E4"):
    c.save(); c.translate(x,y); c.rotate(rot); c.drawRect(skia.Rect.MakeXYWH(-w/2+6,-h/2+10,w,h),skia.Paint(Color4f=skia.Color4f(0,0,0,.45*a),AntiAlias=True,MaskFilter=blur(8))); c.drawRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),P(col,a)); c.restore()
def ransom(c,L,x,y,sz,t,t0,step=.035,seed=4):
    """a letter glued together from cut-out characters, one after the other"""
    rg=random.Random(seed); C=("#FF5D5D","#FFD23F","#3BCEAC","#4D94FF","#FFFFFF","#15204A","#F49AC2","#B7F07A"); n=0
    for j,ln in enumerate(L):
        W_=sum((tw(k,sz,900)+sz*.30 if k!=" " else sz*.42) for k in ln); X=x-W_/2
        for k in ln:
            if k==" ": X+=sz*.42; continue
            m=tw(k,sz,900)+sz*.30; r=rg.uniform(-9,9); q=rg.choice(C); dy=rg.uniform(-5,5); g=pop(t,t0+n*step,.12,.4); n+=1
            if g>0: c.save(); c.translate(X+m/2,y+j*sz*1.42+dy); c.rotate(r); c.scale(g,g); rr(c,-m/2+1+2,-sz*.60+4,m-3,sz*1.16,4,"#000000",.35); rr(c,-m/2+1,-sz*.60,m-3,sz*1.16,4,q); text(c,k,0,sz*.335,sz,"#FFFFFF" if q in("#15204A","#FF5D5D","#4D94FF") else "#15204A",1,900); c.restore()
            X+=m
