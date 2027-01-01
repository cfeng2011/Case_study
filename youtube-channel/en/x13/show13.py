"""x13, part 1: Bob's tower. The seven rooms as machines (walls, pins, belts, windmills, drum, scale, flippers, cups), the marbles, Bob, the panel on the right with everybody who is still in"""
import sys,os; H13=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H13,H13+"/../race",H13+"/../b3",H13+"/../sim",H13+"/../x04",H13+"/../x06"]
import words; from kit import *
import rooms as RM; from rooms import TGO
RACE=RM.chain(0); AGAIN=RM.chain(0,eps=1e-7); TR={i+1:t for i,t in enumerate(RACE)}; TW=1320.; PX0=1348.; GO=T_["GO"]; SLW=T_["SLOW"]; SCN={1:"bell",2:"drum",3:"belts",4:"scale",5:"pin",6:"cups",7:"final"}
TH={1:dict(bg=("#0B1B5C","#1F4FB8","#081036"),k="#58C8FF",k2="#FFD24A",nm="THE BELL",ru="THE FULLEST BOX GETS EATEN"),2:dict(bg=("#2B0F5E","#7A35CC","#170838"),k="#D79BFF",k2="#FFD24A",nm="THE DRUM",ru="ONLY 110 GET OUT"),
 3:dict(bg=("#431A08","#B4551A","#1E0B06"),k="#FFB35C",k2="#FFE08A",nm="THE BELTS",ru="NO RULES. RUN!"),4:dict(bg=("#053A3E","#119085","#04202A"),k="#5CF0D0",k2="#FFD24A",nm="THE SCALE",ru="THE HEAVIER SIDE GETS EATEN"),
 5:dict(bg=("#420838","#B8207E","#1C0420"),k="#FF7FC8",k2="#7FE3FF",nm="PINBALL",ru="THE HOLE IS BOB'S MOUTH"),6:dict(bg=("#3E2C06","#A67C1C","#1E1404"),k="#FFDD6A",k2="#FF8A5C",nm="THE CUPS",ru="ONLY 1 MARBLE PER CUP"),7:dict(bg=("#0B1444","#3238A8","#3E0A20"),k="#9FB0FF",k2="#FFD24A",nm="THE FINAL",ru="ONLY THE FIRST ONE GETS OUT")}
def mixc(a,b,u): A=[int(a[i:i+2],16) for i in(1,3,5)]; B=[int(b[i:i+2],16) for i in(1,3,5)]; return "#%02X%02X%02X"%tuple(int(round(x+(y-x)*u)) for x,y in zip(A,B))
def dark(k,u=.5): return mixc(k,"#050818",u)
def light(k,u=.5): return mixc(k,"#FFFFFF",u)
def sec(n,t,key=None):
    """film second -> second of room n: the marbles fall in, wait, and at GO the doors open"""
    key=key or str(n); r=words.race(GO[key],SLW.get(key,[]),t)
    if r>=-.1: return TGO+r
    t0=min(ENTER.get(key,GO[key]-2.5),GO[key]-2.5); return min(max(0.,t-t0),TGO-.1)
ENTER={str(n):TS[q]+.10 for n,q in SCN.items()}
def film(n,s,key=None): key=key or str(n); return words.film(GO[key],SLW.get(key,[]),s)      # s = seconds after GO
# --- pieces of a machine ------------------------------------------------------------------------------------------------
def line_(c,p,k,a=1.,w=0): c.drawPath(p,P(k,a,w))
def poly(pts): p=skia.Path().moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; return p
def beam(c,pts,th,k,glow=True):
    """a wall: dark edge, color, light from above"""
    p=poly(pts); g=P(k,.50,2*th+10); g.setMaskFilter(blur(9)); g.setBlendMode(skia.BlendMode.kPlus); glow and c.drawPath(p,g); line_(c,p,"#04071C",.9,2*th+7); line_(c,p,dark(k,.38),1,2*th); c.save(); c.translate(0,-th*.16); line_(c,p,k,1,2*th*.66); c.translate(0,-th*.34); line_(c,p,light(k,.72),.85,max(1.6,th*.34)); c.restore()
