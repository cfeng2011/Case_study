"""The kit for films with a script: the clock of the recordings, lips, names and flags of the 195 countries, small drawings (words that jump in, panels, chips, balls with faces), Gut, Math and Bob, questions with three answers, countries cut out of the globe, cameras.
A film has its own words.py (SEQ, lines, rec, clockof) and times.json; its modules start with: import words; from kit import *"""
import sys,os; import words,subprocess
HK=os.path.dirname(os.path.abspath(words.__file__)); _B3=os.path.dirname(os.path.abspath(__file__)); sys.path+=[_B3+"/../x07",_B3+"/../x09"]
from bob import *
from globe9 import *
import orbs as OR
HK=os.path.dirname(os.path.abspath(words.__file__)); T_=json.load(open(HK+"/times.json")); AT=T_["AT"]; DUR=T_["DUR"]; TS={k:a for k,a,_ in T_["SHOTS"]}; TE={k:b for k,_,b in T_["SHOTS"]}; STG=[tuple(x) for x in T_["ST"]]; END=T_["END"]; LINE=words.LINE; AL={}
GOLD="#FFC83D"; RED="#FF4D5E"; GREEN="#39D98A"; INK="#0A1030"; CYAN="#7FE3FF"; ORG="#FF8A3C"; BLUE="#4D94FF"; DEG=math.pi/180
def al(k):
    if k not in AL: AL[k]=words.clockof(k)
    return AL[k]
def W(k,ph,off=0.,n=0):
    """second at which the words ph begin in line k"""
    X,a,_=al(k); i=-1
    for _ in range(n+1): i=X.index(ph,i+1)
    return AT[k]+a[i]+off
def E_(k,ph,off=0.): X,_,b=al(k); return AT[k]+b[X.index(ph)+len(ph)-1]+off
def Z_(k): return AT[k]+DUR[k]
def st(name,sc=None,n=0): return [(a,b) for m,s,a,b in STG if m==name and (sc is None or s==sc)][n]
def ask(sc): return next((a,b) for s,a,b in T_["ASK"] if s==sc)
_LP={}
def lips(t,v):
    """how wide the mouth of voice v is open at second t"""
    if not _LP:
        f=HK+"/audio/lips.npz"; ks=list(AT); old=dict(np.load(f)) if os.path.exists(f) else {}; new=False
        for k in ks:
            n=int(DUR[k]*60)+1
            if k not in old or abs(len(old[k])-n)>2:
                x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",words.rec(k),"-f","f32le","-ac","1","-ar","12000","-"]),np.float32); m=len(x)//200; r=np.sqrt((x[:m*200].reshape(m,200)**2).mean(1)); r=np.convolve(r,(.25,.5,.25),"same"); old[k]=np.clip(r/max(1e-4,np.percentile(r,92)),0,1.15).astype(np.float32); new=True
        if new and os.path.isdir(HK+"/audio") and "/fake/" not in words.rec(ks[0]): np.savez(f,**{k:old[k] for k in ks})
        _LP.update({k:(AT[k],LINE[k][1],old[k]) for k in ks})
    for a,w,r in _LP.values():
        if w==v and a<=t<a+len(r)/60: return float(r[min(len(r)-1,int((t-a)*60))])
    return 0.
def talking(t,v,lead=.0,tail=.0):
    lips(0,"M"); return next((k for k,(a,w,r) in _LP.items() if w==v and a-lead<=t<a+len(r)/60+tail),None)
