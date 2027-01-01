"""x08, part 1: the clock, the 195 names and their letters, who is eaten when, small drawings. No whole picture is made here."""
import sys,os; H8=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H8)
import words,abc8 as A8,subprocess
sys.path.insert(1,H8+"/../x07")
from bob import *
H8=os.path.dirname(os.path.abspath(words.__file__)); T_=json.load(open(H8+"/times.json")); AT=T_["AT"]; DUR=T_["DUR"]; TS={k:a for k,a,_ in T_["SHOTS"]}; TE={k:b for k,_,b in T_["SHOTS"]}; STG=[tuple(x) for x in T_["ST"]]; END=T_["END"]; LINE=words.LINE; AL={}; W8=WD_+"/x08/"; W7=WD_+"/x07/"
GOLD="#FFC83D"; RED="#FF4D5E"; GREEN="#39D98A"; INK="#0A1030"; CYAN="#7FE3FF"; ORG="#FF8A3C"; BLUE="#4D94FF"; VOW="AEIOU"
def al(k):
    if k not in AL: AL[k]=words.clockof(k)
    return AL[k]
def W(k,ph,off=0.,n=0):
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
        f=H8+"/audio/lips.npz"; ks=list(AT); old=dict(np.load(f)) if os.path.exists(f) else {}; new=False
        for k in ks:
            n=int(DUR[k]*60)+1
            if k not in old or abs(len(old[k])-n)>2:
                x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",words.rec(k),"-f","f32le","-ac","1","-ar","12000","-"]),np.float32); m=len(x)//200; r=np.sqrt((x[:m*200].reshape(m,200)**2).mean(1)); r=np.convolve(r,(.25,.5,.25),"same"); old[k]=np.clip(r/max(1e-4,np.percentile(r,92)),0,1.15).astype(np.float32); new=True
        if new and os.path.isdir(H8+"/audio"): np.savez(f,**{k:old[k] for k in ks})
        _LP.update({k:(AT[k],LINE[k][1],old[k]) for k in ks})
    for a,w,r in _LP.values():
        if w==v and a<=t<a+len(r)/60: return float(r[min(len(r)-1,int((t-a)*60))])
    return 0.
def talking(t,v,lead=.0,tail=.0): return next((k for k,(a,w,r) in _LP.items() if w==v and a-lead<=t<a+len(r)/60+tail),None)
# --- names and letters --------------------------------------------------------------
NM=[A8.NM[k] for k in CC]; UP=[n.upper() for n in NM]; LET=[A8.LS[k] for k in CC]; ids=lambda q: [IX[c] for c in q]; ALPH=sorted(range(N_),key=lambda i:A8.plain(NM[i])); RK={i:n for n,i in enumerate(ALPH)}
_pl={}
def pl(ch):
    if ch not in _pl: _pl[ch]=A8.plain(ch)
    return _pl[ch]
_GL={}; SQ={}
def glyphs(s_,w=900,ls=.030):
    """the letters of a word at size 1: (letter, left edge, width), and the whole width"""
    k=(s_,w)
    if k not in _GL:
        x=0.; L=[]; q=sum(tw(ch,100,w)/100+ls for ch in s_); z=1. if q<9.6 else max(.66,9.6/q)      # long names are set narrower
        for ch in s_: m=tw(ch,100,w)/100*z; L.append((ch,x,m)); x+=m+ls*z
        _GL[k]=(L,x-ls*z); SQ[s_]=z
    return _GL[k]
def wide(s_,w=900): return glyphs(s_,w)[1]
_BL={}
def blob(s_,f,hit,part,w=900):
    """the letters of a word as one drawing: part 0 = those that are not in hit, 1 = those that are"""
    k=(s_,round(f,1),hit,part,w)
    if k not in _BL:
        L=[(ch,x) for ch,x,m in glyphs(s_,w)[0] if ch!=" " and bool(hit and pl(ch) and pl(ch) in hit)==bool(part)]; F=font(f,w); z=SQ[s_]
        if z<1: F=skia.Font(F.getTypeface(),f); F.setScaleX(z); F.setSubpixel(True); F.setEdging(skia.Font.Edging.kAntiAlias)
        _BL[k]=skia.TextBlob.MakeFromPosTextH("".join(q[0] for q in L),[q[1]*f for q in L],0.,F) if L else None
    return _BL[k]
def word(c,s_,x,y,f,hit="",col="#FFFFFF",hcol=RED,a=1.,al_="l",w=900,sh=True):
    """a word, baseline at y; the letters in hit get another color"""
    if a<=0: return
    m=wide(s_,w)*f; x-=0 if al_=="l" else m/2 if al_=="c" else m
    for part,cc_ in((0,col),(1,hcol)):
        b=blob(s_,f,hit,part,w)
        if b is not None: sh and c.drawTextBlob(b,x+f*.045,y+f*.06,P("#050818",.55*a)); c.drawTextBlob(b,x,y,P(cc_,a))
    return m
