"""x04: the clock of the film, the list of balls, and small drawings"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+"/../b3"]
from parade import *
import words,tune
T_=json.load(open(D+"/times.json")); LA=json.load(open(D+"/lands.json")); A_=D+"/art/"; AT=T_["AT"]; AL={}
CY="#7FE3FF"; PI=math.pi
def al(k):
    if k not in AL: j=json.load(open(f"{D}/audio/{k}.json")); AL[k]=("".join(j["characters"]),j["character_start_times_seconds"],j["character_end_times_seconds"])
    return AL[k]
def W(k,ph,off=0.,n=0):
    """second at which a phrase of line k is said (n: the n-th time it occurs)"""
    X,a,_=al(k); i=-1
    for _ in range(n+1): i=X.index(ph,i+1)
    return AT[k]+a[i]+off
def E_(k,ph,off=0.): X,_,b=al(k); return AT[k]+b[X.index(ph)+len(ph)-1]+off
def Z_(k): return AT[k]+T_["DUR"][k]
MOON=dict(deimos=(12.4,"Deimos","moon of Mars"),phobos=(22.16,"Phobos","moon of Mars"),amalthea=(167.,"Amalthea","moon of Jupiter"),janus=(178.4,"Janus","moon of Saturn"),phoebe=(213.,"Phoebe","moon of Saturn"),hyperion=(270.,"Hyperion","moon of Saturn"),mimas=(396.4,"Mimas","moon of Saturn"),proteus=(416.,"Proteus","moon of Neptune"),miranda=(471.6,"Miranda","moon of Uranus"),enceladus=(504.2,"Enceladus","moon of Saturn"),vesta=(522.77,"Vesta","asteroid"),ceres=(939.4,"Ceres","dwarf planet"),tethys=(1062.2,"Tethys","moon of Saturn"),dione=(1122.8,"Dione","moon of Saturn"),ariel=(1157.8,"Ariel","moon of Uranus"),umbriel=(1169.4,"Umbriel","moon of Uranus"),charon=(1212.,"Charon","moon of Pluto"),iapetus=(1468.6,"Iapetus","moon of Saturn"),oberon=(1522.8,"Oberon","moon of Uranus"),rhea=(1527.,"Rhea","moon of Saturn"),titania=(1577.8,"Titania","moon of Uranus"),eris=(2326.,"Eris","dwarf planet"),pluto=(2376.6,"Pluto","dwarf planet"),triton=(2705.2,"Triton","moon of Neptune"),europa=(3121.6,"Europa","moon of Jupiter"),moon=(3474.8,"The Moon","our moon"))
GUEST=dict(tx=(470.57,"Texas","not a country"),gl=(830.36,"Greenland","biggest island"))
TOWER=dict(esb=("va",.381,.17,"Empire State|Building","381 m to the roof"),burj=("mc",.828,.17,"Burj Khalifa","828 m"),everest=("kn",8.849,15.,"Mount Everest","8.8 km"))
DI={q["c"]:q["d"] for q in LA}; NC={q["c"] for q in LA}
TS={k:a for k,a,_ in T_["SHOTS"]}; TS["end"]=T_["END"]
def zoomer():
    """how wide the ball in the middle is on the screen"""
    Z=dict(va=430,mc=430,kn=400,mt=318,b2=430,b4=430,jm=430,ls=400,be=420,md=420,ch=430,c3=430,nl=440,hr=400,d0=420,kr=410,np=420,d3=430,ph=400,d4=410,jp=410,es=420,fr=420,e1=420,cl=175,e2=430,mn=380,id=330,gl=400,ar=420,f2=250,au=420,cn=330,f5=300,ru=430,g1=400,g2=545,g3=545,g4=470); Z["in"]=430
    t=np.arange(0,T_["END"]+2,1/30); v=np.full(len(t),345.)
    for k,d in Z.items(): a,b=AT[k]-.35,Z_(k)+(1.2 if k in("d4","g2","f2") else .1); v[(t>=a)&(t<=b)]=d
    h=np.hanning(55); h/=h.sum(); v=np.exp(np.convolve(np.pad(np.log(v),27,mode="edge"),h,"valid")); return lambda q: float(np.interp(q,t,v))
def build():
    I=[Item(q["c"],"flag",q["d"],q["l"]) for q in LA]+[Item(k,"moon",d,n,s) for k,(d,n,s) in MOON.items()]+[Item(k,"guest",d,n,s) for k,(d,n,s) in GUEST.items()]; I.sort(key=lambda q:q.d)
    for k,(after,h,w,n,s) in TOWER.items(): i=[q.k for q in I].index(after); I.insert(i+1,Item(k,"tower",h,n,s,w=w))
    N={q.k:q for q in I}; KEY=[(t,k) for t,k in T_["KEYS"]]; i=[j for j,(t,k) in enumerate(KEY) if abs(t-W("f5","waiting"))<.01][0]; KEY[i]=(W("f5","Pluto"),"eris"); KEY.insert(i+1,(W("f5","waiting",.3),"eris"))
    for t,k in KEY: N[k].wake=min(N[k].wake,t)
    N["esb"].wake=W("va","Empire"); N["burj"].wake=W("mc","Burj"); N["everest"].wake=W("kn","Mount"); N["de"].wake=W("d4","Germany"); N["jp"].wake=W("d4","Japan"); N["tg"].wake=W("hr","Togo"); N["pluto"].wake=W("f5","Pluto"); N["ru"].wake=W("ru","Russia"); N["sa"].wake=W("gl","Saudi"); N["eris"].wake=W("f5","left")
    P_=Parade(I,KEY,zoomer()); f=np.array([float(P_.f(t)) for t in P_.T])
    for j,q in enumerate(I):
        if q.wake>1e8: k=np.where(f>=j-.40)[0]; q.wake=float(P_.T[k[0]]) if len(k) else 1e9
    P_.order=sorted([q for q in I if q.kind!="tower" and q.wake<1e8],key=lambda q:q.wake); return P_
# --- small drawings ------------------------------------------------------------
def kmi(d): return size(d)
def tag(c,s_,x,y,sz=40,col=FG,a=1.,bg="#0B1130",al_="c",w=800,ba=.80):
    if a<=0: return
    L=s_.split("|"); m=max(tw(q,sz,w) for q in L); X=x-m/2 if al_=="c" else x-m if al_=="r" else x; rr(c,X-sz*.5,y-sz*.98,m+sz,sz*1.18*len(L)+sz*.20,sz*.42,bg,ba*a); [text(c,q,X+m/2,y+i*sz*1.18,sz,col,a,w) for i,q in enumerate(L)]
def arrow(c,x0,y0,x1,y1,col=YEL,w=6,a=1.,both=False):
    p=P(col,a,w); c.drawLine(x0,y0,x1,y1,p); g=math.atan2(y1-y0,x1-x0); h=w*3.2
    for X,Y,G in([(x1,y1,g)]+([(x0,y0,g+PI)] if both else [])): c.drawPath(skia.Path().moveTo(X-h*math.cos(G-.5),Y-h*math.sin(G-.5)).lineTo(X,Y).lineTo(X-h*math.cos(G+.5),Y-h*math.sin(G+.5)),p)
def dash(c,x0,y0,x1,y1,col=CY,a=1.,w=4,on=18,off=12): p=P(col,a,w); p.setPathEffect(skia.DashPathEffect.Make([on,off],0)); c.drawLine(x0,y0,x1,y1,p)
def bubble(c,s_,x,y,sz=44,a=1.,g=1.,side=-1):
    """speech bubble, its tip at x,y"""
    if g<=0: return
    w=tw(s_,sz,800)+sz*1.1; h=sz*1.7; c.save(); c.translate(x,y); c.scale(g,g); X=-w*.25 if side<0 else -w*.75; c.drawPath(skia.Path().addRoundRect(skia.Rect.MakeXYWH(X,-h-sz*.55,w,h),sz*.6,sz*.6).moveTo(-sz*.28,-sz*.60).lineTo(0,0).lineTo(sz*.45,-sz*.60).close(),P("#FFFFFF",a)); text(c,s_,X+w/2,-h*.38-sz*.55+sz*.02,sz,"#15204A",a,800); c.restore()
def person(c,x,y,h,ph=0.,col="#FFC83D",leg="#22306B",rot=0.,skin="#F2BF92"):
    """a walking or running figure, h high, feet at x,y"""
    c.save(); c.translate(x,y); c.rotate(math.degrees(rot)); c.scale(h,h); s_=math.sin(ph); k=math.cos(ph)
    for q,z in((s_,.9),(-s_,1.)): c.drawLine(0,-.42,q*.20,-.02-max(0,-k if q==s_ else k)*.05,P(leg,1,.11))
    for q in(-s_,s_): c.drawLine(0,-.66,q*.19,-.47,P(skin,1,.075))
    c.drawLine(0,-.44,0,-.70,P(col,1,.20)); c.drawCircle(0,-.90,.115,P(skin)); c.drawArc(skia.Rect.MakeXYWH(-.125,-1.03,.25,.25),180,180,True,P("#4A2C1A")); c.restore()
SH=None
def shape(k,x,y,s_,lon0=None,lat0=None,merc=False,rot=0.,only=None,big=0):
    """outline of a country as a path: equal-area around its middle (km times s_), or as on a Mercator map (s_ per radian)"""
    global SH
    if SH is None: SH=json.load(open(A_+"shapes.json"))
    p=skia.Path(); R=6371.
    for r in (sorted(SH[k],key=len)[-big:] if big else SH[k] if only is None else SH[k][only:only+1]):
        a=np.radians(np.array(r)); lo,la=a[:,0],a[:,1]
        if merc: X=lo*s_; Y=-np.log(np.tan(PI/4+np.clip(la,-1.45,1.45)/2))*s_
        else: l0,b0=math.radians(lon0),math.radians(lat0); q=np.sqrt(2/(1+np.sin(b0)*np.sin(la)+math.cos(b0)*np.cos(la)*np.cos(lo-l0))); X=R*q*np.cos(la)*np.sin(lo-l0)*s_; Y=-R*q*(math.cos(b0)*np.sin(la)-math.sin(b0)*np.cos(la)*np.cos(lo-l0))*s_
        if rot: X,Y=X*math.cos(rot)-Y*math.sin(rot),X*math.sin(rot)+Y*math.cos(rot)
        p.addPoly([skia.Point(float(u+x),float(v+y)) for u,v in zip(X,Y)],True)
    return p
_fl={}
def fl(k):
    if k not in _fl: _fl[k]=load(f"{A_}flags/flag_{k}.png")
    return _fl[k]
_w={}
def wd(k):
    if k not in _w: _w[k]=(load(WT+f"w_{k}.png"),load(WT+f"h_{k}.png"))
    return _w[k]
def pic(k,own=0):
    if k not in _w: _w[k]=load(f"{A_}{k}.png" if own else f"{WT}{k}.png")
    return _w[k]
def art(k):
    if k not in _w: _w[k]=load(f"{A_}{k}.png")
    return _w[k]
def panel(c,x,y,w,h,a=1.): rr(c,x,y,w,h,26,"#0A1030",.86*a); rr(c,x,y,w,h,26,"#8FA2FF",.55*a,2.5)

def mixc(a,b,u): return "#"+"".join("%02X"%int(int(a[i:i+2],16)+(int(b[i:i+2],16)-int(a[i:i+2],16))*max(0,min(1,u))) for i in(1,3,5))
