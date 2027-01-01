"""x13, part 2: who is eaten at which second of the film, the panel on the right, the pictures at the beginning and levels 1 to 3"""
from show13 import *
LV={n:set(TR[n].ids) for n in TR}; LIVE={n:[i for i in ALPH9 if i in LV[n]] for n in TR}; WINNER=TR[7].out[0]; DIE=np.full(195,1e9); EAT={}; SAFE=[]
def endpos(n,S_,ids):
    tr=TR[n]; R=tr.at(S_)[0]; g=set(ids); return [(tr.ids[i],float(R[i,0]),float(R[i,1]),float(tr.r[i]),float(R[i,2])) for i in range(tr.n) if tr.ids[i] in g and R[i,0]==R[i,0]]
def stopped(n,t,stop,d=.6):
    """second of room n, but the machine runs out: it stands still at film second stop"""
    if t<=stop-d: return sec(n,t)
    a=sec(n,stop-d); u=min(1.,(t-stop+d)/d); return a+(u-u*u/2)*d
VAC={}; STOP={}
# level 1: the fullest box
t0=AT["a8"]+.45; VAC[1]=vac(1,endpos(1,99.,TR[1].gone),t0,((TR[1].bad+.5)*RM.BW,500.),((TR[1].bad+.5)*RM.BW,-300.),RB(0),RB(len(TR[1].gone)),dur=1.5,d=.55,tin=AT["a8"]-.35)
# level 2: everybody who is still in the drum (or never got in)
STOP[2]=Z_("b7")+.15; t0=AT["b8"]+.40; VAC[2]=vac(2,endpos(2,stopped(2,STOP[2],STOP[2]),TR[2].gone),t0,(660.,536.),(660.,536.),RB(45),RB(85),dur=1.35,d=.6,spin=2.2,tin=AT["b8"]-.30,look=(0,0)); VAC[2]["grow"]=True
# level 4: the heavier side
bl=TR[4].badleft; t0=AT["d9"]+.45; X_=660.+(-1 if bl else 1)*400.; VAC[4]=vac(4,[q for q in endpos(4,99.,TR[4].gone) if q[2]<1080],t0,(X_-10,470.),(X_+(-700 if bl else 760),120.),RB(125),RB(163),dur=1.5,d=.6,tin=AT["d9"]-.45)
for n,V in VAC.items():
    for cc,*_,ta in V["L"]: DIE[cc]=ta+V["d"]
def ev(n,cc,s): DIE[cc]=film(n,s-TGO)
for i,te,_,_ in TR[3].ea: ev(3,TR[3].ids[int(i)],te+.12)
for i,te in TR[5].passed(): ev(5,TR[5].ids[i],te+.10)
LOST6=sorted((te,i) for i,te in TR[6].passed()); LOST6=[(te+.16,i) for te,i in LOST6]
for te,i in LOST6: ev(6,TR[6].ids[i],te)
FELL=[]                      # level 4: two marbles miss the baskets
for i in TR[4].fell:
    q=TR[4].a[:,3*i+1]; te=float(np.flatnonzero(q>1090)[0])/60; DIE[TR[4].ids[i]]=film(4,te-TGO); FELL.append((film(4,te-TGO),TR[4].ids[i]))