# --- places: every country is g = (x,y,R of the ball, x of the first letter, baseline, size of the letters) ---------------------
X0,X1,Y0,Y1=26.,1432.,126.,1064.; BX,BY=1683.,262.
def rows(keys,x0=X0,y0=Y0,x1=X1,y1=Y1,kmax=9,fmax=92.,q=.82,rf=.60):
    """names in columns, read from top to bottom"""
    n=len(keys); u=sorted(wide(UP[i]) for i in keys); typ=u[min(n-1,int(q*n))]; best=None
    for k in range(1,min(n,kmax)+1):
        r=math.ceil(n/k); ch=(y1-y0)/r; cw=(x1-x0)/k; f=min(fmax,ch*rf,cw*.95/(1.75+typ))
        if best is None or f>best[0]*1.01: best=(f,k,r,cw,ch)
    f,k,r,cw,ch=best; cw=min(cw,f*(2.6+typ)); ch=min(ch,f*1.9); ox=(x1-x0-cw*k)/2; oy=(y1-y0-ch*r)/2; o={}
    for j,i in enumerate(keys): a,b=divmod(j,r); R=.60*f; x=x0+ox+a*cw+R+f*.10; y=y0+oy+(b+.5)*ch; g=min(f,(cw-2*R-f*.62)/wide(UP[i])); o[i]=(x,y,R,x+R+f*.34,y+g*.36,g)
    return o
def grid(keys,x0=X0,x1=X1,y0=Y0,y1=Y1,cap=150.,fcap=60.,fq=.150):
    """balls as big as they can be, the name below"""
    n=len(keys); W_,H_=x1-x0,y1-y0; best=None
    for k in range(1,n+1):
        r=math.ceil(n/k); cw,ch=W_/k,H_/r; f=max(13.,min(fcap,fq*cw,.20*ch)); R=min(cw*.44,(ch-f*1.45)*.47,cap)
        if best is None or R>best[0]: best=(R,k,r,cw,ch,f)
    R,k,r,cw,ch,f=best; o={}
    for j,i in enumerate(keys): q,w_=divmod(j,k); m=min(k,n-q*k); x=x0+W_/2+(w_-(m-1)/2)*cw; y=y0+ch*(q+.5)-f*.62; g=min(f,cw*(.94 if fq<.16 else .88)/wide(UP[i])); o[i]=(x,y,R,x-wide(UP[i])*g/2,y+R+f*1.12,g)
    return o
# --- the games: who is eaten when ----------------------------------------------------
def spread(L,a,b,pins={},order=None):
    """seconds for all of L between a and b; pinned ones keep their own second"""
    L=sorted(L,key=order or RK.get); P_={IX[k]:v for k,v in pins.items()}; fr=[i for i in L if i not in P_]; o=dict(P_)
    for j,i in enumerate(fr): o[i]=a+(b-a)*(j/max(1,len(fr)-1) if len(fr)>1 else .5)
    return o
