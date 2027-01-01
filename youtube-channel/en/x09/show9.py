"""x09, part 2: what comes back all the time: the globe with its scars, the laser with sparks, names that pop up and fly into the list, Bob with the laser gun, Gut and Math, the question with three answers"""
from base9 import *
GX,GY=690.,540.; BOBX,BOBY,BOBR=1662.,152.,60.; LX0,LX1,LY0,LY1=1272.,1898.,322.,1062.
def blurp(col,a,w,b): p=P(col,a,w); p.setMaskFilter(blur(b)); return p
# --- small drawings ------------------------------------------------------------------------------
def pop(t,t0,d=.22,over=.35):
    """0 before t0, then it jumps to 1"""
    if t<t0: return 0.
    u=min(1.,(t-t0)/d); return u*(1+over*math.sin(u*PI))
def fade(t,a,b,i=.18,o=.18): return float(max(0.,min(1.,(t-a)/i,(b-t)/o)))
def big(c,tx,x,y,sz,t,t0,t1=1e9,col="#FFFFFF",w=900,pop_=.22,rot=0.,al_="c",out=0):
    """a word that jumps in and stays until t1; out = width of a dark outline"""
    if not t0<=t<t1: return
    k=pop(t,t0,pop_); a=min(1.,(t1-t)/.15); m=tw(tx,sz,w); dx=0 if al_=="c" else m/2 if al_=="l" else -m/2; c.save(); c.translate(x+dx,y); c.rotate(rot); c.scale(k,k); text(c,tx,0,sz*.35+sz*.045,sz,"#050818",.75*a,w,out=out); text(c,tx,0,sz*.35,sz,col,a,w,out=out); c.restore()
def panel(c,x,y,w,h,a=1.,r=26,col="#0A1030",edge="#8FA2FF",ba=.84): rr(c,x,y,w,h,r,col,ba*a); rr(c,x,y,w,h,r,edge,.50*a,2.5)
def tag(c,s_,x,y,sz=34,col="#FFFFFF",a=1.,bg="#0B1130",w=800,ba=.84):
    """words on a dark strip, middle at x,y"""
    if a<=0: return
    L=s_.split("|"); m=max(tw(q,sz,w) for q in L); h=sz*1.18*len(L)+sz*.30; rr(c,x-m/2-sz*.5,y-h/2,m+sz,h,sz*.42,bg,ba*a); [text(c,q,x,y-h/2+sz*1.05+i*sz*1.18,sz,col,a,w) for i,q in enumerate(L)]
def arrow(c,x0,y0,x1,y1,col=GOLD,w=6,a=1.):
    p=P(col,a,w); g=math.atan2(y1-y0,x1-x0); h=w*3.2; c.drawLine(x0,y0,x1,y1,p); c.drawPath(skia.Path().moveTo(x1-h*math.cos(g-.5),y1-h*math.sin(g-.5)).lineTo(x1,y1).lineTo(x1-h*math.cos(g+.5),y1-h*math.sin(g+.5)),p)
def cross(c,x,y,r,a=1.,w=3.,col=RED): p=P(col,a,w); c.drawLine(x-r,y-r,x+r,y+r,p); c.drawLine(x+r,y-r,x-r,y+r,p)
def check(c,x,y,r,a=1.,w=5.,col=GREEN): c.drawPath(skia.Path().moveTo(x-r,y+.05*r).lineTo(x-.25*r,y+.75*r).lineTo(x+r,y-.75*r),P(col,a,w))
def chip(c,i,x,y,r,a=1.,ring=None):
    """the flag in a flat circle"""
    im=fl9(i); z=skia.Path().addCircle(x,y,r); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); c.drawImageRect(im,skia.Rect.MakeXYWH(x-r,y-r,2*r,2*r),SP,skia.Paint(Alphaf=a)); c.restore(); c.drawCircle(x,y,r,P(ring or "#FFFFFF",a*(1 if ring else .6),max(1.2,r*(.13 if ring else .07))))
_SPR={}
def small(c,i,x,y,R,roll=0.,a=1.,ex=1.):
    """a small flag ball: the shader draws it once for every size, then it is only moved and turned"""
    M_=c.getTotalMatrix(); r=R*math.hypot(M_.getScaleX(),M_.getSkewY()); k=max(18,int(math.ceil(math.log(max(8.,r))/math.log(1.13)))); q=_SPR.get((i,k))
    if q is None: z=1.13**k; n=int(2*z+8); g=surf(n,n); h=g.getCanvas(); h.clear(skia.ColorTRANSPARENT); flag(h,fl9(i),n/2,n/2,z,0.,0.,.14,1.,.8); q=_SPR[i,k]=(g.makeImageSnapshot().withDefaultMipmaps(),z,n)
    im,z,n=q; m=n/2*R/z; p=skia.Paint(AntiAlias=True,Alphaf=a); ex!=1. and p.setColorFilter(skia.ColorFilters.Blend(skia.Color4f(min(1.,ex),min(1.,ex),min(1.,ex),1.).toColor(),skia.BlendMode.kModulate)); c.save(); c.translate(x,y); c.rotate(math.degrees(roll)); c.drawImageRect(im,skia.Rect.MakeLTRB(-m,-m,m,m),SP,p); c.restore()
