"""x10, part 2: what comes back all the time: the globe with its holes, the number of neighbors on every country, countries that jump out like pieces of a puzzle and fly into Bob's mouth, names that fly into the list, the card with the neighbors of one country"""
from base10 import *
GX,GY=690.,540.; BOBX,BOBY,BOBR=1640.,170.,74.; LX0,LX1,LY0,LY1=1272.,1898.,352.,1062.; FLY=(.30,.50); FT=sum(FLY)
EMB=np.array([(0.,255,246,220,1.),(.08,255,216,120,1.),(.22,255,120,40,1.),(.55,140,36,34,1.),(1.1,36,16,42,1.),(2.2,11,12,32,1.)])
BCOL={"ok":(GREEN,"#05301B"),"edge":(GOLD,"#3A2600"),"out":(RED,"#FFFFFF")}; AREA=np.array([float((PTS[OFF[BIGP[i]]:OFF[BIGP[i]+1]]@unit(PTS[OFF[BIGP[i]]:OFF[BIGP[i]+1]].mean(0))).min()) for i in range(N9)])
def bump(u,a=.20,b=.16):
    """0 … 1 … 0 around u=0"""
    return max(0.,1+u/a) if u<0 else max(0.,1-u/b)
def badge(c,x,y,r,n,k,a=1.,u=9.,col=None):
    """the number of neighbors: green = more than enough, yellow = just enough, red = too few; u = seconds since the last loss"""
    if r<=0 or a<=0: return
    b,ink=BCOL["out" if n<k else "edge" if n==k else "ok"] if col is None else col; r*=1+.50*math.exp(-u*6)*(u>=0); c.drawCircle(x,y+r*.12,r*1.08,P("#050818",.55*a)); c.drawCircle(x,y,r,P(b,a)); c.drawCircle(x,y,r*.95,P("#FFFFFF",.95*a,max(1.3,r*.11))); z=r*(1.34 if n<10 else 1.12); text(c,str(n),x,y+.36*z,z,ink,a,900)
class World:
    """a planet with countries: the painter, a place for the number of every country, how big that place is (radians), pairs of neighbors, outline(i) = points around country i"""
    def __init__(s,G,LP,RIN,EA,EB,outline): s.G,s.LP,s.RIN,s.EA,s.EB,s.outline=G,LP,RIN,EA,EB,outline; s.n=len(LP); s.by=np.argsort(-RIN)
    def count(s,t,D):
        n=np.zeros(s.n,int); l=np.full(s.n,-99.); a,b=D[s.EA],D[s.EB]; np.add.at(n,s.EA,b>t); np.add.at(n,s.EB,a>t); np.maximum.at(l,s.EA,np.where(b<=t,b,-99.)); np.maximum.at(l,s.EB,np.where(a<=t,a,-99.)); return n,l
