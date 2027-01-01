"""x05, part 1: the row. Every country drops in with the size it has on the map and swells or shrinks to the size its people need. Ball, faces and sky come from ../x04/acts.py."""
from types import SimpleNamespace as NS_
from parade import *
import base as F
A4=F.other("acts4","acts")      # its "base", "extras" and "ends" are the ones of this film
W,E_,Z_,AT,TS,CY,PI=F.W,F.E_,F.Z_,F.AT,F.TS,F.CY,math.pi
HOP=.40; FALL=.34
A4.PAL[:]=[(0,("#0A0F2C","#1A1F5C","#3A2A7C"),("#4B3BC9","#B23E9A","#1E7FC9")),("is",("#04161F","#0B3350","#1E6A92"),("#2BA7D8","#3B6BD9","#5AD0E8")),("sr",("#06170F","#12402C","#2A7A54"),("#3BD98A","#2B9BC9","#B0E06A")),("gw",("#10102A","#2B2458","#5A4674"),("#C9A24B","#7A4BC9","#D98A5A")),("mn",("#0D0B26","#2A1B5A","#5A2F84"),("#8A3BD9","#D94B9A","#3B5BE9")),("sg",("#1A0A14","#4A1428","#8A2A44"),("#E0485F","#8A3B9A","#E0A03F")),("by",("#071325","#0F2C55","#1B5577"),("#1E9FC9","#3B5BD9","#2BC7A8")),("j1",("#1A0F14","#46241E","#7E4A2C"),("#E08A3C","#B23E4A","#F0B060")),("nl",("#0A0F2C","#1A1F5C","#3A2A7C"),("#E0843F","#4B3BC9","#1E7FC9")),("kz",("#04161F","#0C3B4A","#1E7A82"),("#2BC7C8","#3B8BD9","#6AE0C8")),("au",("#17110E","#4A2A18","#8A4A2A"),("#E0843F","#8A3B5A","#E0A860")),("ca",("#1A0A14","#4A1428","#8A2A34"),("#E0483F","#8A3B9A","#E0A03F")),("es",("#0E1230","#26306E","#4A5AA0"),("#8FB2FF","#7A4BC9","#B0C8FF")),("fr",("#060D30","#10247A","#2A4FC0"),("#3B6BF9","#7A4BD9","#2BA7E8")),("jp",("#1A0A1E","#4A1A48","#8A3A74"),("#E0488F","#8A3BBA","#F0A0C0")),("ru",("#05060F","#10122C","#241F4C"),("#4B3B89","#7A3E7A","#2E4F99")),("bd",("#06170F","#12402C","#2A7A54"),("#3BD98A","#2B9BC9","#B0E06A")),("m1",("#070A18","#141A3C","#2A3260"),("#6B7BD9","#4B5BA9","#8FA0E9")),("us",("#060D30","#10247A","#2A4FC0"),("#3B6BF9","#D94B6A","#2BA7E8")),("c1",("#05060F","#10122C","#241F4C"),("#4B3B89","#7A3E7A","#2E4F99")),("cn",("#1A0A14","#4A1428","#8A2A34"),("#E0483F","#8A3B9A","#E0A03F")),("in",("#0A0F2C","#1A1F5C","#3A2A7C"),("#E0843F","#4B3BC9","#2BC78A"))]
A4.DROP[:]=[("earth","va","vc",300,330,.62,-.5),("mars","ag","bb",250,300,.60,0),("earth","mv","cy",250,210,.60,.8),("jupiter","gw","ge",300,420,.60,0),("saturn","sg","py",240,230,.60,0),("jupiter","j1","ss",300,360,.58,0),("neptune","kz","bf",250,280,.60,0),("earth","au","ve",250,240,.60,2.3),("saturn","es","mm",240,230,.60,0),("uranus","fr","cd",250,290,.56,0),("neptune","jp","ru",250,260,.56,0),("saturn","m1","ng",250,250,.62,0),("uranus","pk","id",250,290,.58,0),("pluto","us","c1",260,200,.60,0)]
def back(u,o=1.5): u=max(0.,min(1.,u)); return 1+(o+1)*(u-1)**3+o*(u-1)**2
class Acts(A4.Acts):      # A4.Acts already stands on the Extras and Ends of this film
    # second and length of the change of size, where it is not right after the landing: WHEN[k]=(start, seconds)
    def when(s,q): return s.WHEN.get(q.k,(q.wake+.06,.42))
    def change(s,q,t):
        """0: size on the map, 1: size for its people"""
        a,d=s.when(q); u=(t-a)/d; return 0. if u<=0 else 1. if u>=1 else (back(u,1.1) if q.old<q.d else back(u,.9))
    def state(s,q,t,V,act):
        d=super().state(q,t,V,act); u=t-q.wake
        if q.kind=="tower": return d
        w=s.change(q,t); r=q.old/q.d; d.k*=math.exp((1-w)*math.log(max(.004,r)))*(1 if abs(r-1)>1e-6 else 1)
        if u<0:      # it falls in from above
            v=(u+FALL)/FALL; d.al=0. if v<=0 else 1.; d.ex=1.; d.blink=0.; d.y=0.; d.fall=max(0.,1-v*v) if v>0 else 1.; d.look=(0.,.6); d.say=.4; d.mood=.2; d.sq=1.06
        else:
            d.fall=0.; d.y*=.0 if u<HOP else 1.; z=u; d.sq=1-.20*math.exp(-z*9)*math.cos(z*24)
            a,n=s.when(q); g=t-a
            if r>1.15:      # the air goes out of it
                if 0<g<n+.2: d.roll+=.10*min(1,math.log(r))*math.sin(g*46)*(1-min(1,g/(n+.2))); d.mood=-.35; d.brow=.9; d.say=.55; d.big=1.3
                elif n+.2<=g<n+1.1 and r>1.5: d.mood=lerp(-.35,d.mood,sm(g,n+.6,.5)); d.brow=.7*(1-sm(g,n+.6,.5)); d.blush=.4
            elif r<.87 and 0<g<n+.6: d.mood=1.; d.say=.9; d.big=1.3; d.blush=.5
        return d
    def row(s,c,t):
        P_=s.p; by=P_.by; X,px,pan=P_.cam(t); sh=s.quake(t); c.save(); c.translate(0,sh); col,neb=s.tint(t); s.sky.draw(c,t,pan,col,neb); s.drops(c,t); floor(c,by,col=(F.mixc(col[2],"#8FA2FF",.25),F.mixc(col[1],"#05060F",.25),F.mixc(col[0],"#02030A",.5)))
        vis=P_.place(t,700); act=P_.active(t); s.V=V={q.k:(x,by-R,R) for q,x,R in vis}; D_={q.k:s.state(q,t,V,act) for q,_,_ in vis}; s.S=D_; s.px=px; s.X=X
        for q,x,R in vis:      # free seats, as wide as the country will be
            a=(1-sm(t,q.wake-.1,.25))*(1-s.nose(q,t))
            if a>0 and R>9 and q.kind=="flag": p=P("#BFD0FF",.34*a,max(1.6,min(4,R*.035))); z=max(5,R*.13); p.setPathEffect(skia.DashPathEffect.Make([z,z*.8],0)); c.drawCircle(x,by-R,R*.985,p); shadow(c,x,by,R*.9,.30*a)
        B=[(q,x,R) for q,x,R in vis if D_[q.k].al>0]; top=lambda z: (abs(z[0].old/z[0].d-1)>1e-6 and -.3<t-s.when(z[0])[0]<s.when(z[0])[1]+.35 or t<z[0].wake+.25,z[0].wake); B.sort(key=lambda z: top(z) if top(z)[0] else (False,0))
        r=skia.Rect.MakeLTRB(0,by,1920,by+170); p=skia.Paint(); p.setAlphaf(.36); c.saveLayer(r,p); c.clipRect(r); c.save(); c.translate(0,2*by+3); c.scale(1,-1)
        for q,x,R in B:
            if R>5: s.drop(c,q,x,R,D_[q.k],True)
        c.restore(); z=grad(0,by,0,by+165,(("#FFFFFF",1,0),("#FFFFFF",.35,.45),("#FFFFFF",0,1))); z.setBlendMode(skia.BlendMode.kDstIn); c.drawRect(skia.Rect.MakeLTRB(-20,by-20,1940,by+260),z); c.restore()
        for q,x,R in B: d=D_[q.k]; R>4 and shadow(c,x,by,R*d.k,.9*d.al*(1-.7*d.fall),d.y*2*R+d.fall*700)
        s.behind(c,t)
        for q,x,R in B: s.drop(c,q,x,R,D_[q.k]); q.kind=="flag" and s.rings(c,q,x,R,D_[q.k],t)
        s.before(c,t)
        for q,x,R in vis: s.label(c,q,x,R,t,act,1.)
        for q,x,R in B: s.chip(c,q,x,R,D_[q.k],t,act)
        c.restore(); s.over(c,t); s.hud(c,t,px,1.)
    def nose(s,q,t): return 0.
    def drop(s,c,q,x,R,d,refl=False):
        if x+R*d.k<-60 or x-R*d.k>1980: return
        if d.fall>0: c.save(); c.translate(0,-d.fall*(s.p.by+2*R*d.k+60)); s.ball(c,q,x,R,d,refl); c.restore()
        else: s.ball(c,q,x,R,d,refl)
    def rings(s,c,q,x,R,d,t):
        """dashed: how big it was on the map"""
        a,n=s.when(q); r=q.old/q.d; g=sm(t,a,.15)*(1-sm(t,a+n+1.0+s.LONG.get(q.k,0.),.4))
        if g<=0 or abs(r-1)<.03 or R*max(r,1)<20: return
        col=F.GROW if r<1 else F.SHRINK; rr_=R*r; w=max(2.,min(6,R*.028)); p=P(col,.95*g,w); z=max(7,min(22,rr_*.16)); p.setPathEffect(skia.DashPathEffect.Make([z,z*.75],t*26%(z*1.75))); rr_>7 and c.drawCircle(x,s.p.by-rr_,rr_,p)
    def chip(s,c,q,x,R,d,t,act):
        """how many times wider or narrower than on the map"""
        if q.kind!="flag" or t<q.wake: return
        a,n=s.when(q); r=q.d/q.old; L=s.LONG.get(q.k,0.); nx=s.after(q); b=max(a+n+.45,min(nx+.55,a+n+1.2))+L; g=pop(t,a+n*.35,.28)*(1-sm(t,b,.25))
        if g<=0 or R<12: return
        up=r>=1; f=r if up else 1/r; same=f<1.03; col="#FFFFFF" if same else F.GROW if up else F.SHRINK; txt="same size" if same else f"{f:.0f}×" if f>=9.95 else f"{f:.1f}×"; sz=min(64,max(24,R*.30)); top=s.p.by-2*R*d.k-sz*.55-(s.UP.get(q.k,0)*R); c.save(); c.translate(x,top); c.scale(g,g); w=tw(txt,sz,800)+(0 if same else sz*.95); rr(c,-w/2-sz*.42,-sz*.98,w+sz*.84,sz*1.30,sz*.45,"#0A1030",.86)
        if not same:      # an arrow up or down
            X=-w/2+sz*.33; h=sz*.36; y0=-sz*.34; k=-1 if up else 1; c.drawPath(skia.Path().moveTo(X,y0+k*h).lineTo(X-h*.95,y0-k*h*.05).lineTo(X-h*.36,y0-k*h*.05).lineTo(X-h*.36,y0-k*h).lineTo(X+h*.36,y0-k*h).lineTo(X+h*.36,y0-k*h*.05).lineTo(X+h*.95,y0-k*h*.05).close(),P(col))
        text(c,txt,-w/2+(0 if same else sz*.86),0,sz,col,1,800,"l"); c.restore()
    def after(s,q):
        """second of the next call"""
        o=s.p.order; i=s.pos[q.k]+1; return o[i].wake if i<len(o) else q.wake+3
    def label(s,c,q,x,R,t,act,m):
        d=s.S[q.k]; u=t-q.wake
        if u<0 or d.al<.05: return
        o=act[0] if act else None; do=s.S[o.k].k if o is not None and o.k in s.S else 1.; on=o is q; D=2*R*(max(1.,d.k) if on else 1.); fs=min(44.,D*.118)
        if fs<11.5: return
        L=q.name.split("|"); wmax=max(D*1.10,150); fs=min(fs,min(fit(l,fs,800,wmax) for l in L)); a=sm(fs,11.5,3.5)*(1-s.hide.get(q.k,0))*(1. if on else 1-sm(do,1.25,.35)); g=pop(t,q.wake+.04,.28); col=YEL if on else CY if q.kind=="moon" else "#FFFFFF"; z=1.+.10*(on and math.exp(-u*3)); c.save(); c.translate(x,s.p.by+30+fs*.55); c.scale(g*z,g*z); y=fs*.35
        for l in L: text(c,l,0,y,fs,col,a,800,out=4); y+=fs*1.06
        f2=max(11.5,fs*.74)
        if q.kind in("moon","guest"): text(c,q.sub,0,y-fs*.10,f2*.92,"#C9D6FF",a,600,out=4); y+=f2*1.05
        if q.kind!="moon": text(c,F.folks(q.p)+" people",0,y-fs*.04,min(f2,fit(F.folks(q.p)+" people",f2,700,wmax*1.05)),"#BFD0FF",a,700,out=4)
        else: text(c,size(q.d),0,y-fs*.04,f2,"#BFD0FF",a,700,out=4)
        c.restore()
    def hud(s,c,t,px,m):
        n=int(np.searchsorted(s.cnt,t,side="right")); a=sm(t,TS["sP"]+.2,.4); b0=AT["m2"]-.1; z=e(t,b0,.7); b=max(0.,min(1.,z)); w=lerp(360,1120,b); x0=lerp(40,400,b); y0=lerp(36,70,b); k=lerp(1,2.35,b); h=150*k; c.save(); rr(c,x0,y0,w,h,26*k,"#0A1030",lerp(.70,.93,b)*a)
        N=n; 
        if t>b0+.3: v=sm(t,W("m2","After"),.45); N=int(round(lerp(n,188,v)))
        sh=s.share[N]; text(c,str(N),x0+w*lerp(.415,.20,b),y0+70*k,66*k**.9,YEL,a,800,"r"); text(c,"of 195",x0+w*lerp(.465,.225,b),y0+68*k,38*k**.9,"#FFFFFF",a,700,"l"); bw=w-40*k; X=x0+20*k; rr(c,X,y0+90*k,bw,14*k,7*k,"#FFFFFF",.22*a); rr(c,X,y0+90*k,max(8,bw*sh),14*k,7*k,"#FF8AC4",a); text(c,f"{100*sh:.{1 if sh>=.001 else 2}f} % of all people",x0+w/2,y0+134*k,27*k,"#FFC4E1",a,700)
        if b>.5: xh=X+bw/2; c.drawLine(xh,y0+82*k,xh,y0+112*k,P("#FFFFFF",a*b,4)); text(c,"half",xh+14,y0+78*k,20*k,"#FFFFFF",a*b,700,"l")
        c.restore(); km=230/px; q=10**math.floor(math.log10(km)); L=next((z*q for z in(5,2,1) if z*q<=km),q); w=L*px; x1=1876; y=1046; c.drawLine(x1-w,y,x1,y,P("#FFFFFF",.9,4)); [c.drawLine(x,y-9,x,y+9,P("#FFFFFF",.9,4)) for x in(x1-w,x1)]; text(c,f"{L*1000:.0f} m" if L<1 else f"{L:,.0f} km",x1-w/2,y-16,26,"#FFFFFF",.9,700,out=3)