def ball(c,i,x,y,R,t,a=1.,face_=1,say=0.,mood=.7,look=(0,0),fear=0.,roll=0.,ex=1.):
    ph=i*1.7; rl=roll+.06*math.sin(t*.9+ph); small(c,i,x,y,R,rl,a,ex) if R<=56. else flag(c,fl9(i),x,y,R,roll=rl,yaw=.22*math.sin(t*.7+ph),pitch=.14,al=a,vn=.8,ex=ex)
    if face_ and R>9: face(c,x,y,R,look=look,mood=mood-1.9*fear,brow=fear*.9,say=max(say,.55*fear),blink=1. if (t+ph)%3.9<.11 and fear<.3 else 0.,big=1.+.28*fear,al=a)
def rows(keys,x0,y0,x1,y1,kmax=9,fmax=92.,rf=.60):
    """names in columns, read from top to bottom: country -> (x,y,R of the ball, x of the name, baseline, size)"""
    n=len(keys); W1={i:tw(UP9[i],100,800)/100 for i in keys}; u=sorted(W1.values()); typ=u[min(n-1,int(.86*n))]; best=None
    for k in range(1,min(n,kmax)+1):
        r=math.ceil(n/k); ch=(y1-y0)/r; cw=(x1-x0)/k; f=min(fmax,ch*rf,cw*.95/(1.75+typ))
        if best is None or f>best[0]*1.01: best=(f,k,r,cw,ch)
    f,k,r,cw,ch=best; cw=min(cw,f*(2.6+typ)); ch=min(ch,f*1.9); ox=(x1-x0-cw*k)/2; oy=(y1-y0-ch*r)/2; o={}
    for j,i in enumerate(keys): a,b=divmod(j,r); R=.60*f; x=x0+ox+a*cw+R+f*.10; y=y0+oy+(b+.5)*ch; g=min(f,(cw-2*R-f*.62)/W1[i]); o[i]=(x,y,R,x+R+f*.34,y+g*.36,g)
    return o
def ring(c,t,t0,t1,X,Y,R=64):
    """the countdown"""
    if not t0<=t<t1: return
    z=t1-t; d=int(math.ceil(z/((t1-t0)/3))); v=1-z/(t1-t0); c.drawCircle(X,Y,R*1.35,P("#060818",.72)); c.drawCircle(X,Y,R,P("#FFFFFF",.16,11)); c.drawArc(skia.Rect.MakeLTRB(X-R,Y-R,X+R,Y+R),-90,360*(1-v),False,P(GOLD,1,11)); e=1+.25*math.exp(-8*((t-t0)%((t1-t0)/3))); text(c,str(d),X,Y+.42*R*e,1.19*R*e,"#FFFFFF",1,900)
HOF=np.concatenate([[0],np.cumsum(Z9["hn"])]); RING=np.concatenate([[0],np.cumsum(Z9["n"])])
def sphull(P):
    """the rubber band around a cloud of points on the sphere (all within one half of it)"""
    m=unit(P.mean(0)); M=turn(m); q=P@M.T; I=np.lexsort((q[:,1]/q[:,2],q[:,0]/q[:,2])); X=np.stack([q[:,0]/q[:,2],q[:,1]/q[:,2]],1)[I]
    def side(X):
        o=[]
        for i,p in enumerate(X):
            while len(o)>1 and (X[o[-1]][0]-X[o[-2]][0])*(p[1]-X[o[-2]][1])-(X[o[-1]][1]-X[o[-2]][1])*(p[0]-X[o[-2]][0])<=0: o.pop()
            o.append(i)
        return o
    a,b=side(X),side(X[::-1]); n=len(X); return P[I[a[:-1]+[n-1-j for j in b[:-1]]]]
_HU={}
def band9(i):
    """the rubber band around a whole country (Chile without its islands far out in the Pacific)"""
    if i not in _HU: p=[j for j in np.flatnonzero(WHO==i) if CC9[i]!="cl" or lola(PTS[OFF[j]:OFF[j+1]].mean(0))[0]>-77]; _HU[i]=sphull(np.concatenate([PTS[OFF[j]:OFF[j+1]] for j in p]))
    return _HU[i]