# --- names and flags ------------------------------------------------------------------------------------------------
SI=[IX[c] for c in CC9]; SHORT9={**SHORT,"Republic of the Congo":"Rep. Congo","Democratic Republic of the Congo":"DR Congo","Central African Republic":"Centr. Afr. Rep.","Papua New Guinea":"Papua N. Guinea","Guinea-Bissau":"Guinea-Bissau","Saint Vincent and the Grenadines":"St. Vincent","North Macedonia":"N. Macedonia","Equatorial Guinea":"Eq. Guinea","Solomon Islands":"Solomon Is.","Marshall Islands":"Marshall Is."}; SN9=[SHORT9.get(n,n) for n in NM9]; UP9=[n.upper() for n in SN9]; ALPH9=sorted(range(N9),key=lambda i:NM9[i].replace("São","Sao").replace("Tü","Tu")); fl9=lambda i: flagim(SI[i])
def blurp(col,a,w,b): p=P(col,a,w); p.setMaskFilter(blur(b)); return p
# --- small drawings ------------------------------------------------------------------------------
def pop(t,t0,d=.22,over=.35):
    """0 before t0, then it jumps to 1"""
    if t<t0: return 0.
    u=min(1.,(t-t0)/d); return u*(1+over*math.sin(u*PI))
def fade(t,a,b,i=.18,o=.18): return float(max(0.,min(1.,(t-a)/i,(b-t)/o)))
def ease(u): u=min(1.,max(0.,u)); return u*u*(3-2*u)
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
def chip(c,i,x,y,r,a=1.,ring=None,im=None):
    """the flag in a flat circle"""
    im=im or fl9(i); z=skia.Path().addCircle(x,y,r); iw,ih=im.width(),im.height(); q=min(iw,ih); sr=skia.Rect.MakeXYWH((iw-q)/2,(ih-q)/2,q,q); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); c.drawImageRect(im,sr,skia.Rect.MakeXYWH(x-r,y-r,2*r,2*r),SP,skia.Paint(Alphaf=a),skia.Canvas.kFast_SrcRectConstraint); c.restore(); c.drawCircle(x,y,r,P(ring or "#FFFFFF",a*(1 if ring else .6),max(1.2,r*(.13 if ring else .07))))
_SPR={}
def small(c,i,x,y,R,roll=0.,a=1.,ex=1.):
    """a small flag ball: the shader draws it once for every size, then it is only moved and turned"""
    M_=c.getTotalMatrix(); r=R*math.hypot(M_.getScaleX(),M_.getSkewY()); k=max(18,int(math.ceil(math.log(max(8.,r))/math.log(1.13)))); q=_SPR.get((i,k))
    if q is None: z=1.13**k; n=int(2*z+8); g=surf(n,n); h=g.getCanvas(); h.clear(skia.ColorTRANSPARENT); flag(h,fl9(i),n/2,n/2,z,0.,0.,.14,1.,.8); q=_SPR[i,k]=(g.makeImageSnapshot().withDefaultMipmaps(),z,n)
    im,z,n=q; m=n/2*R/z; p=skia.Paint(AntiAlias=True,Alphaf=a); ex!=1. and p.setColorFilter(skia.ColorFilters.Blend(skia.Color4f(min(1.,ex),min(1.,ex),min(1.,ex),1.).toColor(),skia.BlendMode.kModulate)); c.save(); c.translate(x,y); c.rotate(math.degrees(roll)); c.drawImageRect(im,skia.Rect.MakeLTRB(-m,-m,m,m),SP,p); c.restore()
def ball(c,i,x,y,R,t,a=1.,face_=1,say=0.,mood=.7,look=(0,0),fear=0.,roll=0.,ex=1.):
    ph=i*1.7; rl=roll+.06*math.sin(t*.9+ph); small(c,i,x,y,R,rl,a,ex) if R<=56. else flag(c,fl9(i),x,y,R,roll=rl,yaw=.22*math.sin(t*.7+ph),pitch=.14,al=a,vn=.8,ex=ex)
    if face_ and R>9: face(c,x,y,R,look=look,mood=mood-1.9*fear,brow=fear*.9,say=max(say,.55*fear),blink=1. if (t+ph)%3.9<.11 and fear<.3 else 0.,big=1.+.28*fear,al=a)
