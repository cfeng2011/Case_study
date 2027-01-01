"""x07, part 1: the clock of the film, when who is eaten, small drawings (flags, cards, big words). No picture is made here."""
import sys,os; H7=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H7)
import words,rules,subprocess
from bob import *
H7=os.path.dirname(os.path.abspath(__file__)); T_=json.load(open(H7+"/times.json")); AT=T_["AT"]; DUR=T_["DUR"]; TS={k:a for k,a,_ in T_["SHOTS"]}; TE={k:b for k,_,b in T_["SHOTS"]}; STG=[tuple(x) for x in T_["ST"]]; END=T_["END"]; LINE=words.LINE; AL={}; W7=WD_+"/x07/"
GOLD="#FFC83D"; RED="#FF4D5E"; GREEN="#39D98A"; INK="#0A1030"; CYAN="#7FE3FF"; ORG="#FF8A3C"
def al(k):
    if k not in AL: AL[k]=words.clockof(k)
    return AL[k]
def W(k,ph,off=0.,n=0):
    X,a,_=al(k); i=-1
    for _ in range(n+1): i=X.index(ph,i+1)
    return AT[k]+a[i]+off
def E_(k,ph,off=0.): X,_,b=al(k); return AT[k]+b[X.index(ph)+len(ph)-1]+off
def Z_(k): return AT[k]+DUR[k]
def st(name,sc=None): return next((a,b) for n,s,a,b in STG if n==name and (sc is None or s==sc))
def ask(sc): return next((a,b) for s,a,b in T_["ASK"] if s==sc)
_LP={}
def lips(t,v):
    """how wide the mouth of voice v is open at second t"""
    if not _LP:
        f=H7+"/audio/lips.npz"; ks=list(AT); old=dict(np.load(f)) if os.path.exists(f) else {}; new=False
        for k in ks:
            n=int(DUR[k]*60)+1
            if k not in old or abs(len(old[k])-n)>2:
                x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",words.rec(k),"-f","f32le","-ac","1","-ar","12000","-"]),np.float32); m=len(x)//200; r=np.sqrt((x[:m*200].reshape(m,200)**2).mean(1)); r=np.convolve(r,(.25,.5,.25),"same"); old[k]=np.clip(r/max(1e-4,np.percentile(r,92)),0,1.15).astype(np.float32); new=True
        if new and os.path.isdir(H7+"/audio"): np.savez(f,**{k:old[k] for k in ks})
        _LP.update({k:(AT[k],LINE[k][1],old[k]) for k in ks})
    for a,w,r in _LP.values():
        if w==v and a<=t<a+len(r)/60: return float(r[min(len(r)-1,int((t-a)*60))])
    return 0.
def talking(t,v,lead=.0,tail=.0): return next((k for k,(a,w,r) in _LP.items() if w==v and a-lead<=t<a+len(r)/60+tail),None)
# --- who is where -------------------------------------------------------------------
ABC=sorted(range(N_),key=lambda i:rules.plain(NAME[i])); RK={i:n for n,i in enumerate(ABC)}; ids=lambda q: [IX[c] for c in q]; GONE=[sorted(ids(g),key=RK.get) for g in rules.GONE]; LEFT=rules.LEFT; WIN=IX[rules.LAST[0]]
SURV=[list(ABC)]
for g in GONE: z_=set(g); SURV.append([i for i in SURV[-1] if i not in z_])
X0,X1,Y0,Y1=26.,1432.,126.,1064.; BX,BY=1683.,262.      # the stage on the left; the place of Bob on the right
def layout(n,X0=X0,X1=X1,Y0=Y0,Y1=Y1,cap=150.):
    """places of n balls, as big as they can be: (x,y) of each, radius, size of the names"""
    W_,H_=X1-X0,Y1-Y0; best=None
    for k in range(1,n+1):
        r=math.ceil(n/k); cw,ch=W_/k,H_/r; f=max(12.5,min(38.,.17*cw,.20*ch)); R=min(cw*.455,(ch-f*1.25)*.475,cap)
        if best is None or R>best[0]: best=(R,k,r,cw,ch,f)
    R,k,r,cw,ch,f=best; P_=[]
    for j in range(n): q,w=divmod(j,k); m=min(k,n-q*k); P_.append((X0+W_/2+(w-(m-1)/2)*cw,Y0+ch*(q+.5)-f*.55)) if q==r-1 and m<k and r<4 else P_.append((X0+cw*(w+.5),Y0+ch*(q+.5)-f*.55))
    return P_,R,f
