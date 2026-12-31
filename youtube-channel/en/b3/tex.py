"""Textures for the 3D Shorts, drawn with skia: fabrics, wood, wallpaper, bread, chocolate … (everything is generated, no stock pictures)"""
import skia,math,random,sys,os; import numpy as np
D=os.path.dirname(os.path.abspath(__file__))+"/tex/"
C=lambda h,a=1.: skia.Color4f(int(h[1:3],16)/255,int(h[3:5],16)/255,int(h[5:7],16)/255,a)
P=lambda h,a=1.,st=0: skia.Paint(Color4f=C(h,a),AntiAlias=True,Style=skia.Paint.kStroke_Style if st else skia.Paint.kFill_Style,StrokeWidth=st,StrokeCap=skia.Paint.kRound_Cap)
def save(s,n): s.makeImageSnapshot().save(D+n+".png",skia.kPNG)
def star(c,x,y,r,p,k=5,a0=-90,q=.42):
    q_=skia.Path(); q_.addPoly([skia.Point(x+(r if i%2==0 else r*q)*math.cos(math.radians(a0+i*180/k)),y+(r if i%2==0 else r*q)*math.sin(math.radians(a0+i*180/k))) for i in range(2*k)],True); c.drawPath(q_,p)
def noise(w,h,cells,seed,oct_=4):
    """smooth noise 0..1 that repeats at the edges"""
    r=np.random.default_rng(seed); o=np.zeros((h,w)); amp=1.; tot=0
    for k in range(oct_):
        n=cells*2**k; g=r.random((n,n)); y=np.arange(h)/h*n; x=np.arange(w)/w*n; i=y.astype(int); j=x.astype(int); u=(y-i)[:,None]; v=(x-j)[None]; u=u*u*(3-2*u); v=v*v*(3-2*v); G=lambda a,b:g[(i+a)%n][:,(j+b)%n]
        o+=amp*((G(0,0)*(1-v)+G(0,1)*v)*(1-u)+(G(1,0)*(1-v)+G(1,1)*v)*u); tot+=amp; amp*=.5
    return o/tot
def arr(a,n): im=skia.Image.fromarray(np.dstack([np.clip(a,0,255).astype(np.uint8),np.full(a.shape[:2],255,np.uint8)]).copy(),skia.kRGBA_8888_ColorType); im.save(D+n+".png",skia.kPNG)
def fabrics():
    """six quilt patches side by side, with seams and stitches"""
    Q=640; s=skia.Surface(Q*6,Q); c=s.getCanvas(); base=("#E8483F","#F6A733","#FBE3B4","#2FA58F","#2B6FD0","#6A3FA8")
    for k,b in enumerate(base):
        c.save(); c.translate(Q*k,0); c.clipRect(skia.Rect.MakeWH(Q,Q)); c.drawRect(skia.Rect.MakeWH(Q,Q),P(b))
        if k==0: [[c.drawCircle(80+160*i+(80 if j%2 else 0),80+160*j,26,P("#FFF1DA")) for i in range(-1,5)] for j in range(4)]
        if k==1: [c.drawLine(-100+80*i,-20,-100+80*i+0,Q+20,P("#FFF1DA" if i%2 else "#D9761B",1,22 if i%2 else 14)) for i in range(12)]
        if k==2: [[star(c,107+213*i,107+213*j,52,P("#E8483F" if (i+j)%2 else "#2B6FD0")) for i in range(3)] for j in range(3)]
        if k==3:
            for i in range(9): c.drawRect(skia.Rect.MakeXYWH(i*80-20,0,40,Q),P("#1C7C6C",.55)); c.drawRect(skia.Rect.MakeXYWH(0,i*80-20,Q,40),P("#1C7C6C",.55))
            for i in range(8): c.drawLine(i*80+40,0,i*80+40,Q,P("#C9F2E4",.8,5)); c.drawLine(0,i*80+40,Q,i*80+40,P("#C9F2E4",.8,5))
        if k==4: [[star(c,80+160*i+(80 if j%2 else 0),80+160*j,40,P("#FFFFFF"),4,-90,.32) for i in range(-1,5)] for j in range(4)]
        if k==5:
            for i in range(4):
                for j in range(4):
                    x,y=80+160*i,80+160*j; [c.drawCircle(x+26*math.cos(a*math.tau/5-1.57),y+26*math.sin(a*math.tau/5-1.57),19,P("#F7B8D8")) for a in range(5)]; c.drawCircle(x,y,15,P("#FFD34D"))
        for i in range(16):      # stitches just inside the seam
            z=i*Q/16+8
            for (x0,y0,x1,y1) in((z,30,z+24,30),(z,Q-30,z+24,Q-30),(30,z,30,z+24),(Q-30,z,Q-30,z+24)): c.drawLine(x0,y0,x1,y1,P("#FFFFFF",.75,6))
        c.drawRect(skia.Rect.MakeXYWH(3,3,Q-6,Q-6),P("#000000",.28,10)); c.restore()
    a=np.array(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType))[...,:3].astype(float); h,w=a.shape[:2]; yy,xx=np.mgrid[:h,:w]; weave=.965+.035*np.sin(xx*math.tau/8)*np.sin(yy*math.tau/8); n=noise(w,h,8,3)[...,None]; arr(a*weave[...,None]*(.90+.16*n),"quilt")
