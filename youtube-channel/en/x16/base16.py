"""x16, base: everybody on Earth guesses a coin. The real numbers of the game (run.txt from flip.cpp), the crowd (thousands of flags in one go: who stands where, who is eaten when), the coin with its two faces, the times of the 37 rounds"""
import sys,os; H16=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H16,H16+"/../b3",H16+"/../sim",H16+"/../x04",H16+"/../x06"]
import words; from kit import *; from fabric import *; import fabric as FAB
from collections import OrderedDict
COIN=words.COIN; B0,B1=words.BITE0,words.BITE1; FL={int(k):tuple(v) for k,v in T_["FLIP"].items()}; BEAT=.5
HC,TC="#3D8BFF","#FF8A2E"; SIDE=dict(H=HC,T=TC); WORD=dict(H="HEADS",T="TAILS")
ZL=(22.,118.,718.,892.); ZR=(1202.,118.,1898.,892.); ZONE=dict(H=ZL,T=ZR); MOUTH=(960.,380.)
_c=json.load(open(H16+"/codes.json")); _R=[list(map(int,l.split())) for l in open(H16+"/run.txt")]; RUN=np.zeros((len(_R),N9),np.int64)
for _j,_q in enumerate(_c): RUN[:,IX9[_q]]=[r[2+_j] for r in _R]
TOT=RUN.sum(1); LEFT=(RUN>0).sum(1); ENDR=(RUN>0).sum(0); OUTR={r:[i for i in ALPH9 if ENDR[i]==r] for r in range(1,38)}      # ENDR: the round in which the last one of a country is eaten
assert TOT[0]==8178153745 and TOT[26]==100 and TOT[33]==1 and SN9[int(ENDR.argmax())]=="Indonesia" and [int(x) for x in LEFT[[10,20,23,29]]]==[194,162,108,9] and ENDR.max()==37
def rnd(t): return max((r for r in FL if FL[r][0]<=t),default=0)      # the round that is being played
def eaten(t,r):
    """0…1: how far the bite of round r has come"""
    return ease((t-FL[r][2]-B0-.12)/(B1-B0-.12))