def hullof(p): return Z9["hull"][HOF[p]:HOF[p+1]]
def length(p):
    """length of the rubber band around piece p (unit sphere)"""
    h=hullof(p); return float(np.arccos(np.clip((h*np.roll(h,-1,0)).sum(1),-1,1)).sum())
def isles(i): return [unit(Z9["pts"][RING[p]:RING[p+1]].astype(float).mean(0)) for p in np.flatnonzero(WHO==i)]
def ringmark(c,x,y,r,t,col=GOLD,a=1.,w=5.):
    """a ring that pulses around a small place"""
    c.drawCircle(x,y,r,P(col,a,w)); q=(t*.9)%1; c.drawCircle(x,y,r*(1+1.1*q),P(col,a*(1-q)**2*.8,w*(1-q)+1))
# --- the laser gun ------------------------------------------------------------------------------
def gun(c,x,y,ang,s,t,on=0.,knob=0.,a=1.,lid=0.):
    """muzzle at x,y; ang = where it points (radians, 0 = right, y down); s = its length; on 0…1 it shoots; knob 0…1 from THIN to FAT"""
    if a<=0: return
    c.save(); c.translate(x,y); c.rotate(math.degrees(ang)); c.scale(-s,s*(1 if abs(ang)<PI/2 else -1)); a<1 and c.saveLayerAlpha(skia.Rect.MakeLTRB(-.4,-.8,1.4,.9),int(255*a)); kk=knob*.10
    c.save(); c.translate(.80,.12); c.rotate(-14); c.drawRoundRect(skia.Rect.MakeXYWH(-.085,0,.17,.42),.06,.06,lin(-.09,0,.09,0,(("#1B2246",0),("#4A5AA8",.5),("#1B2246",1)))); [c.drawLine(-.06,.10+.08*i,.06,.10+.08*i,P("#0A1030",.7,.018)) for i in range(4)]; c.restore(); c.drawArc(skia.Rect.MakeXYWH(.56,.08,.20,.20),0,180,False,P("#9FB0FF",1,.028))      # grip and trigger
    c.drawPath(skia.Path().moveTo(.86,-.13).quadTo(1.02,-.42,1.20,-.44).quadTo(1.10,-.22,1.08,0).quadTo(1.10,.14,1.14,.24).quadTo(.98,.20,.88,.12).close(),lin(.86,-.4,1.2,.2,(("#FFD667",0),("#E8812A",1))))      # tail fins
    c.drawPath(skia.Path().moveTo(.02,-.045-kk).lineTo(.46,-.11-kk*.6).lineTo(.46,.11+kk*.6).lineTo(.02,.045+kk).close(),lin(0,-.12,0,.12,(("#8C98B4",0),("#F4F8FF",.35),("#6E7BA0",1))))
    for i,(X,h) in enumerate(((.13,.135),(.24,.175),(.35,.215))): hh=h+kk; c.drawRoundRect(skia.Rect.MakeXYWH(X-.026,-hh,.052,2*hh),.026,.026,lin(0,-hh,0,hh,(("#FFE08A",0),("#FFB030",.4),("#B3541A",1)))); on>0 and c.drawRoundRect(skia.Rect.MakeXYWH(X-.026,-hh,.052,2*hh),.026,.026,P("#FFFFFF",.55*on*max(0.,math.sin(t*30-i*1.4))))
    r=skia.Rect.MakeXYWH(.42,-.19,.60,.38); c.drawRoundRect(r,.18,.18,lin(0,-.19,0,.19,(("#FF8A94",0),("#F0354A",.35),("#8E1026",1)))); c.drawRoundRect(r,.18,.18,P("#4A0614",.7,.016)); c.drawRoundRect(skia.Rect.MakeXYWH(.50,-.155,.34,.05),.025,.025,P("#FFFFFF",.45))
    c.save(); c.translate(.64,-.19); c.drawCircle(0,-.05,.12,skia.Paint(AntiAlias=True,Shader=rad(-.03,-.09,.17,(("#FFFFFF",.9,0),("#FF6A76" if on>.1 else "#9FE6FF",.9,.35),("#7A0E22" if on>.1 else "#1E5FA8",.95,1))))); c.drawCircle(0,-.05,.12,P("#DDF0FF",.9,.014)); c.restore()
    w=(-130+260*knob)*DEG; c.drawCircle(.72,.0,.115,P("#15204A")); c.drawCircle(.72,.0,.098,P("#F4F8FF")); [c.drawLine(.72+.07*math.sin(q*DEG),-.07*math.cos(q*DEG),.72+.09*math.sin(q*DEG),-.09*math.cos(q*DEG),P("#15204A",1,.010)) for q in range(-130,131,26)]; c.drawLine(.72,0,.72+.072*math.sin(w),-.072*math.cos(w),P("#F0354A",1,.026)); c.drawCircle(.72,0,.022,P("#15204A"))
    c.drawCircle(0,0,.055+kk,skia.Paint(AntiAlias=True,Shader=rad(0,0,.06+kk,(("#FFFFFF",1,0),("#FF6A76",1,.5),("#B3122B",1,1)))))
    if on>0: c.drawCircle(0,0,.20+kk,skia.Paint(AntiAlias=True,Shader=rad(0,0,.20+kk,(("#FFD0B0",.95*on,0),("#FF3A4A",.55*on,.35),("#FF2030",0,1))),BlendMode=skia.BlendMode.kPlus))
    a<1 and c.restore(); c.restore()