def wood(n,c0,c1,seed,w=2048,h=512,knots=3):
    r=np.random.default_rng(seed); yy,xx=np.mgrid[:h,:w].astype(float); d=np.zeros((h,w))
    for _ in range(knots): x0,y0=r.random()*w,r.random()*h; dx=(xx-x0+w/2)%w-w/2; dy=(yy-y0+h/2)%h-h/2; d+=34*np.exp(-((dx/170)**2+(dy/44)**2))
    f=noise(w,h,3,seed+1,3); g=.5+.5*np.sin((yy+60*f+d)*math.tau/38); fine=noise(w,h,4,seed+2,2); st=np.repeat(np.random.default_rng(seed+3).random((h,w//32)),32,1); q=(.55*g+.25*fine+.20*st)[...,None]
    a=np.array([int(c0[i:i+2],16) for i in(1,3,5)])*(1-q)+np.array([int(c1[i:i+2],16) for i in(1,3,5)])*q; arr(a,n)
def paper(n,base,dot,seed=1,Q=1024):
    s=skia.Surface(Q,Q); c=s.getCanvas(); c.clear(C(base)); [[star(c,64+128*i+(64 if j%2 else 0),64+128*j,20,P(dot),4,-90,.3) if (i+j)%2 else c.drawCircle(64+128*i+(64 if j%2 else 0),64+128*j,7,P(dot)) for i in range(-1,9)] for j in range(8)]; save(s,n)
def tiles(n,a,b,line,Q=1024,k=4,seed=4):
    s=skia.Surface(Q,Q); c=s.getCanvas(); c.clear(C(line)); q=Q/k; [[rr(c,i*q+5,j*q+5,q-10,q-10,14,b if (i+j)%2 else a) for i in range(k)] for j in range(k)]; x=np.array(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType))[...,:3].astype(float); arr(x*(.92+.13*noise(Q,Q,5,seed)[...,None]),n)
def rr(c,x,y,w,h,r,h_,a=1.): c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r,P(h_,a))
def crumb(n,base,hole,seed,Q=768,m=900,big=9):
    """bread and cake inside: small pores"""
    r=np.random.default_rng(seed); s=skia.Surface(Q,Q); c=s.getCanvas(); c.clear(C(base))
    for _ in range(m):
        x,y,q=r.random()*Q,r.random()*Q,2+r.random()**3*big
        for dx in(-Q,0,Q):
            for dy in(-Q,0,Q): c.save(); c.translate(x+dx,y+dy); c.rotate(r.random()*0+x%90); c.scale(1.5,1); c.drawCircle(0,0,q,P(hole,.55)); c.drawCircle(q*.2,q*.25,q*.7,P(hole,.6)); c.restore()
    x=np.array(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType))[...,:3].astype(float); arr(x*(.92+.14*noise(Q,Q,7,seed+1)[...,None]),n)