def need(t): return 2 if t<TS["rules"] else 1 if t<TS["r1"] else {1:1,2:2,3:3,4:4,5:5}[max(1,RNO(t))]
class Show10(Kit):
    DIE=DG; PICK=([("de",W("r6","Germany"),AT["j1"]-.05),("cn",W("j1","China"),1e9)],[("uz",W("r7","Uzbek"),1e9)])
    def setup(s): super().setup(); s.E=World(s.G,LP_,RIN,EA,EB,lambda i: [PTS[OFF[j]:OFF[j+1]] for j in np.flatnonzero(WHO==i)])
    def ground(s,t,D=None,k=None,warn=1.,cnt=None,wd=None):
        """holes glow for a moment, then they are dark; who has too few neighbors turns red"""
        D=DG if D is None else D; g=Ground(); u=t-D; q=np.flatnonzero(u>=0)
        for j in range(4): g.st[q+1,j]=np.interp(u[q],EMB[:,0],EMB[:,j+1])
        if warn>0 and k:
            n,l=cnt or (wd or s.E).count(t,D)
            for i in np.flatnonzero((n<k)&(u<0)): e=float(sm(t,max(l[i],-9),.15)); g.st[i+1,:4]=(255,50,66,warn*e*(.34+.22*math.sin(t*11+i)))
        return g
    def world(s,c,t,M,cx,cy,R,g=None,wd=None,**kw): (wd or s.E).G.paint(c,cx,cy,R,M,g,**kw)
    def badges(s,c,t,M,cx,cy,R,k,D=None,cnt=None,rmax=33.,rmin=10.5,only=None,a=1.,clip=(20,20,1900,1060),floor={},wd=None):
        """the number on every country that is big enough on the screen; floor: these get one that is at least this big"""
        D=DG if D is None else D; e=wd or s.E; n,l=cnt or e.count(t,D); q=e.LP@M.T; X,Y,Z=cx+R*q[:,0],cy-R*q[:,1],q[:,2]
        for i in e.by:
            if D[i]<=t or Z[i]<.20 or (only is not None and i not in only): continue
            r=min(rmax,e.RIN[i]*R*.78*(.6+.4*Z[i])); r=max(r,floor.get(CC9[i],0.)) if floor else r
            if r<rmin or not(clip[0]<X[i]<clip[2] and clip[1]<Y[i]<clip[3]): continue
            u=t-l[i]; badge(c,X[i],Y[i],r,int(n[i]),k,a*min(1.,(Z[i]-.20)/.12),u)
            if 0<=u<.75 and r>12: text(c,"–1",X[i]+r*.9,Y[i]-r*.9-34*u,r*1.25,"#FF8A94",a*min(1.,(.75-u)/.3),900,out=max(3.,r*.20))
    # --- a country jumps out and is eaten -------------------------------------------------------------------
    def cut(s,key,i,M,R,cx,cy,wd=None):
        """country i as it lies on the globe under this camera, as a picture: image, left, top, width, height, middle; None = on the far side"""
        e=wd or s.E
        def f():
            x,y,z=spot(M,cx,cy,R,e.LP[i])
            if z<.08: return None
            q=[p[p[:,2]>0][:,:2] for p in (o@M.T for o in e.outline(i))]; q=np.concatenate([p for p in q if len(p)]); x0,x1,y0,y1=max(-260.,cx+R*q[:,0].min()-5),min(2180.,cx+R*q[:,0].max()+5),max(-260.,cy-R*q[:,1].max()-5),min(1340.,cy-R*q[:,1].min()+5); w,h=x1-x0,y1-y0
            if w<2 or h<2: return None
            m=s.m0*(1.25 if w*h<4e5 else 1.); z=surf(int(w*m)+2,int(h*m)+2); g=z.getCanvas(); g.clear(skia.ColorTRANSPARENT); g.scale(m,m); g.translate(-x0,-y0); e.G.paint(g,cx,cy,R,M,Ground().only([i]),rim=0.,glow=0.,lum=1.14); return z.makeImageSnapshot(),x0,y0,(int(w*m)+2)/m,(int(h*m)+2)/m,x,y
        return s.places((key,i,round(s.m0,3)),f)
    def eat(s,c,t,cam,cx=GX,cy=GY,D=None,who=None,key="game",to=None,end=34.,slab=1.,fly=None,wd=None):
        """all countries that are on their way to Bob right now"""
        D=DG if D is None else D; fy=fly or FLY; L=np.flatnonzero((D<=t)&(t<D+sum(fy))); tx,ty=to or (BOBX,BOBY+.06*BOBR)
        for i in sorted(L,key=lambda i:-D[i]):
            if who is not None and i not in who: continue
            T=float(D[i]); u=t-T; q=s.cut((key,),i,cam.M(T),cam.R(T),cx,cy,wd); z=min(1.,u/fy[0]); lift=ease(z)*(1+.25*math.sin(PI*z)); e=max(0.,(u-fy[0]*.85)/(sum(fy)-fy[0]*.85)); e=e*e*(1.6-.6*e); sg=1 if i%2 else -1
            if q is None:      # from the far side: a small ball comes around the edge
                a,b,_=spot(cam.M(T),cx,cy,cam.R(T),(wd or s.E).LP[i]); m=math.hypot(a-cx,b-cy)+1e-6; r=cam.R(T); a,b=cx+(a-cx)/m*r*(.93+.12*lift),cy+(b-cy)/m*r*(.93+.12*lift); X,Y=a+(tx-a)*e,b+(ty-b)*e-60*math.sin(PI*e)
                if -40<a<1960 and -40<b<1120 and wd is None: small(c,i,X,Y,(24*min(1.,z*1.4))*(1-.35*e),sg*3*e); 
                continue
            im,x0,y0,w,h,mx,my=q; kt=min(1.,end*2/max(w,h)); k=(1+.20*lift)*(1-e)+kt*e; X=mx+(tx-mx)*e; Y=my-22*lift*(1-e)+(ty-my)*e-70*math.sin(PI*e); rot=sg*(7*lift*(1-e)+150*e); rc=skia.Rect.MakeXYWH(x0,y0,w,h)
            if e<.5: c.save(); c.translate(X+16*lift,Y+40*lift); c.rotate(rot); c.scale(k,k); c.translate(-mx,-my); c.drawImageRect(im,rc,SP,skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xFF02030C,skia.BlendMode.kSrcIn),ImageFilter=skia.ImageFilters.Blur(9*lift+.5,9*lift+.5),Alphaf=.55*(1-2*e))); c.restore()
            c.save(); c.translate(X,Y); c.rotate(rot); c.scale(k,k); dk=skia.Paint(AntiAlias=True,ColorFilter=skia.ColorFilters.Blend(skia.Color4f(.34,.30,.52,1.).toColor(),skia.BlendMode.kModulate)); n=int(max(2,min(7,max(w,h)/26)))*slab*lift; ca,sa=math.cos(-rot*DEG),math.sin(-rot*DEG)
            for j in range(int(n),0,-1): dy=j*1.5/k; c.save(); c.translate(-mx-dy*sa,-my+dy*ca); c.drawImageRect(im,rc,SP,dk); c.restore()
            c.translate(-mx,-my); c.drawImageRect(im,rc,SP,skia.Paint(AntiAlias=True)); u<.16 and c.drawImageRect(im,rc,SP,skia.Paint(AntiAlias=True,ColorFilter=skia.ColorFilters.Blend(0xFFFFFFFF,skia.BlendMode.kSrcIn),Alphaf=.85*(1-u/.16))); c.restore()
    def bob_(s,c,t,D=None,x=BOBX,y=BOBY,R=BOBR,fy=None,**k):
        """Bob: his mouth opens for everything that arrives; crumbs"""
        D=DG if D is None else D; a=t-(D+sum(fy or FLY)); q=a[(a>-.30)&(a<.20)]; g=max([bump(v) for v in q]+[0.]); m=a[(a>0)&(a<.9)]; ch=.20*abs(math.sin(t*19))*min(1.,len(m)) if g<.05 else 0.; lb=lips(t,"B"); d=dict(look=(-.9,-.5) if len(q) or len(m) else (-.45,-.15),say=max(lb,ch),gulp=1.05*g,brow=.5*g+.2*(lb>.1),lid=.10,smile=1.,big=1.06); d.update(k); z=1+.06*g; bob(c,x,y,R*z,t,**d)
        for i in np.flatnonzero((a>0)&(a<.55))[:9]:
            rg=np.random.default_rng(i+5); u=a[i]
            for j in range(7): w=rg.uniform(.15*PI,.85*PI); v=rg.uniform(120,330)*R/74; X=x+v*u*math.cos(w)*(1 if j%2 else 1.1); Y=y+.45*R+v*u*math.sin(w)*.6+620*u*u; c.drawCircle(X,Y,rg.uniform(2.4,5.6)*(1-u/.55)*R/74,P((GOLD,"#FFFFFF","#FF8A3C",GREEN)[j%4],1.))
    # --- top left: round, how many are left, how many neighbors are needed ---------------------------------------
    def hud(s,c,t,title=None,L=None,a=1.,x=34.,y=30.,k=None,D=None):
        D_=DS if D is None else np.sort(D); L=int((D_>t).sum()) if L is None else L; j=int(np.searchsorted(D_,t,side="right")); u=t-(D_[j-1] if j else -9); z=1+.13*math.exp(-u*10); k=need(t) if k is None else k; tl=title or f"ROUND {max(1,RNO(t))}"; w=max(tw(tl,52,900),tw(str(L),92,900)+18+tw("LEFT",40,800))+56
        panel(c,x,y,w,186,a,24); text(c,tl,x+28,y+60,52,"#FFFFFF",a,900,"l"); w1=tw(str(L),92,900); c.save(); c.translate(x+28+w1/2,y+122); c.scale(z,z); text(c,str(L),0,36,92,GOLD,a,900); c.restore(); text(c,"LEFT",x+28+w1+18,y+158,40,"#FFFFFF",a,800,"l")
        if k: X=x+w+14; panel(c,X,y,168,186,a,24); text(c,"YOU NEED",X+84,y+44,27,"#C9D4FF",a,800); badge(c,X+84,y+110,50,k,k,a,9.,BCOL["edge"]); 
    # --- the list on the right --------------------------------------------------------------------------------
    def slots(s,n,y0=LY0,y1=LY1):
        """places in the list: x, y, R of the chip, size of the letters, width"""
        k=1 if n<=10 else 2; r=math.ceil(n/k); ch=min(74.,(y1-y0-92)/r); f=min(44.,ch*.66,34. if k==2 else 44.); w=(LX1-LX0-44)/k; return [(LX0+24+w*(j//r)+f*.72,y0+88+ch*(j%r+.5),f*.56,f,w-f*1.75) for j in range(n)]
    def order(s,key,cs): return s.places(("o",key),lambda: sorted([IX9[q] for q in cs],key=lambda i:DG[i]))
    def board(s,c,t,O,title,a=1.,D=None):
        """who is gone in this scene"""
        D=DG if D is None else D; S_=s.slots(len(O)); n=sum(D[i]<=t for i in O); panel(c,LX0,LY0,LX1-LX0,LY1-LY0,a,26,ba=.88); tx=f"{n} GONE"; w=tw(tx,50,900); f=fit(title,46,900,LX1-LX0-96-w); text(c,title,LX0+28,LY0+60,f,"#FFFFFF",a,900,"l"); u=t-max([D[i] for i in O if D[i]<=t]+[-9.]); k=1+.16*math.exp(-u*10); c.save(); c.translate(LX1-28-w/2,LY0+44); c.scale(k,k); n and text(c,tx,0,18,50,RED,a,900); c.restore(); c.drawLine(LX0+24,LY0+78,LX1-24,LY0+78,P("#8FA2FF",.35*a,2))
        for j,i in enumerate(O):
            T=D[i]+NF[0]+NF[1]; x,y,r,f,w=S_[j]
            if t<T: continue
            e=math.exp(-(t-T)*7); chip(c,i,x,y,r*(1+.25*e),a); text(c,UP9[i],x+r+f*.38,y+f*.36,fit(UP9[i],f,800,w),"#FFFFFF" if e<.5 else GOLD,a,800,"l")
    def lanes(s,O,cam,cx,cy,D,loud,x1,f0,f1,key):
        """free places for the names: who stands in the way of an earlier name goes one line lower or higher"""
        def f():
            o={}; old=[]
            for i in O:
                T=D[i]; z=f1 if CC9[i] in loud else f0; x,y=s.spotname(i,cam.M(T),cam.R(T),cx,cy,z,x1); w=tw(UP9[i],z,900)+14; best=None
                for k in (0,1,-1,2,-2,3,-3,4,5):
                    Y=y+k*(z*1.12)
                    if Y<236 or Y>1040: continue
                    if all(T>=t1+.02 or abs(X2-x)>(w+w2)/2 or abs(Y2-Y)>(z+z2)*.54 for X2,Y2,w2,z2,t1 in old): best=k; break
                best=best or 0; o[i]=best*z*1.12; old.append((x,y+o[i],w,z,T+NF[0]+.16))
            return o
        return s.places(("lanes",key,tuple(O[:3]),len(O)),f)
    def spotname(s,i,M,R,cx,cy,f,x1):
        """where the name of country i stands"""
        x,y,z=spot(M,cx,cy,R,LP_[i])
        if z<.05: m=math.hypot(x-cx,y-cy)+1e-6; x,y=cx+(x-cx)/m*R,cy+(y-cy)/m*R
        w=tw(UP9[i],f,900); return min(max(x,w/2+20),x1-w/2),min(max(y+max(34.,min(120.,RIN[i]*R*1.1))+f*.5,240.),1030.)
    def tags(s,c,t,O,cam,cx=GX,cy=GY,loud=(),D=None,tofly=True,x1=1240.,f0=29.,f1=46.):
        """the name of every country that goes: first at its place (it moves with the globe), then it flies into the list; loud = codes of those that are called out"""
        D=DG if D is None else D; S_=s.slots(len(O)) if tofly else None; Ln=s.lanes(O,cam,cx,cy,D,loud,x1,f0,f1,(tofly,f1,round(cx)))
        for j,i in enumerate(O):
            T=D[i]; u=t-T
            if not 0<=u<NF[0]+NF[1]+.02: continue
            f=f1 if CC9[i] in loud else f0; q=min(t,T+NF[0]); X,Y=s.spotname(i,cam.M(q),cam.R(q),cx,cy,f,x1); Y+=Ln[i]; nm=UP9[i]; g=pop(t,T,.16,.4); e=float(sm(u,*NF)) if tofly else 0.; k=1.
            if e>0: x2,y2,r2,f2,_=S_[j]; X2=x2+r2+f2*.38+tw(nm,f2,900)/2; X,Y=X+(X2-X)*e,Y+(y2-Y)*e-50*math.sin(PI*e); k=1+(f2/f-1)*e
            a=1. if tofly else min(1.,(NF[0]+NF[1]-u)/.2); c.save(); c.translate(X,Y); c.scale(g*k,g*k); text(c,nm,0,f*.36,f,"#FFFFFF",a,900,out=f*.20); c.restore()
    # --- one country and its neighbors -------------------------------------------------------------------------
    def card(s,c,t,i,x,y,w,h,t0,t1=1e9,k=None,D=None,sub=None,order=None,show=None,big_=1.):
        """flag, name, the number that is left, all neighbors; who is gone is crossed out. show = (t0, t1): the neighbors come one after the other"""
        a=fade(t,t0,t1,.01,.15); z=pop(t,t0,.22,.18)
        if z<=0 or a<=0: return
        D=DG if D is None else D; i=IX9[i] if isinstance(i,str) else i; k=need(t) if k is None else k; nb=[IX9[q] for q in order] if order else sorted(NBI[i],key=lambda q:NM9[q]); n=len(nb); al_=[q for q in nb if D[q]>t]; l=max([D[q] for q in nb if D[q]<=t]+[-9.]); seen=n if show is None else sum(t>=show[0]+(show[1]-show[0])*j/max(1,n-1) for j in range(n)); m=len(al_) if show is None else seen; u=t-l if show is None else t-(show[0]+(show[1]-show[0])*max(0,seen-1)/max(1,n-1)); gone=t>=D[i]
        c.save(); c.translate(x+w/2,y+h/2); c.scale(z,z); c.translate(-w/2,-h/2); panel(c,0,0,w,h,a,28,ba=.90,edge=RED if gone else "#8FA2FF"); chip(c,i,74,76,48,a*(.5 if gone else 1.)); gone and cross(c,74,76,30,a,9.); f=fit(UP9[i],52,900,w-300); text(c,UP9[i],140,72+(18 if not sub else 4),f,"#FFFFFF" if not gone else "#FF9AA4",a,900,"l"); sub and text(c,sub,140,110,fit(sub,28,700,w-310),"#C9D4FF",a,700,"l"); badge(c,w-78,76,46,m,k if show is None else 0,a,u); c.drawLine(26,142,w-26,142,P("#8FA2FF",.35*a,2))
        q=1 if n<=5 else 2; r=math.ceil(n/q); ch=min(92.,(h-166)/r); cw=(w-44)/q; fz=min(42.,ch*.52)
        for j,o in enumerate(nb):
            p,b=divmod(j,r); X=22+cw*p+fz*.85; Y=154+(h-166-ch*r)/2+ch*(b+.5); dead=D[o]<=t
            if show and j>=seen: continue
            e=math.exp(-7*(t-D[o])) if dead else math.exp(-7*(t-(show[0]+(show[1]-show[0])*j/max(1,n-1)))) if show else 0.; chip(c,o,X,Y,fz*.62*(1+.35*e),a*(.38 if dead else 1.)); dead and cross(c,X,Y,fz*.44,a,5.); f=fit(UP9[o],fz,800,cw-fz*2.1); text(c,UP9[o],X+fz*.95,Y+f*.36,f,"#FFFFFF" if not dead else "#8A93B8",a*(1 if not dead else .75),800,"l"); dead and c.drawLine(X+fz*.95,Y,X+fz*.95+tw(UP9[o],f,800)*min(1.,(t-D[o])/.2),Y,P(RED,.9*a,3.5))
        c.restore()
    # --- a part of the world falls apart: everything together -----------------------------------------------------
    def fall(s,c,t,cam,O,title,loud=(),board=True,k=None,rmax=33.,hud=True,floor={},tags=True,duo=True,warn=1.,bobk={}):
        M,R=cam.M(t),cam.R(t); k=need(t) if k is None else k; cn=count(t); s.world(c,t,M,GX,GY,R,s.ground(t,None,k,warn,cn)); s.badges(c,t,M,GX,GY,R,k,None,cn,rmax,floor=floor,clip=(20,230,1262,1060)); board and s.board(c,t,O,title); tags and s.tags(c,t,O,cam,loud=loud,tofly=board); s.eat(c,t,cam); s.bob_(c,t,**bobk); duo and s.duo(c,t); duo and s.says(c,t); hud and s.hud(c,t); return M,R
NF=(.55,.36)      # how long a name stays at its place, how long it flies
