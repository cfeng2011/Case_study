"""x13, the pictures: level 4 the scale, level 5 pinball, level 6 the cups"""
from scenes13a import *
VAC[4]["out"]=AT["d10"]+.05; VAC[4]["to"]=(1900.,-300.)
def arrivals():
    """who lands in which basket, and when (seconds after GO)"""
    tr=TR[4]; o=[]
    for i in range(tr.n):
        a=tr.a[:,3*i:3*i+2]; an=tr.a[:,3*tr.n+1]; z=-1 if a[-1,0]<660 else 1
        if i in tr.fell: continue
        bx=660+z*tr.LA*np.cos(an); by=520+z*tr.LA*np.sin(an)+RM.DRP; ok=(np.abs(a[:,0]-bx)<tr.B)&(a[:,1]>by-tr.Hh+20)&(a[:,1]<by); k=len(ok)-1
        while k>0 and ok[k-1]: k-=1
        o.append((k/60-TGO,z,tr.ids[i]))
    return sorted(o)
ARR=arrivals(); WAYOUT5=sorted((te,i) for i,te in TR[5].passed()); SEAT=[]
for i,k in TR[6].seat.items():
    x,y=TR[6].cup[k]; a=TR[6].a[:,3*i:3*i+2]; q=np.flatnonzero(np.hypot(a[:,0]-x,a[:,1]-y)>26); SEAT.append(((q[-1]+1)/60-TGO,i,k))