def beam(c,x0,y0,x1,y1,t,w=9.,a=1.):
    """the laser from x0,y0 to x1,y1"""
    if a<=0: return
    f=1+.14*math.sin(t*61)+.10*math.sin(t*97+1)
    for col,k,al_,b in((HOT,4.6,.30,2.0),(HOT,2.2,.70,.8),("#FF8A7A",1.15,.95,0.),("#FFFFFF",.55,1.,0.)): p=P(col,al_*a,w*k*f); b and p.setMaskFilter(blur(w*b)); c.drawLine(x0,y0,x1,y1,p)
AGE=(0.,.05,.14,.30,.55,.95,1.7); TCOL=(("#FFFFF0",7.5,1.),("#FFF2A0",7.,1.),("#FFB53A",6.,1.),("#FF7A2A",5.2,1.),("#E0442A",4.4,1.),("#A83222",3.6,.95)); SCAR="#8E3B26"
def trail(c,t,cut,M,cx,cy,R):
    """the line on the ground: white, orange, red, a scar"""
    th=2*math.sin(cut.thick/2/RE)*R if cut.thick else 0.; k=min(1.35,max(.75,(R/700)**.35)); F=lambda a: float(cut.f(min(max(t-a,cut.a),cut.b)))
    f0=F(AGE[-1]); ff=float(cut.f(cut.a))
    if f0>ff+1e-4: p=trace(M,cx,cy,R,cut.L,ff,f0); c.drawPath(p,P("#0A0610",.55,max(5.*k,th))); c.drawPath(p,P(SCAR,.95,max(2.6*k,th*.9)))
    L=[]
    for i,(col,w,a) in enumerate(TCOL):
        x,y=F(AGE[i+1]),F(AGE[i])
        if y-x>1e-5: L.append((trace(M,cx,cy,R,cut.L,x,y),col,max(w*k,th),a,i))
    for p,col,w,a,i in L[::-1]: i<4 and c.drawPath(p,blurp(HOT,.42-.08*i,w*3.0,w*1.1))
    for p,col,w,a,i in L[::-1]: c.drawPath(p,P(col,a,w))
def scars(c,t,M,cx,cy,R,js,a=1.):
    """the lines of the rounds before"""
    for j in js: p=half(M,cx,cy,R,NORM[j]); c.drawPath(p,P("#0A0610",.50*a,4.6)); c.drawPath(p,P(SCAR,.85*a,2.2))
def sparks(c,t,cut,place,w=1.):
    """bits that fly away from the point where the laser cuts; place(t) -> x,y of that point"""
    h=1/90.; n0=int(t/h)
    for n in range(n0,n0-46,-1):
        q=n*h
        if not cut.a<=q<=cut.b: continue
        rg=np.random.default_rng(n*7+3); u=t-q; l=rg.uniform(.22,.50)
        if u>l: continue
        x,y,z=place(q)
        if z<.05: continue
        g=rg.uniform(0,2*PI); v=rg.uniform(120,620)*w; e=1-math.exp(-u*4.); d=v*e/4*1.6; X,Y=x+d*math.cos(g),y+d*math.sin(g)*.9+240*u*u; l2=.030*v*(1-u/l); k=1-u/l; c.drawLine(X,Y,X-l2*math.cos(g),Y-l2*math.sin(g)*.9,P(("#FFFFF0","#FFD267","#FF8A3C")[n%3],k,3.4*k+.8))
# --- the picks of Gut and Math -----------------------------------------------------------------------
PICKG=[("ki",W("r5","Kiribati"),AT["g6"]-.02),("ph",W("g6","The Phil"),AT["i6"]+1.2),("nr",W("i6","Nauru"),1e9)]; PICKM=[("va",W("r6","Vatican"),1e9)]
def thoughts(k):
    """a long line in pieces that fit into a bubble: [(second, words)]"""
    import re; X,a,_=al(k); o=[]; p=0
    for m in re.finditer(r"[^.!?]+[.!?]+",X):
        tx=m.group().strip(); i=m.start()+len(m.group())-len(m.group().lstrip())
        if o and (len(o[-1][1].split())<3 or len(tx.split())<2 or len(o[-1][1])+len(tx)<30): o[-1][1]+=" "+tx
        else: o.append([AT[k]+a[i],tx])
    return [tuple(x) for x in o] or [(AT[k],X)]