def rows(keys,x0,y0,x1,y1,kmax=9,fmax=92.,rf=.60,extra=0.,names=None):
    """names in columns, read from top to bottom: country -> (x,y,R of the ball, x of the name, baseline, size); extra = room behind the name (in letter sizes)"""
    names=names or UP9; n=len(keys); W1={i:tw(names[i],100,800)/100+extra for i in keys}; u=sorted(W1.values()); typ=u[min(n-1,int(.86*n))]; best=None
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
def ringmark(c,x,y,r,t,col=GOLD,a=1.,w=5.):
    """a ring that pulses around a small place"""
    c.drawCircle(x,y,r,P(col,a,w)); q=(t*.9)%1; c.drawCircle(x,y,r*(1+1.1*q),P(col,a*(1-q)**2*.8,w*(1-q)+1))
def thoughts(k):
    """a long line in pieces that fit into a bubble: [(second, words)]"""
    import re; X,a,_=al(k); o=[]; p=0
    for m in re.finditer(r"[^.!?]+[.!?]+",X):
        tx=m.group().strip(); i=m.start()+len(m.group())-len(m.group().lstrip())
        if o and (len(o[-1][1].split())<3 or len(tx.split())<2 or len(o[-1][1])+len(tx)<30): o[-1][1]+=" "+tx
        else: o.append([AT[k]+a[i],tx])
    return [tuple(x) for x in o] or [(AT[k],X)]
class View:
    """a camera that goes from place to place: keys (second, lon, lat, radius of the globe[, roll]); smooth = it does not stop in between"""
    def __init__(s,keys): s.K=[(k[0],turn(ll(k[1],k[2]),k[4] if len(k)>4 else 0.),math.log(k[3])) for k in keys]
    def _u(s,t):
        K=s.K; i=0
        while i+1<len(K) and K[i+1][0]<=t: i+=1
        if t<=K[0][0] or i+1>=len(K): return K[0 if t<=K[0][0] else -1],None,0.
        u=(t-K[i][0])/(K[i+1][0]-K[i][0]); return K[i],K[i+1],u*u*(3-2*u)
    def M(s,t): a,b,u=s._u(t); return a[1] if b is None else mix(a[1],b[1],u)
    def R(s,t): a,b,u=s._u(t); return math.exp(a[2] if b is None else a[2]+(b[2]-a[2])*u)
class Glide(View):
    """the same, but the way is smoothed over sig seconds: no stop, no jerk"""
    def __init__(s,keys,sig=.30):
        super().__init__(keys); s.ta=keys[0][0]-1.5; s.tb=keys[-1][0]+1.5; tt=np.arange(s.ta,s.tb,1/60); Q=[]; r=[]
        for t in tt: q=q9(View.M(s,t)); Q.append(-q if Q and q@Q[-1]<0 else q); r.append(math.log(View.R(s,t)))
        m=int(sig*180); w=np.exp(-.5*(np.arange(-m,m+1)/(sig*60))**2); w/=w.sum(); Q=np.pad(np.array(Q),((m,m),(0,0)),mode="edge"); s.Q=np.stack([np.convolve(Q[:,k],w,"valid") for k in range(4)],1); s.Q/=np.linalg.norm(s.Q,axis=1)[:,None]; s.r=np.convolve(np.pad(np.array(r),m,mode="edge"),w,"valid")
    def _i(s,t): u=min(max((t-s.ta)*60,0),len(s.Q)-1.001); return int(u),u-int(u)
    def M(s,t): i,f=s._i(t); q=s.Q[i]+(s.Q[i+1]-s.Q[i])*f; return m9(q/np.linalg.norm(q))
    def R(s,t): i,f=s._i(t); return math.exp(float(s.r[i]+(s.r[i+1]-s.r[i])*f))