SEAT.sort(); SIX=[TR[6].ids[i] for _,i,_ in SEAT]
def plate13(c,x,y,w,h,k,a=1.,r=26): rr(c,x-w/2,y-h/2,w,h,r,"#050818",.92*a); rr(c,x-w/2,y-h/2,w,h,r,k,a,5)
class SceneB(SceneA):
    # ---- level 4 ------------------------------------------------------------------------------------------------------------------
    def baskets(s,c,S_,f=92,bad=0.,t=0.):
        """how many marbles are on every side"""
        q=S_-TGO; n={z:sum(1 for a,y,_ in ARR if y==z and a<=q) for z in(-1,1)}; an=float(TR[4].at(S_)[1][1])
        for z,k in((-1,ORG),(1,BLUE)):
            X=660+z*400*math.cos(an); Y=520+z*400*math.sin(an)+RM.DRP; last=max([a for a,y,_ in ARR if y==z and a<=q],default=-9); u=max(0.,1-(q-last)/.25); more=n[z]>n[-z]; sz=f*(1+.16*u); text(c,str(n[z]),X,min(1066,Y+86),sz,"#FF8A94" if more else "#FFFFFF",1,900,out=18)
            if bad and more: c.drawRect(skia.Rect.MakeLTRB(X-196,Y-RM.DRP+140,X+196,Y-8),P(RED,bad*(.22+.14*math.sin(t*10))))
        return n
    def do_scale(s,c,t,a,b,k):
        def draw():
            S_=sec(4,t); g0=GO["4"]; F0=(660,540,1.); t6=AT["d6"]; t7=AT["d7"]; s.cam(c,t,[(0,*F0),(g0+.8,*F0),(g0+1.9,660,320,1.45),(g0+4.6,660,320,1.45),(g0+6.4,*F0),(t6-.75,*F0),(t6+.15,470,690,1.35),(t7-.55,470,690,1.35),(t7+.35,*F0)])
            sw=IX9["ch"]; tg=set(BIG12)|({sw} if t>t6-1.3 else set())|({i for _,_,i in ARR if S_>TGO+14.2}-{i for a_,_,i in ARR if a_<14.2} if S_>TGO+14.2 else set()); s.chamber(c,4,S_,t,tags=tg); n=s.baskets(c,S_) if t>g0+1 else None; c.restore(); s.title(c,t,4,a,AT["d1"]+1.9)
            tl,tr_,th=W("d1","Left or",-.05),W("d1","right",-.05),W("d1","The heavier",-.05); big(c,"LEFT",260,470,110,t,tl,th,ORG,out=26); big(c,"RIGHT",1060,470,110,t,tr_,th,CYAN,out=26); big(c,"THE HEAVIER SIDE GETS EATEN",660,470,78,t,th,AT["d2"]-.05,RED,out=20); big(c,"GO!",660,420,300,t,g0-.03,g0+.7,GREEN,out=54)
            for ft,i in FELL:
                if i!=sw: big(c,f"{UP9[i]} FELL OFF!",380,482,60,t,ft-.55,ft+1.3,RED,out=14)
            big(c,"ALL MARBLES WEIGH THE SAME",660,1040,66,t,AT["d3"]-.05,W("d3","So all",-.05),"#FFFFFF",out=16); big(c,"MORE MARBLES = HEAVIER",660,1040,66,t,W("d3","So all",-.05),Z_("d3")+.3,GOLD,out=16)
            n and big(c,f"{n[-1]} : {n[1]}",660,300,140,t,AT["d4"]-.05,t6-.35,GOLD,out=32); big(c,"8 MARBLES LEFT",660,420,72,t,W("d5","Only",-.05),t6-.35,"#FFFFFF",out=18)
            big(c,"SWITZERLAND",660,210,104,t,t6-.05,t7-.15,"#FFFFFF",out=26); big(c,"NEUTRAL TO THE END",660,320,84,t,W("d6","Neutral",-.05),t7-.15,RED,out=22)
            n and big(c,f"{n[-1]} : {n[1]}",660,250,140,t,t7-.05,b,GOLD,out=32); [big(c,"RIGHT!",950+40*j,350+95*j,76,t,W("d7","Right",-.05,j),W("d7","Why",-.05),CYAN,out=18) for j in range(3) if t>=t7]
        s.level(c,t,4,a,b+9,draw)
    def do_scaleeat(s,c,t,a,b,k):
        V=VAC[4]; g=set(TR[4].gone); hd=[i for i in range(70) if TR[4].ids[i] in g]
        def draw():
            S_=sec(4,t); s.chamber(c,4,S_,t,tags=() if t>V["t0"] else BIG12,hide=hd if t>=V["t0"]-.35 else ()); n=s.baskets(c,S_,bad=1.,t=t) if t<V["t0"] else None; n and big(c,f"{n[-1]} : {n[1]}",660,250,140,t,a-.3,AT["d9"]-.3,GOLD,out=32); big(c,"RIGHT IS TOO HEAVY",660,380,78,t,W("d8","Now that",-.05),AT["d9"]-.3,RED,out=20); s.vbob(c,t,V); t>=V["t0"]-.35 and s.suck(c,t,V); big(c,"DINNER!",500,170,140,t,AT["d9"]-.05,V["t1"]+.2,"#FFC98A",out=28); s.eatlist(c,t,4,AT["d10"]-.05,b-.3,"38 COUNTRIES GONE IN LEVEL 4")
        s.level(c,t,4,a-9,b,draw,mini=1-ease((t-V["in"])/.3)*(1-ease((t-V["out"]-.3)/.3)))
    # ---- level 5 ------------------------------------------------------------------------------------------------------------------
    def mouth(s,c,t,S_):
        """the hole at the bottom is Bob's mouth; the eyes sit on both sides"""
        q=[te for te,_ in WAYOUT5 if te<=S_]; u=max(0.,1-(S_-q[-1])/.22) if q else 0.; shut=ease((S_-TR[5].t1-.10)/.25); near=sorted(((float(y),float(x)) for x,y,_ in TR[5].at(S_)[0] if y==y and y<1000),reverse=True)[:1]; lk=((near[0][1]-660)/660,.75) if near and S_>TGO else (.3*math.sin(t),.5); say=lips(t,"B")
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0,820,TW,1080)); c.drawRect(skia.Rect.MakeLTRB(0,820,TW,1080),skia.Paint(Shader=rad(660,1040,820,(("#3A0714",.85,0),("#16030C",.75,.6),("#16030C",0,1))))); c.save(); c.translate(660,942); h=(118+10*math.sin(t*3))*(1-.28*u)*(1-.82*shut)+(70*say if shut>.5 else 0); gob(c,610,max(16,h),.55+.5*shut,1.,t); c.restore(); c.restore()
        for z in(-1,1): X=660+z*495; eye(c,X,972,60,(lk[0]*.9,lk[1]),lid=.12+.5*u*0,blink=1. if t%4.3<.12 else 0.,a=1.,big=1.); c.drawLine(X-z*62,912-10,X+z*58,896,P("#FFB25A",1,15))
    def do_pin(s,c,t,a,b,k):
        def draw():
            S_=sec(5,t); g0=GO["5"]; s.chamber(c,5,S_,t,tags=range(195),over=lambda R,kb:s.mouth(c,t,S_),tagf=lambda i,x,y:1. if TR[5].ids[i] in BIG12 and len(WAYOUT5) and y<905 else max(0.,min(1.,(812-y)/26))); s.title(c,t,5,a,AT["e1"]+1.9); big(c,"THE HOLE IS BOB'S MOUTH",660,620,86,t,W("e1","The hole",-.05),W("e1","When",-.06),"#FFC98A",out=22); big(c,"16 MUST GO",660,620,120,t,W("e1","When",-.05),Z_("e1")+.25,RED,out=28); big(c,"GO!",660,620,300,t,g0-.03,g0+.7,GREEN,out=54)
            m=sum(1 for te,_ in WAYOUT5 if te<=S_)
            if t>g0: plate13(c,146,184,236,120,RED if m<16 else GREEN); text(c,f"{m} / 16",146,192,58,"#FFFFFF",1,900); text(c,"EATEN",146,230,30,"#FF8A94",1,900)
            for j,(te,i) in enumerate(WAYOUT5):
                x0=film(5,te-TGO)
                if x0-.05<=t<x0+1.25: nx=film(5,WAYOUT5[j+1][0]-TGO) if j<15 else 1e9; u=t-x0; big(c,f"{UP9[TR[5].ids[i]]}!",660,850-70*u,72 if TR[5].ids[i] in BIG12 or UP9[TR[5].ids[i]] in("THAILAND","AUSTRIA") else 60,t,x0-.05,min(x0+1.2,nx-.02),"#FF8A94",out=16)
            for w_,tx in(("e6","3 TO GO"),("e7","2 TO GO"),("e8","1 TO GO")): big(c,tx,660,620,120,t,AT[w_]-.05,AT[w_]+1.1,RED,out=28)
        s.level(c,t,5,a,b+9,draw,mini=0.)
    def do_sixteen(s,c,t,a,b,k):
        def draw():
            S_=sec(5,t); s.chamber(c,5,S_,t,over=lambda R,kb:s.mouth(c,t,S_)); L=LIVE[6]; big(c,"STOP!",660,520,220,t,a,AT["e9"]+.62,RED,out=44); t1=AT["e9"]+.60; u=pop(t,t1,.25,.06)
            if u<=0: return
            c.save(); c.translate(660,420); c.scale(u,u); c.translate(-660,-420); rr(c,50,130,1220,640,40,"#050818",.93); rr(c,50,130,1220,640,40,GREEN,.95,5); text(c,"16 COUNTRIES ARE STILL IN",660,204,60,GREEN,1,900); W_={"us":"USA","jp":"Japan","tr":"rkiye","co":"Colombia","za":"South","nr":"Nauru"}
            for j,i in enumerate(L):
                x=72+(j%4)*302; y=246+(j//4)*128; k_=next((q for q,v in IX9.items() if v==i),""); hot=k_ in W_ and t>=W("e9",W_[k_],-.05); rr(c,x,y,286,112,20,"#123A2A" if hot else "#10183A"); rr(c,x,y,286,112,20,GOLD if hot else "#8FA2FF",1 if hot else .35,4 if hot else 2); q=pop(t,W("e9",W_[k_],-.05),.2,.2) if hot else 1.; small(c,i,x+54,y+56,36*q); text(c,UP9[i],x+100,y+68,fit(UP9[i],34,900,178),"#FFFFFF",1,900,"l")
            c.restore()
        s.level(c,t,5,a-9,b,draw,mini=0.)
    # ---- level 6 ------------------------------------------------------------------------------------------------------------------
    def below(s,c,t,S_,up=0.):
        """Bob under the cups, with his mouth open"""
        R=TR[6].at(S_)[0]; q=sorted(((float(y),float(x)) for x,y,_ in R if y==y and 905<y<1250),reverse=True); n6=sorted(((float(y),float(x)) for x,y,_ in R if y==y and y<880),reverse=True); z=(q or n6 or [(500,660)])[0]; u=max([max(0.,1-(S_-te)/.3) for te,_ in LOST6 if te<=S_],default=0.); say=lips(t,"B")
        bob(c,660,1236-260*up,205,t,look=((z[1]-660)/560,.9),say=say,gulp=0. if say>.1 else (.55+.5*min(1.,len(q)))*(1-.7*u),brow=.5,hot=1.+.4*u)
    def do_cups(s,c,t,a,b,k):
        def draw():
            S_=sec(6,t); g0=GO["6"]; t7=AT["f7"]; up=ease((t-t7+.25)/.3); s.cam(c,t,[(0,660,540,1.),(AT["f1"]+2.1,660,540,1.),(AT["f1"]+3.,660,690,1.),(Z_("f1"),660,690,1.),(g0-.1,660,560,1.),(g0+.8,660,560,1.),(g0+2.4,660,690,1.)],1230.)
            s.chamber(c,6,S_,t,tags=range(195),trail=True,over=lambda R,kb:s.below(c,t,S_,up)); m=0
            for te,i,q in SEAT:
                x0=film(6,te); x,y=TR[6].cup[q]
                if t>=x0: m+=1; d=t-x0; d<.7 and c.drawCircle(x,y,34+70*d,P(GREEN,1-d/.7,6)); c.drawCircle(x,y,33,P(GREEN,.9,5))
            tc=W("f1","Ten cups",-.05)
            if tc<=t<AT["f2"]: [c.drawCircle(x,y,34+10*pop(t,tc+.06*j,.25,.6)*max(0.,1-(t-tc-.06*j)/.6),P(GOLD,pop(t,tc+.06*j,.2,.1),6)) for j,(x,y) in enumerate(TR[6].cup)]
            c.restore(); s.title(c,t,6,a,tc-.05); big(c,"10 CUPS",660,420,120,t,tc,W("f1","and only",-.05),GOLD,out=28); big(c,"1 MARBLE PER CUP",660,420,100,t,W("f1","and only",-.05),AT["f2"]+.1,"#FFFFFF",out=24); big(c,"GO!",660,470,300,t,g0-.03,g0+.6,GREEN,out=54)
            if t>g0+.5: plate13(c,165,86,290,92,GREEN); text(c,f"{m} IN",165,106,60,"#FFFFFF",1,900)
            for te,i,q in SEAT: x0=film(6,te); nx=min([film(6,z) for z,_,_ in SEAT if z>te],default=1e9); big(c,f"{UP9[TR[6].ids[i]]} IS IN!",660,300,92,t,x0,min(x0+1.5,nx-.02,t7-.3),GREEN,out=22)
            big(c,"WHERE'S THE USA?",660,300,100,t,AT["f6"]-.05,t7-.1,"#FFFFFF",out=24); big(c,"IN HERE.",660,300,140,t,t7-.05,b,"#FFC98A",out=30)
        s.level(c,t,6,a,b+9,draw,mini=0.)
    def do_cupseat(s,c,t,a,b,k):
        def draw():
            S_=99.; s.cam(c,t,[(a-.01,660,690,1.),(a+.6,660,690,1.)],1230.); s.chamber(c,6,S_,t,tags=range(195),over=lambda R,kb:s.below(c,t,S_,1-ease((t-a)/.4)))
            used={q for _,_,q in SEAT}
            for j,(x,y) in enumerate(TR[6].cup):
                if j in used: c.drawCircle(x,y,33,P(GREEN,.9,5))
                elif t>=W("f8","And four",-.05): u=pop(t,W("f8","And four",-.05)+.08*j,.2,.3); c.drawCircle(x,y,40*u,P(RED,.8+.2*math.sin(t*9),6)); text(c,"EMPTY",x,y-52,30*u,"#FF8A94",1,900,out=9)
            c.restore(); u=pop(t,a+.15,.25,.06); c.save(); c.translate(660,330); c.scale(u,u); c.translate(-660,-330); rr(c,60,50,1200,560,40,"#050818",.93); rr(c,60,50,1200,560,40,GOLD,.95,5); text(c,"6 COUNTRIES LEFT",660,134,76,GOLD,1,900)
            for j,i in enumerate(SIX): x=85+(j%3)*390; y=168+(j//3)*212; rr(c,x,y,370,196,24,"#10183A"); rr(c,x,y,370,196,24,"#8FA2FF",.5,2.5); ball(c,i,x+185,y+80,58*pop(t,a+.3+.09*j,.2,.3),t,mood=.8); text(c,UP9[i],x+185,y+178,fit(UP9[i],40,900,340),"#FFFFFF",1,900)
            c.restore()
        s.level(c,t,6,a-9,b,draw,mini=0.)
