"""x13, the pictures: the beginning, level 1 the bell, level 2 the drum, level 3 the belts"""
from base13 import *
VAC[1]["out"]=AT["a9"]+.05; VAC[2]["out"]=AT["b9"]+.05
def qball(c,x,y,r,t,a=1.):
    """the golden marble nobody knows yet"""
    c.drawCircle(x+r*.1,y+r*.25,r*1.02,P("#02040F",.35*a)); c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Alphaf=a,Shader=rad(x-r*.35,y-r*.4,r*1.6,(("#FFF6C0",1,0),("#FFC21F",1,.5),("#C26A00",1,1))))); text(c,"?",x,y+r*.52,r*1.45,"#FFFFFF",a,900,out=r*.16)
class SceneA(Base13):
    # ---- the beginning --------------------------------------------------------------------------------------------------------
    def do_rain(s,c,t,a,b,k):
        """Bob above the open tower, the marbles fall in"""
        s.sky(c,t); z=1.02+.05*ease((t-a)/(b-a)); c.save(); c.translate(960,560); c.scale(z,z); c.translate(-960,-560); th=W("o1","And one",-.05); g=pop(t,th,.3,.5); R=112*(1+.38*g)
        c.save(); c.translate(300,560); c.drawRect(skia.Rect.MakeXYWH(-34,-26,TW+68,1200),P("#04071C",.95)); rr(c,-46,-44,TW+92,34,10,"#4A58A8"); rr(c,-46,-44,TW+92,13,6,"#9FB0FF"); [rr(c,-40+i*(TW+46)/11,-92,64,52,8,"#3A4690") for i in range(12)]; [rr(c,-40+i*(TW+46)/11,-92,64,12,6,"#9FB0FF",.8) for i in range(12)]; S_=min(TGO-.1,.10+t*1.0); c.restore()
        bob(c,960,250-26*g,R,t,look=(.25*math.sin(t*1.3),-.9),gulp=.9*max(0.,math.sin(min(PI,max(0.,(t-th-.1)/1.5*PI))))+.12,brow=.6,hot=1+.4*g)
        c.save(); c.translate(300,560); c.save(); c.clipRect(skia.Rect.MakeLTRB(-4,-1500,TW+4,600)); s.chamber(c,1,S_,t); c.restore(); c.restore(); c.restore()
        big(c,"195 COUNTRIES",960,930,170,t,W("o1","One hundred",-.1),th,"#FFFFFF",out=34); big(c,"1 HUNGRY BLACK HOLE",960,930,138,t,th,b,GOLD,out=30)
    def do_tower(s,c,t,a,b,k):
        """down the whole tower, past all seven levels (the marbles are from another race, so that nothing is given away)"""
        s.sky(c,t); z=.66; H7=6*1080.; u=min(1.,max(0.,(t-a)/(b-a-.45))); u=u*u*(3-2*u)*.75+u*.25; y=300+(H7+RM.YW-620-300)*u; c.save(); c.translate(960,540); c.scale(z,z); c.translate(-TW/2,-y); c.drawRect(skia.Rect.MakeXYWH(-40,-200,TW+80,H7+RM.HF+500),P("#04071C",.95)); v=540/z; SS={1:9.,2:9.,3:12.,4:12.,5:9.,6:5.6}
        for n in range(1,8):
            y0=(n-1)*1080.; h=MA[n].H if n==7 else 1080.
            if y0+h<y-v or y0>y+v: continue
            c.save(); c.translate(0,y0); c.clipRect(skia.Rect.MakeXYWH(0,0,TW,h)); tr=AGAIN[n-1]
            if n==7: s.chamber(c,7,1.,t,MB,hide=range(tr.n),bob_=False)
            else: s.chamber(c,n,SS[n]+(t-a),t,MB,bob_=False)
            c.restore(); rr(c,-46,y0-16,TW+92,32,10,"#4A58A8"); rr(c,-46,y0-16,TW+92,11,5,"#9FB0FF"); th=TH[n]; yy=max(y0+540,min(y0+h-540,y)); text(c,str(n),-250,yy+120,360,th["k"],1,900,out=34); text(c,th["nm"],TW+300,yy+40,fit(th["nm"],120,900,470),"#FFFFFF",1,900,out=22)
        c.restore(); big(c,"7 LEVELS",960,120,130,t,W("o2","Seven",-.05),W("o2","Only one",-.1),"#FFFFFF",out=28); t1=W("o2","Only one",-.05); big(c,"ONLY 1 GETS OUT",960,190,130,t,t1,b,GOLD,out=28)
        if t>t1: u=pop(t,t1+.1,.3,.4); qball(c,960,470-26*abs(math.sin((t-t1)*5)),105*u,t)
    def do_boss(s,c,t,a,b,k):
        s.sky(c,t); u=ease((t-a)/.5); bob(c,960,470,150+78*u+6*math.sin(t*3),t,look=(0,-.1),say=lips(t,"B"),tools=1.,brow=.55,hot=1.2); big(c,"I SKIPPED BREAKFAST.",960,930,118,t,AT["o3"]-.05,b,"#FFC98A",out=28)
    def do_find(s,c,t,a,b,k):
        s.sky(c,t); t5=AT["o5"]-.05; d=ease((t-t5)/.3); L=s.places("find",lambda: rows(ALPH9,18,112,1902,1068,9,40.,.62)); text(c,"FIND YOUR FLAG!",960,82,84,GOLD,1-d,900,out=18)
        c.saveLayerAlpha(skia.Rect.MakeWH(1920,1080),int(255*(1-.72*d))) if d>0 else c.save()
        for j,(i,(x,y,R,X,Y,f)) in enumerate(L.items()):
            u=pop(t,a+.02+.0022*j,.16,.2)
            if u>0: small(c,i,x,y+2.5*math.sin(t*3+i),R*u*1.06); text(c,UP9[i],X,Y,f,"#FFFFFF",1,800,"l")
        c.restore()
        if d>0:
            big(c,"IF YOUR COUNTRY GETS EATEN:",960,330,92,t,t5,b,"#FFFFFF",out=22); big(c,"DON'T LEAVE!",960,490,170,t,W("o5","don't leave",-.05),b,RED,out=34); t2=W("o5","At the end",-.05); big(c,"AT THE END: 10,000 RACES",960,690,104,t,t2,b,GOLD,out=24); big(c,"HOW OFTEN DOES IT WIN?",960,830,104,t,W("o5","how often",-.05),b,"#FFFFFF",out=24)
    # ---- level 1 ------------------------------------------------------------------------------------------------------------------
    def boxes(s,c,t,S_,lead=True,num=True):
        """how many marbles are in every box"""
        R=TR[1].at(S_)[0]; n=np.bincount(np.clip((R[R[:,1]>RM.YB+14,0]//RM.BW).astype(int),0,RM.NB-1),minlength=RM.NB); m=int(n.argmax()); tot=int(n.sum())
        for i in range(RM.NB):
            X=(i+.5)*RM.BW
            if lead and tot>20 and n[i]==n[m]: c.drawRect(skia.Rect.MakeLTRB(i*RM.BW+5,RM.YB,(i+1)*RM.BW-5,RM.YF-8),P(RED,.20+.10*math.sin(t*9)))
            if num and tot>0 and n[i]>0: f=(66 if n[i]==n[m] and tot>20 else 48); text(c,str(int(n[i])),X,RM.YB-16 if f>50 else RM.YB-12,f,"#FF8A94" if n[i]==n[m] and tot>20 else "#FFFFFF",1,900,out=12)
        return n
    def do_bell(s,c,t,a,b,k):
        def draw():
            S_=sec(1,t); t2=AT["a2"]-.05; g0=GO["1"]; t6=AT["a6"]-.1; F0=(660,540,1.); K=[(0,*F0),(g0+.7,*F0),(g0+1.9,660,300,1.62),(g0+4.2,660,390,1.62),(g0+6.4,660,720,1.5),(g0+8.,*F0),(t6-.5,*F0),(t6+.6,660,720,1.5),(AT["a7"]+.1,660,720,1.5),(AT["a7"]+1.,*F0)]; s.cam(c,t,K); R,_=s.chamber(c,1,S_,t,tags=BIG12); n_=s.boxes(c,t,S_) if t>g0 else None; c.restore()
            # the boxes get their numbers, then the question
            tb=W("a1","into one",-.05)
            if t<g0+.5:
                for i in range(RM.NB):
                    u=pop(t,tb+.05*i,.2,.4); X=(i+.5)*RM.BW
                    if u>0: c.drawCircle(X,1010,34*u,P("#04071C",.75)); text(c,str(i+1),X,1010+15*u,44*u,"#FFFFFF",1,900)
            tp=W("a1","the pins",-.05)
            if tp<=t<tp+1.1:
                for j,(_,d) in enumerate(MA[1].pegs): f=max(0.,1-abs(t-tp-.15-.0045*(d["y"]-300)*1.6)/.22); f>0 and c.drawCircle(d["x"],d["y"],8+13*f,P("#FFFFFF",.8*f))
            tf=W("a1","The fullest",-.05); big(c,"THE FULLEST BOX GETS EATEN",660,470,76,t,tf,t2,RED,out=18)
            if tf<=t<t2: X=5.5*RM.BW; c.drawRect(skia.Rect.MakeLTRB(5*RM.BW+5,RM.YB,6*RM.BW-5,RM.YF-8),P(RED,.35+.2*math.sin(t*10)))
            q0,q1=ask("bell"); ta,tb2=W("a2","At the edge",-.05),W("a2","or in",-.05)
            if t2<=t<q1+.25:
                big(c,"WHERE DON'T YOU WANT TO LAND?",660,396,70,t,t2,q1+.2,"#FFFFFF",out=16)
                for tx,nm,ti,bx,col in(("A","THE EDGE",ta,(0,1,9,10),CYAN),("B","THE MIDDLE",tb2,(4,5,6),GOLD)):
                    if t>=ti:
                        for i in bx: c.drawRect(skia.Rect.MakeLTRB(i*RM.BW+5,RM.YB,(i+1)*RM.BW-5,RM.YF-8),P(col,.26+.12*math.sin(t*7)))
                        u=pop(t,ti,.22,.3); X=330 if tx=="A" else 990; c.save(); c.translate(X,540); c.scale(u,u); rr(c,-270,-62,540,124,30,"#050818",.92); rr(c,-270,-62,540,124,30,col,1,5); c.drawCircle(-205,0,40,P(col)); text(c,tx,-205,19,54,INK,1,900); text(c,nm,42,19,fit(nm,54,900,390),"#FFFFFF",1,900); c.restore()
                ring(c,t,q0,q1,660,540,46)
            for w,tx in(("Three","3"),("two","2"),("one","1")): x0=W("a3",w,-.04); big(c,tx,660,470,300,t,x0,x0+.42,"#FFFFFF",out=50)
            big(c,"GO!",660,470,320,t,g0-.03,g0+.75,GREEN,out=54)
            big(c,"LEFT OR RIGHT?",660,900,84,t,AT["a4"]-.05,Z_("a4")+.2,"#FFFFFF",out=16)
            if AT["a5"]-.05<=t<Z_("a5")+.3: f=fade(t,AT["a5"]-.05,Z_("a5")+.3); [(c.drawRect(skia.Rect.MakeLTRB(i*RM.BW+5,RM.YB,(i+1)*RM.BW-5,RM.YF-8),P(CYAN,.22*f)),text(c,"EMPTY",(i+.5)*RM.BW,900,30,CYAN,f,900,out=8)) for i in(0,9,10)]
            n_ is not None and big(c,f"{n_[4]} : {n_[6]}",660,210,150,t,t6+.3,AT["a7"]-.1,GOLD,out=32); big(c,"BOX 5: 45 COUNTRIES",660,300,92,t,AT["a7"]-.05,b,RED,out=22)
            s.title(c,t,1,a,AT["a1"]+2.05)
        s.level(c,t,1,a,b+9,draw)
    def do_belleat(s,c,t,a,b,k):
        V=VAC[1]; g=set(TR[1].gone); hd=[i for i in range(195) if TR[1].ids[i] in g]
        def draw():
            s.chamber(c,1,sec(1,t),t,tags=() if t>V["t0"] else BIG12,hide=hd if t>=V["t0"]-.35 else ()); t<V["t0"] and s.boxes(c,t,99.); i=TR[1].bad; c.drawRect(skia.Rect.MakeLTRB(i*RM.BW+5,RM.YB,(i+1)*RM.BW-5,RM.YF-8),P(RED,.25*fade(t,a,V["t1"])))
            s.vbob(c,t,V); t>=V["t0"]-.35 and s.suck(c,t,V); big(c,"BREAKFAST!",660,190,130,t,AT["a8"]-.05,V["t1"]+.1,"#FFC98A",out=28); s.eatlist(c,t,1,AT["a9"]-.05,b,"45 COUNTRIES EATEN IN LEVEL 1")
        s.level(c,t,1,a-9,b+9,draw,mini=1-ease((t-V["in"])/.3)*(1-ease((t-V["out"]-.3)/.3)))
    def do_ways(s,c,t,a,b,k):
        """eight rows of pins, and how many ways lead into every box"""
        k_="a11"; WY=[1,8,28,56,70,56,28,8,1]; sx,sy,y0=118.,69.,246.; X=lambda j,i: 660+(i-j/2)*sx; Y=lambda j: y0+j*sy; t1=W(k_,"you have",-.1); t2=W(k_,"But there",-.05)
        def draw():
            s.plate(c,("plain",1),TW,1080,lambda g:backdrop(g,1,1080.)); u=pop(t,a,.25,.1)
            for i in range(9):
                x=X(8,i); f=pop(t,a+.1+.04*i,.2,.3); rr(c,x-52,Y(8)-6,104,190,10,"#0A1030",.55*f); [c.drawLine(x+z*59,Y(8)-14,x+z*59,Y(8)+188,P(TH[1]["k"],f,8)) for z in(-1,1)]
            c.drawLine(X(8,0)-59,Y(8)+188,X(8,8)+59,Y(8)+188,P(TH[1]["k"],u,10))
            # the single way, then all seventy
            m=min(8.,max(0.,(t-t1)/.22)); pts=[(X(j,0),Y(j)-26) for j in range(9)]; pts[-1]=(X(8,0),Y(8)+70)
            if t>=t1 and t<t2: n_=int(m); q=pts[:n_+1]+([(pts[n_][0]+(pts[n_+1][0]-pts[n_][0])*(m-n_),pts[n_][1]+(pts[n_+1][1]-pts[n_][1])*(m-n_))] if n_<8 else []); len(q)>1 and c.drawPath(poly(q),P(RED,1,11))
            if t>=t2:
                import itertools; A_=s.places("w70",lambda: [p for p in itertools.product((0,1),repeat=8) if sum(p)==4]); m=int(min(70,(t-t2)/max(.5,Z_(k_)-t2-.9)*70)); c.drawPath(poly(pts),P(RED,.5,8))
                for j,p in enumerate(A_[:m]):
                    i=0; q=[(X(0,0),Y(0)-26)]
                    for r,v in enumerate(p): i+=v; q.append((X(r+1,i)+((j*7)%9-4)*1.6,Y(r+1)-26 if r<7 else Y(8)+70))
                    c.drawPath(poly(q),P(GOLD,.9 if j==m-1 else .22,7 if j==m-1 else 3.2))
            for j in range(8):
                for i in range(j+1): pin(c,X(j,i),Y(j),11,TH[1]["k2"])
            qx,qy=pts[min(8,int(min(8.,max(0.,(t-t1)/.22))))]; t<t1 and qball(c,660,Y(0)-62+8*math.sin(t*6),25,t)
            if t1<=t<t2: qball(c,*q[-1],25,t)
            for i,v in enumerate(WY):
                show=t>=(t1+1.75 if i==0 else t2+.1+.07*abs(i-4)*3 if i!=4 else t2+.05); n_=v if i!=4 else max(1,min(70,int(max(0.,(t-t2))/max(.5,Z_(k_)-t2-.9)*70)))
                if show: text(c,str(n_),X(8,i),Y(8)+150,72 if i==4 else 50,RED if i==0 else GOLD if i==4 else "#FFFFFF",1,900,out=14)
            big(c,"1 WAY TO THE EDGE",660,92,84,t,a+.1,t2,RED,out=20); big(c,"70 WAYS TO THE MIDDLE",660,92,84,t,t2,b,GOLD,out=20)
        s.level(c,t,1,a-9,b,draw)
    # ---- level 2 ------------------------------------------------------------------------------------------------------------------
    def exits(s,c,t,n,x,y,N,f=62):
        """how many are out"""
        m=sum(1 for q,i in SAFE if q<=t and i in LV[n] and q>=GO[str(n)]); tx=f"{min(m,N)} / {N}"; w=tw(tx,f,900)+50; rr(c,x-w/2,y-f*.72,w,f*1.06,18,"#050818",.88); rr(c,x-w/2,y-f*.72,w,f*1.06,18,GREEN if m<N else RED,1,4); text(c,tx,x,y+f*.10,f,"#FFFFFF",1,900); return m
    def do_drum(s,c,t,a,b,k):
        def draw():
            S_=stopped(2,t,STOP[2]); g0=GO["2"]; t6=AT["b6"]; F0=(660,540,1.); s.cam(c,t,[(0,*F0),(g0+1.,*F0),(g0+2.4,700,250,1.35),(g0+6.,700,300,1.35),(g0+8.,*F0),(t6+.3,*F0),(t6+1.5,680,620,1.22),(STOP[2]+.2,680,620,1.22),(STOP[2]+.9,*F0)]); s.chamber(c,2,S_,t,tags=BIG12); c.restore(); s.title(c,t,2,a,AT["b1"]+1.9); th=W("b1","only one hole",-.05)
            if th<=t<th+1.5: an=float(TR[2].at(S_)[1][0])-PI/2; x,y=660+404*math.cos(an),536+404*math.sin(an); ringmark(c,x,y,74,t,GREEN,1,8)
            big(c,"ONLY 1 HOLE",660,560,110,t,th,W("b1","When",-.1),GREEN,out=26); big(c,"THE FIRST 110 GET OUT",660,560,92,t,W("b1","When",-.05),AT["b2"],"#FFFFFF",out=22); big(c,"GO!",660,560,300,t,g0-.03,g0+.7,GREEN,out=54)
            t>g0 and s.exits(c,t,2,1130,1030,110); big(c,"FRANCE IS OUT!",660,560,92,t,AT["b3"]-.05,W("b3","Congo",-.1),GREEN,out=22); big(c,"CONGO! INDONESIA!",660,560,86,t,W("b3","Congo",-.05),Z_("b3")+.3,GREEN,out=22); big(c,"10 PLACES LEFT!",660,560,100,t,AT["b6"]-.05,AT["b7"]-.15,RED,out=24); big(c,"MALI!",660,560,130,t,AT["b7"]-.05,W("b7","Micronesia",-.06),GREEN,out=28); big(c,"MICRONESIA!",660,560,120,t,W("b7","Micronesia",-.05),W("b7","And the",-.06),GREEN,out=28); big(c,"SHUT!",660,560,190,t,W("b7","And the",-.05),b,RED,out=36)
        s.level(c,t,2,a,b+9,draw)
    def do_drumeat(s,c,t,a,b,k):
        V=VAC[2]; g=set(TR[2].gone); hd=[i for i in range(TR[2].n) if TR[2].ids[i] in g]
        def draw():
            s.chamber(c,2,stopped(2,STOP[2],STOP[2]),t,tags=() if t>V["t0"] else BIG12,hide=hd if t>=V["t0"]-.35 else ()); s.exits(c,t,2,1130,1030,110); s.vbob(c,t,V); t>=V["t0"]-.35 and s.suck(c,t,V); big(c,"LUNCH!",660,160,140,t,AT["b8"]-.05,V["t1"]+.2,"#FFC98A",out=28); s.eatlist(c,t,2,AT["b9"]-.05,b-.3,"40 COUNTRIES EATEN IN LEVEL 2")
        s.level(c,t,2,a-9,b,draw,mini=1-ease((t-V["in"])/.3)*(1-ease((t-V["out"]-.3)/.3)))
    # ---- level 3 ------------------------------------------------------------------------------------------------------------------
    def do_belts(s,c,t,a,b,k):
        S_=sec(3,t); inn=ease((S_-TGO-3.5)/1.)
        def draw():
            R,kb=s.chamber(c,3,S_,t,tags=BIG12); g0=GO["3"]; s.shout(c,t,3,S_,kb); s.title(c,t,3,a,AT["c1"]+1.9); big(c,"NO RULES",660,560,130,t,W("c1","No rules",-.05),W("c1","Just run",-.06),"#FFFFFF",out=28); big(c,"JUST RUN!",660,560,150,t,W("c1","Just run",-.05),AT["c2"]-.05,GOLD,out=30)
            u=ease((t-AT["c3"]+.35)/.3)*(1-ease((t-Z_("c3")-.45)/.35))
            if u>0: bob(c,660,-250+300*u,RB(85),t,look=(.1,-.9),say=lips(t,"B"),brow=.8,hot=1.3); 
            big(c,"FROM ME.",660,620,150,t,AT["c3"]-.05,Z_("c3")+.5,"#FFC98A",out=30)
            t>g0 and s.exits(c,t,3,1120,1040,70) if 0 else None
            for w,tx in(("Austria","AUSTRIA IS OUT!"),("Uganda","UGANDA IS OUT!"),("Togo","TOGO IS OUT!")): x0=W("c6",w,-.05); big(c,tx,760,1010,70,t,x0,{"Austria":W("c6","Uganda",-.06),"Uganda":W("c6","Togo",-.06)}.get(w,Z_("c6")+.5),GREEN,out=18)
            t2=AT["c9"]-.05; big(c,"HE GROWS!",760,1010,84,t,t2,W("c9","Real",-.06),"#FFC98A",out=20); big(c,"LIKE A REAL BLACK HOLE",760,1010,64,t,W("c9","Real",-.05),Z_("c9")+.4,"#FFFFFF",out=16)
            t3=AT["c12"]-.05
            if t3<=t<Z_("c12")+.9:
                f=fade(t,t3,Z_("c12")+.9); rr(c,330,946,960,122,26,"#050818",.90*f); rr(c,330,946,960,122,26,"#FFB25A",f,3); [(c.drawCircle(x,1007,r,P("#FFB25A",f)),c.drawCircle(x,1007,r-4,P("#000000",f)),text(c,m,x,1007+r*.36,r*.95,"#FFFFFF",f,900)) for x,r,m in((400,23,"1"),(500,46,"2"))]; text(c,"2x THE MASS = 2x THE SIZE",920,1026,54,"#FFFFFF",f,900)
            big(c,"THE EMIRATES: JUST IN TIME!",720,1010,64,t,AT["c13"]-.05,W("c13","And Russia",-.06),GREEN,out=16); big(c,"RUSSIA: TOO LATE!",720,1010,70,t,W("c13","And Russia",-.05),b,RED,out=18)
        s.level(c,t,3,a,b+9,draw,mini=1-max(inn,ease((t-AT["c3"]+.35)/.3)*(1-ease((t-Z_("c3")-.6)/.35))))
    def do_beltseat(s,c,t,a,b,k):
        def draw(): s.chamber(c,3,sec(3,t),t); s.eatlist(c,t,3,a,b-.3,"40 COUNTRIES EATEN IN LEVEL 3")
        s.level(c,t,3,a-9,b,draw,mini=0.)