LAY=[layout(max(1,len(s))) for s in SURV]; POS=[{i:p for i,p in zip(s,l[0])} for s,l in zip(SURV,LAY)]
RG=[st("regroup",f"r{n}")[0] if n<8 else st("two","r8")[0] if n==8 else st("winner","r9")[0] for n in range(1,10)]      # from here on the survivors of round n stand in their new order
PIN={1:{"ch":W("a11","My",-.05),"at":0.},2:{"jp":W("b10","Bye",.15),"au":W("b11","Australia",.25),"za":W("b11","South",.3),"ie":W("b11","Ireland",.2),"ke":W("b11","Kenya",.2)},3:{"ca":0.,"be":0.,"se":W("c8","Sweden",.2)},4:{"br":0.,"ec":1e9},5:{"it":W("e7","pizza",.05),"me":0.,"bg":0.},6:{"cn":W("f12","China",.2),"us":W("f12","United",.3),"vn":W("f12","Vietnam",.2),"cl":W("f12","Chile",.2),"cu":W("f12","Cuba",.2),"ar":0.,"uy":0.},7:{"kr":0.,"pl":W("g9","gone",.05),"ro":W("g9","gone",.05,1),"ci":0.},8:{"ye":0.,"bj":.1,"pe":1e9},9:{"eg":0.}}
GAP,LX,RUN_=238.,1150.,.90
class Belt:
    """the queue into Bob's mouth: who is eaten when, and where everybody is"""
    def __init__(s,n):
        s.n=n; s.a,s.b=st("belt",f"r{n}"); L=GONE[n-1]; t0,t1=T_["BELT"][str(n)]; m=len(L); s.T=np.linspace(t0,t1,m) if m>1 else np.array([t0]); slot=[None]*m
        for c,tm in sorted(PIN.get(n,{}).items(),key=lambda q:q[1]):
            if IX[c] in L: j=min((j for j in range(m) if slot[j] is None),key=lambda j:abs(s.T[j]-tm)); slot[j]=IX[c]
        it=iter([i for i in L if i not in slot]); s.L=[x if x is not None else next(it) for x in slot]; s.lanes=2 if m>=28 else 1; s.R=82. if s.lanes==2 else 108. if m>3 else 140.; gap=GAP if s.lanes==2 else 300. if m>3 else 420.; s.v=gap*(m-1)/max(.1,t1-t0)/s.lanes if m>1 else 420.; s.ly=(372.,792.) if s.lanes==2 else (610.,); s.tl=-RUN_-(LX-120.)/s.v
        s.go=[max(s.a+.55+.012*(j%9),s.T[j]+s.tl-.30) for j in range(m)]
    def at(s,j,t,mouth):
        """x, y, radius, stretch, direction, share of the fall 0…1, on the belt 0…1"""
        u=t-s.T[j]; i=s.L[j]; g0=POS[s.n-1][i]; r0=LAY[s.n-1][1]; m=float(sm(t,s.go[j],.50)); ly=s.ly[j%s.lanes]+7*math.sin(t*2.1+j)
        if u<-RUN_: x,y,th,w=LX+s.v*(u+RUN_),ly,0.,0.
        else:
            w=min(1.,(u+RUN_)/RUN_); q=.606*w+.394*w**3; P0,P1,P2,P3=(LX,ly),(LX+s.v*RUN_*.55,ly),(mouth[0]-170,mouth[1]+(ly-mouth[1])*.30),mouth; f=lambda a: tuple((1-a)**3*P0[k]+3*(1-a)**2*a*P1[k]+3*(1-a)*a*a*P2[k]+a**3*P3[k] for k in(0,1)); x,y=f(q); x2,y2=f(min(1.,q+.01)); x1,y1=f(max(0,min(1.,q+.01)-.02)); th=math.atan2(y2-y1,x2-x1)
        z=max(0.,(w-.30)/.70); return g0[0]+(x-g0[0])*m,g0[1]+(y-g0[1])*m,(r0+(s.R-r0)*m)*(1-.66*z**1.6),1+3.4*z*z,th,w,m