def pin(c,x,y,r,k):
    c.drawCircle(x+r*.25,y+r*.55,r*1.05,P("#02040F",.45)); c.drawCircle(x,y,r+2.2,P("#04071C",.9)); c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Shader=rad(x-r*.35,y-r*.42,r*1.7,((light(k,.85),1,0),(k,1,.45),(dark(k,.55),1,1)))))
def bumper(c,x,y,r,k,k2,f=0.):
    """a round bumper; f: how freshly it was hit"""
    z=1+.10*f; c.save(); c.translate(x,y); c.scale(z,z); f>0 and c.drawCircle(0,0,r*(1.5+.5*(1-f)),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=rad(0,0,r*(1.5+.5*(1-f)),((light(k,.5),.75*f,0),(k,.40*f,.6),(k,0,1))))); c.drawCircle(r*.10,r*.22,r*1.02,P("#02040F",.42)); c.drawCircle(0,0,r+3,P("#04071C",.95)); c.drawCircle(0,0,r,skia.Paint(AntiAlias=True,Shader=rad(-r*.3,-r*.4,r*1.7,((light(k,.55+.4*f),1,0),(mixc(k,"#FFFFFF",.35*f),1,.5),(dark(k,.45*(1-f)),1,1))))); c.drawCircle(0,0,r*.70,P("#FFFFFF",.90)); c.drawCircle(0,0,r*.60,P(mixc(dark(k2,.15),"#FFFFFF",.75*f))); p=skia.Path()
    for i in range(10): a=-PI/2+i*PI/5; q=r*(.44 if i%2==0 else .19); (p.moveTo if i==0 else p.lineTo)(q*math.cos(a),q*math.sin(a))
    p.close(); c.drawPath(p,P("#FFFFFF",.95)); c.restore()
def hub(c,x,y,r,k): c.drawCircle(x,y,r+3,P("#04071C",.95)); c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Shader=rad(x-r*.3,y-r*.4,r*1.7,((light(k,.8),1,0),(k,1,.5),(dark(k,.5),1,1))))); c.drawCircle(x,y,r*.34,P("#04071C",.8))
def blades(c,x,y,arms,a,k,hr):
    co,si=math.cos(a),math.sin(a)
    for w,col,al in((7,"#04071C",.9),(0,dark(k,.30),1)):
        for x1,y1,x2,y2,th,h in arms: c.drawLine(x+co*x1-si*y1,y+si*x1+co*y1,x+co*x2-si*y2,y+si*x2+co*y2,P(col,al,2*th+w))
    for x1,y1,x2,y2,th,h in arms: X0,Y0,X1,Y1=x+co*x1-si*y1,y+si*x1+co*y1,x+co*x2-si*y2,y+si*x2+co*y2; c.drawLine(X0,Y0,X1,Y1,P(k,1,2*th*.60)); c.drawLine(X0,Y0-th*.35,X1,Y1-th*.35,P(light(k,.75),.8,max(1.6,th*.3)))
    hub(c,x,y,hr,k)
def conveyor(c,p,q,th,phase,k,on=1.):
    """a belt with arrows that move"""
    dx,dy=q[0]-p[0],q[1]-p[1]; L=math.hypot(dx,dy); c.save(); c.translate(*p); c.rotate(math.degrees(math.atan2(dy,dx))); h=th*1.0
    rr(c,-h-4,-h-4,L+2*h+8,2*h+8+14,h+8,"#04071C",.9); rr(c,-h,-h,L+2*h,2*h+14,h+5,"#2B2430"); n=int(L/46)
    for i in range(n+1): X=L*(i+.0)/max(1,n); c.drawCircle(X,h*.55,h*.52,P("#6B6070")); c.drawCircle(X,h*.55,h*.18,P("#1A1420")); z=phase/(h*.52)+i; c.drawLine(X,h*.55,X+h*.44*math.cos(z),h*.55+h*.44*math.sin(z),P("#C8BCD0",.8,2.))
    rr(c,-h,-h,L+2*h,h*1.05,h*.5,"#3A3240"); g=58.; c.save(); c.clipRect(skia.Rect.MakeXYWH(-h,-h,L+2*h,h*1.05)); s=1 if phase>=0 else -1; o=phase%g
    for i in range(-1,int(L/g)+2): X=i*g+o; z=skia.Path().moveTo(X-7*s,-h+2).lineTo(X+5*s,-h*.48).lineTo(X-7*s,h*.02); c.drawPath(z,P(k,.35+.65*on,4.2))
    c.restore(); c.drawLine(0,-h,L,-h,P(light(k,.5),.55,2.2)); c.restore()