class Show9:
    fly=(.58,.38)
    def setup(s): s.G=Globe(); s._bg=None; lips(0,"M"); s.lay={}; rg=np.random.default_rng(8); s.stars=[(rg.uniform(0,2200),rg.uniform(0,1080),rg.uniform(.7,2.3),rg.uniform(.25,.95),rg.uniform(0,6.3)) for _ in range(260)]
    def places(s,key,f):
        if key not in s.lay: s.lay[key]=f()
        return s.lay[key]
    def sky(s,c,t):
        """deep blue space; drawn once, the stars twinkle and drift"""
        m=s.m0
        if s._bg is None or s._bg[0]!=round(m,3):
            q=surf(int(1920*m),int(1080*m)); g=q.getCanvas(); g.scale(m,m); Sky(9).draw(g,3.,200.,("#050A22","#0B1440","#16205C"),("#3B4BC9","#7A3E9A","#1E7FC9")); s._bg=(round(m,3),q.makeImageSnapshot())
        c.save(); c.scale(1/m,1/m); c.drawImage(s._bg[1],0,0); c.restore()
        for x,y,r,a,ph in s.stars: X=(x-t*3.2*r)%2200-100; c.drawCircle(X,y,r,P("#FFFFFF",a*(.65+.35*math.sin(t*1.7+ph))))
    # --- Bob and his gun ----------------------------------------------------------------------
    def bobgun(s,c,t,aim=None,on=0.,x=BOBX,y=BOBY,R=BOBR,gx=None,gy=None,gs=205.,knob=None,**k):
        """Bob and the gun left of him; aim = the point where it points to; gives the muzzle back"""
        gx=x-318*R/60 if gx is None else gx; gy=y+78*R/60 if gy is None else gy; ax,ay=aim or (gx-300,gy+150); w=math.atan2(ay-gy,ax-gx); j=on*2.2; X,Y=gx+j*math.sin(t*83),gy+j*math.cos(t*71)
        d=dict(look=(-.9,-.45) if aim else (-.5,-.2),say=lips(t,"B"),brow=.55*on,lid=.10,smile=1.,big=1.08); d.update(k); bob(c,x+on*1.2*math.sin(t*77),y,R,t,**d); kn=(0. if t<AT["m8"] else float(sm(t,AT["m8"]-.1,1.3))) if knob is None else knob; gun(c,X,Y,w,gs,t,on,kn); return X,Y
    # --- Gut and Math ---------------------------------------------------------------------------
    def duo(s,c,t,x0=112.,x1=306.,y=1070.,h=206.,cards=True,gk_={},mk_={},only=""):
        G,M=lips(t,"G"),lips(t,"M"); gk,mk=talking(t,"G"),talking(t,"M"); cur=[None,None]; sad=[0.,0.]; new=[0.,0.]; joy=float(sm(t,AT["n8"]-.1,.2))
        for j,PK in enumerate((PICKG,PICKM)):
            q=[p for p in PK if p[1]<=t<p[2]]; cur[j]=q[-1] if q else None
            if cur[j]: d=DG[IX9[cur[j][0]]]; sad[j]=float(sm(t,d-.1,.3)); new[j]=max(0.,1-(t-cur[j][1])/1.1)
        if only!="M": kw=dict(say=G,mood=-1. if sad[0]>.4 else 1.,brow=-.9 if sad[0]>.4 else .3*(gk is not None),look=(.5,.5),arms=.55*(G>.25),jump=.10*abs(math.sin(t*9))*new[0]+.16*abs(math.sin(t*8))*joy*(t<AT["n9"]+2.5),cheer=max(new[0],joy*(t<AT["n9"]+2.5))); kw.update(gk_); gut(c,x0+(3.5*math.sin(t*31) if .5<sad[0]<1 else 0),y,h*(1+.03*(G>.05)),t,**kw)
        if only!="G": kw=dict(say=M,mood=.8-1.1*sad[1]*(mk is None),look=(.5,.5) if mk is None else (-.3,.3),point=.8*(M>.2 and (t%5)<2.5),shock=.5*(0<sad[1]<1)); kw.update(mk_); mth(c,x1,y,h*(1+.03*(M>.05)),t,**kw)
        if cards:
            for j,X in((0,x0),(1,x1)):
                if not cur[j] or only=="MG"[j]: continue
                k,t0,_=cur[j]; i=IX9[k]; out=t>=DG[i]; z=pop(t,t0,.25,.3); Y=y-h-84; c.save(); c.translate(X,Y); c.scale(z,z); chip(c,i,0,0,44,.45 if out else 1.,ring=RED if out else ("#FB8A34",BLUE)[j]); out and cross(c,0,0,28,1.,8.); nm=UP9[i]; f=fit(nm,25,800,190); text(c,nm,0,76,f,"#FFFFFF" if not out else "#FF9AA4",1,800,out=5); c.restore()
    def says(s,c,t,x=150.,y=790.,sz=34,mx=18,side=1,keys=(),who="G"):
        """what Gut says, in a bubble"""
        k=talking(t,who,.02,.30)
        if k is None or k in keys: return
        P2=s.places(("say",k),lambda: thoughts(k)); j=max(0,sum(t>=p[0]-.06 for p in P2)-1); t0,tx=P2[j]; t1=P2[j+1][0]-.06 if j+1<len(P2) else Z_(k)+.30; u=t-t0+(.06 if j else 0.); v=t1-t; g=min(1.,max(0.,u/.14)); g*=1+.18*math.sin(g*PI); L=[""]
        for w in tx.split():
            if len(L[-1])+len(w)>mx and L[-1]: L.append("")
            L[-1]=(L[-1]+" "+w).strip()
        bubble(c,"|".join(L),x,y,sz,max(0.,min(1.,v/.15)),g,side=side)
    def column(s,c,t,**k): s.bobgun(c,t,x=1683.,y=250.,R=84.,gx=1392.,gy=452.,gs=190.,**k); s.duo(c,t,1558.,1806.,1060.,232.)
    # --- top left: which line, how many are left ------------------------------------------------------
    def hud(s,c,t,n=None,a=1.,L=None,x=34.,y=30.,title=None):
        n=lineno(t) if n is None else n; L=left9(t) if L is None else L; k_=int(np.searchsorted(DS,t,side="right")); u=t-(DS[k_-1] if k_ else -9); k=1+.14*math.exp(-u*10); tl=title or f"LINE {n:,}"; w=max(tw(tl,52,900),tw(str(L),92,900)+18+tw("LEFT",40,800))+56; panel(c,x,y,w,186,a,24); text(c,tl,x+28,y+60,52,"#FFFFFF",a,900,"l"); w1=tw(str(L),92,900); c.save(); c.translate(x+28+w1/2,y+122); c.scale(k,k); text(c,str(L),0,36,92,GOLD,a,900); c.restore(); text(c,"LEFT",x+28+w1+18,y+158,40,"#FFFFFF",a,800,"l")
    # --- names that pop up at the laser and fly into the list ---------------------------------------
    def slots(s,n):
        """places in the list on the right: x, y, R of the chip, size of the letters, width"""
        k=1 if n<=10 else 2; r=math.ceil(n/k); ch=min(74.,(LY1-LY0-92)/r); f=min(44.,ch*.64,35. if k==2 else 44.); w=(LX1-LX0-44)/k; return [(LX0+24+w*(j//r)+f*.72,LY0+88+ch*(j%r+.5),f*.56,f,w-f*1.75) for j in range(n)]
    def order(s,cut,who): return s.places(("o",id(cut)),lambda: sorted([i for i in cut.hit if who(i)],key=lambda i:cut.hit[i]))
    def lanes(s,cut,O):
        """left or right of the line, near or far: a free lane for every name"""
        def f():
            o={}; free=[-9.]*6
            for i in O: T=cut.hit[i]; k=min(range(6),key=lambda q:(free[q]>T,(q if free[q]<=T else free[q]))); o[i]=k; free[k]=T+.62
            return o
        return s.places(("l",id(cut)),f)
    def board(s,c,t,cut,O,title,tend=1e9,a=1.,name=None):
        """the list: who is gone with this line"""
        S_=s.slots(len(O)); n=sum(cut.hit[i]<=t for i in O); panel(c,LX0,LY0,LX1-LX0,LY1-LY0,a,26,ba=.88); text(c,title,LX0+28,LY0+62,46,"#FFFFFF",a,900,"l"); u=t-max([cut.hit[i] for i in O if cut.hit[i]<=t]+[-9.]); k=1+.16*math.exp(-u*10); tx=f"{n} GONE"; w=tw(tx,50,900); c.save(); c.translate(LX1-28-w/2,LY0+46); c.scale(k,k); n and text(c,tx,0,18,50,RED,a,900); c.restore(); c.drawLine(LX0+24,LY0+80,LX1-24,LY0+80,P("#8FA2FF",.35*a,2))
        for j,i in enumerate(O):
            T=cut.hit[i]; x,y,r,f,w=S_[j]
            d=sum(s.fly)
            if t<T+d: continue
            e=math.exp(-(t-T-d)*7); chip(c,i,x,y,r*(1+.25*e),a); text(c,UP9[i],x+r+f*.38,y+f*.36,fit(UP9[i],f,800,w),"#FFFFFF" if e<.5 else GOLD,a,800,"l")
    def tags(s,c,t,cut,O,M,cx,cy,R,fly=True):
        """the names at the laser"""
        S_=s.slots(len(O)) if fly else None; Ln=s.lanes(cut,O); q0=spot(M,cx,cy,R,cut.at(t)); q1=spot(M,cx,cy,R,cut.L.at(float(cut.f(min(max(t,cut.a),cut.b)))+.03)); dx,dy=q1[0]-q0[0],q1[1]-q0[1]; m=math.hypot(dx,dy)+1e-6; px_,py_=-dy/m,dx/m
        if px_<0 or (abs(px_)<.05 and py_<0): px_,py_=-px_,-py_
        for j,i in enumerate(O):
            T=cut.hit[i]; u=t-T
            if not 0<=u<(sum(s.fly)+.02 if fly else 1.15): continue
            x,y,z=spot(M,cx,cy,R,cut.L.at(cut.L.lab[i] if i in cut.L.lab else cut.L.first[i])); f=46.; nm=UP9[i]; w=tw(nm,f,900); rb=30.; W_=w+2*rb+14; k=Ln[i]; sd=1 if k%2==0 else -1; off=64+(W_/2)*abs(px_)+(k//2)*(1.02*(W_*abs(px_)+74*abs(py_))) if 1 else 0; X,Y=x+sd*px_*off,y+sd*py_*(off if abs(py_)>.3 else 40.)
            X=min(max(X,W_/2+20),(1235. if fly else 1880.)-W_/2); Y=Y if 60<=Y<=1020 else 60.+62*(k//2) if Y<60 else 1020.-62*(k//2); g=pop(t,T,.16,.4); e=0. if not fly else float(sm(u,*s.fly)); k_=1.
            if e>0: x2,y2,r2,f2,_=S_[j]; X2=x2-r2+f2*.5+(tw(nm,f2,900)+2*r2)/2; X,Y=X+(X2-X)*e,Y+(y2-Y)*e-60*math.sin(PI*e); k_=1+(f2/f-1)*e
            a=1. if fly else min(1.,(1.15-u)/.2); c.save(); c.translate(X,Y); c.scale(g*k_,g*k_); small(c,i,-W_/2+rb,0,rb,.12*math.sin(t*6+i),a); text(c,nm,-W_/2+2*rb+14,f*.36,f,"#FFFFFF",a,900,"l",out=9); c.restore()
    # --- a cut, complete ------------------------------------------------------------------------------
    def world(s,c,t,M,cx,cy,R,g=None,js=(),**k): s.G.paint(c,cx,cy,R,M,g,**k); js and scars(c,t,M,cx,cy,R,js)
    def ground(s,t,D=None,line=None,N=None): return Ground().burn(t,DG if D is None else D,FIRST if line is None else line,NORM if N is None else N)
    def shoot(s,c,t,cut,g,js=(),cx=GX,cy=GY,bob_=True,cam=None,trail_=True,**k):
        """globe, trail, sparks, Bob with the beam; cam: another camera than that of the cut; gives camera and radius back"""
        cam=cam or cut; M=cam.M(t); R=cam.R(t); s.world(c,t,M,cx,cy,R,g,js); trail_ and trail(c,t,cut,M,cx,cy,R); on=1. if cut.on(t) else 0.; x,y,z=spot(M,cx,cy,R,cut.at(t)); on=on*(z>.03)
        mz=s.bobgun(c,t,(x,y) if z>-.3 else None,on,**k) if bob_ else None
        if on and mz: th=2*math.sin(cut.thick/2/RE)*R if cut.thick else 0.; beam(c,*mz,x,y,t,max(9.,th*.8)); c.drawCircle(x,y,70.,skia.Paint(AntiAlias=True,Shader=rad(x,y,70.,(("#FFFFF0",1.,0),("#FFB040",.75,.22),("#FF3A2A",.28,.55),("#FF2030",0,1))),BlendMode=skia.BlendMode.kPlus))
        sparks(c,t,cut,lambda q: spot(cam.M(q),cx,cy,cam.R(q),cut.at(q))); return M,R
    def line(s,c,t,k,j,js,title=None,**kw):
        """one round of the game: everything"""
        cut=CUT[k]; O=s.order(cut,lambda i: FIRST[i]==j); M,R=s.shoot(c,t,cut,s.ground(t),js,**kw); s.board(c,t,cut,O,title or f"LINE {j+1}"); s.tags(c,t,cut,O,M,GX,GY,R); s.hud(c,t); return cut,M,R
    def wall(s,c,t,a,title,sub=None,keys=None):
        """all the names that are still there"""
        K=s.places(("w",title),lambda: [i for i in ALPH9 if DG[i]>a]); G=s.places(("wg",title),lambda: rows(K,24,158,1896,1062,kmax=8,fmax=60.,rf=.62)); big(c,title,960,84,104,t,a+.02,col=GOLD)
        for n,i in enumerate(K): x,y,R,tx_,by,f=G[i]; z=pop(t,a+.05+.35*(x/1920)+.10*(y/1080),.2,.25); z>0 and (small(c,i,x,y,R*z,.05*math.sin(t*1.3+i)),text(c,UP9[i],tx_,by,f*min(1.,z),"#FFFFFF",1,800,"l"))
    def cutout(s,i,R,pad=12,keep=None):
        """one country alone, cut out of the globe, as a picture (drawn once): image, width, height; its middle is in the middle; M for the same view"""
        def f():
            p=band9(i); m=unit(p.max(0)+p.min(0)); M=turn(m)
            for _ in range(3): q=p@M.T; x,y=(q[:,0].max()+q[:,0].min())/2,(q[:,1].max()+q[:,1].min())/2; m=unit(M.T@np.array([x,y,math.sqrt(max(0.,1-x*x-y*y))])); M=turn(m)
            q=p@M.T; W2,H2=(q[:,0].max()-q[:,0].min())*R+2*pad,(q[:,1].max()-q[:,1].min())*R+2*pad; k=2; z=surf(int(W2*k),int(H2*k)); g=z.getCanvas(); g.clear(skia.ColorTRANSPARENT); g.scale(k,k); s.G.paint(g,W2/2,H2/2,R,M,Ground().only([i]),rim=0.,glow=0.,lum=1.12); return z.makeImageSnapshot().withDefaultMipmaps(),W2,H2,M,i
        return s.places(("cut",i,round(R,2)),f)
    def drawcut(s,c,i,R,x,y,k=1.,a=1.): im,w,h,M,p=s.cutout(i,R); c.drawImageRect(im,skia.Rect.MakeXYWH(x-w*k/2,y-h*k/2,w*k,h*k),SP,skia.Paint(Alphaf=a)); return M,p
    # --- a question -------------------------------------------------------------------------------------
    def quiz(s,c,t,a,b,k,q_,opts,ph,good,sc,ans,th=None,pic=None):
        """q_: lines of the question [(text, words when it comes)]; opts: three answers; ph: the words when they come; good: index; ans: key of the answer"""
        q0,q1=ask(sc); R_=t>=AT[ans]; panel(c,70,120,1310,920,pop(t,a+.05,.2,0),34); n=len(q_); fm=112. if n<3 else 92.; f0=min(fit(tx,fm,900,1230) for tx,_ in q_); y=120+(330 if n<3 else 375)/2-(n-1)*f0*.62+4
        for m,(tx,w) in enumerate(q_): f=fit(tx,fm,900,1230); big(c,tx,725,y,f,t,W(k,w,-.05),b,"#FFFFFF" if m<n-1 else GOLD); y+=f0*1.24
        w=388; h=420 if n<3 else 385; y=450 if n<3 else 490
        for j,o in enumerate(opts):
            u=pop(t,W(k,ph[j],-.03),.22,.18); g_=R_ and j==good; bad=R_ and j!=good
            if u<=0: continue
            g=u*(1+.07*g_*math.exp(-3*(t-AT[ans]))); X=107+j*(w+36)+w/2; f=.35 if bad else 1.; c.save(); c.translate(X,y+h/2); c.scale(g,g); rr(c,-w/2,-h/2,w,h,30,"#1E8F5A" if g_ else "#26305F",.96*f); rr(c,-w/2,-h/2,w,h,30,GREEN if g_ else "#9FB0FF",.9*f,5.); c.drawCircle(-w/2+52,-h/2+52,34,P(GOLD,f)); text(c,"ABC"[j],-w/2+52,-h/2+68,46,INK,f,900)
            if pic: pic(c,t,j,f); text(c,o,0,h/2-34,fit(o,50,900,w-50),"#FFFFFF",f,900)
            else: text(c,o,14,64,fit(o,180,900,w-60),"#FFFFFF",f,900)
            c.restore(); g_ and check(c,X+w/2-50,y+44,28,1.,13.,"#FFFFFF")
        ring(c,t,q0,q1,725,957,50); R_ and big(c,"+1 POINT",725,957,74,t,AT[ans]+.15,b,GREEN,rot=-3); s.column(c,t); s.says(c,t,1508.,742.,40,17,-1)