WALL=rows(ALPH,kmax=7,rf=.68); WALL0=rows(ALPH,24,16,1436,1070,kmax=7,rf=.68); near=lambda i: (1700-WALL[i][0])+.55*abs(WALL[i][1]-420)+120*math.sin(i*7.7)
ea=T_["EAT"]; G1={l:ids(g) for l,g in zip(A8.GAME1,A8.G1)}; MEAL={}
def meal(k,seg,l,o,view): MEAL[k]=dict(seg=seg,l=l,T=o,view=view,a=min(o.values()) if o else None,b=max(o.values()) if o else None)
meal("open","open","A",spread(ids(A8.GA[0]),*ea["open"],order=near),"wall")
meal("x","g1","X",{IX["mx"]:W("x4","gone",.22),IX["lu"]:W("x5","Adi",.30)},"rows")
meal("y","g1","Y",spread(G1["Y"],*ea["y"],{"it":W("y4","Italy",.45),"de":W("y4","Germany",.45),"eg":W("y4","Egypt",.45),"no":W("y4","Norway",.45),"ye":E_("y5","Yemen",.32)}),"rows")
meal("b","g1","B",spread(G1["B"],*ea["b"],{"br":W("b2","Brazil",.5),"be":W("b2","Belgium",.5),"cu":W("b2","Cuba",.45),"lb":W("b2","Lebanon",.5)}),"rows")
meal("j","g1","J",{IX[k]:W("j3",w,.55) for k,w in(("jp","Japan"),("jo","Jordan"),("jm","Jamaica"),("tj","Tajik"),("fj","Fiji"))},"rows")
meal("a","g1","A",spread(G1["A"],*ea["a"],{"us":W("a3","The United",.75),"cn":W("a3","China",.45),"in":W("a3","India",.45),"ru":W("a3","Russia",.45),"fr":W("a3","France",.45),"ca":W("a3","Canada",.45),"au":W("a3","Australia",.5),"vc":W("a4","Saint",.65)}),"rows")
meal("s","g1","S",{IX[k]:W("s3",w,.62) for k,w in(("se","Sweden"),("ph","Philipp"),("km","Comoros"),("ls","Lesotho"),("tl","Timor"),("li","Liech"))},"grid")
meal("t","g1","T",{IX[k]:W("t2",w,.62) for k,w in(("gb","United"),("me","Monte"),("tg","Togo"))},"grid")
meal("n","g1","N",{IX["ne"]:W("n2","Niger",.45)},"grid"); meal("g","g1","G",{IX["gr"]:W("g3","Greece",.42)},"grid"); meal("r","g1","R",{IX["pe"]:AT["f7"]+.62,IX["ma"]:AT["f7"]+.80},"three")
meal("up1","up","Q",spread(ids(A8.G2[0]),*ea["up1"],order=near),"wall"); meal("up2","up","U",{IX["iq"]:W("u10","Iraq",.35),IX["qa"]:W("u10","Qatar",.35)},"four"); meal("up3","up","Z",{IX["gq"]:AT["u11"]+.62},"four")
for j,l in enumerate(A8.FOUR): meal(f"four{j+1}","four",l,spread(ids(A8.G4[j]),*ea[f"four{j+1}"],order=near if j==0 else None),"wall" if j==0 else "grid")
SEG={"open":(0.,TS["rules"]),"g1":(TS["rules"],TS["odds"]),"odds":(TS["odds"],TS["up"]),"up":(TS["up"],TS["four"]),"four":(TS["four"],TS["cta"]),"end":(TS["cta"],END+9)}; DEAD={s:np.full(N_,1e9) for s in SEG}; BITES=[]
for k,m in MEAL.items():
    for i,t in m["T"].items(): DEAD[m["seg"]][i]=t; BITES.append((float(t),i,k))
BITES.sort(); BT=np.array([q[0] for q in BITES]); seg=lambda t: next(s for s,(a,b) in SEG.items() if a<=t<b)
def left(t,s=None): s=s or seg(t); return int((DEAD[s]>t).sum())
def alive(t,s=None): s=s or seg(t); return [i for i in ALPH if DEAD[s][i]>t]
DRAWN={"g1":[(l,AT[k]) for l,k in zip(A8.GAME1,("x1","y1","b1","j1","a1","s1","v1","t1","n1","g1","f7"))],"up":[(l,AT[k]) for l,k in zip(A8.GAME2,("u5","u9","u11"))],"four":[(l,W(k,w,-.02)) for l,k,w in zip(A8.FOUR,("q4","q5","q6","q7"),("A","E.","O.","I."))]}
BURP=[]
for k in("open","y","b","a","up1"):
    """after a big meal: (second, length, how heavy)"""
    b=MEAL[k]["b"]; nx=min([a for a in AT.values() if a>b+.45]+[1e9]); a=max(b+.30,max([Z_(q) for q in AT if Z_(q)<nx and AT[q]<b+.8]+[0.])+.02); BURP.append((a,max(.28,min(.55,nx-a+.02)),len(MEAL[k]["T"])/40))
def burp(t):
    for a,d,_ in BURP:
        if a<=t<a+d: u=(t-a)/d; return .85*math.sin(u*PI)**.5*(.85+.15*math.sin(t*75))
    return 0.
def gulp(t):
    """Bob's mouth: open just before every bite"""
    i=int(np.searchsorted(BT,t-.1)); v=0.
    for q in BT[i:i+3]: u=t-q; v=max(v,float(sm(u,-.50,.26))*(1-float(sm(u,.06,.14))))
    return v
# --- small drawings -------------------------------------------------------------------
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
def pop(t,t0,d=.22,over=.35):
    """0 before t0, then it jumps to 1"""
    if t<t0: return 0.
    u=min(1.,(t-t0)/d); return u*(1+over*math.sin(u*PI))
def big(c,tx,x,y,sz,t,t0,t1=1e9,col="#FFFFFF",w=900,pop_=.22,rot=0.,al_="c",shadow=True):
    """a word that jumps in and stays until t1"""
    if not t0<=t<t1: return
    k=pop(t,t0,pop_); a=min(1.,(t1-t)/.15); m=tw(tx,sz,w); dx=0 if al_=="c" else m/2 if al_=="l" else -m/2; c.save(); c.translate(x+dx,y); c.rotate(rot); c.scale(k,k); shadow and text(c,tx,0,sz*.35+sz*.045,sz,"#050818",.75*a,w); text(c,tx,0,sz*.35,sz,col,a,w); c.restore()