# --- who stands where ---------------------------------------------------------------------------------------------------------
def slots(n,box,top=330.):
    """n places in a box, as large as possible: x, y (middle), width of a flag, and whether the flags have eyes and legs"""
    x0,y0,x1,y1=box; W_,H_=x1-x0,y1-y0
    def go(a,b):
        best=(0,1)
        for k in range(1,min(n,int(W_/4))+1): w=min(W_/k/a,H_/(-(-n//k))/b,top); best=(w,k) if w>best[0]*1.0001 else best
        return best
    w,k=go(1.40,1.34); G=w>=38
    if not G: w,k=go(1.15,.90)
    r=-(-n//k); cw,ch=min(W_/k,w*(1.62 if G else 1.3)),min(H_/r,w*(1.50 if G else 1.)); j=np.arange(n); a,b=j//k,j%k; m=np.where(a<r-1,k,n-k*(r-1)); return (x0+x1)/2+(b-(m-1)/2)*cw,(y0+y1)/2+(a-(r-1)/2)*ch,w,G,k
class Crowd:
    """rounds r0+1 … r1 with one flag for every `unit` people; the numbers of every country follow run.txt"""
    def __init__(s,unit,r0,r1,seed):
        s.unit,s.r0,s.r1=unit,r0,r1; m=np.zeros((r1-r0+1,N9),int); low=np.zeros(N9,int)
        for r in range(r1,r0-1,-1):
            x=RUN[r]/unit; k=np.maximum(low,np.floor(x+1e-9).astype(int)); d=int(round(TOT[r]/unit))-k.sum()
            while d>0: o=np.argsort(-(x-k),kind="stable")[:d]; k[o]+=1; d-=len(o)
            while d<0: o=[i for i in np.argsort(x-k,kind="stable") if k[i]>low[i]][:-d]; k[o]-=1; d+=len(o)
            m[r-r0]=k; low=k
        s.m=m; c=[]; D_=[]
        for i in range(N9):
            for j in range(m[0,i]): c.append(i); D_.append(r0+int((m[:,i]>j).sum()))
        rg=np.random.default_rng(seed); o=rg.permutation(len(c)); s.c=np.array(c)[o]; s.d=np.array(D_)[o]; n=len(c); s.n=n; s.z=rg.random(n); s.P={}; s.rounds=list(range(r0+1,r1+1)); assert [(s.d>r).sum() for r in range(r0,r1+1)]==[int(round(TOT[r]/unit)) for r in range(r0,r1+1)]
        X=np.zeros(n); Y=np.zeros(n); W_=np.zeros(n); G=False; first=rg.random(n); h=n//2
        for side,q in(("H",np.arange(h)),("T",np.arange(h,n))): x,y,w,g,_=slots(len(q),s.box(side)); X[q],Y[q],W_[q]=x,y,w; G=g
        s.I0=dict(x=X,y=Y,w=W_,g=np.full(n,G)); P0=s.I0
        for r in s.rounds:
            ids=np.flatnonzero(s.d>=r); X,Y,W_,G=np.zeros(n),np.zeros(n),np.zeros(n),np.zeros(n,bool)
            for side in "HT":
                q=ids[(s.d[ids]>r)==(COIN[r]==side)]
                if not len(q): continue
                x,y,w,g,k=slots(len(q),s.box(side)); v=P0["y"][q]; u=np.where(P0["x"][q]<960,P0["x"][q]-ZL[0],P0["x"][q]-ZR[0]); o=q[np.argsort(v+u*1e-4+rg.random(len(q))*1e-3,kind="stable")]; R=[]
                for a in range(0,len(q),k): z=o[a:a+k]; uz=np.where(P0["x"][z]<960,P0["x"][z]-ZL[0],P0["x"][z]-ZR[0]); R.append(z[np.argsort(uz,kind="stable")])
                o=np.concatenate(R); X[o],Y[o],W_[o],G[o]=x,y,w,g
            lo=ids[s.d[ids]==r]; rk=np.zeros(n); 
            if len(lo): e_=np.hypot(X[lo]-MOUTH[0],Y[lo]-MOUTH[1])+90*s.z[lo]; rk[lo]=(e_-e_.min())/max(1.,np.ptp(e_))
            s.P[r]=dict(ids=ids,x=X,y=Y,w=W_,g=G,rk=rk); P0=s.P[r]
    def box(s,side): x0,y0,x1,y1=ZONE[side]; return x0+10,y0+84,x1-10,y1-10
    def now(s,t):
        """everybody who is still to be seen: ids, x, y, w, rotation, mood (0 calm, 1 afraid, 2 happy), eyes and legs?"""
        rs=[r for r in s.rounds if FL[r][0]<=t]; r=rs[-1] if rs else None
        if r is None:
            if s.r0==0: r=s.rounds[0]
            else: q=s.I0; return np.arange(s.n),q["x"],q["y"],q["w"],np.zeros(s.n),0,q["g"],None
        sp,up,ld=FL[r]; P1=s.P[r]; ids=P1["ids"]; x,y,w,g=(P1[k][ids] for k in "xywg"); rot=np.zeros(len(ids)); P0=s.P.get(r-1,s.I0 if s.r0>0 else None); lose=s.d[ids]==r; mood=np.zeros(len(ids),int)
        if P0 is not None and t<sp+.62:
            u=np.clip((t-sp-.16*s.z[ids])/.44,0,1); u=u*u*(3-2*u); x0,y0,w0=(P0[k][ids] for k in "xyw"); far=np.abs(x-x0); x=x0+(x-x0)*u; y=y0+(y-y0)*u-np.sin(u*PI)*(10+.07*far); w=w0+(w-w0)*u; g=np.where(u<.5,P0["g"][ids],g)
        if t>=ld+.05:
            mood=np.where(lose,1,2); win=~lose; big_=w>15; z=t-ld-.05
            if z<1.3: y=y-np.where(win&big_,np.abs(np.sin(PI*(z/.325+0*s.z[ids])))*w*.20*max(0.,1-z/1.3),0.); x=x+np.where(lose&big_,np.sin(t*63+ids)*w*.035,0.)
            e_=(t-ld-B0-.52*P1["rk"][ids])/(B1-B0-.52); u=np.where(lose,np.clip(e_,0,1),0.)
            if u.any():
                f=u**1.9; dx,dy=MOUTH[0]-x,MOUTH[1]-y; L=np.hypot(dx,dy)+1e-6; k=np.sin(PI*u)*(.10+.16*s.z[ids])*L*np.where(ids%2,1,-1); x=x+dx*f-dy/L*k; y=y+dy*f+dx/L*k; w=w*(1-.86*f); rot=rot+u*u*(3+5*s.z[ids])*np.where(ids%2,1,-1)
            keep=u<1; return ids[keep],x[keep],y[keep],w[keep],rot[keep],mood[keep],g[keep],r
        return ids,x,y,w,rot,mood,g,r
    def still(s,t):
        """(round, part) while nobody moves: the picture can be kept"""
        r=rnd(t); r=r if r in s.rounds else None
        if r is None: return (s.r0,"I") if s.r0>0 else (1,"A") if t<FL[1][2]+.05 else None
        sp,up,ld=FL[r]; return (r,"A") if sp+.64<=t<ld+.05 or (r==1 and t<ld+.05) else (r,"B") if t>=ld+max(B1,1.36)+.02 else None
# --- thousands of flags in one go ----------------------------------------------------------------------------------------------
def qz16(q): return q
_AT=OrderedDict()
def guest16(c,q,x,y,w,mood=0,t=0.,**k):
    """a flag with eyes, arms and legs (x15's party guest); y = its middle"""
    from base15g import guest
    kw=dict(dance=0.,sh=False,blink=False,look=(0,.25),lid=.10); kw.update([{}, dict(fear=1.,up=.55,lid=0.,look=(0,-.3)), dict(up=1.,lid=0.,look=(0,-.2))][mood]); kw.update(k); guest(c,q,x,y+w*.575,w,t,**kw)
def atlas(w,mood,eyes):
    """all 195 flags w pixels wide in one picture: (picture, size of a cell, width)"""
    w=max(6,int(math.ceil(w))); w=w if w<48 else int(math.ceil(w/6)*6); k=(w,mood if eyes else 0,eyes)
    if k not in _AT:
        cw,ch=(int(w*1.66)+4,int(w*1.52)+4) if eyes else (w+4,int(w*.75)+5); m=max(1,min(15,8000//cw)); g_=surf(cw*m,ch*(-(-N9//m))); g=g_.getCanvas(); g.clear(skia.ColorTRANSPARENT)
        for i in range(N9):
            b,a=divmod(i,m); X,Y=a*cw+cw/2,b*ch+ch/2; g.save(); g.clipRect(skia.Rect.MakeXYWH(a*cw,b*ch,cw,ch)); guest16(g,CC9[i],X,Y+w*.03,w,mood) if eyes else cardf(g,CC9[i],X,Y,w,sh=False); g.restore()
        _AT[k]=(g_.makeImageSnapshot().withDefaultMipmaps(),cw,ch,m,w)
        while len(_AT)>3 and (len(_AT)>14 or sum(z[0].width()*z[0].height() for z in _AT.values())>80e6): _AT.popitem(last=False)      # at most ≈ 430 MB for every process
    _AT.move_to_end(k); return _AT[k]
def flock(c,m0,cc,x,y,w,rot,mood,g,a=1.):
    """draws flags: cc countries, x y middle, w width, rot radians, mood, g = with eyes and legs"""
    n=len(cc); mood=np.broadcast_to(mood,(n,)); g=np.broadcast_to(g,(n,)); w=np.broadcast_to(np.asarray(w,float),(n,)); rot=np.broadcast_to(rot,(n,))
    for e_ in(False,True):
        for md in(range(3) if e_ else (None,)):
            q=np.flatnonzero((g==e_)&((mood==md) if e_ else True)&(w>.8))
            if not len(q): continue
            im,cw,ch,m,wa=atlas(float(w[q].max())*m0,md or 0,e_); k=w[q]/wa; co,si=k*np.cos(rot[q]),k*np.sin(rot[q]); tx=x[q]-(co*cw/2-si*ch/2); ty=y[q]-(si*cw/2+co*ch/2); T=[skia.RSXform(*z) for z in zip(co.tolist(),si.tolist(),tx.tolist(),ty.tolist())]; I=cc[q]; R=[skia.Rect.MakeXYWH((i%m)*cw,(i//m)*ch,cw,ch) for i in I.tolist()]; p=skia.Paint(AntiAlias=True); c.drawAtlas(im,T,R,[int(255*a)<<24|0xFFFFFF]*len(q),skia.BlendMode.kModulate,SP,None,p)
# --- the coin -------------------------------------------------------------------------------------------------------------------
_CO={}
def coinface(side):
    """512 x 512: gold with an enamel middle; HEADS = the head of the black hole, TAILS = a comet with its tail"""
    if side not in _CO:
        q=surf(512,512); c=q.getCanvas(); c.clear(skia.ColorTRANSPARENT); c.translate(256,256); col=SIDE[side]; c.drawCircle(0,0,250,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(-200,-220),(200,230)],[C4("#FFF3B8"),C4("#FFC83D"),C4("#C47F12"),C4("#FFD86A")],[0,.35,.75,1])))
        for i in range(72): a=i*PI/36; c.drawLine(238*math.cos(a),238*math.sin(a),249*math.cos(a),249*math.sin(a),P("#8A5408",.55,4.))
        c.drawCircle(0,0,222,P("#8A5408",.9,7.)); c.drawCircle(0,0,214,skia.Paint(AntiAlias=True,Shader=rad(-60,-80,330,((mixk(col,"#FFFFFF",.30),1,0),(col,1,.45),(mixk(col,"#000020",.45),1,1))))); [text(c,ch_,0,0,1,GOLD,0) for ch_ in ""]
        if side=="H":
            c.save(); c.translate(0,-34); c.save(); c.scale(1,.42); c.drawCircle(0,0,196,P("#FFE9A0",1,26.)); c.restore(); c.drawCircle(0,0,118,P("#FFE9A0")); c.drawCircle(0,0,108,P("#120A2A")); c.save(); c.scale(1,.42); c.drawArc(skia.Rect.MakeLTRB(-196,-196,196,196),14,152,False,P("#FFE9A0",1,26.)); c.restore()
            for sg in(-1,1): c.drawOval(skia.Rect.MakeLTRB(sg*42-29,-62,sg*42+29,6),P("#FFF6D8")); c.drawCircle(sg*42,-24,15,P("#120A2A"))
            c.drawPath(skia.Path().moveTo(-62,26).quadTo(0,92,62,26).close(),P("#FFE9A0")); c.restore()
        else:
            for j,(l,w_,yy) in enumerate(((250,34,-52),(292,44,0),(236,30,50))): p=skia.Path().moveTo(78,-34+yy*.5-w_/2).quadTo(-40,-44+yy*1.15,-l*.66,10+yy*1.05).quadTo(-30,-14+yy*1.05,78,-34+yy*.5+w_/2).close(); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(-190,0),(80,0)],[C4("#FFE9A0",.10),C4("#FFF6D8",1)])))
            c.drawCircle(92,-36,66,P("#FFF6D8")); c.drawCircle(92,-36,52,P("#FFC83D")); [c.drawCircle(92+dx,-36+dy,r_,P("#C47F12",.75)) for dx,dy,r_ in((-16,-14,11),(14,6,14),(-8,20,7),(22,-22,7))]
        f=64; text(c,WORD[side],0,140,f,"#3A1E02",.9,900,out=3); text(c,WORD[side],0,137,f,"#FFF6D8",1,900); c.drawArc(skia.Rect.MakeLTRB(-236,-236,236,236),200,70,False,P("#FFFFFF",.55,9.)); _CO[side]=q.makeImageSnapshot().withDefaultMipmaps()
    return _CO[side]
def coin(c,x,y,R,th=0.,a=1.,glow_=0.):
    """th: how far it is turned (0 = heads, pi = tails)"""
    co,si=math.cos(th),math.sin(th); side="H" if co>=0 else "T"; k=max(.03,abs(co)); d=.13*R*abs(si); sg=1 if si*co>=0 else -1
    if glow_>0: c.drawCircle(x,y,R*1.9,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=rad(x,y,R*1.9,(("#FFE28A",.75*glow_,0),("#FFB52E",.30*glow_,.5),("#FF8A00",0,1)))))
    c.save(); c.translate(x,y); [c.drawOval(skia.Rect.MakeLTRB(-R*.98,-R*.98*k+sg*d*j/4,R*.98,R*.98*k+sg*d*j/4),P("#9A6410" if j<4 else "#6E430A",a)) for j in(4,3,2,1)]; c.scale(1,k); c.drawImageRect(coinface(side),skia.Rect.MakeLTRB(-R,-R,R,R),SP,skia.Paint(Alphaf=a)); k<.6 and c.drawCircle(0,0,R*.98,P("#000010",.35*(1-k/.6)*a)); c.restore()
def minicoin(c,x,y,r,side,a=1.,k=1.):
    """a small one for the list of results"""
    if k<=0: return
    c.save(); c.translate(x,y); c.scale(k,k); c.drawCircle(0,0,r,P("#FFC83D",a)); c.drawCircle(0,0,r*.84,P(SIDE[side],a)); text(c,side,0,r*.46,r*1.28,"#FFFFFF",a,900); c.restore()
CY,CR=742.,84.      # where the coin lies, its radius
def coinat(t,r=None):
    """height and turn of the coin at second t"""
    r=rnd(t) if r is None else r
    if r==0: return CY,0.,0.
    sp,up,ld=FL[r]; a=0. if COIN[r-1]!="T" else PI; b=0. if COIN[r]=="H" else PI
    if t<up: return CY,a,0.
    if t>=ld: z=t-ld; return CY-16*abs(math.sin(min(1.,z/.24)*PI))*(z<.24),b,0.
    u=(t-up)/(ld-up); N=max(2,round((ld-up)*2.2)); return CY-235*min(1.35,(ld-up)/1.9)**.5*4*u*(1-u),a+(2*PI*N+b-a)*u,1.