for i,te,_,_ in TR[7].ea: ev(7,TR[7].ids[int(i)],te+.12)
LAST2=[i for i in TR[7].ids if DIE[i]>1e8 and i!=WINNER]; [DIE.__setitem__(i,AT["h2"]+1.15+.35*j) for j,i in enumerate(LAST2)]
assert int((DIE<1e8).sum())==194
for n in(2,3): SAFE+=[(film(n,te-TGO),TR[n].ids[i]) for i,te in TR[n].passed()]
SAFE+=[(film(6,2.0+max(0,0)),-1)]*0; SAFE.sort(); DT=np.sort(DIE); alive=lambda t: 195-int(np.searchsorted(DT,t,side="right"))
EVT=sorted([(float(DIE[i]),i,0) for i in range(195) if DIE[i]<1e8]+[(a,i,1) for a,i in SAFE])
LOUD=set(BIG12)|{IX9[k] for k in('fr','it','es','pt','pl','ca','au','ar','za','ae','kr','ir')}
# --- the grid of everybody who is still in --------------------------------------------------------------------------------
GX,GY,GW,GH=1356.,392.,552.,344.
def cells(L,names=False):
    n=len(L); o={}
    if names: k=2 if n>8 else 1; r=-(-n//k); h=GH/r; w=GW/k; return {i:(GX+(j//r)*w+h*.52,GY+(j%r+.5)*h,h*.40) for j,i in enumerate(L)}
    k=max(range(1,n+1),key=lambda q:min(GW/q,GH/(-(-n//q)))); r=-(-n//k); z=min(GW/k,GH/r); ox=GX+(GW-z*k)/2; oy=GY+(GH-min(GH/r,z*1.12)*r)/2; zy=min(GH/r,z*1.12); return {i:(ox+(j%k+.5)*z,oy+(j//k+.5)*zy,z*.445) for j,i in enumerate(L)}
CELL={n:cells(LIVE[n],n==6) for n in range(1,7)}
# --- places in the last race ----------------------------------------------------------------------------------------------
def rank7(S_):
    """place of every marble of the final, softened so that the lines slide"""
    tr=TR[7]; o={i:0. for i in range(tr.n)}; m=7
    for q in range(m):
        R=tr.at(max(0.,S_-.05*q))[0]; Y=[(-(float(R[i,1]) if R[i,0]==R[i,0] else -9e3-i) if tr.ids[i]!=WINNER or R[i,0]==R[i,0] else -1e5,i) for i in range(tr.n)]; Y.sort()
        for p,(y,i) in enumerate(Y): o[i]+=p/m
    return o
class Base13(Show13):
    DIE=DIE; PICK=([("ca",AT["a3"]+.1,TE["bell"]+.3),("au",AT["b2"]+.4,TE["drum"]+.3),("br",AT["c4"],TE["belts"]+.3),("cn",AT["d2"],TE["scale"]+.3),("th",AT["e3"],TE["pin"]+.3),("us",AT["f2"]+.3,TE["cups"]+.3),("gr",AT["g2"]+.2,TE["final"])],[])
    def panel_bg(s,c):
        c.drawRect(skia.Rect.MakeXYWH(1320,0,600,1080),lin(0,0,0,1080,(("#0C1238",0),("#131B52",.5),("#090D2A",1))))
        c.drawRect(skia.Rect.MakeXYWH(1320,0,20,1080),lin(1320,0,1340,0,(("#151B45",0),("#6E7BC8",.45),("#2A3270",1))))
        for i in range(19): bolt(c,1330,30+i*57,5,"#9FB0FF")
        rr(c,1352,152,560,162,22,"#060A24",.85); rr(c,1352,152,560,162,22,"#8FA2FF",.35,2.5); rr(c,1352,326,560,418,22,"#060A24",.72); rr(c,1352,326,560,418,22,"#8FA2FF",.28,2.5)
    def side(s,c,t,n,mini=1.,quiet=()):
        """level, rule, how many are still in, who was eaten last, all flags, Gut and Math"""
        s.plate(c,"panel",1920,1080,s.panel_bg); th=TH[n]; rr(c,1352,16,560,124,22,dark(th["k"],.72)); rr(c,1352,16,560,124,22,th["k"],.9,3.5); text(c,f"LEVEL {n} OF 7",1376,54,28,light(th["k"],.5),1,900,"l"); text(c,th["nm"],1632,116,fit(th["nm"],70,900,500),"#FFFFFF",1,900,out=8)
        v=alive(t); u=max(0.,1-(t-max([x for x in DT if x<=t],default=-9))/.25); text(c,str(v),1480,258,112*(1+.08*u),mixc("#FFFFFF",RED,.8*u),1,900,out=10); text(c,"STILL IN",1480,298,30,"#9FB0FF",1,900)
        e=195-v; text(c,str(e),1700,238,64,"#FFB25A",1,900,"c",out=8); text(c,"EATEN",1700,298,30,"#9FB0FF",1,900); mini>.02 and bob(c,1826,222,27*mini,t,look=(-.9,-.3),say=lips(t,"B"),smile=1.)
        # the last thing that happened
        E_2=[q for q in EVT if q[0]<=t<q[0]+1.6]
        if E_2 and n!=7:
            a,i,ok=E_2[-1]; j=next((k for k in range(len(E_2)-1,-1,-1) if E_2[k][2]==0),None); (a,i,ok)=E_2[j] if j is not None else (a,i,ok); al_=min(1.,(a+1.6-t)/.3); k=GREEN if ok else RED; rr(c,1362,336,540,48,14,dark(k,.55),.95*al_); rr(c,1362,336,540,48,14,k,.9*al_,2.5); small(c,i,1392,360,17,0.,al_); tx=f"{UP9[i]} {'IS OUT!' if ok else 'IS EATEN'}"; text(c,tx,1420,372,fit(tx,32,900,470),"#FFFFFF",al_,900,"l")
        elif n!=7: text(c,"WHO IS STILL IN?",1632,372,30,"#9FB0FF",.9,900)
        if n==7: s.ranking(c,t)
        else:
            a0=TS[SCN[n]]; u=ease((t-a0)/.55) if n>1 else 1.
            for i in LIVE[n]:
                x,y,r=CELL[n][i]
                if u<1 and i in CELL[n-1]: X,Y,q=CELL[n-1][i]; x,y,r=X+(x-X)*u,Y+(y-Y)*u,q+(r-q)*u
                d=t-DIE[i]
                if d<0: small(c,i,x,y,r); n==6 and text(c,SN9[i].upper(),x+r+10,y+10,fit(UP9[i],28,900,GW/2-2*r-26),"#FFFFFF",1,900,"l")
                else: f=max(0.,1-d/.35); small(c,i,x,y,r*(1+.5*f),0.,.16+.84*f); f>0 and c.drawCircle(x,y,r*(1+.9*(1-f)),P(RED,f,3)); len(LIVE[n])<=70 and cross(c,x,y,r*.55,.75,max(2.,r*.2)); n==6 and text(c,UP9[i],x+r+10,y+10,fit(UP9[i],28,900,GW/2-2*r-26),"#8A93B8",.45,900,"l")
        s.talkers(c,t,quiet)
    def talkers(s,c,t,quiet=(),**k):
        q=next((q for q in s.PICK[0] if q[1]<=t<q[2]),None); s.duo(c,t,1462.,1770.,1072.,222.,gk_=dict(look=(-.8,.2)),mk_=dict(look=(-.8,.2))); s.bubb(c,t,"G",1400.,826.,36,15,1,quiet)
    def ranking(s,c,t):
        """the final: who is where"""
        S_=s.S7(t); o=rank7(S_); h=68.; tr=TR[7]; text(c,"THE RACE",1632,372,30,"#9FB0FF",.9,900)
        for p in range(6): text(c,str(p+1),1386,GY+(p+.5)*57+13,36,"#6E7BC8",1,900)
        for i,p in sorted(o.items(),key=lambda q:-q[1]):
            cc=tr.ids[i]; y=GY+(p+.5)*57; out=t>=DIE[cc]; k=GOLD if p<.5 and not out else "#9FB0FF"; rr(c,1410,y-25,492,50,14,dark(k,.70),.95); rr(c,1410,y-25,492,50,14,k,.35 if out else .9,2.5); small(c,cc,1440,y,20,0.,.35 if out else 1.); text(c,UP9[cc],1474,y+12,fit(UP9[cc],34,900,330),"#8A93B8" if out else "#FFFFFF",1,900,"l"); out and text(c,"EATEN",1888,y+11,28,RED,1,900,"r")
    S7=staticmethod(lambda t: sec(7,t))
    # ---- frame of a level ----------------------------------------------------------------------------------------------------
    def whip(s,t,a,b,first=False):
        """a level comes from below and leaves at the top"""
        u=(t-a)/.42; v=(t-b+.34)/.34; return (900*(1-ease(.5+.5*min(1.,u))) if u<1 and not first else 0.)-(1080*v*v if v>0 else 0.)
    def cam(s,c,t,K,H=1080.):
        """K = [(film second, x, y, zoom) …]: the camera glides from one to the next and never looks past the walls; afterwards c.restore()"""
        k=max(0,next((i for i in range(len(K)) if K[i][0]>t),len(K))-1); p=K[k]; q=K[min(k+1,len(K)-1)]; u=ease((t-p[0])/max(.01,q[0]-p[0])) if q[0]>p[0] else 0.; x,y,z=[p[i]+(q[i]-p[i])*u for i in(1,2,3)]; z=max(1.,z); x=min(max(x,660/z),TW-660/z); y=min(max(y,540/z),H-540/z); c.save(); c.translate(660,540); c.scale(z,z); c.translate(-x,-y); return x,y,z
    def level(s,c,t,n,a,b,draw,mini=1.,quiet=()):
        """draw(): what happens in the room, in the units of the room"""
        c.save(); c.clipRect(skia.Rect.MakeWH(TW,1080)); c.drawRect(skia.Rect.MakeWH(TW,1080),P("#080C26")); c.translate(0,s.whip(t,a,b)); draw(); c.restore(); s.side(c,t,n,mini,quiet)
    def title(s,c,t,n,a,t1):
        """the name of the level, big"""
        if not a<=t<t1: return
        th=TH[n]; u=pop(t,a+.15,.25,.12); v=min(1.,(t1-t)/.2); w=tw(th["nm"],150,900)+150; c.save(); c.translate(660,420); c.scale(u*(.8+.2*v),u*(.8+.2*v)); rr(c,-max(w,760)/2,-170,max(w,760),320,40,"#050818",.90*v); rr(c,-max(w,760)/2,-170,max(w,760),320,40,th["k"],v,6); text(c,f"LEVEL {n}",0,-84,70,th["k2"],v,900); text(c,th["nm"],0,84,150,"#FFFFFF",v,900,out=10); c.restore()
    def eatlist(s,c,t,n,t0,t1,tx,box=(60,250,1260,800),y0=0.):
        """everybody who was eaten in this level, with names"""
        if not t0<=t<t1: return
        u=pop(t,t0,.22,.06)*min(1.,(t1-t)/.15); x0,y0_,x1,y1=box; L=[i for i in LIVE[n] if i in set(TR[n].gone)]; c.save(); c.translate((x0+x1)/2,(y0_+y1)/2); c.scale(u,u); c.translate(-(x0+x1)/2,-(y0_+y1)/2); rr(c,x0,y0_,x1-x0,y1-y0_,34,"#14040C",.93); rr(c,x0,y0_,x1-x0,y1-y0_,34,RED,.95,5); text(c,tx,(x0+x1)/2,y0_+66,fit(tx,54,900,x1-x0-80),"#FF8A94",1,900)
        for i,(x,y,r,X,Y,f) in s.places(("eat",n),lambda: rows(L,x0+26,y0_+92,x1-26,y1-20,5,46.,.66)).items(): small(c,i,x,y,r); text(c,UP9[i],X,Y,f,"#FFFFFF",1,800,"l")
        c.restore()
    def shout(s,c,t,n,S_,kb):
        """names that jump out of Bob's ring when somebody is eaten"""
        if not kb: return
        bx,by,BR_,_=kb[0]; Z=((-1.9,-.5),(1.9,-.5),(-1.3,-1.35),(1.3,-1.35),(-2.1,.5),(2.1,.5))
        for j,(i,te,_,_) in enumerate(TR[n].ea):
            a=film(n,te-TGO)
            if a<=t<a+.95 and (TR[n].ids[int(i)] in LOUD or len(TR[n].ids)<60): u=t-a; dx,dy=Z[j%6]; cc=TR[n].ids[int(i)]; f=46 if cc in BIG12 or len(TR[n].ids)<40 else 34; w=tw(UP9[cc],f,900); x=min(max(bx+dx*BR_,w/2+14),TW-w/2-14); y=max(by+dy*BR_-70*u,f+8); big(c,UP9[cc],x,y,f,t,a,a+.95,"#FF8A94",900,.12,out=f*.30)