BELT={n:Belt(n) for n in range(1,10)}; DEAD=np.full(N_,1e9); BITES=[]
for n,b in BELT.items():
    for i,t in zip(b.L,b.T): DEAD[i]=t; BITES.append((float(t),i,n))
BITES.sort(); BT=np.array([q[0] for q in BITES]); left=lambda t: N_-int(np.searchsorted(BT,t,side="right"))
BURP=[]
for n_,b_ in BELT.items():
    """after every meal: (second, length, round)"""
    if n_<9: nx=min([a for a in AT.values() if a>b_.T[-1]+.60]+[1e9]); a=max(float(b_.T[-1])+.34,max([Z_(k) for k in AT if Z_(k)<nx and AT[k]<b_.T[-1]+.9]+[0.])+.02); BURP.append((a,max(.30,min(.34+.035*n_,nx-a+.04)),n_))
def burp(t):
    for a,d,_ in BURP:
        if a<=t<a+d: u=(t-a)/d; return .85*math.sin(u*PI)**.5*(.85+.15*math.sin(t*75))
    return 0.
def gulp(t):
    """Bob's mouth: open just before every bite"""
    i=int(np.searchsorted(BT,t-.1)); v=0.
    for q in BT[i:i+3]:
        u=t-q; v=max(v,float(sm(u,-.36,.20))*(1-float(sm(u,-.03,.10))))
    return v
# --- drawings -----------------------------------------------------------------------
_r43={}
def rect_(k):
    """a flag in its real 4:3 shape, sharp"""
    if k not in _r43: f=f"{W7}r43/{k}.png"; _r43[k]=load(f) if os.path.exists(f) else flagim(IX[k])
    return _r43[k]
def card_flag(c,k,x,y,w,a=1.,h=None,col="#FFFFFF",lw=3.):
    im=rect_(k); h=h or w*.75; r=skia.Rect.MakeXYWH(x-w/2,y-h/2,w,h); c.save(); c.clipRRect(skia.RRect.MakeRectXY(r,w*.03,w*.03),skia.ClipOp.kIntersect,True); c.drawImageRect(im,r,SP,skia.Paint(Alphaf=a)); c.restore(); c.drawRoundRect(r,w*.03,w*.03,P(col,.9*a,lw))
def chip(c,i,x,y,r,a=1.,ring=None):
    im=flagim(i); z=skia.Path().addCircle(x,y,r); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); c.drawImageRect(im,skia.Rect.MakeXYWH(x-r,y-r,2*r,2*r),SP,skia.Paint(Alphaf=a)); c.restore(); c.drawCircle(x,y,r,P(ring or "#FFFFFF",a*(1 if ring else .6),max(1.2,r*(.13 if ring else .07))))
