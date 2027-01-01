"""x04, part 1: how the balls in the row live (sleep, wake up, hop, look), the row itself and its background. Part 2 (extras.py): what happens at the single countries. Part 3 (ends.py): opening and ending."""
from types import SimpleNamespace as NS_
from parade import *
import base as F
from extras import Extras
from ends import Ends
W,E_,Z_,AT,TS,CY,PI=F.W,F.E_,F.Z_,F.AT,F.TS,F.CY,math.pi
HOP=.40
PAL=[(0,("#0A0F2C","#1A1F5C","#3A2A7C"),("#4B3BC9","#B23E9A","#1E7FC9")),("b2",("#140A1E","#3A1434","#6E2A3A"),("#C2482A","#8E2F8A","#E0843F")),("jm",("#071325","#0F2C55","#1B5577"),("#1E9FC9","#3B5BD9","#2BC7A8")),("nl",("#0A0F2C","#1A1F5C","#3A2A7C"),("#4B3BC9","#B23E9A","#1E7FC9")),("d0",("#1A0F14","#46241E","#7E4A2C"),("#E08A3C","#B23E4A","#F0B060")),("kr",("#10102A","#2B2458","#5A4674"),("#C9A24B","#7A4BC9","#D98A5A")),("d4",("#07142A","#12305E","#2B5A8C"),("#3B8BE9","#6A4BD9","#2BC7C8")),("es",("#101024","#2A2450","#5E4A66"),("#C9A24B","#7A4BC9","#D9A05A")),("fr",("#060D30","#10247A","#2A4FC0"),("#3B6BF9","#7A4BD9","#2BA7E8")),("e1",("#04161F","#0C3B4A","#1E7A82"),("#2BC7C8","#3B8BD9","#6AE0C8")),("e2",("#0E1230","#26306E","#4A5AA0"),("#8FB2FF","#7A4BC9","#B0C8FF")),("mn",("#0D0B26","#2A1B5A","#5A2F84"),("#8A3BD9","#D94B9A","#3B5BE9")),("gl",("#04161F","#0B3350","#1E6A92"),("#2BA7D8","#3B6BD9","#5AD0E8")),("ar",("#17110E","#3E2A20","#6A4A34"),("#C98A4B","#8A5A3B","#E0A860")),("in",("#0A0F2C","#1A1F5C","#3A2A7C"),("#E0843F","#4B3BC9","#2BC78A")),("au",("#04161F","#0C3B4A","#1E7A82"),("#2BC7C8","#3B8BD9","#6AE0C8")),("cn",("#1A0A14","#4A1428","#8A2A34"),("#E0483F","#8A3B9A","#E0A03F")),("f5",("#05060F","#10122C","#241F4C"),("#4B3B89","#7A3E7A","#2E4F99")),("g4",("#070A18","#141A3C","#2A3260"),("#6B7BD9","#4B5BA9","#8FA0E9"))]
DROP=[("earth","mv","b2",300,330,.62,-.5),("mars","b2","km",250,300,.60,0),("jupiter","d0","rs",300,420,.62,0),("saturn","kr","np",230,210,.60,0),("saturn","d3","ph",250,250,.60,0),("saturn","es","th",240,240,.62,0),("neptune","fr","ke",250,280,.62,0),("uranus","e1","zm",250,290,.58,0),("saturn","e2","ve",230,250,.60,0),("uranus","au","br",250,290,.55,0),("earth","g4","sZ",250,150,.75,0)]
RING=[(1.30,1.62,"#D8C08A",.75),(1.64,1.98,"#B59A66",.85),(2.06,2.26,"#E6D3A4",.60)]
class Acts(Extras,Ends):
    def secs(s,k): return k if isinstance(k,(int,float)) else AT[k] if k in AT else TS[k]
    def tint(s,t):
        L=[(s.secs(k),a,b) for k,a,b in PAL]; i=max(j for j,q in enumerate(L) if q[0]<=t or j==0)
        if i==0: return L[0][1:]
        u=sm(t,L[i][0]-.3,2.6); mix_=lambda p,q: tuple("#"+"".join("%02X"%int(lerp_(int(x[n:n+2],16),int(y[n:n+2],16),u)) for n in(1,3,5)) for x,y in zip(p,q)); return mix_(L[i-1][1],L[i][1]),mix_(L[i-1][2],L[i][2])
    # ---- one ball ----
    def state(s,q,t,V,act):
        u=t-q.wake; d=NS_(y=0.,sq=1.,look=(0.,0.),mood=.25,blink=1.,big=1.,brow=0.,say=0.,yaw=0.,pitch=0.,ex=.46,roll=.035*math.sin(t*.9+q.seed),blush=0.,k=1.,al=1.)
        if u>=0:
            d.ex=.46+.54*e(t,q.wake,.16); v=u/HOP; d.blink=0. if u>.05 else 1.
            if v<1: d.y=.20*4*v*(1-v); d.sq=1+.06*math.sin(PI*v)
            else: z=u-HOP; d.sq=1-.13*math.exp(-z*9)*math.cos(z*27)
            d.mood=1.; d.say=.85*(1-sm(t,q.wake+.22,.3)); d.big=1+.18*math.exp(-u*2.5); d.roll=.045*math.sin(t*2.1+q.seed)*min(1,u)
            if u>.8 and ((t+q.seed)%(3.1+q.seed*.23))<.11: d.blink=1.
            if act and act[0] is not None:
                def to(a): 
                    if a is q or a.k not in V or q.k not in V: return (0.,0.)
                    dx=V[a.k][0]-V[q.k][0]; return (math.copysign(min(1.,.45+abs(dx)/900),dx),(V[a.k][1]-V[q.k][1])/max(60.,abs(dx))*.9)
                a,b,ta=act; w=sm(t,ta+.02*(q.seed%3),.22); p0,p1=to(b),to(a); d.look=(p0[0]+(p1[0]-p0[0])*w,p0[1]+(p1[1]-p0[1])*w); d.yaw=.22*d.look[0]
        for a,b,ch in q.ev:      # extra moods: (from, to, {name: value})
            w=min(sm(t,a,.22),1-sm(t,b,.25))
            if w>0:
                for n,v in ch.items():
                    if n=="hop": z=(t-a)/HOP; d.y+=(.16*v*4*z*(1-z) if 0<=z<1 else 0)
                    elif n=="shake": d.roll+=v*w*math.sin((t-a)*38)
                    elif n=="look": d.look=tuple(x+(y-x)*w for x,y in zip(d.look,v)); d.yaw=.22*d.look[0]
                    else: setattr(d,n,getattr(d,n)+(v-getattr(d,n))*w)
        return d
    def ball(s,c,q,x,R,d,refl=False):
        by=s.p.by; R=R*d.k; c.save(); c.translate(x,by-d.y*2*R); c.scale(1/math.sqrt(d.sq),d.sq)
        if q.kind in("flag","guest"): F.flag(c,F.fl(q.k),0,-R,R,d.roll,d.yaw*.6,.20+d.pitch,d.ex,1.,d.al)
        else: w,h=F.wd(q.k); p=POT.get(q.k,(0,0,0,0)); globe(c,w,0,-R,R,s.LON.get(q.k,0.)+d.yaw*.6,s.TILT.get(q.k,.10),s.ROLL.get(q.k,0.)+d.roll,h,min(.33,max(.03,HGT[q.k]*.55)),d.ex*1.05,.10,p,(0,0,0,0),d.al)
        if not refl and R>13: face(c,0,-R*(1.02 if q.kind=="moon" else 1.),R*(.90 if q.kind=="moon" else 1.),d.look,d.mood,d.blink,d.big,d.brow,d.say,d.yaw,d.pitch,d.blush,d.al,roll=d.roll)
        c.restore()
    LON=dict(mimas=-.15); TILT=dict(enceladus=.35,pluto=.06); ROLL=dict(enceladus=PI)
    # ---- the surface of the Earth, for the smallest ones ----
    def earth(s,c,t,pan,px,X):
        by=s.p.by; km=1920/px; k=min(1,max(0,math.log(km/4)/math.log(14))); top=F.mixc("#3E97EE","#1B4FA8",k); c.drawRect(skia.Rect.MakeWH(1920,by+10),grad(0,0,0,by,((top,1,0),("#8CCBFA",1,.55),("#E9F7FF",1,1)))); sx,sy=1560-pan*.004,170; c.drawCircle(sx,sy,520,skia.Paint(AntiAlias=True,Shader=rad(sx,sy,520,(("#FFF7D8",.85,0),("#FFF0C0",.28,.22),("#FFFFFF",0,1)))))
        for i in range(9): x=(i*330-pan*.05+70*math.sin(i*5))%2900-420; s.cloud(c,x,150+95*((i*7)%4),190+60*((i*3)%3),.80)
        for j,(amp,col,v,y0) in enumerate(((90,"#A9CDE6",.10,-26),(70,"#8DBDA6",.18,-12),(46,"#77B36C",.30,0))):
            p=skia.Path().moveTo(-10,by+8)
            for i in range(0,1960,20): z=(i+pan*v)*.0021*(1+.35*j); p.lineTo(i,by+y0-amp*(.42+.34*math.sin(z*2.1+j*2)+.18*math.sin(z*5.3+j)+.08*math.sin(z*11.7)))
            c.drawPath(p.lineTo(1940,by+8).close(),P(col))
        c.drawRect(skia.Rect.MakeLTRB(0,by-8,1920,1080),grad(0,by-8,0,1080,(("#8FCB68",1,0),("#5FA84C",1,.35),("#3C7F3A",1,1)))); N=s.N
        for k_,at_,dx in(("nyback","esb",-.55),("dubai","burj",.35)):
            m=s.ART[k_]; x=s.p.cx+(N[at_].x+dx-X)*px; w=m[0]*px
            if x+w/2>0 and x-w/2<1920 and w>40: im=F.art(k_); h=im.height()/m[2]*px; p=skia.Paint(AntiAlias=True); p.setAlphaf(.93); c.drawImageRect(im,skia.Rect.MakeXYWH(x-w/2,by-h+m[1]*px+2,w,h),SP,p)
    def clouds(s,c,t,px,X):
        """clouds at their real height, in front of the balls"""
        for i,(x,y,w) in enumerate(((-9,2.3,4.5),(8.5,1.9,3.4),(17,2.6,4.2),(24,2.0,3.2),(33,2.9,5.),(41,2.1,3.6),(50,3.1,5.2),(66,2.4,5.),(84,3.,6.))):
            W_=w*px; 
            if 110<W_<1500: s.cloud(c,s.p.cx+(x+.10*t%3-X)*px,s.p.by-y*px,W_,.92*sm(W_,110,90)*(1-sm(W_,900,600)))
    _cl=None
    def cloud(s,c,x,y,w,a=1.):
        if x+w<-50 or x-w>1970 or a<=0: return
        if Acts._cl is None:
            q=surf(900,420); g=q.getCanvas(); B=[(-250,60,90),(-130,10,130),(20,-40,165),(170,0,125),(270,55,85),(-40,70,120),(110,70,110)]
            for X,Y,r in B: g.drawCircle(450+X,230+Y+10,r,skia.Paint(Color4f=skia.Color4f(.66,.76,.90,1),AntiAlias=True,MaskFilter=blur(10)))
            for X,Y,r in B: g.drawCircle(450+X,230+Y-16,r*.95,skia.Paint(AntiAlias=True,MaskFilter=blur(12),Shader=rad(450+X-r*.2,230+Y-r*.5,r*1.5,(("#FFFFFF",1,0),("#FFFFFF",1,.5),("#FFFFFF",0,1)))))
            Acts._cl=q.makeImageSnapshot().withDefaultMipmaps()
        h=w*420/900; p=skia.Paint(AntiAlias=True); p.setAlphaf(a); c.drawImageRect(Acts._cl,skia.Rect.MakeXYWH(x-w/2,y-h/2,w,h),SP,p)
    # ---- the row ----
    def space(s,t): return sm(t,W("kn","We need",.25),1.7)      # 0: on the Earth, 1: in space
    def quake(s,t): return 6*math.exp(-max(0,t-AT["ru"]-.62)*5)*math.sin(t*70) if t>AT["ru"]+.6 else 0.
    def row(s,c,t):
        P_=s.p; by=P_.by; X,px,pan=P_.cam(t); m=s.space(t); sh=s.quake(t); c.save(); c.translate(0,sh)
        if m<1: s.earth(c,t,pan,px,X)
        if m>0:
            m<1 and c.saveLayerAlpha(None,int(255*m)); col,neb=s.tint(t); s.sky.draw(c,t,pan,col,neb); s.drops(c,t); floor(c,by,col=(F.mixc(col[2],"#8FA2FF",.25),F.mixc(col[1],"#05060F",.25),F.mixc(col[0],"#02030A",.5))); m<1 and c.restore()
        vis=P_.place(t); act=P_.active(t); s.V=V={q.k:(x,by-R,R) for q,x,R in vis}; D_={q.k:s.state(q,t,V,act) for q,_,_ in vis}; s.S=D_; s.px=px; s.X=X; B=[(q,x,R) for q,x,R in vis if q.kind!="tower"]
        if m>.02:      # mirror image in the floor
            r=skia.Rect.MakeLTRB(0,by,1920,by+170); p=skia.Paint(); p.setAlphaf(.36*m); c.saveLayer(r,p); c.clipRect(r); c.save(); c.translate(0,2*by+3); c.scale(1,-1)
            for q,x,R in B:
                if R>5: s.ball(c,q,x,R,D_[q.k],True)
            c.restore(); z=grad(0,by,0,by+165,(("#FFFFFF",1,0),("#FFFFFF",.35,.45),("#FFFFFF",0,1))); z.setBlendMode(skia.BlendMode.kDstIn); c.drawRect(skia.Rect.MakeLTRB(-20,by-20,1940,by+260),z); c.restore()
        for q,x,R in B: R>4 and shadow(c,x,by,R*D_[q.k].k,(.9 if m>.5 else .6)*D_[q.k].al,D_[q.k].y*2*R)
        for q,x,R in vis:
            if q.kind=="tower": k=s.ART[q.k]; im=F.art(q.k); w=k[0]*px; h=im.height()/k[2]*px; w>6 and c.drawImageRect(im,skia.Rect.MakeXYWH(x-w/2,by-h+k[1]*px,w,h),SP,skia.Paint(AntiAlias=True))
        m<1 and s.clouds(c,t,px,X); s.behind(c,t)
        for q,x,R in B: s.ball(c,q,x,R,D_[q.k])
        s.before(c,t)
        for q,x,R in vis: s.label(c,q,x,R,t,act,m)
        c.restore(); s.over(c,t); s.hud(c,t,px,m)
    def label(s,c,q,x,R,t,act,m):
        d=s.S[q.k]; u=t-q.wake
        if u<0 or d.al<.05: return
        D=2*R if q.kind!="tower" else max(150,min(430,q.d*s.px)); fs=min(44.,D*.118)
        if fs<11.5: return
        L=q.name.split("|"); wmax=max(D*1.10,150); fs=min(fs,min(fit(l,fs,800,wmax) for l in L)); a=sm(fs,11.5,3.5)*d.al*(1-s.hide.get(q.k,0)); g=pop(t,q.wake+.04,.28); on=act and act[0] is q and q.kind!="tower"; col=YEL if on else CY if q.kind=="moon" else "#FFFFFF"; z=1.+.10*(on and math.exp(-u*3)); c.save(); c.translate(x,s.p.by+30+fs*.55); c.scale(g*z,g*z); y=fs*.35; o=5 if m<1 else 0
        for l in L: text(c,l,0,y,fs,col,a,800,out=o); y+=fs*1.06
        sz=s.num.get(q.k) or (q.sub if q.kind=="tower" else size(q.d)); f2=max(11.5,fs*.74)
        if q.kind in("moon","guest"): text(c,q.sub,0,y-fs*.10,f2*.92,"#C9D6FF",a,600,out=o); y+=f2*1.05
        text(c,sz,0,y-fs*.04,f2,"#BFD0FF" if m>.5 else "#FFFFFF",a,700,out=o); c.restore()
    def drops(s,c,t):
        for n,k0,k1,y,R,ex,lon in DROP:
            a,b=s.secs(k0)-.8,s.secs(k1)+1.0
            if a<t<b: u=(t-a)/(b-a); backdrop_planet(c,n,1700-1150*u,y,R,ex,.15,min(sm(t,a,1.2),1-sm(t,b-1.2,1.2)),RING if n=="saturn" else None,(.3,.55,1.,.5) if n=="earth" else (0,0,0,0),lon)
    def hud(s,c,t,px,m):
        n=int(np.searchsorted(s.cnt,t,side="right")); a=sm(t,TS["sA"]+.3,.4)*(1-sm(t,AT["ru"]+4.5,.5))
        if a>0 and n: rr(c,40,36,330,96,26,"#0A1030",.66*a); text(c,str(n),186,104,66,YEL,a,800,"r"); text(c,"of 195",204,102,38,"#FFFFFF",a,700,"l"); rr(c,60,116,290,6,3,"#FFFFFF",.25*a); rr(c,60,116,290*n/195,6,3,YEL,a)
        km=230/px; b=10**math.floor(math.log10(km)); L=next((z*b for z in(5,2,1) if z*b<=km),b); w=L*px; x1=1876; y=1046; a=.9; c.drawLine(x1-w,y,x1,y,P("#FFFFFF",a,4)); [c.drawLine(x,y-9,x,y+9,P("#FFFFFF",a,4)) for x in(x1-w,x1)]; text(c,f"{L*1000:.0f} m" if L<1 else f"{L:,.0f} km",x1-w/2,y-16,26,"#FFFFFF",a,700,out=3)
def lerp_(a,b,u): return a+(b-a)*u