class Kit:
    PICK=([],[]); DIE=np.full(N9,1e9); BX,BY,BR=1662.,152.,60.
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
    def bubb(s,c,t,who,x,y,sz=34,mx=18,side=1,keys=(),col="#15204A",bg="#FFFFFF"):
        """what somebody says, in a bubble"""
        k=talking(t,who,.02,.30)
        if k is None or k in keys: return
        P2=s.places(("say",k),lambda: thoughts(k)); j=max(0,sum(t>=p[0]-.06 for p in P2)-1); t0,tx=P2[j]; t1=P2[j+1][0]-.06 if j+1<len(P2) else Z_(k)+.30; u=t-t0+(.06 if j else 0.); v=t1-t; g=min(1.,max(0.,u/.14)); g*=1+.18*math.sin(g*PI); L=[""]
        for w in tx.split():
            if len(L[-1])+len(w)>mx and L[-1]: L.append("")
            L[-1]=(L[-1]+" "+w).strip()
        bubble(c,"|".join(L),x,y,sz,max(0.,min(1.,v/.15)),g,side=side,col=col,bg=bg)
    says=lambda s,c,t,x=150.,y=790.,sz=34,mx=18,side=1,keys=(): s.bubb(c,t,"G",x,y,sz,mx,side,keys)
    def duo(s,c,t,x0=112.,x1=306.,y=1070.,h=206.,cards=True,gk_={},mk_={},only="",a=1.):
        """Gut and Math at the lower edge, over their heads the country they have picked"""
        G,M=lips(t,"G"),lips(t,"M"); gk,mk=talking(t,"G"),talking(t,"M"); cur=[None,None]; sad=[0.,0.]; new=[0.,0.]
        for j,PK in enumerate(s.PICK):
            q=[p for p in PK if p[1]<=t<p[2]]; cur[j]=q[-1] if q else None
            if cur[j]: d=s.DIE[IX9[cur[j][0]]]; sad[j]=float(sm(t,d-.1,.3)); new[j]=max(0.,1-(t-cur[j][1])/1.1)
        if only!="M": kw=dict(say=G,mood=-1. if sad[0]>.4 else 1.,brow=-.9 if sad[0]>.4 else .3*(gk is not None),look=(.5,.5),arms=.55*(G>.25),jump=.10*abs(math.sin(t*9))*new[0],cheer=new[0]); kw.update(gk_); gut(c,x0+(3.5*math.sin(t*31) if .5<sad[0]<1 else 0),y,h*(1+.03*(G>.05)),t,**kw)
        if only!="G": kw=dict(say=M,mood=.8-1.1*sad[1]*(mk is None),look=(.5,.5) if mk is None else (-.3,.3),point=.8*(M>.2 and (t%5)<2.5),shock=.5*(0<sad[1]<1)); kw.update(mk_); mth(c,x1,y,h*(1+.03*(M>.05)),t,**kw)
        if cards:
            for j,X in((0,x0),(1,x1)):
                if not cur[j] or only=="MG"[j]: continue
                k,t0,_=cur[j]; i=IX9[k]; out=t>=s.DIE[i]; z=pop(t,t0,.25,.3); Y=y-h-84; c.save(); c.translate(X,Y); c.scale(z,z); chip(c,i,0,0,44,.45 if out else 1.,ring=RED if out else ("#FB8A34",BLUE)[j]); out and cross(c,0,0,28,1.,8.); nm=UP9[i]; f=fit(nm,25,800,190); text(c,nm,0,76,f,"#FFFFFF" if not out else "#FF9AA4",1,800,out=5); c.restore()
    def cutout(s,i,R,pad=12):
        """one country alone, cut out of the globe, as a picture (drawn once): image, width, height; its middle is in the middle; M for the same view"""
        def f():
            J=np.flatnonzero(WHO==i); ex=[float(np.ptp(PTS[OFF[j]:OFF[j+1]],axis=0).max()) for j in J]; p=np.concatenate([PTS[OFF[j]:OFF[j+1]] for j,e in zip(J,ex) if e>(.9 if CC9[i] in ("ec",) else .10)*max(ex)]); b=PTS[OFF[BIGP[i]]:OFF[BIGP[i]+1]]; m0=unit(b.mean(0)); p=p[p@m0>.94 if (b@m0).min()>.94 else p@m0>.3]; m=m0; M=turn(m)
            for _ in range(4): q=p@M.T; x,y=(q[:,0].max()+q[:,0].min())/2,(q[:,1].max()+q[:,1].min())/2; m=unit(M.T@np.array([x,y,math.sqrt(max(0.,1-x*x-y*y))])); M=turn(m)
            q=p@M.T; W2,H2=(q[:,0].max()-q[:,0].min())*R+2*pad,(q[:,1].max()-q[:,1].min())*R+2*pad; k=2; z=surf(int(W2*k),int(H2*k)); g=z.getCanvas(); g.clear(skia.ColorTRANSPARENT); g.scale(k,k); s.G.paint(g,W2/2,H2/2,R,M,Ground().only([i]),rim=0.,glow=0.,lum=1.12); return z.makeImageSnapshot().withDefaultMipmaps(),W2,H2,M,i
        return s.places(("cut",i,round(R,2)),f)
    def fitcut(s,i,w,h):
        """radius of the globe so that country i fits into w x h"""
        _,a,b,_,_=s.cutout(i,1000.); return 1000.*min((w-24)/max(1,a-24),(h-24)/max(1,b-24))
    def drawcut(s,c,i,R,x,y,k=1.,a=1.): im,w,h,M,p=s.cutout(i,R); c.drawImageRect(im,skia.Rect.MakeXYWH(x-w*k/2,y-h*k/2,w*k,h*k),SP,skia.Paint(Alphaf=a)); return M,p
    def quiz(s,c,t,a,b,k,q_,opts,ph,good,sc,ans,pic=None,box=(70,120,1310,920)):
        """q_: lines of the question [(text, words when it comes)]; opts: three answers; ph: the words when they come; good: index; ans: key of the answer"""
        q0,q1=ask(sc); R_=t>=AT[ans]; panel(c,*box,pop(t,a+.05,.2,0),34); n=len(q_); fm=112. if n<3 else 92.; f0=min(fit(tx,fm,900,1230) for tx,_ in q_); y=120+(330 if n<3 else 375)/2-(n-1)*f0*.62+4
        for m,(tx,w) in enumerate(q_): f=fit(tx,fm,900,1230); big(c,tx,725,y,f,t,W(k,w,-.05),b,"#FFFFFF" if m<n-1 else GOLD); y+=f0*1.24
        w=388; h=420 if n<3 else 385; y=450 if n<3 else 490
        for j,o in enumerate(opts):
            u=pop(t,W(k,ph[j],-.03),.22,.18); g_=R_ and j==good; bad=R_ and j!=good
            if u<=0: continue
            g=u*(1+.07*g_*math.exp(-3*max(0.,t-AT[ans]))); X=107+j*(w+36)+w/2; f=.35 if bad else 1.; c.save(); c.translate(X,y+h/2); c.scale(g,g); rr(c,-w/2,-h/2,w,h,30,"#1E8F5A" if g_ else "#26305F",.96*f); rr(c,-w/2,-h/2,w,h,30,GREEN if g_ else "#9FB0FF",.9*f,5.); c.drawCircle(-w/2+52,-h/2+52,34,P(GOLD,f)); text(c,"ABC"[j],-w/2+52,-h/2+68,46,INK,f,900)
            if pic: pic(c,t,j,f); text(c,o,0,h/2-34,fit(o,50,900,w-50),"#FFFFFF",f,900)
            else: text(c,o,14,64,fit(o,180,900,w-60),"#FFFFFF",f,900)
            c.restore(); g_ and check(c,X+w/2-50,y+44,28,1.,13.,"#FFFFFF")
        ring(c,t,q0,q1,725,957,50); R_ and big(c,"+1 POINT",725,957,74,t,AT[ans]+.15,b,GREEN,rot=-3)
