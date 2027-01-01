"""s139: outlines slide over a Mercator map and keep their true size on the globe, so they shrink on the way to the equator.
python3 en/b3/maps.py DATA   draws the map (tex/mercator.png) from the outlines of world-countries (ODbL)"""
import sys,os,json,math,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
my=lambda la: np.degrees(np.log(np.tan(np.pi/4+np.radians(np.clip(la,-85,85))/2)))      # latitude -> height on the map, in degrees of the equator
MW,TOPY,BOTY=6144,172.,-78.; PX=MW/360.
def base(src):
    import skia; h=int((TOPY-BOTY)*PX); q=skia.Surface(MW,h); c=q.getCanvas(); c.clear(skia.Color(14,44,92)); A=[json.load(open(f)) for f in glob.glob(src+"/*.geo.json")]
    for w,col in ((9,skia.Color(36,92,150)),(0,skia.Color(58,104,140))):
        for g in A:
            for f in g["features"]:
                G=f.get("geometry")
                if not G: continue
                P_=G["coordinates"] if G["type"]=="MultiPolygon" else [G["coordinates"]]
                for p in P_:
                    a=np.array([x[:2] for x in p[0]],float); X=(a[:,0]+180)*PX; Y=(TOPY-my(a[:,1]))*PX; k=skia.Path(); k.addPoly([skia.Point(float(x),float(y)) for x,y in zip(X,Y)],True); pa=skia.Paint(AntiAlias=True,Color=col)
                    if w: pa.setStyle(skia.Paint.kStroke_Style); pa.setStrokeWidth(w*2); pa.setStrokeJoin(skia.Paint.kRound_Join)
                    c.drawPath(k,pa)
                    if not w: c.drawPath(k,skia.Paint(AntiAlias=True,Color=skia.Color(24,62,104),Style=skia.Paint.kStroke_Style,StrokeWidth=1.6))
    f=os.path.dirname(os.path.abspath(__file__))+"/tex/mercator.png"; q.makeImageSnapshot().save(f,skia.kPNG); print(f,MW,h)