def pizza(n,Q=1600,seed=7,pep=((0,0),)):
    """pizza from above: sauce edge, molten cheese, pepperoni, basil, olives (radius 1 = picture edge)"""
    r=np.random.default_rng(seed); s=skia.Surface(Q,Q); c=s.getCanvas(); c.clear(C("#C98A45")); R=Q/2; c.drawCircle(R,R,R*.93,P("#C8401F")); b=skia.Paint(AntiAlias=True)
    q=skia.Path(); [(q.moveTo if i==0 else q.lineTo)(R+R*(.885+.022*math.sin(9*a)+.014*math.sin(17*a+1))*math.cos(a),R+R*(.885+.022*math.sin(9*a)+.014*math.sin(17*a+1))*math.sin(a)) for i,a in enumerate(np.linspace(0,math.tau,240))]; c.drawPath(q,P("#F3C04E"))
    for _ in range(170):
        a,d=r.random()*math.tau,R*.84*math.sqrt(r.random()); x,y,z=R+d*math.cos(a),R+d*math.sin(a),12+r.random()*46; p=P(("#FFE08A","#FFD36B","#E9A63A","#D98A2C")[int(r.random()*4)],.34); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,7)); c.save(); c.translate(x,y); c.rotate(r.random()*180); c.scale(1.5,1); c.drawCircle(0,0,z,p); c.restore()
    for (px,py) in pep:
        x,y=R+px*R,R-py*R; p=P("#6E1D0C",.5); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9)); c.drawCircle(x+4,y+7,R*.118,p); c.drawCircle(x,y,R*.112,P("#B5341D")); c.drawCircle(x,y,R*.098,P("#D24A2B")); [c.drawCircle(x+R*.07*math.sqrt(r.random())*math.cos(t),y+R*.07*math.sqrt(r.random())*math.sin(t),R*.012*(1+r.random()),P(("#E87B56","#A92F19")[int(r.random()*2)],.8)) for t in r.random(12)*math.tau]
    for _ in range(26):
        a,d=r.random()*math.tau,R*.80*math.sqrt(r.random()); c.save(); c.translate(R+d*math.cos(a),R+d*math.sin(a)); c.rotate(r.random()*360); l=skia.Path(); w=R*.052; l.moveTo(-w,0); l.quadTo(0,-w*.8,w,0); l.quadTo(0,w*.8,-w,0); c.drawPath(l,P("#2F7D32")); c.drawLine(-w*.8,0,w*.8,0,P("#79B65A",.9,3)); c.restore()
    save(s,n)
def bagel(n,W=2048,H=1024,seed=11):
    """crust of a bagel: x runs around the ring, y around the tube (0 = outside, 1/4 = top, 1/2 = hole side, 3/4 = bottom)"""
    y=(np.arange(H)/H)[:,None]; q=(.5+.5*np.cos((y-.25)*2*np.pi)); q=np.clip(q+.35*(noise(W,H,6,seed)-.5)+.16*(noise(W,H,24,seed+1,3)-.5),0,1)[...,None]; L=[np.array([int(c[i:i+2],16) for i in(1,3,5)],float) for c in("#E9C48C","#D79A4F","#B06421")]; a=np.where(q<.55,L[0]*(1-q/.55)+L[1]*(q/.55),L[1]*(1-(q-.55)/.45)+L[2]*((q-.55)/.45)); arr(a[::-1],n)
def cheese(n,base="#FFB820",dark="#D27A08",light="#FFDC74",seed=21,Q=1024,m=13,big=62):
    """cheese: smooth yellow with round holes, shaded so that they look deep; repeats at the edges"""
    r=np.random.default_rng(seed); s=skia.Surface(Q,Q); c=s.getCanvas(); c.clear(C(base)); O=[]
    for _ in range(4000):
        if len(O)>=m: break
        x,y,q=r.random()*Q,r.random()*Q,14+big*r.random()**2
        if any(math.hypot((x-u+Q/2)%Q-Q/2,(y-v+Q/2)%Q-Q/2)<q+w+26 for u,v,w in O): continue
        O.append((x,y,q))
        for dx in(-Q,0,Q):
            for dy in(-Q,0,Q):
                X,Y=x+dx,y+dy; c.drawCircle(X+q*.05,Y+q*.07,q*1.05,P(light)); p=skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeRadial(skia.Point(X+q*.28,Y+q*.34),q*1.35,[C(base),C(dark)],[.10,1.])); c.drawCircle(X,Y,q,p)
    x=np.array(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType))[...,:3].astype(float); arr(x*(.95+.09*noise(Q,Q,5,seed)[...,None]),n)
