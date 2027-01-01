"""Single Shorts with the planet engine (1080x1920 units, drawn at 1440x2560, 60 pictures a second).
python3 en/b3/tall.py NAME cut | look T1,T2,… [COLS] [TILE] | video | audio | meta
s137 every country in one planet, s138 400 times the land and only 20 times as wide, s139 the map that lies"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from march import *
import look as LK
SEA_="#0B2A55"
def take(d,k,src,tx,D,sp=1.):
    """a recording goes into the folder of the Short, together with the moment of every letter"""
    os.makedirs(d+"/audio",exist_ok=True); subprocess.check_call(["ffmpeg","-v","error","-y","-i",src+".mp3"]+(["-af",f"atempo={sp}"] if sp!=1 else [])+["-b:a","192k",f"{d}/audio/{k}.mp3"]); D[k]=round(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{d}/audio/{k}.mp3"])),3)
    j=json.load(open(src+".json")); json.dump({a:(v if a=="characters" else [round(z/sp,3) for z in v]) for a,v in j.items()},open(f"{d}/audio/{k}.json","w"))
class Short(March):
    COL=("#0A1236","#1B2A78","#4A2F9A"); L=(); TAIL=.5; KEY=0
    def __init__(s,name):
        s.nm=name; d=MH+"/../"+name; T=json.load(open(d+"/times.json")); s.AT,s.DUR,s.END,s.T=T["AT"],T["DUR"],T["END"],T; s.SHOTS=[("s",0.,T["END"])]; Flat.__init__(s,d); s.W_,s.H_=1080,1920; s.W,s.H=1080,1920; s.PALE=s.COL; s._j={}; s.build()
    def build(s): pass
    def at(s,k,ph,off=0.):
        """the moment when these words of line k begin"""
        if k not in s._j: j=json.load(open(f"{s.d}/audio/{k}.json")); s._j[k]=("".join(j["characters"]),j["character_start_times_seconds"],j["character_end_times_seconds"])
        x,a,_=s._j[k]; return s.AT[k]+a[x.index(ph)]+off
    def z(s,k): return s.AT[k]+s.DUR[k]
    @classmethod
    def cut(cl,name):
        """L: (line, pause after it) in order; the recordings are in $WORK/march/out"""
        d=MH+"/../"+name; SC=dict(json.load(open(OUT+"../rec/script.json"))); D={}; AT={}; t=.12
        for k,gap in cl.L: take(d,k,OUT+k,SC[k],D); AT[k]=round(t,3); t+=D[k]+gap
        T=dict(AT=AT,DUR=D,END=round(t*60)/60); json.dump(T,open(d+"/times.json","w"),indent=0); json.dump([[k,SC[k]] for k,_ in cl.L],open(d+"/script.json","w"),indent=0); print(name,T)
    def title(s,c,a,l1,l2,l3="",y=210,col=YEL):
        if a<=0: return
        text(c,l1,540,y,fit(l1,72,800,980),"#FFFFFF",a,800,out=10); text(c,l2,540,y+110,fit(l2,120,800,980),col,a,800,out=14); l3 and text(c,l3,540,y+192,fit(l3,72,800,980),"#FFFFFF",a,800,out=10)
    def label(s,c,x,y,t,t0,t1,s_,sz=60,col=YEL):
        g=pop(t,t0,.28)*(1-sm(t,t1-.2,.2))
        if g>0: c.save(); c.translate(x,y); c.scale(g,g); F.tag(c,s_,0,sz*.34,sz,col); c.restore()
    def music(s,n,L,hits): x=tune.tune(s.total,2.,L,hits,key=lambda t: s.KEY)[:n]; x=np.pad(x,((0,n-len(x)),(0,0))); g=.050/max(1e-6,float(np.sqrt((x**2).mean()))); return np.tanh(x*g*2.6)/2.6
    def note(s,t,m): return 440*2**((min([q+12*o for q in tune.CH[int(t/2.)%4][:5] for o in(-2,-1,0,1,2,3)],key=lambda z:abs(z-m))-69)/12)
def water():
    if not hasattr(water,"im"): rg=np.random.default_rng(5); w=np.zeros((64,128,4),np.uint8); n=rg.normal(0,1,(64,128)); n=(n+np.roll(n,1,0)+np.roll(n,1,1)+np.roll(n,-1,0)+np.roll(n,-1,1))/3; w[...,0]=np.clip(24+7*n,0,255); w[...,1]=np.clip(92+11*n,0,255); w[...,2]=np.clip(186+12*n,0,255); w[...,3]=255; water.im=skia.Image.fromarray(w,skia.kRGBA_8888_ColorType)
    return water.im
# ================= s137: all countries in one planet ==============================
class Clump(Short):
    """loops: the last picture is the first one"""
    L=(("a1",.25),("a2",1.15),("a3",.75),("a4",1.55),("a5",.35)); R0=330.; CY_=890.; FL=.95
    def build(s):
        L=sorted(F.LA,key=lambda z:-z["a"]); rg=np.random.default_rng(4); n=len(L); s.tS=s.at("a1","stick",-.15); P_=rg.permutation(n); s._ga=[(z["c"],z["d"],.16+1.25*(P_[i]/n),s.tS+2.0*(i/n)**.75,rg.uniform(0,2*PI),rg.uniform(.5,1.1)*(1 if i%2 else -1),z["a"]) for i,z in enumerate(L)]; s._gs=sum(z["a"] for z in L)
    def draw(s,c,t):
        A=s.AT; a2,a3,a4,a5=(A[k] for k in("a2","a3","a4","a5")); cy=s.CY_; R0=s.R0; s.sky(c,t,t*26); q,qh=F.pic("quilt",1),F.pic("quilt_h",1); wat=s.at("a4","water",.10); G=2.05; lon=lambda: .35+.10*(t-s.END)-1.9*(1-sm(t,a4,a5-a4))*(t>a3); hello=s.at("a5","Hello")
        # the Earth loses its land
        if t<s.tS+.7:
            wu=sm(t,.25,1.3); R=R0*(1-sm(t,s.tS-.1,.7)); rr_=max(.5,R); earth(c,540,cy,rr_,.35+.10*t,.22,1.05,1.,(.30,.55,1.,.55)); wu>0 and R>1 and globe(c,water(),540,cy,rr_,.35+.10*t,.22,0,None,0,1.05,.5,(0,0,0,0),(.30,.55,1.,.55),wu); R>20 and face(c,540,cy,R,(0,.9*sm(t,.2,.3)*(1-sm(t,1.6,.3))),lerp(1.,-.5,sm(t,.3,.5)),1. if 1.95<t<2.06 else 0.,1+.25*math.exp(-max(0,t-.2)*2)*(t>.2),0,.7*sm(t,.2,.15)*(1-sm(t,1.0,.3)))
            rg=np.random.default_rng(8)
            for i in range(120):
                a=s.tS-.1+.6*rg.random(); u=t-a; an=rg.uniform(0,2*PI); sp=rg.uniform(160,620)
                if 0<u<.8: c.drawCircle(540+math.cos(an)*(R0*.55*(1-u)+sp*u*.5),cy+math.sin(an)*(R0*.55*(1-u)+sp*u*.5)+900*u*u,rg.uniform(4,12),P("#58BBFF",.9*(1-u/.8)))
        got=sum(z[6] for z in s._ga if z[3]+s.FL<=t)/s._gs; grow=math.sqrt(max(0.,got)); ml=sm(t,a3-.15,.6)*(1-sm(t,a4,.7)); zo=sm(t,a4+.05,.9); wt=sm(t,wat,G); Rq=lerp(270.*lerp(1,235/270,ml),R0*6522/12742.,zo)*grow; Re=Rq*lerp(1,12742/6522.,wt); cx=lerp(540,283,ml); nb=sum(1 for z in s._ga if 0<t-z[3]-s.FL<.12); Re*=1+.006*min(5,nb); spin=.45*max(0,t-s.tS)
        if Re>4:
            if wt<1: globe(c,q,cx,cy,Re,spin,.12,0,qh,.10,1.05,.85,(0,0,0,0),(.3,.55,1.,.35*wt))
            if wt>0:
                c.save(); yl=cy+Re*(1.12-2.3*wt); X=range(0,1090,16); w_=lambda x: yl+13*math.sin(x*.021+t*9)+7*math.sin(x*.047-t*6); p=skia.Path().moveTo(0,1920).lineTo(0,yl); [p.lineTo(x,w_(x)) for x in X]; p.lineTo(1080,1920).close(); wt<1 and c.clipPath(p,skia.ClipOp.kIntersect,True); earth(c,cx,cy,Re,lon(),.22,1.05,1.,(.30,.55,1.,.55*wt)); c.restore()
                if wt<1: c.save(); c.clipPath(skia.Path().addCircle(cx,cy,Re),skia.ClipOp.kIntersect,True); p2=skia.Path().moveTo(0,w_(0)); [p2.lineTo(x,w_(x)) for x in X]; c.drawPath(p2,P("#E6F6FF",.95,10)); c.restore()
            fa=sm(t,a2-.45,.35)
            if fa>0: bl=1. if ((t%3.2)<.12) else 0.; wet=sm(t,wat+.15,.35)*(1-sm(t,a5-.3,.35)); face(c,cx,cy,Re,(.9,.05) if a3<t<a4 else (0,.9) if a4<t<wat+.3 else (0,0),lerp(1.,-.2,wet) if t<a5 else 1.,max(bl,wet*.9*(t<a5-.3)),1+.15*(a4<t<a5),0,max(.8*(0<t-s.at("a3","Almost")<1.0)*abs(math.sin(t*9)),.9*(0<t-hello<.5)),al=fa,blush=.5*sm(t,a5,.3)*(1-sm(t,s.END-.35,.3)))
        for i,(k,d,a,b,g,w_,_) in enumerate(s._ga):      # all the balls
            if a<t<b+s.FL: o=e(t,a,.8); v=min(1,max(0,(t-b)/s.FL)); r=lerp(R0*.9,500+90*w_,o)*(1-v**2.2); an=g+w_*(.9*t+2.4*v); R=max(9.,d/2*270/3261.)*min(1,.3+o)*(1+.25*(1-v)); x,y=540+math.cos(an)*r*.92,cy+math.sin(an)*r*1.28; F.flag(c,F.fl(k),x,y,R,.10*math.sin(t*3+i)+an*.0,0,.2); R>14 and face(c,x,y,R,(0,0),.8,1. if (t+i*.37)%3.3<.1 else 0.,1.1,0,.5*(t<a+.5))
        # words
        s.title(c,(1-sm(t,a3-.1,.25)) if t<a4 else sm(t,s.END-.28,.25),"All 195 countries","in ONE planet","How big is it?")
        o=(1-sm(t,a3+.02,.25))
        if t>a2 and o>0:
            for i,(k,n,ph) in enumerate((("moon","like the Moon","Like the Moon"),("mars","like Mars","like Mars"),("earth","like the Earth","like the Earth"))):
                g=pop(t,s.at("a2",ph),.28)*o
                if g>0:
                    y=1300+122*i; r=(28,40,54)[i]*g; rr(c,150,y-54,780,108,54,"#0A1030",.62*g)
                    if k=="earth": earth(c,350,y,r,.3)
                    else: w,h=F.wd(k); globe(c,w,350,y,r,0,.1,0,h,.08,1.05,.1)
                    c.drawCircle(222,y,36*g,P(YEL)); text(c,"ABC"[i],222,y+17,48,"#0A1030",g,800); text(c,n,440,y+20,58,"#FFFFFF",g,800,"l")
            z=s.z("a2"); u=(t-z)/1.05; 0<u<1 and (rr(c,240,1240,600,10,5,"#FFFFFF",.25),rr(c,240,1240,600*(1-u),10,5,YEL,1))
        a=sm(t,a3-.1,.3)*(1-sm(t,a4+.05,.3))
        if a>0:
            u=e(t,a3-.12,.7)-sm(t,a4,.5); x=lerp(1500,795,u); R=235*6779/6522; w,h=F.wd("mars"); globe(c,w,x,cy,R,.2+.05*t,.15,0,h,.13,1.05,.1); face(c,x,cy,R,(-.9,0),.8,0,1.15,0,.4*(t<a3+.9)); s.title(c,a,"almost as big as","MARS",col="#FF9A6B"); text(c,"195 countries",cx,cy+330,52,"#FFFFFF",a,800,out=7); text(c,"6,522 km",cx,cy+396,58,YEL,a,800,out=7); text(c,"Mars",x,cy+330,52,"#FFFFFF",a,800,out=7); text(c,"6,779 km",x,cy+396,58,YEL,a,800,out=7)
        a=sm(t,wat-.1,.2)*(1-sm(t,a5-.15,.25))
        if a>0:
            rg=np.random.default_rng(2)
            for i in range(130): ph=rg.random(); an=rg.uniform(0,2*PI); v=(t*1.1+ph)%1.; r=Re*(1+1.0*(1-v)); c.drawCircle(cx+math.cos(an)*r,cy+math.sin(an)*r,rg.uniform(5,13)*(.5+v*.5),P("#58BBFF",.85*a*min(1,v*4)))
            s.title(c,a,"Now add","WATER",col="#8FD3FF")
        s.title(c,sm(t,hello-.15,.2)*(1-sm(t,s.END-.30,.2)),"Hello,","EARTH!",col="#8FF0B4")
    def sounds(s):
        E=[]; m0=52
        for i,z in enumerate(s._ga): t=z[3]+s.FL; E.append((t,"mar",s.note(t,54+30*i/195),.10+.25*(z[1]/2333),(i%9)/4.5-1))
        E+=[(z[2],"tick" if i%3 else "soft",900.+5*i,.10,(i%7)/3.5-1) for i,z in enumerate(s._ga)]; a3=s.at("a3","Mars"); E+=[(s.z("a2")+.33*i,"tick",1500.,.5,0.) for i in range(3)]+[(a3+.1*i,"bell",s.note(a3,74+4*i),.30,0.) for i in range(3)]; w=s.at("a4","water"); rg=np.random.default_rng(1); E+=[(float(x),"soft",float(f),.17,float(p)) for x,f,p in zip(rg.uniform(w,s.AT["a5"],100),rg.uniform(380,1500,100),rg.uniform(-.8,.8,100))]; h=s.at("a5","Hello"); return E+[(h+.09*i,"bell",s.note(h,70+4*i),.30,0.) for i in range(5)]
    def track(s,out): s.UI=[(.12,"whoosh"),(s.tS,"whoosh"),(s.at("a3","Mars",-.45),"whoosh"),(s.at("a4","water"),"whoosh")]; return super(March,s).track(out)
    def bed(s,n):
        b=lambda *v: [(a+.01,q) for a,q in v]; z2,a3,a4,a5=s.z("a2"),s.AT["a3"],s.AT["a4"],s.at("a5","Hello"); k=[(0,.8),(s.AT["a2"]-.01,.8),(s.AT["a2"],.45),(z2-.02,.45),(z2,0.),(a3-.02,0.),(a3,.9),(a4-.02,.9),(a4,.3),(a5-.02,.3),(a5,1.)]; return s.music(n,dict(pluck=b((0,1.),(s.AT["a2"],.6),(a3,1.),(a4,.5),(a5,1.)),bass=b((0,.9),(s.AT["a2"],.5),(a3,1.),(a4,.5),(a5,1.)),pad=b((0,.5),(a4,1.2),(a5,.6)),kick=k,hat=[(a,q*.14) for a,q in k],fast=[(a,.35 if q>.7 else 0.) for a,q in k],rise=[(s.tS-.3,s.tS+2.4,.4),(a4,a5,.8)]),[(a3,.7),(a5,1.)])
from ends import earth
# ================= s138: 400 times the land, 20 times as wide ======================
class Twenty(Short):
    L=(("b1",.30),("b2",1.15),("b3",1.55),("b4",1.0)); COL=("#0C1434","#16386E","#1F7A8C"); RB=380.; CY_=860.; KEY=2; N=20
    def build(s):
        F.shape("zaf",0,0,1,0,0) if F.SH is None else None; S_=F.SH; S_["rus"]=[[[x+360 if x<0 else x,y] for x,y in r] for r in S_["rus"]]; s.k=1000/9300.; s.p={k:F.shape(k,0,0,1.,l,b,big=g) for k,l,b,g in(("rus",98.,64.,12),("che",8.2,46.8,1))}; s.roll=s.at("b2","Roll",.15); s.cnt=s.at("b3","twenty",-.05); s.DD=s.RB*2/20.35
    def land(s,c,k,key,cx,cy,sc,tilt,al=1.):
        p=s.p[key]; b=p.getBounds(); H=max(b.width(),b.height())/2; ox,oy=(b.left()+b.right())/2,(b.top()+b.bottom())/2; c.save(); al<1 and c.saveLayerAlpha(None,int(255*al)); c.translate(cx,cy)
        for i in range(int(26*math.sin(tilt)*min(1,sc*40)),0,-2): c.save(); c.translate(0,i*1.3); c.scale(sc,sc*math.cos(tilt)); c.translate(-ox,-oy); c.drawPath(p,P("#6B4226" if i>8 else "#3F8E3A")); c.restore()
        c.scale(sc,sc*math.cos(tilt)); c.translate(-ox,-oy); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); V=b.height()/2 if key=="rus" else H; c.drawImageRect(F.fl(k),skia.Rect.MakeLTRB(ox-H,oy-V,ox+H,oy+V),SP); c.restore(); c.drawPath(p,P("#FFFFFF",1,3./sc)); al<1 and c.restore(); c.restore()
    def draw(s,c,t):
        A=s.AT; b2,b3,b4=A["b2"],A["b3"],A["b4"]; cy=s.CY_; R=s.RB; ru=Item("ru","flag",1,""); ch=Item("ch","flag",1,""); s.sky(c,t,t*30); r=s.roll; u=sm(t,r,.85); k0=s.k; D=s.DD
        # flat countries, then balls
        if u<1:
            til=.9*sm(t,.3,1.)*(1-u); q=1-u; s.land(c,"ru","rus",540,lerp(780,cy,u),k0*(1-.55*u),til,min(1,q*2)); s.land(c,"ch","che",540,lerp(1250,1330,u),k0*lerp(1,1.,u),til,min(1,q*2))
        if u>.45: z=sm(t,r+.4,.5); bk=1-.72*sm(t,s.at("b4","twenty times"),.9); g=z*(1+.10*math.exp(-max(0,t-r-.9)*7)*math.cos(max(0,t-r-.9)*26)); s.ball(c,ru,540,cy,R*lerp(.45,1,g),1.,.03*math.sin(t*2),((0,.9) if t<b3 or b3+.2<t<b4 else (0,0)),1.,1. if t%3.4<.11 else 0.,1.1,.9*(0<t-s.at("b3","Only")<.5),0.,bk)
        row=t>s.cnt; y0=cy+R+62
        if u>.45 and not row: z=sm(t,r+.4,.4); s.ball(c,ch,540,1330,D/2*z*1.0,1.,.2*math.sin(t*3),(0,-.9),1.)
        # labels
        a=(1-sm(t,r-.1,.25)); le=a*pop(t,-.3,.3)
        if le>.02: c.save(); c.translate(820,1235); c.scale(le,le); c.drawLine(-262,16,-60,0,P(CY,1,5)); c.drawCircle(0,0,104,P("#0A1030",.92)); c.drawCircle(0,0,104,P(CY,1,6)); s.land(c,"ch","che",0,0,.50,0.); c.restore(); c.drawCircle(540,1250,34,P(CY,a,5))
        text(c,"Russia",540,530,80,"#FFFFFF",a,800,out=10); text(c,"Switzerland",820,1420,60,"#FFFFFF",a,800,out=8); g=pop(t,s.at("b1","four hundred"),.3)*(1-sm(t,b2-.05,.2)); g>0 and (c.save(),c.translate(540,1090),c.scale(g,g),F.tag(c,"400 × the land",0,24,76,YEL),c.restore())
        if t<b3: s.title(c,1-sm(t,b2-.1,.2),"Same math, two countries","400 × the land" if 0 else "Russia or 400 ×","") if 0 else None
        s.title(c,1-sm(t,b3-.05,.2),"400 × the land","How many","times as wide?")
        # the guess
        o=1-sm(t,b3,.25); q0=s.at("b2","How many",.3)
        if t>q0 and o>0:
            for i,n in enumerate(("400 ×","100 ×","20 ×")): g=pop(t,q0+.28*i,.28)*o; c.save(); c.translate(540+(i-1)*310,1480); c.scale(g,g); rr(c,-138,-62,276,124,62,"#0A1030",.75); rr(c,-138,-62,276,124,62,YEL,1,4); text(c,n,0,24,66,"#FFFFFF",1,800); c.restore()
            z=s.z("b2"); v=(t-z)/1.05; 0<v<1 and (rr(c,240,1394,600,10,5,"#FFFFFF",.25),rr(c,240,1394,600*(1-v),10,5,YEL,1))
        # twenty in a row, then twenty rows
        if row:
            n=min(s.N,int((t-s.cnt)/.065)+1); x0=540-R; g4=s.at("b4","twenty times"); jn=sm(t,b4-.05,.35); rows=1 if t<g4 else min(s.N,1+int((t-g4)/.055)); w=R*2/s.N; fl=F.fl("ch")
            for j in range(rows-1,-1,-1):
                for i in range(n if j==0 else s.N):
                    v=pop(t,(s.cnt+.065*i) if j==0 else (g4+.055*j),.16); x,y=x0+w*(i+.5),lerp(y0,cy+R-w/2,jn)-w*j
                    if j==0 and rows==1: s.ball(c,ch,x,y,w/2*v,1.,0.,(0,-.9),1.)
                    elif j==0: h=w*.5*.94; c.drawImageRect(fl,skia.Rect.MakeLTRB(x-h,y-h,x+h,y+h),SP)
                    else: h=w*.5*.94*v; c.drawImageRect(fl,skia.Rect.MakeLTRB(x-h,y-h,x+h,y+h),SP)
            d=sm(t,s.cnt,.3)*(rows<2); d>0 and (F.dash(c,x0,cy,x0,y0+40,CY,d),F.dash(c,x0+2*R,cy,x0+2*R,y0+40,CY,d)); s.title(c,sm(t,b3,.2)*(1-sm(t,b4-.05,.2)),"Only",f"{n} ×"); f4=s.at("b4","four hundred"); s.title(c,sm(t,b4,.2),"20 × 20 =","400" if t>f4 else "?"); text(c,f"{n}",540,y0+120,90,YEL,(rows<2)*sm(t,s.cnt,.1),800,out=10)
            b_=sm(t,f4+.3,.3); text(c,"400 × the land, 20 × as wide",540,1480,58,"#FFFFFF",b_,800,out=8)
    def sounds(s):
        c0=s.cnt; E=[(c0+.065*i,"mar",440*2**((57+i-69)/12),.42,i/10-1) for i in range(20)]; g=s.at("b4","twenty times"); E+=[(g+.055*j,"mar",440*2**((60+j-69)/12),.30,0.) for j in range(1,20)]; f=s.at("b4","four hundred"); return E+[(f+.08*i,"bell",s.note(f,72+4*i),.32,0.) for i in range(4)]+[(s.z("b2")+.33*i,"tick",1500.,.5,0.) for i in range(3)]+[(s.roll+.8,"thud",60.,.8,0.)]
    def track(s,out): s.UI=[(.05,"whoosh"),(s.at("b1","four hundred"),"pop"),(s.roll-.1,"whoosh")]; return super(March,s).track(out)
    def bed(s,n):
        b=lambda *v: [(a+.01,q) for a,q in v]; z2,b3=s.z("b2"),s.AT["b3"]; k=[(0,.7),(z2-.02,.7),(z2,0.),(b3-.02,0.),(b3,.9)]; return s.music(n,dict(pluck=b((0,.9),(b3,1.)),bass=b((0,.8),(b3,1.)),pad=b((0,.5)),kick=k,hat=[(a,q*.14) for a,q in k],fast=[(a,.35 if q>.8 else 0.) for a,q in k],rise=[(z2,b3,.5)]),[(b3,.8)])
REG_={"s137":Clump,"s138":Twenty}
if __name__=="__main__":
    n=sys.argv.pop(1)
    if n=="s139": import maps; REG_[n]=maps.Lie
    if sys.argv[1]=="cut": REG_[n].cut(n)
    elif sys.argv[1]=="meta": import tallmeta; tallmeta.meta(n)
    else: REG_[n](n).cli()