def panel(c,x,y,w,h,a=1.,r=26,col="#0A1030",edge="#8FA2FF",ba=.84): rr(c,x,y,w,h,r,col,ba*a); rr(c,x,y,w,h,r,edge,.50*a,2.5)
def tag(c,s_,x,y,sz=34,col="#FFFFFF",a=1.,bg="#0B1130",w=800,ba=.84):
    """words on a dark strip, middle at x,y"""
    if a<=0: return
    L=s_.split("|"); m=max(tw(q,sz,w) for q in L); h=sz*1.18*len(L)+sz*.30; rr(c,x-m/2-sz*.5,y-h/2,m+sz,h,sz*.42,bg,ba*a); [text(c,q,x,y-h/2+sz*1.05+i*sz*1.18,sz,col,a,w) for i,q in enumerate(L)]
def arrow(c,x0,y0,x1,y1,col=GOLD,w=6,a=1.):
    p=P(col,a,w); g=math.atan2(y1-y0,x1-x0); h=w*3.2; c.drawLine(x0,y0,x1,y1,p); c.drawPath(skia.Path().moveTo(x1-h*math.cos(g-.5),y1-h*math.sin(g-.5)).lineTo(x1,y1).lineTo(x1-h*math.cos(g+.5),y1-h*math.sin(g+.5)),p)
def fade(t,a,b,i=.18,o=.18): return float(max(0.,min(1.,(t-a)/i,(b-t)/o)))
def tile(c,ch,x,y,s_,col="#FFFFFF",bg="#26305F",a=1.,edge="#9FB0FF",rot=0.,handle=0.,hcol=GOLD):
    """one letter on a square s_ wide, middle at x,y; handle 0…1: a grip on top"""
    c.save(); c.translate(x,y); rot and c.rotate(rot)
    if handle>0: h=s_*.40*handle; z=skia.Path().moveTo(-s_*.26,-s_*.46).cubicTo(-s_*.26,-s_*.50-h,s_*.26,-s_*.50-h,s_*.26,-s_*.46); c.drawPath(z,P("#050818",.55*a,s_*.16)); c.drawPath(z,P(hcol,a,s_*.11))
    rr(c,-s_*.46,-s_*.46,s_*.92,s_*.92,s_*.17,bg,a); rr(c,-s_*.46,-s_*.46,s_*.92,s_*.92,s_*.17,edge,.85*a,max(1.,s_*.035)); text(c,ch,0,s_*.235,s_*.66,col,a,900); c.restore()
_SPR={}
def small(c,i,x,y,R,roll=0.,a=1.,ex=1.):
    """a small flag ball: the shader draws it once for every size, then it is only moved and turned"""
    M_=c.getTotalMatrix(); r=R*math.hypot(M_.getScaleX(),M_.getSkewY()); k=max(18,int(math.ceil(math.log(max(8.,r))/math.log(1.13)))); q=_SPR.get((i,k))
    if q is None: z=1.13**k; n=int(2*z+8); g=surf(n,n); h=g.getCanvas(); h.clear(skia.ColorTRANSPARENT); flag(h,flagim(i),n/2,n/2,z,0.,0.,.14,1.,.8); q=_SPR[i,k]=(g.makeImageSnapshot().withDefaultMipmaps(),z,n)
    im,z,n=q; m=n/2*R/z; p=skia.Paint(AntiAlias=True,Alphaf=a); ex!=1. and p.setColorFilter(skia.ColorFilters.Blend(skia.Color4f(min(1.,ex),min(1.,ex),min(1.,ex),1.).toColor(),skia.BlendMode.kModulate)); c.save(); c.translate(x,y); c.rotate(math.degrees(roll)); c.drawImageRect(im,skia.Rect.MakeLTRB(-m,-m,m,m),SP,p); c.restore()
SMALL=56.
def ball(c,i,x,y,R,t,a=1.,face_=0,say=0.,mood=.7,look=(0,0),fear=0.,roll=0.):
    ph=i*1.7; rl=roll+.06*math.sin(t*.9+ph); small(c,i,x,y,R,rl,a) if R<=SMALL else flag(c,flagim(i),x,y,R,roll=rl,yaw=.22*math.sin(t*.7+ph)*float(sm(R,SMALL,26.)),pitch=.14,al=a,vn=.8)
    if face_ and R>9: face(c,x,y,R,look=look,mood=mood-1.9*fear,brow=fear*.9,say=max(say,.55*fear),blink=1. if (t+ph)%3.9<.11 and fear<.3 else 0.,big=1.+.28*fear,al=a)