def bolt(c,x,y,r,k): c.drawCircle(x,y,r,P(dark(k,.6))); c.drawCircle(x-r*.15,y-r*.2,r*.72,P(light(k,.25))); c.drawLine(x-r*.4,y+r*.1,x+r*.3,y-r*.4,P(dark(k,.6),1,r*.2))
def flipper(c,x,y,L,a,z,k,th=13.):
    """a flipper of a pinball machine: thick at the axle"""
    c.save(); c.translate(x,y); c.rotate(math.degrees(a)); r0,r1=th+9,th
    for w,col in((5,"#04071C"),(0,dark(k,.35)),(-5,k)): p=skia.Path(); p.moveTo(0,-r0-w); p.lineTo(L,-r1-w); p.arcTo(skia.Rect.MakeLTRB(L-r1-w,-r1-w,L+r1+w,r1+w),-90,180,False); p.lineTo(0,r0+w); p.arcTo(skia.Rect.MakeLTRB(-r0-w,-r0-w,r0+w,r0+w),90,180,False); p.close(); c.drawPath(p,P(col,.95 if w==5 else 1))
    c.drawLine(8,-r0*.42*(1),L-6,-r1*.45,P(light(k,.75),.8,5)); c.restore(); hub(c,x,y,12,"#FFD24A")
def confetti13(c,t,t0,n=150,seed=3,y1=1100,x0=0,x1=1920):
    u=t-t0
    if not 0<=u<5: return
    g=np.random.default_rng(seed)
    for i in range(n): x,v,q,w=g.uniform(x0,x1),g.uniform(300,620),g.uniform(0,6.3),g.uniform(8,17); y=-60-g.uniform(0,520)+v*u; k=("#FFC83D","#FF4D5E","#39D98A","#4D94FF","#FF8A3C","#C77DFF")[i%6]; x+=26*math.sin(u*2.2+q); y<y1 and (c.save(),c.translate(x,y),c.rotate(math.degrees(u*4+q)),c.drawRect(skia.Rect.MakeXYWH(-w/2,-w*.3*abs(math.cos(u*6+q)),w,w*.6*abs(math.cos(u*6+q))),P(k)),c.restore())
# --- what the painter knows about a room ----------------------------------------------------------------------------------
class Mach:
    def __init__(q,n,tr):
        q.n,q.tr=n,tr; q.still=[]; q.belts=[]; q.rot=[]; q.doors=[]; q.gates=[]; q.pegs=[]
        for k,d in tr.look:
            if k in("belt2",): q.belts.append(d)
            elif k=="gate": q.gates.append(d)
            elif k in("belt","ghost"): pass
            elif k in("p","bump"): q.pegs.append((k,d))
            elif k in("drum","cross","shake","scale","flip"): q.rot.append((k,d))
            elif k in("d","finish","mouth"): q.doors.append((k,d))
            else: q.still.append((k,d))
        m=len(q.pegs); q.hit=[np.zeros(0)]*m; z=tr.ht[tr.ht[:,4]==2] if len(tr.ht) else np.zeros((0,5))
        if m and len(z): Q=np.array([(d["x"],d["y"],d["r"]) for _,d in q.pegs]); D=np.hypot(z[:,1:2]-Q[:,0],z[:,2:3]-Q[:,1])-Q[:,2]; i=D.argmin(1); q.hit=[np.sort(z[i==j,0]) for j in range(m)]
        q.H=RM.HF+160 if n==7 else 1230. if n==6 else 1080.
    def fresh(q,j,s,life=.22):
        """how freshly pin j was hit at second s: 1 … 0"""
        h=q.hit[j]; i=int(np.searchsorted(h,s,side="right"))-1; return max(0.,1-(s-h[i])/life) if i>=0 else 0.