if __name__=="__main__": base(sys.argv[1]); sys.exit()
from tall import *
AFR=[q for q in REG["Africa"]]+["eh"]
class Lie(Short):
    L=(("m1",.22),("m2",.95),("m3",1.35),("m4",1.15),("m5",1.35),("m6",.75)); COL=("#07142E","#0E2C5C","#1A4A80"); KEY=3
    def build(s):
        F.SH is None and F.shape("zaf",0,0,1,0,0); S_=F.SH; C3={c["cca2"].lower():c["cca3"].lower() for c in json.load(open(os.environ["S"]+"/dl/world-countries/package/countries.json"))} if "S" in os.environ else {}; s.base=load(WT+"mercator.png"); s.R_={}
        for k,l0,b0,big in(("grl",-41.,72.,40),("swe",16.5,62.5,30),("mdg",46.7,-19.,3),("rus",97.,62.,160)): r=[np.array(q,float) for q in sorted(S_[k],key=len)[-big:]]; r=[np.stack([np.where(q[:,0]<-20,q[:,0]+360,q[:,0]),q[:,1]],1) if k=="rus" else q for q in r]; s.R_[k]=(r,l0,b0)
        # Africa, every country in its flag, drawn once
        k=18.; x0,x1,y0,y1=-26.,60.,my(38.5),my(-36.); q=surf(int((x1-x0)*k),int((y0-y1)*k)); c=q.getCanvas(); s.af=(x0,y0,k); al=skia.Path()
        for a in AFR:
            if a=="eh": code="esh"
            else: code=C3[a]
            if code not in S_: print("no outline",a); continue
            p=skia.Path(); [p.addPoly([skia.Point(float((x-x0)*k),float((y0-my(y))*k)) for x,y in r],True) for r in S_[code]]; r=max(S_[code],key=len); pm=skia.Path(); pm.addPoly([skia.Point(float((x-x0)*k),float((y0-my(y))*k)) for x,y in r],True); b=pm.getBounds(); H=max(b.width(),b.height())/2*1.02; cx,cy=b.centerX(),b.centerY(); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True)
            if a=="eh": c.drawPaint(P("#C9B26A"))
            else: c.drawImageRect(F.fl(a),skia.Rect.MakeLTRB(cx-H,cy-H,cx+H,cy+H),SP)
            c.restore(); c.drawPath(p,P("#FFFFFF",.9,2.2)); al.addPath(p)
        s.aim=q.makeImageSnapshot(); s.apath=al
        A=s.AT; s.t1=s.at("m2","slide",-.05); s.t2=s.z("m3")+1.0; s.t3=s.z("m5")+1.0
        # camera: middle (longitude, height), pixels per degree
        K=[(-.5,10.,44.,3.02),(.25,10.,44.,3.06),(A["m2"]-.15,-12.,62.,6.1),(A["m2"]+.6,-12.,62.,6.12),(s.t1+1.3,-3.,36.,6.9),(A["m3"]-.35,0.,28.,7.4),(A["m3"]+.45,31.,44.,8.6),(s.t2+.1,31.,44.,8.6),(s.t2+1.35,40.,-17.,27.),(A["m5"]-.25,40.,-17.,27.),(A["m5"]+.65,86.,61.,5.05),(s.t3+.1,86.,61.,5.05),(s.t3+1.5,24.,2.,10.2),(s.END+1,24.,2.,10.2)]; T=[k[0] for k in K]; s.cf=[pchip(T,[k[1] for k in K]),pchip(T,[k[2] for k in K]),pchip(T,[math.log(k[3]) for k in K])]
    def cam(s,t): return float(s.cf[0](t)),float(s.cf[1](t)),math.exp(float(s.cf[2](t)))
    def move(s,k,u,lo1,la1):
        """outline after a part u of the way from its home to (lo1,la1), as on a globe; longitude and height on the map"""
        r,l0,b0=s.R_[k]; b=math.radians(lerp(b0,la1,u)-b0); out=[]; l1=lerp(l0,lo1,u)
        for q in r:
            lo,la=np.radians(q[:,0]-l0),np.radians(q[:,1]); x,y,z=np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la); x,z=x*math.cos(b)-z*math.sin(b),x*math.sin(b)+z*math.cos(b); out.append((np.degrees(np.arctan2(y,x))+l1,my(np.degrees(np.arcsin(np.clip(z,-1,1))))))
        return out
    def draw(s,c,t):
        A=s.AT; X,Y,k=s.cam(t); cy=980.; PXx=lambda lo: 540+(lo-X)*k; PYy=lambda h: cy-(h-Y)*k; c.drawRect(skia.Rect.MakeWH(1080,1920),P("#0E2C5C"))
        for w in(-360,0,360):
            r=skia.Rect.MakeLTRB(PXx(-180+w),PYy(TOPY),PXx(180+w),PYy(BOTY))
            if r.right()>0 and r.left()<1080: c.drawImageRect(s.base,r,SP)
        for g in(-60,-40,-20,0,20,40,60,70,80): y=PYy(float(my(g))); c.drawLine(0,y,1080,y,P("#FFD75A" if g==0 else "#FFFFFF",.55 if g==0 else .10,4 if g==0 else 2))
        for g in range(-180,361,20): x=PXx(g); 0<x<1080 and c.drawLine(x,0,x,1920,P("#FFFFFF",.08,2))
        x0,y0,q=s.af; im=s.aim; dst=skia.Rect.MakeXYWH(PXx(x0),PYy(y0),im.width()/q*k,im.height()/q*k); glow=lambda a: .5+.5*math.sin(t*5)
        afa=max(1-sm(t,A["m3"]-.1,.5),sm(t,A["m5"]-.1,.5)); afa>0 and c.drawImageRect(im,dst,SP,skia.Paint(Alphaf=afa))
        def shape(key,fl_,u,lo1,la1,al=1.,lift=0.):
            if al<=0: return None
            P_=skia.Path(); [P_.addPoly([skia.Point(float(PXx(a)),float(PYy(b))) for a,b in zip(x,y)],True) for x,y in s.move(key,u,lo1,la1)]; b=P_.getBounds(); c.save(); al<1 and c.saveLayerAlpha(None,int(255*al)); h=26*math.sin(PI*min(1,max(0,lift))) if lift else 0.
            if h>1: c.save(); c.translate(h*.6,h); c.drawPath(P_,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(0,0,.05,.45),MaskFilter=blur(12))); c.restore(); c.translate(0,-h*.6)
            H=max(b.width(),b.height())/2; c.save(); c.clipPath(P_,skia.ClipOp.kIntersect,True); V=b.height()/2 if key=="rus" else H; c.drawImageRect(F.fl(fl_),skia.Rect.MakeLTRB(b.centerX()-H,b.centerY()-V,b.centerX()+H,b.centerY()+V),SP); c.restore(); c.drawPath(P_,P("#FFFFFF",1,4)); al<1 and c.restore(); c.restore(); return b
        ease=lambda a,d: sm(t,a,d)
        # Greenland: first its size on the map, laid over Africa
        g0=s.at("m2","looks",-.05); g1=s.at("m2","Africa",.35); gu=sm(t,g0,.75); go=sm(t,g0,.2)*(1-sm(t,g1,.3))
        if go>0:
            P_=skia.Path(); [P_.addPoly([skia.Point(float(PXx(a_)),float(PYy(b_))) for a_,b_ in zip(x,y)],True) for x,y in s.move("grl",0.,0,0)]; c.save(); c.translate(lerp(0,(18.+41.)*k,gu),lerp(0,(108.-4.)*k,gu)); c.drawPath(P_,P("#FF5A5F",.42*go)); q_=P("#FFFFFF",go,6); q_.setPathEffect(skia.DashPathEffect.Make([22,14],t*40)); c.drawPath(P_,q_); c.restore()
        u=ease(s.t1,1.55); ga=1-sm(t,A["m3"]-.1,.4); b=shape("grl","gl",u,19.,7.,ga,u)
        # Sweden and Madagascar
        u2=ease(s.t2,1.25); sa=sm(t,A["m3"]+.35,.4)*(1-sm(t,A["m5"]-.25,.3)); bm=shape("mdg","mg",0.,0,0,sa); bs=shape("swe","se",u2,33.5,-19.,sa,u2)
        # Russia
        u3=ease(s.t3,1.45); ra=sm(t,A["m5"]+.35,.4); br=shape("rus","ru",u3,21.,4.,ra*(1-.0*u3),u3)
        # dark strip behind the words
        g_=skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,560)],[skia.Color4f(.02,.05,.14,.92).toColor(),skia.Color4f(.02,.05,.14,.80).toColor(),skia.Color4f(.02,.05,.14,0).toColor()],[0,.62,1])); c.drawRect(skia.Rect.MakeWH(1080,560),g_)
        tg=lambda x,y,x_,t0,t1,col="#FFFFFF",sz=56: s.label(c,min(900,max(180,x)),y,t,t0,t1,x_,sz,col)
        li=1+.16*math.exp(-max(0,t-s.at("m1","lying"))*9)*(t>s.at("m1","lying")); c.save(); c.translate(540,300); c.scale(li,li); c.translate(-540,-300); s.title(c,1-sm(t,A["m2"]+.9,.25),"Your map is","LYING",col="#FF8A80"); c.restore()
        m3=A["m3"]; m5=A["m5"]; z=s.at("m2","shrinks",.1); s.title(c,sm(t,z,.25)*(1-sm(t,m3-.1,.2)),"Greenland is","14 × smaller"); s.title(c,sm(t,s.at("m2","Greenland",1.05),.25)*(1-sm(t,z-.05,.2)),"Greenland =","Africa ?"); s.title(c,sm(t,m3+.1,.2)*(1-sm(t,A["m4"]-.05,.2)),"Which one is","bigger?"); s.title(c,sm(t,A["m4"]+.05,.2)*(1-sm(t,m5-.1,.2)),"Madagascar is","30% bigger"); s.title(c,sm(t,m5+.1,.2)*(1-sm(t,A["m6"]-.05,.2)),"Russia or","all of Africa?"); s.title(c,sm(t,A["m6"]+.05,.2),"Africa is almost","twice as big")
        b and (tg(b.centerX(),b.bottom()+46 if t<s.t1 else b.centerY()+0,"Greenland",A["m2"]-.3,m3-.1) if t<s.t1+.2 else None); tg(PXx(18),PYy(-38)+44,"Africa",s.at("m2","Africa",-.1),m3-.1,YEL)
        if bs: tg(bs.centerX(),bs.top()-44,"Sweden",s.at("m3","Sweden",-.05),m5-.2); nz=sm(t,s.t2,.9); tg(lerp(bm.left()-190,bm.centerX(),nz),lerp(bm.centerY(),bm.bottom()+46,nz),"Madagascar",s.at("m3","Madagascar",-.05),m5-.2,YEL); tg(bs.centerX()-50,bs.bottom()+124,"450,000 km²",s.t2+1.5,m5-.2,"#FFFFFF",46); tg(bm.centerX()+20,bm.bottom()+124,"587,000 km²",s.t2+1.6,m5-.2,YEL,46)
        if br and t<s.t3+.2: tg(br.centerX(),br.top()-44,"Russia",s.at("m5","Russia",-.05),s.t3+.2); tg(PXx(18),PYy(-38)+44,"Africa",s.at("m5","Africa",-.05),s.t3+.2,YEL)
        if t>s.t3+1.2: tg(540,1500,"Africa  30.4 million km²",s.t3+1.4,99,YEL,54); tg(540,1596,"Russia  17.1 million km²",s.t3+1.55,99,"#FFFFFF",54)
        for z in(s.z("m3"),s.z("m5")):      # time to guess
            v=(t-z)/1.0; 0<v<1 and (rr(c,240,382,600,12,6,"#FFFFFF",.25),rr(c,240,382,600*(1-v),12,6,YEL,1))
    def sounds(s):
        E=[]
        for a,d in((s.t1,1.5),(s.t2,1.2),(s.t3,1.4)): E+=[(a+d*i/14,"mar",s.note(a,82-2.2*i),.34,i/14-.5) for i in range(15)]+[(a+d+.05,"thud",62.,.9,0.)]
        for a in(s.z("m3"),s.z("m5")): E+=[(a+.33*i,"tick",1500.,.5,0.) for i in range(3)]
        for a in(s.AT["m4"],s.AT["m6"]): E+=[(a+.1*i,"bell",s.note(a,72+4*i),.30,0.) for i in range(4)]
        return E
    def track(s,out): s.UI=[(.05,"whoosh"),(s.t1-.1,"whoosh"),(s.AT["m3"]-.2,"whoosh"),(s.t2-.1,"whoosh"),(s.AT["m5"]-.2,"whoosh"),(s.t3-.1,"whoosh")]; return super(March,s).track(out)
    def bed(s,n):
        b=lambda *v: [(a+.01,q) for a,q in v]; k=[(0,.7)]
        for z,a in((s.z("m3"),s.AT["m4"]),(s.z("m5"),s.AT["m6"])): k+=[(z-.02,.7),(z,0.),(a-.02,0.),(a,.9)]
        return s.music(n,dict(pluck=b((0,.9)),bass=b((0,.85)),pad=b((0,.5)),kick=k,hat=[(a,q*.14) for a,q in k],fast=[(a,.35 if q>.6 else 0.) for a,q in k],rise=[(s.t2-.9,s.AT["m4"],.5),(s.t3-.9,s.AT["m6"],.6)]),[(s.AT["m4"],.7),(s.AT["m6"],1.)])