def shingles(n,cols=("#B5523B","#A8452F","#C2604A","#9C3E2B"),line="#5E2016",Q=1024,k=6,seed=31):
    """roof tiles in rows, rounded at the lower end"""
    r=np.random.default_rng(seed); s=skia.Surface(Q,Q); c=s.getCanvas(); c.clear(C(line)); q=Q/k
    for j in range(k,-2,-1):
        for i in range(-1,k+1):
            x=(i+(.5 if j%2 else 0))*q; y=j*q; h=cols[int(np.random.default_rng(seed+(i%k)*7+(j%k)*131).random()*len(cols))]; c.save(); b=skia.Path(); b.addRoundRect(skia.Rect.MakeXYWH(x+4,y-q*.6,q-8,q*1.62),q*.36,q*.36); g=skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([skia.Point(0,y),skia.Point(0,y+q*1.02)],[C(line),C(h),C(h)],[0.,.30,1.])); c.drawPath(b,P(line,1.,10)); c.drawPath(b,g); c.restore()
    x=np.array(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType))[...,:3].astype(float); arr(x*(.88+.22*noise(Q,Q,7,seed)[...,None]),n)
def earth(n,W=2048,H=1024):
    """globe: country outlines from Natural Earth (public domain), ocean and land in the colors of the room"""
    import json; s=skia.Surface(W,H); c=s.getCanvas(); g=skia.Paint(); g.setShader(skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,H)],[C("#1F5FBF"),C("#2F86E0"),C("#1F5FBF")])); c.drawPaint(g); p=skia.Path()
    for r in json.load(open(os.path.dirname(os.path.abspath(__file__))+"/earth.json")): p.moveTo(*((r[0][0]+180)/360*W,(90-r[0][1])/180*H)); [p.lineTo((x+180)/360*W,(90-y)/180*H) for x,y in r[1:]]; p.close()
    c.drawPath(p,P("#8FD0F5",.55,14)); c.drawPath(p,P("#58B368")); c.save(); c.clipPath(p,True)
    for y0,y1,h,a in((60,90,"#F4FAFF",.95),(-90,-62,"#F4FAFF",1.),(12,32,"#E3C878",.55),(-30,-18,"#E3C878",.35)): q=P(h,a); q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,26)); c.drawRect(skia.Rect.MakeLTRB(-80,(90-y1)/180*H,W+80,(90-y0)/180*H),q)
    c.restore(); x=np.array(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType))[...,:3].astype(float); arr(x*(.90+.18*noise(W,H,9,3)[...,None]),n)
if __name__=="__main__":
    os.makedirs(D,exist_ok=True); fabrics(); wood("floor","#6E4526","#A9713F",5); wood("oak","#B98A54","#E2BC85",9); wood("walnut","#4A2C1A","#7B4C2C",12); paper("wall","#24407A","#3E63AE"); tiles("tiles","#3C7C93","#5BA0B0","#DCEBEA"); paper("wall2","#7C3246","#9C4D60",seed=2); crumb("sponge","#F6DC9C","#DDB464",3); crumb("bread","#F3DFB4","#D9BA84",5,m=1300,big=12); bagel("bagel"); cheese("cheese"); cheese("cheese2","#FFD057","#E0962A","#FFEBA8",seed=5,m=16,big=44); shingles("shingle"); pizza("pizza",pep=[(.0,.52),(.48,.30),(.55,-.22),(.18,-.55),(-.32,-.50),(-.60,-.08),(-.42,.40),(.10,.06),(-.14,-.14)]); print(sorted(os.listdir(D))); earth("earth")