def cross(c,x,y,r,a=1.,w=3.,col=RED): p=P(col,a,w); c.drawLine(x-r,y-r,x+r,y+r,p); c.drawLine(x+r,y-r,x-r,y+r,p)
def check(c,x,y,r,a=1.,w=5.,col=GREEN): c.drawPath(skia.Path().moveTo(x-r,y+.05*r).lineTo(x-.25*r,y+.75*r).lineTo(x+r,y-.75*r),P(col,a,w))
def big(c,tx,x,y,sz,t,t0,t1=1e9,col="#FFFFFF",w=900,pop_=.22,rot=0.,al_="c",shadow=True):
    """a word that jumps in and stays until t1"""
    if not t0<=t<t1: return
    u=min(1.,(t-t0)/pop_); k=u*(1+.35*math.sin(u*PI)); a=min(1.,(t1-t)/.15); m=tw(tx,sz,w); dx=0 if al_=="c" else m/2 if al_=="l" else -m/2; c.save(); c.translate(x+dx,y); c.rotate(rot); c.scale(k,k); shadow and text(c,tx,0,sz*.35+sz*.045,sz,"#050818",.75*a,w); text(c,tx,0,sz*.35,sz,col,a,w); c.restore()
def panel(c,x,y,w,h,a=1.,r=26,col="#0A1030",edge="#8FA2FF",ba=.84): rr(c,x,y,w,h,r,col,ba*a); rr(c,x,y,w,h,r,edge,.50*a,2.5)
def tag(c,s_,x,y,sz=34,col="#FFFFFF",a=1.,bg="#0B1130",w=800,ba=.84):
    """words on a dark strip, middle at x,y"""
    if a<=0: return
    L=s_.split("|"); m=max(tw(q,sz,w) for q in L); h=sz*1.18*len(L)+sz*.30; rr(c,x-m/2-sz*.5,y-h/2,m+sz,h,sz*.42,bg,ba*a); [text(c,q,x,y-h/2+sz*1.05+i*sz*1.18,sz,col,a,w) for i,q in enumerate(L)]
def arrow(c,x0,y0,x1,y1,col=GOLD,w=6,a=1.):
    p=P(col,a,w); g=math.atan2(y1-y0,x1-x0); h=w*3.2; c.drawLine(x0,y0,x1,y1,p); c.drawPath(skia.Path().moveTo(x1-h*math.cos(g-.5),y1-h*math.sin(g-.5)).lineTo(x1,y1).lineTo(x1-h*math.cos(g+.5),y1-h*math.sin(g+.5)),p)
def fade(t,a,b,i=.18,o=.18): return float(max(0.,min(1.,(t-a)/i,(b-t)/o)))
def env(c,x,y,w,t,opened=0.,a=1.,rot=0.):
    """the envelope with the name of the winner; opened 0…1"""
    h=w*.64; c.save(); c.translate(x,y); c.rotate(rot); z=skia.Rect.MakeXYWH(-w/2,-h/2,w,h); c.drawRoundRect(z,w*.05,w*.05,P("#F3E3C2",a)); k=1-2*min(1.,opened*1.0)
    if opened>.02: c.drawPath(skia.Path().moveTo(-w/2,-h/2+2).lineTo(0,-h/2+h*.55*k).lineTo(w/2,-h/2+2).close(),P("#D9BE8C",a))
    c.drawPath(skia.Path().moveTo(-w/2,h/2).lineTo(0,-h*.02).lineTo(w/2,h/2).close(),P("#E7D2A6",a)); c.drawRoundRect(z,w*.05,w*.05,P("#8A6A35",.9*a,w*.018))
    if opened<=.02: c.drawPath(skia.Path().moveTo(-w/2,-h/2+2).lineTo(0,h*.08).lineTo(w/2,-h/2+2).close(),P("#EAD7AE",a)); c.drawPath(skia.Path().moveTo(-w/2+3,-h/2+3).lineTo(0,h*.08).lineTo(w/2-3,-h/2+3),P("#8A6A35",.9*a,w*.018)); c.drawCircle(0,h*.06,w*.105,P("#C4283B",a)); text(c,"?",0,h*.06+w*.055,w*.15,"#FFFFFF",a,900)
    c.restore()