MA={n:Mach(n,t) for n,t in TR.items()}; MB={i+1:Mach(i+1,t) for i,t in enumerate(AGAIN)}
def backdrop(c,n,h):
    th=TH[n]; w=TW; b0,b1,b2=th["bg"]; c.drawRect(skia.Rect.MakeWH(w,h),lin(0,0,0,h,((b0,0),(mixc(b0,b1,.45),.45),(b2,1)))); m=max(1,int(round(h/1080)))
    for j in range(m): y=540+j*1080; c.drawRect(skia.Rect.MakeXYWH(0,y-700,w,1400),skia.Paint(Shader=rad(w/2,y-60,760,((b1,.95,0),(b1,.38,.5),(b1,0,1)))))
    c.save(); c.clipRect(skia.Rect.MakeWH(w,h)); z=64.
    for j in range(int(h/(z*1.5))+2):
        for i in range(int(w/(z*1.732))+2): x=(i+.5*(j%2))*z*1.732; y=j*z*1.5; p=poly([(x+z*.94*math.cos(a*PI/3+PI/6),y+z*.94*math.sin(a*PI/3+PI/6)) for a in range(6)]); p.close(); v=((i*7+j*13)%11)/11; c.drawPath(p,P(th["k"],.018+.030*v)); c.drawPath(p,P(th["k"],.055,1.6))
    if h<1300: text(c,str(n),w/2,h*.5+300,820,"#FFFFFF",.045,900)
    c.restore(); c.drawRect(skia.Rect.MakeWH(w,h),skia.Paint(Shader=rad(w/2,h/2,max(w,h)*.72,(("#02030E",0,0),("#02030E",0,.55),("#02030E",.58,1)))))
def still(c,n):
    """everything in a room that never moves"""
    q=MA[n]; th=TH[n]; backdrop(c,n,q.H)
    if n==1:      # the boxes
        for i in range(RM.NB): c.drawRect(skia.Rect.MakeLTRB(i*RM.BW+5,RM.YB,(i+1)*RM.BW-5,RM.YF),lin(0,RM.YB,0,RM.YF,((th["k"],0),(th["k"],1)),.0) if 0 else skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,RM.YB),(0,RM.YF)],[C4(th["k"],.02),C4(th["k"],.20)])))
    for k,d in q.still: beam(c,d["pts"],d["th"],{"cup":"#FF9A6A","floor":th["k"]}.get(k,th["k"]))
    if n==7:
        y=RM.YW; c.drawRect(skia.Rect.MakeXYWH(0,y,TW,30),P("#FFFFFF"))
        for i in range(88): c.drawRect(skia.Rect.MakeXYWH((i//2)*30.,y+15*(i%2) if (i//2)%2==0 else y+15*(1-i%2),30,15),P("#0A0E26")) if i%2==0 or True and (i//2)%1==1 else None
        text(c,"EXIT",TW/2,y+142,120,GREEN,1,900,out=14); [arrow(c,TW/2+z*250,y+60,TW/2+z*250,y+140,GREEN,13) for z in(-1,1)]
    for k,d in q.pegs: pin(c,d["x"],d["y"],d["r"],th["k2"]) if k=="p" else bumper(c,d["x"],d["y"],d["r"],th["k"],th["k2"])
BIG12=[IX9[k] for k in("in","cn","us","id","pk","ng","br","bd","ru","et","mx","jp","ph","tr","gb","de")]
MA[5].eaten5={i for i,_ in TR[5].passed()}; MB[5].eaten5={i for i,_ in AGAIN[4].passed()}
PRI={i:j for j,i in enumerate(BIG12)}
class Show13(Kit):
    BX,BY,BR=1812.,232.,31.
    def setup(s): s._bg=None; lips(0,"M"); s.lay={}; s._ar={}; rg=np.random.default_rng(8); s.stars=[(rg.uniform(0,2200),rg.uniform(0,1080),rg.uniform(.7,2.3),rg.uniform(.25,.95),rg.uniform(0,6.3)) for _ in range(160)]
    def plate(s,c,key,w,h,f):
        """something that never changes is drawn only once for every size"""
        M_=c.getTotalMatrix(); m=math.hypot(M_.getScaleX(),M_.getSkewY()); z=next((q for q in(.25,.35,.5,.7,1.,1.3334,2.) if q>=m*.985),2.)
        if (key,z) not in s._ar: q=surf(int(math.ceil(w*z)),int(math.ceil(h*z))); g=q.getCanvas(); g.clear(skia.ColorTRANSPARENT); g.scale(z,z); f(g); s._ar[key,z]=q.makeImageSnapshot().withDefaultMipmaps()
        im=s._ar[key,z]; c.drawImageRect(im,skia.Rect.MakeWH(im.width()/z,im.height()/z),SP)
    # ---- a room --------------------------------------------------------------------------------------------------------
    def chamber(s,c,n,S_,t,M=None,tags=None,faces=None,hide=(),trail=False,bob_=True,ring_=None,f0=0,over=None,mark=None,tagf=None):
        """room n as it is at its second S_; returns where the marbles are [(x,y,angle) …] and Bob"""
        q=(M or MA)[n]; tr=q.tr; th=TH[n]; s.plate(c,("room",n),TW,q.H,lambda g:still(g,n)); R,h,m,D=tr.at(S_); kb=[tuple(map(float,b)) for b in tr.kb]; go=S_-TGO
        # belts
        for d in q.belts: (x0,y0),(x1,y1)=d["pts"][:2]; on=ease(go/.25) if n==3 else 1.; conveyor(c,(x0,y0),(x1,y1),d["th"],d["belt"]*(max(0.,go) if n==3 else S_),th["k"],on)
        for d in q.gates: (x0,y0),(x1,y1)=d["pts"][:2]; u=1-ease(go/.18); u>0 and beam(c,[(x0,y0),(x1,y0+(y1-y0)*u)],d["th"],RED,False)
        n==2 and s.drum_back(c,q,h)
        # pins that were just hit
        for j,(k,d) in enumerate(q.pegs):
            f=q.fresh(j,S_)
            if f>0: bumper(c,d["x"],d["y"],d["r"],th["k"],th["k2"],f) if k=="bump" else (c.drawCircle(d["x"],d["y"],d["r"]*(2.6-.9*f),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=rad(d["x"],d["y"],d["r"]*(2.6-.9*f),((light(th["k2"],.5),.75*f,0),(th["k2"],0,1))))),c.drawCircle(d["x"],d["y"],d["r"]*(1+.25*f),P("#FFFFFF",f)))
        for k,d in q.rot:
            a=float(h[d["i"]])
            if k in("cross","shake"): blades(c,d["x"],d["y"],d["arms"],a,th["k2"] if k=="cross" else th["k"],d["hub"] if k=="cross" else 9)
            elif k=="scale": s.scale_(c,d,a,0)
        over and over(R,kb)
        # the marbles
        N_=tr.n; F=(tr.r[0]>=18) if faces is None else faces; vis=[i for i in range(N_) if R[i,0]==R[i,0] and i not in hide]; r0=float(tr.r[0])
        if trail:
            for j,(dt,al_) in enumerate(((.09,.10),(.06,.16),(.03,.24))):
                R2=tr.at(max(0.,S_-dt))[0]
                for i in vis:
                    if R2[i,0]==R2[i,0]: c.drawCircle(float(R2[i,0]),float(R2[i,1]),r0*(.78+.07*j),P("#FFFFFF",al_*.8))
            tr.at(S_)
        for i in vis: x,y=float(R[i,0]),float(R[i,1]); c.drawCircle(x+r0*.16,y+r0*.30,r0*1.02,P("#02040F",.34))
        B=kb[0] if kb and bob_ else None
        for i in vis:
            x,y,an=map(float,R[i]); cc=tr.ids[i]; r=r0; a_=1.
            if n==5 and y>905 and i in q.eaten5: u=min(1.,(y-905)/110); r*=1-.55*u; a_=1-.75*u
            if mark and i in mark: c.drawCircle(x,y,r+5,P(GOLD,1,4.5))
            small(c,cc,x,y,r,an,a_)
            if F and a_>.6:
                fear=0.; lx,ly=math.sin(t*.7+cc),.15
                if B and S_>TGO+.5: dx,dy=B[0]-x,B[1]-y; dd=math.hypot(dx,dy); fear=max(0.,min(1.,2.1-dd/max(60.,B[2])*.80)); dd<5*B[2] and (lx:=dx/max(1,dd),ly:=-dy/max(1,dd))
                face(c,x,y,r,look=(lx*.8,ly*.8),mood=.8-1.9*fear,brow=fear*.9,say=.6*fear,blink=1. if (t+cc*1.7)%3.9<.11 and fear<.3 else 0.,big=1.+.25*fear)
        n==2 and s.drum_front(c,q,h)
        for k,d in q.rot:
            a=float(h[d["i"]])
            if k=="flip": z=1 if d["x"]<660 else -1; flipper(c,d["x"],d["y"],252.,a,z,"#7FE3FF")
            elif k=="scale": s.scale_(c,d,a,1)
        for k,d in q.doors: k=="d" and s.door_(c,tr,d,S_)
        if tags:      # names: above the marble, else below it; in a crowd some stay away
            put=[]; free=lambda q: all(q[0]>z[2] or q[2]<z[0] or q[1]>z[3] or q[3]<z[1] for z in put)
            for i in sorted((i for i in vis if tr.ids[i] in tags),key=lambda i:PRI.get(tr.ids[i],50+tr.ids[i])):
                x,y=float(R[i,0]),float(R[i,1]); al_=1. if tagf is None else tagf(i,x,y)
                if al_<=.02: continue
                f=f0 or max(17.,r0*.95); nm=UP9[tr.ids[i]]; w=tw(nm,f,900); x=min(max(x,w/2+12),TW-w/2-12); O=[y-r0-f*.30,y+r0+f*1.05]+([y-r0-f*1.45,y+r0+f*2.2] if n>5 else []); bx_=lambda v:(x-w/2-5,v-f*.80,x+w/2+5,v+f*.12); v=next((v for v in O if free(bx_(v))),None)
                if v is None:
                    if n<=5: continue
                    v=O[0]
                put.append(bx_(v)); text(c,nm,x,v,f,"#FFFFFF",al_,900,out=f*.30)
        if bob_ and kb and S_>TGO: s.chase(c,q,S_,t,kb[0],R,vis)
        return R,kb
    def door_(s,c,tr,d,S_):
        """a gate with two halves that slide apart"""
        x1,x2,y=d["x1"],d["x2"],d["y"]; tO=tr.D[d["i"]][5]; tc=tr.closed(d["i"]); u=1-ease((S_-tO)/.16) if tO>0 else 0.
        if tc is not None and S_>=tc-.03: u=ease((S_-tc+.03)/.10)
        w=(x2-x1)/2
        if u<=.01: return
        for z,X in((0,x1-w*(1-u)),(1,x2-w*u)): c.save(); c.clipRect(skia.Rect.MakeLTRB(x1-4,y-20,x2+4,y+20)); rr(c,X,y-11,w,22,5,"#04071C"); rr(c,X+2,y-9,w-4,18,4,RED); [c.drawLine(X+10+j*18,y+8,X+20+j*18,y-8,P("#FFFFFF",.75,5)) for j in range(int(w/18))]; c.restore()
    def drum_back(s,c,q,h): tr=q.tr; c.drawCircle(tr.cx,tr.cy,tr.R,P("#FFFFFF",.055)); c.drawCircle(tr.cx,tr.cy,tr.R*.66,P("#FFFFFF",.04,3)); c.drawCircle(tr.cx,tr.cy,tr.R*.33,P("#FFFFFF",.04,3))
    def drum_front(s,c,q,h):
        """the turning ring with its one hole"""
        tr=q.tr; d=q.rot[0][1]; a=math.degrees(float(h[d["i"]])); g=math.degrees(tr.g); R=tr.R; k=TH[2]["k"]; c.save(); c.translate(tr.cx,tr.cy); c.rotate(a); o=skia.Rect.MakeLTRB(-R,-R,R,R); a0=-90+g; sw=360-2*g
        for w,col,al_ in((30,"#04071C",.95),(22,dark(k,.45),1),(14,k,1)): c.drawArc(o,a0,sw,False,P(col,al_,w))
        c.drawArc(skia.Rect.MakeLTRB(-R+4,-R+4,R-4,R-4),a0,sw,False,P(light(k,.7),.75,3)); [bolt(c,R*math.cos(u),R*math.sin(u),5.5,"#FFD24A") for u in [(-90+g+sw*(i+.5)/22)*DEG for i in range(22)]]
        for x1,y1,x2,y2,th,_ in d["arms"][46:]: [c.drawLine(x1,y1,x2,y2,P(col,1,w)) for w,col in((27,"#04071C"),(20,dark(k,.4)),(12,k))]
        for z in(-1,1): X,Y=R*math.sin(z*tr.g),-R*math.cos(tr.g); c.drawCircle(X,Y,18,P("#04071C")); c.drawCircle(X,Y,14,P(GREEN)); c.drawCircle(X-4,Y-4,5,P("#FFFFFF",.8))
        c.restore()
    def scale_(s,c,d,a,front):
        """the beam and two hanging baskets"""
        x,y=d["x"],d["y"]; tr=TR[4]; LA,B,Hh,DR=tr.LA,tr.B,tr.Hh,RM.DRP; co,si=math.cos(a),math.sin(a); G_=("#FFE58A","#F2A516","#8A5206")
        E2=[(x+z*LA*co,y+z*LA*si) for z in(-1,1)]
        if not front:
            rr(c,x-20,y,40,620,10,"#04071C",.9); c.drawRect(skia.Rect.MakeXYWH(x-15,y,30,620),lin(x-15,0,x+15,0,((G_[2],0),(G_[0],.45),(G_[1],.6),(G_[2],1))))
            for (X,Y),k in zip(E2,(ORG,BLUE)):
                [c.drawLine(X,Y,X+m*B,Y+DR-Hh,P("#04071C",.9,8)) for m in(-1,1)]; [c.drawLine(X,Y,X+m*B,Y+DR-Hh,P("#FFD75A",1,4)) for m in(-1,1)]; c.drawRect(skia.Rect.MakeLTRB(X-B,Y+DR-Hh,X+B,Y+DR),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,Y+DR-Hh),(0,Y+DR)],[C4(k,.06),C4(k,.30)])))
            return
        for w,col in((38,"#04071C"),(30,G_[2]),(20,G_[1]),(6,G_[0])): c.drawLine(*E2[0],*E2[1],P(col,1,w))
        c.drawCircle(x,y,40,P("#04071C")); c.drawCircle(x,y,34,skia.Paint(AntiAlias=True,Shader=rad(x-10,y-12,54,((G_[0],1,0),(G_[1],1,.5),(G_[2],1,1))))); c.drawCircle(x,y,11,P("#04071C",.8))
        for (X,Y),k in zip(E2,(ORG,BLUE)): c.drawCircle(X,Y,17,P("#04071C")); c.drawCircle(X,Y,12,P("#FFD75A")); p=poly([(X-B,Y+DR-Hh),(X-B,Y+DR),(X+B,Y+DR),(X+B,Y+DR-Hh)]); [c.drawPath(p,P(col,al_,w)) for w,col,al_ in((25,"#04071C",.9),(19,dark(k,.3),1),(11,k,1),(3,"#FFFFFF",.6))]
    def chase(s,c,q,S_,t,K,R,vis):
        """Bob behind the marbles: he opens his mouth when somebody is near; who was just eaten flies into it"""
        bx,by,BR_,n=K; tr=q.tr; ea=tr.ea; near=min((math.hypot(float(R[i,0])-bx,float(R[i,1])-by) for i in vis),default=1e9); j=min(vis,key=lambda i:math.hypot(float(R[i,0])-bx,float(R[i,1])-by),default=None); g=max(0.,min(1.,2.2-near/max(60,BR_)*.8)); lk=(0,-.6) if j is None else ((float(R[j,0])-bx)/max(1,near),-(float(R[j,1])-by)/max(1,near))
        last=[float(z[1]) for z in ea if z[1]<=S_]; u=max(0.,1-(S_-last[-1])/.25) if last else 0.; say=lips(t,"B"); wob=1+.07*u; bob(c,bx,by,BR_*wob,t,look=lk,gulp=max(0.,(.25+.75*g)*(1-.8*u)) if say<.1 else 0.,say=say,brow=.5,hot=1.+.4*u)
        for z in ea:
            i,te=int(z[0]),float(z[1])
            if te<=S_<te+.24: v=(S_-te)/.24; X,Y=float(z[2]),float(z[3]); tx,ty=bx,by+.10*BR_; w=v*2.6; dx,dy=(X-tx)*(1-v),(Y-ty)*(1-v); small(c,tr.ids[i],tx+dx*math.cos(w)-dy*math.sin(w),ty+dx*math.sin(w)+dy*math.cos(w),tr.r[i]*(1-.65*v),w*3)
    # ---- the vacuum cleaner: Bob eats everybody who lost ---------------------------------------------------------------------
    def suck(s,c,t,V):
        """V = vac(...): the losers fly into his mouth, one after the other"""
        bx,by=V["at"]; t0,t1=V["t0"],V["t1"]; n=0
        for cc,x,y,r,an,ta in V["L"]:
            if t>=ta+V["d"]: n+=1; continue
            u=max(0.,(t-ta)/V["d"]); e=u*u*(1.6-.6*u); w=2.4*e*V["spin"]; tx,ty=bx,by+.12*V["R"](t); sh=3*math.sin(t*50+cc)*min(1.,max(0.,(t-t0)/.3))*(u==0); dx,dy=(x-tx)*(1-e),(y-ty)*(1-e); small(c,cc,tx+dx*math.cos(w)-dy*math.sin(w)+sh,ty+dx*math.sin(w)+dy*math.cos(w),r*(1-.6*max(0.,(u-.5)*2)),an+w*4); r>=18 and u<.7 and face(c,tx+dx*math.cos(w)-dy*math.sin(w)+sh,ty+dx*math.sin(w)+dy*math.cos(w),r,mood=-1,brow=.9,say=.8,big=1.25)
        return n
    def vbob(s,c,t,V,front=True,**k):
        """Bob comes in, opens his mouth, chews"""
        t0,t1=V["t0"],V["t1"]; u=ease((t-V["in"])/.45); bx,by=V["at"]; fx,fy=V["from"]; x,y=fx+(bx-fx)*u,fy+(by-fy)*u; gr=u if V.get("grow") else 1.; o_=V.get("out")
        if o_ and t>o_: w_=ease((t-o_)/.45); X2,Y2=V.get("to",(bx,-420.)); x,y=x+(X2-x)*w_,y+(Y2-y)*w_
        if t<V["in"]: return
        sy=lips(t,"B"); g=ease((t-t0+.15)/.2)*(1-ease((t-t1)/.2)); chew=.35+.35*math.sin(t*17) if t1+.15<t<t1+1.1 else 0.; bob(c,x,y+4*math.sin(t*2.1),V["R"](t)*gr,t,look=V.get("look",(0,-.7)) if t<t1 else (0,.1),say=max(sy,chew),gulp=1.15*g if sy<.15 or g>.6 else 0.,brow=.6,hot=1+.5*g,**k)
def vac(n,items,t0,at,frm,R0,R1,dur=1.1,d=.5,spin=1.,tin=None,look=(0,-.7)):
    """items [(country,x,y,r,angle)]: who is near goes first"""
    D=[math.hypot(x-at[0],y-at[1]) for _,x,y,_,_ in items]; m0,m1=min(D),max(D)+1e-6; L=[(c_,x,y,r,a,t0+(dur-d)*((q-m0)/(m1-m0))**.8) for (c_,x,y,r,a),q in zip(items,D)]; E=sorted(z[5]+d for z in L); R=lambda t: R0+(R1-R0)*(sum(e<=t for e in E)/len(E)); return dict(n=n,L=L,t0=t0,t1=max(E),at=at,d=d,spin=spin,R=R,**{"in":t0-.55 if tin is None else tin,"from":frm},look=look)
RB=lambda eaten: RM.R0B*(1+eaten*RM.GROW)
