"""x21, the special pictures: the opening, the map that lies, the race, the flight to the Moon and its peel, Bob, the puzzle of the Earth, the table, the joke at the end"""
from scenes21a import *
from world21 import W21,Piece21,shift,merc,ee,frame,L0
import ast
def _borrow(f,names):
    """takes single drawings out of another film"""
    src=open(os.path.join(HK,"..",f)).read(); ns=dict(globals())
    for n in ast.parse(src).body:
        if isinstance(n,ast.FunctionDef) and n.name in names: exec(compile(ast.Module([n],[]),"old","exec"),ns)
    return [ns[n] for n in names]
def el(c,x,y,rx,ry,col,a=1.): c.drawOval(skia.Rect.MakeXYWH(x-rx,y-ry,2*rx,2*ry),P(col,a))
def mixk(a,b,u): A,B=hx(a),hx(b); return "#%02X%02X%02X"%tuple(round(x+(y-x)*u) for x,y in zip(A,B))
def pol(c,L,col,a=1.,st=0):
    z=skia.Path().moveTo(*L[0]); [z.lineTo(*q) for q in L[1:]]; z.close(); c.drawPath(z,P(col,a,st) if st else P(col,a))
def box(c,x,y,w,h,col,a=1.,r=0.): c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r,P(col,a))
def lg(x0,y0,x1,y1,a,b): return lin_(x0,y0,x1,y1,(a,b)) if callable(lin_) else P(a)
rocket,=_borrow("x09/scenes9a.py",["rocket"])
ALPH=[CC9[i] for i in ALPH9]; AFR=[c for c in json.load(open(HK+"/../x04/regions.json"))["Africa"]] if os.path.exists(HK+"/../x04/regions.json") else []
def poly_(P_): return BO.path(P_)
def shout(c,tx,x,y,sz,t,t0,t1=1e9,col="#FFFFFF",rot=0.,w=1800.):
    """big words that fall in and stay until t1"""
    if not t0<=t<t1: return
    u=pop(t,t0,.20); a=min(1.,(t1-t)/.10); f=fit(tx,sz,900,w); c.save(); c.translate(x,y); c.rotate(rot); c.scale(u,u); text(c,tx,0,f*.35,f,col,a,900,out=max(10,f*.17)); c.restore()
class SceneB(Stage):
    def setup(s):
        super().setup(); s.SHR=sorted(s.box("aus",*RA_).shk+s.box("usa",*RU_).shk); s.OPN=None
    # ======================================================================== the opening
    def do_rain(s,c,t,a,b):
        """from the very first moment countries rain on the Moon"""
        B=s.box("moon",(960.,600.),(868.,868.)); x=2.5+.97*(t-a); sky21(c,t,B21["moon"][3],960.,600.,stars=True); B.draw(c,x,ground=lambda g: B.eyes(g,t,x)); k=B.count(x); t1=W("a1","onto",-.08); t2=W("a2","Real shapes",-.05); t3=W("a2","Real size",-.05); t4=W("a2","Nobody",-.05)
        shout(c,"EVERY COUNTRY",960,78,126,t,a-1,t1,"#FFFFFF"); shout(c,"ONTO THE MOON!",960,78,136,t,t1,t2,GOLD); shout(c,"REAL SHAPES",960,78,126,t,t2,t3); shout(c,"REAL SIZE",960,78,126,t,t3,t4); shout(c,"NOBODY GETS CUT",960,78,126,t,t4,b+1,GOLD)
        s.bigcount(c,t,k,B,x,1700.); s.pair(c,t)
    def bigcount(s,c,t,k,B,x,X,y=430.):
        z=1+.10*(math.exp(-9*max(0.,x-B.T[k-1])) if k else 0); c.save(); c.translate(X,y); c.scale(z,z); text(c,str(k),0,70,230,GOLD,1,900,out=24); c.restore(); text(c,"COUNTRIES",X,y+128,50,"#FFFFFF",1,900,out=12)
        if k: q=B.code[k-1]; fimg(c,q,X,y+230,104,190); nm=nice(q); text(c,nm,X,y+338,fit(nm,48,900,390),"#FFFFFF",1,900,out=10)
    def pair(s,c,t,gk={},mk={}):
        """Gut and Math large at the lower left"""
        g0=dict(look=(.8,.4)); g0.update(gk); m0=dict(look=(.8,.4)); m0.update(mk); s.duo(c,t,150.,410.,1068.,270.,cards=False,gk_=g0,mk_=m0); s.bubb(c,t,"G",175.,742.,42,18,1)
    def do_flash(s,c,t,a,b):
        L=[("texas","TEXAS!",a-1,W("a3","And into Africa",-.05),4.2),("africa","AFRICA!",W("a3","And into Africa",-.05),W("a3","And onto Mars",-.05),3.6),("mars","MARS!",W("a3","And onto Mars",-.05),b+1,4.6)]; n,tx,t0,t1,x0=next(q for q in L if q[2]<=t<q[3]); T0=max(a,t0); B=s.box(n,(960.,600.),(1500.,868.)); x=x0+1.5*(t-T0); z=1+.035*(t-T0); sky21(c,t,B21[n][3],960.,600.,stars=n in ON); c.save(); c.translate(960,600); c.scale(z,z); c.translate(-960,-600); B.draw(c,x,ground=lambda g: B.eyes(g,t,x)); c.restore(); shout(c,tx,960,84,168,t,T0-.02,9e9,GOLD,-2.5); s.bigcount(c,t,B.count(x),B,x,1690.); s.pair(c,t)
        w=1-(t-T0)/.14
        if w>0: c.drawRect(skia.Rect.MakeWH(1920,1080),P("#FFFFFF",.75*w))
    def do_row(s,c,t,a,b):
        """ten boxes to scale; the camera goes back until all of them can be seen"""
        sky21(c,t,("#3A55D9","#1B2A86","#0A1140"),960.,620.); L=[q for k in RO21 for q in(("aus","usa") if k=="race" else (k,))]; R,V=s.places(("row21",),lambda: s.rowplan(L)); t0=W("a4","Ten",-.1); tq=W("a4","Which",-.05); T=[t0+(tq-.35-t0)*(i/len(L))**.92 for i in range(len(L))]; u=np.interp(t,T+[tq],[i-.55 for i in range(len(L))]+[len(L)-1]); u=min(len(L)-1.,max(0.,u+.45)); I=range(len(L)); k=math.exp(np.interp(u,I,[v[2] for v in V])); cx,cy=(float(np.interp(u,I,[v[q] for v in V])) for q in(0,1)); X=lambda v: 960+(v-cx)*k; Y=lambda v: 572+(v-cy)*k
        for i,(q,(x_,y_,w,h)) in enumerate(zip(L,R)):
            z=pop(t,T[i],.25)
            if z<=0: continue
            x,y=X(x_),Y(y_); c.save(); c.translate(x,y+h*k/2); c.scale(z,z); c.translate(0,-h*k/2); c.scale(k,k); p=s.places(("sil1",q),lambda: s.sil(q,w,h)); col={"moon":("#D5D9E6","#8A90A5"),"mars":("#FF9A66","#B5451F"),"atlantic":("#7FD0FF","#2472C8"),"pacific":("#7FD0FF","#2472C8")}.get(q,(B21[q][3][0],B21[q][3][1])); c.save(); c.translate(6/k,10/k); c.drawPath(p,P("#000418",.35)); c.restore(); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,-h/2),(0,h/2)],[skia.Color(*hx(v)) for v in col]))); c.drawPath(p,P("#FFFFFF",1,5/k)); c.restore(); nm=B21[q][1]; into=q in("africa","moon","atlantic","mars","pacific"); f=min(62.,w*k*.24+14) if into else min(56.,w*k*.26+17); f=fit(nm,f,900,max(70.,w*k*(.9 if into else 1.25))); text(c,nm,x,y+f*.35 if into else y+h*k/2+10+f,f,"#FFFFFF",min(1.,z),900,out=max(4,f*.17))
        shout(c,"10 ROUNDS",960,84,140,t,t0,W("a4","Every",-.05),GOLD); shout(c,"EVERY BOX IS BIGGER",960,84,118,t,W("a4","Every",-.05),tq); shout(c,"WHICH ONE HOLDS ALL 195?",960,84,128,t,tq,b+1,GOLD); t>t0+.5 and text(c,"ALL TRUE TO SCALE",1890,1050,28,"#C9D6FF",min(1.,(t-t0-.5)/.3),800,"r")
    def rowplan(s,L):
        """the small ones in the upper row, the large ones below; for every step the part of the plane that the camera shows"""
        R=[]; x=0.; lo=-17200.; right=0.
        for q in L:
            r=LA.land(PO[words.BOX[q]]["of"])["ring"]; w,h=(float(v) for v in np.ptp(r,axis=0))
            if q=="russia": x=2600.; lo=-10500.
            if q=="africa": x=0.; lo=0.
            if q=="atlantic": x=right+300.
            g=1500. if q in("texas","greenland") else 900.; x+=g; R.append((x+w/2,lo-h/2,w,h)); x+=w; right=max(right,x)
        V=[]
        for i in range(len(R)): B_=R[:i+1]; x0=min(v[0]-v[2]/2 for v in B_); x1=max(v[0]+v[2]/2 for v in B_); y0=min(v[1]-v[3]/2 for v in B_); y1=max(v[1]+v[3]/2 for v in B_); V.append(((x0+x1)/2,(y0+y1)/2,math.log(min(1830./(x1-x0),800./(y1-y0),.42))))
        return R,V
    def do_pick(s,c,t,a,b):
        """all 195, in the order of the alphabet"""
        sky21(c,t,("#3A55D9","#1B2A86","#0A1140"),960.,540.); tj=W("a6","Jamaica",-.12); tm=W("a7","Mexico",-.12); shout(c,"PICK YOUR COUNTRY!",960,58,92,t,a-.02 if t>a+.02 else a,b+1,GOLD); K=s.places(("pick21",),lambda: rows([IX9[q] for q in ALPH],18,112,1902,1070,9,40,.64,names=[nice(q) for q in CC9]))
        dim=sm(t,tj,.25)
        for j,q in enumerate(ALPH):
            x,y,R,x1,y1,f=K[IX9[q]]; z=pop(t,a+.10+.0035*j,.16); k=1-.72*dim*(q not in("jm","mx"))
            if z<=0: continue
            c.save(); c.translate(x,y); c.scale(z,z); fimg(c,q,0,0,R*1.45,R*2.2,k,1.5); c.restore(); text(c,nice(q),x1+3,y1,f*.96,"#FFFFFF",min(1.,z)*k,800,"l")
        for who,q,t0,X in(("G","jm",tj,560.),("M","mx",tm,1400.)):
            u=pop(t,t0,.3)
            if u<=0: continue
            x,y=K[IX9[q]][:2]; v=out_((t-t0)/.3); cx,cy=x+(X-x)*v,y+(520-y)*v; A=s.places(("pk",q),lambda: TL.Art(q,190/TL.load([q])[q]["R"])); c.save(); c.translate(cx,cy); c.scale(.1+.9*u,.1+.9*u); c.drawCircle(0,0,262,P("#060B2A",.82)); c.drawCircle(0,0,262,P("#E8632A" if who=="G" else "#2F6BE0",1,10)); c.rotate(4*math.sin(t*2.4+X)); A.draw(c,lw=2.6); c.rotate(-4*math.sin(t*2.4+X)); text(c,nice(q).upper(),0,232,62,"#FFFFFF",1,900,out=14); c.restore()
            g=lips(t,who); (gut if who=="G" else mth)(c,X-(250 if who=="G" else -250),1062,300,t,say=g,**(dict(mood=1.,cheer=.6*(t<t0+1.2),look=(.5,.5)) if who=="G" else dict(mood=.9,look=(-.5,.5),arms=.5*(t<t0+1.2))))
    # ======================================================================== the map that lies
    def merc_(s,c,t,a,who,cap,t_go,t_in,dst,lab,lab2,tq,hl=True):
        """the stretched map; one country slides down to the equator and shrinks to its true size"""
        k=276.; X0,Y0=960.-.02*k,848.; D=W21(); c.clear(0xFF2E6FD0); m=s.m0
        def base():
            q=surf(int(1920*m),int(1080*m)); g=q.getCanvas(); g.scale(m,m); g.drawRect(skia.Rect.MakeWH(1920,1080),lin_(0,0,0,1080,("#4C93EE","#2660C4"))); g.translate(X0,Y0); g.scale(k,k)
            for lo in range(-180,181,20): x=math.radians(lo); g.drawLine(x,-4,x,2,P("#FFFFFF",.20,.005))
            for la in range(-60,81,20): y=-math.log(math.tan(PI/4+math.radians(la)/2)); g.drawLine(-4,y,4,y,P("#FFFFFF",.20 if la else .55,.005 if la else .010))
            for _,_,P2 in D["rest"]: [g.drawPath(BO.path([v]),P("#DCE6F5")) for v in P2]
            for q_,P2 in D["merc"].items(): [g.drawPath(BO.path([v]),P("#EDF2FA")) for v in P2]; [g.drawPath(BO.path([v]),P("#9DB4D8",1,.0045)) for v in P2]
            z=skia.Path(); [[z.addPath(BO.path([v])) for v in D["merc"][q_]] for q_ in AFR]; [[z.addPath(BO.path([v])) for v in P2] for n,_,P2 in D["rest"] if n=="W. Sahara"]; g.drawPath(z,P("#C4761A",1,.035)); g.drawPath(z,P("#FFC23D")); g.drawPath(z,P("#FFC23D",1,.008)); return q.makeImageSnapshot()
        c.save(); c.scale(1/m,1/m); c.drawImage(s.places(("merc21",round(m,3)),base),0,0); c.restore(); R=D["ll"][who]; cen=np.array(dict(greenland=(-41.,74.),ru=(96.,64.))[who]); u=ease((t-t_go)/(t_in-t_go)); ct=cen+(np.array(dst)-cen)*u; RR=shift(R,cen,ct) if u>0 else R; pts=[np.stack([X0+k*np.radians(r[:,0]-L0),Y0-k*np.log(np.tan(PI/4+np.radians(np.clip(r[:,1],-82,83.6))/2))],1) for r in RR]; z=BO.path([[p] for p in pts]); col=("#F4FAFF","#5AA9E6") if who=="greenland" else ("#FF8A7A","#C0392B")
        if u>0: o=BO.path([[np.stack([X0+k*np.radians(r[:,0]-L0),Y0-k*np.log(np.tan(PI/4+np.radians(np.clip(r[:,1],-82,83.6))/2))],1)] for r in R]); c.drawPath(o,P("#2E6FD0")); c.drawPath(o,P("#FFFFFF",.8,3))
        c.save(); c.translate(5,9); c.drawPath(z,P("#001040",.35)); c.restore(); c.drawPath(z,P(col[0],1)); c.drawPath(z,P(col[1],1,6)); big_=np.concatenate(pts); mx,my=(big_.min(0)+big_.max(0))/2; return mx,my,u,X0,Y0,k,np.ptp(big_,axis=0)
    def do_map(s,c,t,a,b):
        t1=W("d1","Africa",-.1); t2=W("d2","Your",-.1); tg=W("d2","Flat",-.05); t3=W("d2","Africa",-.1); mx,my,u,X0,Y0,k,_=s.merc_(c,t,a,"greenland","",W("d2","blow",-.1),t3+.05,(21.,3.),"","",0); ax,ay=X0+k*math.radians(19-L0),Y0-k*.06
        u<.5 and shout(c,"GREENLAND",mx,my+6,64,t,a+.1,b+1,"#FFFFFF"); u>.96 and (arrow(c,mx+250,my+150,mx+44,my+22,"#FFFFFF",6.,1.),shout(c,"GREENLAND",mx+300,my+190,60,t,t3,b+1,"#FFFFFF")); t<t3 and shout(c,"AFRICA",ax,ay+(70 if u>.6 else 0),92,t,t1,b+1,"#FFFFFF"); shout(c,"ROUND 3: GREENLAND",1330,70,76,t,a+.05,t2,GOLD,w=1100); shout(c,"THE SAME SIZE?",1330,150,60,t,t1+.2,t2,"#FFFFFF",w=900)
        shout(c,"THIS MAP LIES!",1330,80,104,t,t2+.1,t3,"#FF5A66",-3,1050); 
        if t>=t3-.02:
            n=14; A=s.places(("gl14",),lambda: [(r,) for r in shift(W21()["ll"]["greenland"],(-41.,74.),(20.,2.))]); shout(c,"AFRICA IS 14 x BIGGER!",1330,80,92,t,t3,b+1,GOLD,0,1060)
        s.pair(c,t,gk=dict(shock=.6*(t>t3),mood=1. if t<t2 else -.4))
    def do_who(s,c,t,a,b):
        t1=AT["g2"]-.05; t2=W("g3","Africa",-.05); tr=W("g3","On many",-.05); tb=W("g3","But",-.05); mx,my,u,X0,Y0,k,_=s.merc_(c,t,a,"ru","",tb-.05,tb+1.25,(21.,4.),"","",0); ax,ay=X0+k*math.radians(19-L0),Y0-k*.06; on=t>=t1
        if not on: c.save(); c.clipRect(skia.Rect.MakeWH(1920,1080)); c.drawPath(s.afr(k,X0,Y0),P("#EDF2FA")); c.drawPath(s.afr(k,X0,Y0),P("#EDF2FA",1,12)); c.restore(); text(c,"?",ax-20,ay+110,300,"#2E6FD0",pop(t,a+.4,.3),900)
        elif u<.05: face(c,ax-18,ay-40,118,look=(.3*math.sin(t),.2),mood=1.,say=lips(t,"A"),big=1.1,blink=1. if (t+.4)%2.9<.11 else 0.); s.bubb(c,t,"A",ax+50,ay-105,46,18,1)
        shout(c,"RUSSIA",mx,my+(0 if u<.5 else -4),110 if u<.5 else 54,t,a+.1,b+1,"#FFFFFF"); shout(c,"WHAT IS BIGGER THAN THE BIGGEST COUNTRY?",960,62,78,t,a+.15,t1,GOLD); shout(c,"ROUND 6: AFRICA!",960,66,112,t,t2,tr,GOLD); shout(c,"THE MAP SAYS: RUSSIA IS BIGGER",960,62,80,t,tr,tb,"#FFFFFF"); shout(c,"THE TRUTH: AFRICA IS 1.8 x BIGGER",960,62,80,t,tb,b+1,GOLD); u>.9 and shout(c,"AFRICA",ax,ay+190,92,t,tb+1.25,b+1,"#FFFFFF"); s.pair(c,t,gk=dict(shock=.5*(t>tb+.8)))
    def afr(s,k,X0,Y0):
        def f():
            z=skia.Path(); D=W21(); [[z.addPath(BO.path([[r*k+np.array([X0,Y0]) for r in v]])) for v in D["merc"][q_]] for q_ in AFR]; [[z.addPath(BO.path([[r*k+np.array([X0,Y0]) for r in v]])) for v in P2] for n,_,P2 in D["rest"] if n=="W. Sahara"]; return z
        return s.places(("afr",k),f)
    # ======================================================================== the race
    def do_race(s,c,t,a,b):
        A,U=s.box("aus",*RA_),s.box("usa",*RU_); x=CL["race"].phys(t); F=T_["PHYS"]["race"]; tf=CL["race"].film(F["full"]); s.back(c,t,"race",a); dy=s.move(t,a,b); ka,ku=A.count(x),U.count(x); tb=W("e5","It's",-.05)
        for B,k,nm,t0,cx,col in((A,ka,"AUSTRALIA",W("e1","Australia",-.05),RA_[0][0],"#FFB04A"),(U,ku,"THE USA",W("e1","the USA",-.05),RU_[0][0],"#7CC8FF")):
            c.save(); c.translate(0,dy); B.draw(c,x,ground=lambda g: B.eyes(g,t,x,look=(.5 if B is A else -.5,.2) if x<.3 else None,mood=.6)); c.restore(); u=pop(t,t0,.25); u>0 and (c.save(),c.translate(cx,58),c.scale(u,u),fitq(c,nm,0,26,74,640,col,1.,16),c.restore()); z=1+.12*(math.exp(-9*max(0.,x-B.T[k-1])) if 0<k and x<B.full else 0.)+(.25*math.exp(-4*(t-tf)) if t>tf else 0); c.save(); c.translate(cx,176); c.scale(z,z); x>.3 and text(c,str(k),0,46,132,GOLD,1,900,out=18); c.restore()
        text(c,"VS",(RA_[0][0]+RU_[0][0])/2,90,60,"#FFFFFF",pop(t,W("e1","against",-.05),.2) if t>W("e1","against",-.05) else 0,900,out=12); shout(c,"IT'S A TIE!",1150,540,190,t,tb,b-.2,GOLD,-5,1300)
        i=4; rr(c,26,22,376,56,20,"#0A1030",.84); text(c,"ROUND 4 OF 10",214,62,34,"#FFFFFF",1,900); n=max(ka,ku); new=(A if ka>=ku else U).code[n-1] if n else None; rr(c,26,90,376,120,24,"#0A1030",.80); text(c,"THE RACE",214,172,58,GOLD,1,900)
        if new: rr(c,26,222,376,104,24,"#0A1030",.78); fimg(c,new,84,274,58,92); nm=nice(new); text(c,nm,143,287,fit(nm,38,800,246),"#FFFFFF",1,800,"l")
        t>tf+.3 and (rr(c,26,338,376,52,20,"#7A1026",.86),text(c,"91 STILL OUTSIDE",214,374,31,"#FFFFFF",1,900))
        # the new ones: three rows under the boxes
        def new_(): o={}; [o.__setitem__(q,min(o.get(q,1e9),float(T))) for B in(A,U) for q,T in zip(B.code,B.T) if FIRST[q]=="race"]; return sorted(o.items(),key=lambda v:v[1])
        L=s.places(("race new",),new_); x0,y0,cw,h=440.,812.,146.,52.; on=sum(T<=x for _,T in L)
        if on:
            rr(c,x0-10,y0-46,cw*10+16,h*4+56-(h if len(L)<=30 else 0),24,"#0A1030",.66); text(c,"FIRST TIME IN",x0+cw*5,y0-12,32,GOLD,1,900)
            for j,(q,T) in enumerate(L[:on]): d=x-T; cx,cy=x0+(j%10)*cw,y0+(j//10+.5)*(h*3/ max(3,-(-len(L)//10)))+2; d<.8 and rr(c,cx-2,cy-19,cw-4,38,9,GOLD,.55*(1-d/.8)); fimg(c,q,cx+21,cy,24,36); nm=nice(q); text(c,nm,cx+44,cy+8,fit(nm,22,800,cw-50),"#FFFFFF",1,800,"l")
        s.ladder(c,t,"race",n); s.who2(c,t,"race",tf,ok="tie",gk_=dict(shock=.6*(tb<t<tb+1.5))); confetti(c,t,tf+.1,1.,4,110)
    # ======================================================================== to the Moon
    def do_fly(s,c,t,a,b):
        s.sky(c,t); u=(t-a)/(b-a); s.G.paint(c,330,1120,520,turn(ll(20+10*u,15)),Ground(),rim=.8,glow=1.); R=150+48*ease(u); mx,my=1560+(985-1560)*ease((u-.55)/.45),300+(566-300)*ease((u-.55)/.45); s.ballmoon(c,mx,my,R*(1 if u<.55 else 1),t); q=ease(u*1.02); 
        x=560+(mx-560-90)*q; y=760+(my-760+70)*q-190*math.sin(PI*q); q2=ease(u*1.02+.02); x2=560+(mx-560-90)*q2; y2=760+(my-760+70)*q2-190*math.sin(PI*q2); an=math.degrees(math.atan2(y2-y,x2-x))+90 if q2>q else 60.; k=1-.55*q
        if u<.93:
            for j,(w,d) in enumerate(((.0,230),(.16,300),(-.17,290),(.05,370),(-.06,150),(.20,210),(-.22,210))): qn=("br","fr","jp","ng","us","in","eg")[j]; A=s.places(("fly",qn),lambda: TL.Art(qn,54/TL.load([qn])[qn]["R"])); g=math.radians(an+90)+w+.05*math.sin(t*5+j); X,Y=x+d*k*math.cos(g),y+d*k*math.sin(g); c.drawLine(x,y,X,Y,P("#FFFFFF",.7,2.4)); c.save(); c.translate(X,Y); c.rotate(14*math.sin(t*4+j)); c.scale(k*1.25,k*1.25); A.draw(c,lw=1.4); c.restore()
            c.save(); c.translate(x,y); c.rotate(an); rocket(c,0,40*k,210*k,t); c.restore()
        shout(c,"ROUND 7: THE MOON",960,84,128,t,a+.35,b+1,GOLD); s.pair(c,t,gk=dict(cheer=.8,mood=1.))
    def crat(s):
        def f(): g=np.random.default_rng(21); return [(math.acos(1-2*v),g.uniform(0,2*PI),.035+.12*g.random()**2.6) for v in g.random(190)]
        return s.places(("craters",),f)
    def ballmoon(s,c,x,y,R,t,say=0.,eyes=True):
        c.drawCircle(x,y,R*1.10,skia.Paint(AntiAlias=True,Shader=rad(x,y,R*1.25,(("#DDE6FF",.35,.72),("#DDE6FF",0,1))))); c.save(); z=skia.Path().addCircle(x,y,R); c.clipPath(z,skia.ClipOp.kIntersect,True); c.drawPaint(skia.Paint(AntiAlias=True,Shader=rad(x-R*.35,y-R*.35,R*1.5,(("#E3E6EE",1,0),("#AEB4C4",1,.6),("#5D6378",1,1)))))
        for th,ph,r in s.crat():
            if th<1.5: q=math.sin(th); X,Y=x+R*q*math.cos(ph),y+R*q*math.sin(ph); c.save(); c.translate(X,Y); c.rotate(math.degrees(ph)); c.scale(max(.15,math.cos(th)),1); c.drawCircle(0,0,R*r,P("#4A5068",.30)); c.drawCircle(R*r*.12,R*r*.12,R*r*.85,P("#FFFFFF",.10)); c.restore()
        c.restore(); eyes and face(c,x,y,R*.72,look=(.2*math.sin(t),.1),mood=.8,say=say,big=1.1,blink=1. if (t+.5)%3.1<.11 else 0.)
    def do_peel(s,c,t,a,b):
        """the skin of the Moon opens like the peel of an orange and becomes a disc of the same area"""
        sky21(c,t,B21["moon"][3],stars=True); X,Y=BXC; R0=BXM[1]/4; tp=W("h2","peel",-.1); tl=W("h2","and lay",-.1); td=W("h2","That",-.1); tw_2=W("h2","twice",-.1); m=ease((t-tp)/(td+.35-tp)); rho=lambda th: (1-m)*math.sin(th)+m*2*math.sin(th/2); lo,hi=PI/2,PI-1e-6
        for _ in range(26): v=(lo+hi)/2; (lo,hi)=(v,hi) if (1-m)*math.cos(v)+m*math.cos(v/2)>0 else (lo,v)
        tm=lo; h=math.sin(PI*min(1.,m*1.02))**.7 if m<1 else 0.; N=12
        if m<.004: s.ballmoon(c,X,Y,R0,t,eyes=t<tp)
        else:
            z=skia.Path(); z.addCircle(X,Y,R0*rho(1.0)); TH=np.linspace(1.0,tm,26); E=skia.Path(); O=skia.Path()
            for j in range(N):
                p0=2*PI*(j+.5)/N; L=[]; 
                for th in TH: g=1-h*(1-min(1.,math.sin(th)/max(1e-6,rho(th)))); L.append((R0*rho(th),PI/N*max(.02,g)))
                A_=[(X+r*math.cos(p0-w),Y+r*math.sin(p0-w)) for r,w in L]; r,w=L[-1]; B_=[(X+r*math.cos(p0-w+2*w*v/10),Y+r*math.sin(p0-w+2*w*v/10)) for v in range(11)]; C_=[(X+r*math.cos(p0+w),Y+r*math.sin(p0+w)) for r,w in reversed(L)]; z.addPoly([skia.Point(*q) for q in A_+B_+C_],True); E.addPoly([skia.Point(*q) for q in A_],False); E.addPoly([skia.Point(*q) for q in C_],False); O.addPoly([skia.Point(*q) for q in B_],False)
            z.setFillType(skia.PathFillType.kWinding); c.save(); c.translate(0,14); c.drawPath(z,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(0,0,.05,.5),MaskFilter=blur(14))); c.restore(); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); c.drawPaint(skia.Paint(AntiAlias=True,Shader=rad(X-R0*.3*(1-m),Y-R0*.3*(1-m),R0*(1.5+.9*m),((mixk("#E3E6EE","#8C92A6",m),1,0),(mixk("#AEB4C4","#737A90",m),1,.6),(mixk("#5D6378","#4C5268",m),1,1)))))
            for th,ph,r in s.crat():
                if th<tm: q=R0*rho(th); fx=max(.15,(1-m)*math.cos(th)+m*math.cos(th/2)); c.save(); c.translate(X+q*math.cos(ph),Y+q*math.sin(ph)); c.rotate(math.degrees(ph)); c.scale(fx,min(2.2,rho(th)/max(.05,math.sin(th)))); c.drawCircle(0,0,R0*r,P("#2F3448",.32)); c.drawCircle(R0*r*.12,R0*r*.12,R0*r*.85,P("#FFFFFF",.09)); c.restore()
            c.restore(); c.drawPath(E,P("#FFFFFF",min(1.,.0+h*2.5),5)); c.drawPath(O,P("#FFFFFF",1,6))
        if t>td: v=ease((t-td)/.3); c.drawCircle(X,Y,R0,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1,1,1,.9*v),Style=skia.Paint.kStroke_Style,StrokeWidth=5,PathEffect=skia.DashPathEffect.Make([18,14],0))); yy=Y-R0*.42; r1=R0*.90; text(c,"THE MOON",X,yy-26,44,"#FFFFFF",v,900,out=10); arrow(c,X,yy,X-r1,yy,"#FFFFFF",6,v); arrow(c,X,yy,X+r1,yy,"#FFFFFF",6,v); text(c,"3,474 km",X,yy+52,38,"#FFFFFF",v,900,out=10)
        if t>tw_2: v=ease((t-tw_2)/.3); yy=Y+R0*.34; r1=R0*(.3+1.66*v); arrow(c,X,yy,X-r1,yy,GOLD,9,v); arrow(c,X,yy,X+r1,yy,GOLD,9,v); text(c,"2 x AS WIDE",X,yy+82,74,GOLD,v,900,out=16)
        shout(c,"PEEL THE MOON",985,84,104,t,a+.1,tl,"#FFFFFF"); shout(c,"ROLL IT OUT FLAT",985,84,104,t,tl,td,"#FFFFFF"); shout(c,"ITS WHOLE SURFACE!",985,84,104,t,td,b+1,GOLD); s.pair(c,t) if 0 else s.who2(c,t); s.ladder(c,t,"moon",0)
    def do_moon(s,c,t,a,b):
        B,x=s.round_(c,t,"moon",a,b,a-.5,still=True); ts=AT["h4"]-.1; tf_=Z_("h6")-.35; u=min(1.,(t-ts)/.2)
        if ts<t<tf_: c.save(); c.translate(1700,330); c.scale(pop(t,ts,.3),pop(t,ts,.3)); rr(c,-190,-120,380,240,30,"#0A1030",.80); rr(c,-190,-120,380,240,30,"#C9CEDC",.9,4); text(c,"GRAVITY",0,-56,44,"#FFFFFF",1,900); text(c,"1/6",0,46,112,GOLD,1,900); text(c,"OF EARTH'S",0,96,38,"#FFFFFF",1,900); c.restore()
        elif tf_<=t<CL["moon"].film(B.shk[0]):
            for j in range(3): z=(t*4+j*.33)%1; pol(c,[(905+j*66,112+22),(905+j*66,112+84),(905+j*66+54,112+53)],GOLD,.45+.55*z)
            [c.drawLine(430,y,1540,y,P("#FFFFFF",.10,3)) for y in np.arange((t*900)%90+170,960,90)]
    # ======================================================================== ten: the Pacific, and Bob
    def do_bob(s,c,t,a,b):
        sky21(c,t,("#2A1459","#120A33","#04020F"),960.,600.,stars=True); tn=AT["k7"]-.05; B=s.box("pacific",(960.,-360.),(1000.,1000.)); no=sm(t,tn,.25); cx,cy=960.,610.
        for j,q in enumerate(B.code):
            g=rnd21(j); u=(t-a)+.9*g[0]; r=(900-430*min(1.5,u)**.8*(.6+.8*g[1]))*(1)+1500*no**2*(.5+g[2]); r=max(215.+70*g[1],r) if no<=0 else max(215.+70*g[1],r); w=2*PI*g[2]+(1.2+260/max(200,r))*(t-a)*1.5; X,Y=cx+r*math.cos(w),cy+r*.62*math.sin(w)
            if r>1500: continue
            A=s.places(("bob",q),lambda: TL.Art(q,.040)); c.save(); c.translate(X,Y); c.rotate(math.degrees(w*1.7)); A.draw(c,lw=1.); c.restore()
        bob(c,cx,cy,150*pop(t,a+.05,.4),t,say=lips(t,"B"),gulp=.9*(1-sm(t,AT["k6"]-.2,.2))*(1-no),look=(.5*math.sin(t*3),.1) if not no else (-.9,-.3),smile=1. if not no else -.6,brow=.4 if not no else -.8,big=1.1); s.bubb(c,t,"B",cx+120,cy-175,54,16,1); shout(c,"BOB THE BLACK HOLE",960,84,92,t,a+.1,tn,"#FFFFFF"); shout(c,"NO, BOB!",960,110,170,t,tn,b+1,"#FF5A66",-4); s.pair(c,t,gk=dict(shock=.9,mood=-.6,arms=.8*(t>tn)))
    # ======================================================================== the last box
    def do_wait(s,c,t,a,b):
        tw=W("l1","There",-.1); tq=W("l1","And",-.1); tg=W("l2","ten",-.1); tx=W("l3","Watch",-.1); c.drawRect(skia.Rect.MakeWH(1920,1080),P("#070B22")); c.drawCircle(960,560,1100,skia.Paint(AntiAlias=True,Shader=rad(960,560,900,(("#24337F",1,0),("#121B4C",1,.55),("#070B22",1,1)))))
        shout(c,"WAIT...",960,120,150,t,a+.1,tw); shout(c,"ONE MORE BOX!",960,110,130,t,tw,tq,GOLD); shout(c,"IT'S SMALLER THAN THE PACIFIC",960,110,104,t,tq,tx); shout(c,"WATCH...",960,120,150,t,tx,b+1,GOLD)
        k=.043; v=out_((t-tq)/.4) if t>tq else 0.; u=pop(t,tw,.3); p=s.places(("sil1w","pacific"),lambda: s.sil("pacific",14500*k*1.02,13200*k*1.02)); bb=p.computeTightBounds(); ar=LA.land("pacific")["km2"]; side=math.sqrt(148.9e6)*k*ar**.5*0+math.sqrt(148.9/ (ar/1e6))*math.sqrt(s.parea(p)); x1=960-430*v; x2=960+430*v
        if v>0: c.save(); c.translate(x2,600); c.scale(v,v); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=lg(0,-300,0,300,"#7FD0FF","#2472C8").refShader() if 0 else skia.GradientShader.MakeLinear([(0,-300),(0,300)],[skia.Color(*hx(q)) for q in("#7FD0FF","#2472C8")]))); c.drawPath(p,P("#FFFFFF",1,6)); text(c,"THE PACIFIC",0,-4,54,"#FFFFFF",1,900,out=12); text(c,"191",0,92,96,GOLD,1,900,out=16); c.restore()
        if u>0: sh_=4*math.sin(t*38)*(.5+.5*math.sin(t*3))*(t>tx); c.save(); c.translate(x1+sh_,600); c.scale(u,u); r=skia.Rect.MakeLTRB(-side/2,-side/2,side/2,side/2); c.drawRoundRect(r,44,44,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,-side/2),(0,side/2)],[skia.Color(*hx(q)) for q in("#3B2C8F","#150D45")]))); c.drawRoundRect(r,44,44,P(GOLD,1,9)); text(c,"?",0,140,400,GOLD,1,900,out=30); c.restore()
        s.pair(c,t,gk=dict(shock=.6*(t>tx),mood=.6)); g=pop(t,tg,.24); g>0 and s.chipbet(c,"10",150,742 if talking(t,"G") is None else 742,g,"#E8632A") if talking(t,"G",.02,.30) is None else None
    def chipbet(s,c,tx,x,y,u,col): f=54; w=max(110.,tw(tx,f,900)+44); c.save(); c.translate(x,y); c.scale(u,u); rr(c,-w/2,-40,w,76,24,"#FFFFFF"); rr(c,-w/2,-40,w,76,24,col,1,6.); text(c,tx,0,f*.35-2,f,col,1,900); c.restore()
    def parea(s,p): q=surf(800,800); g=q.getCanvas(); g.clear(0); g.translate(400,400); g.drawPath(p,P("#FFFFFF")); return float((q.makeImageSnapshot().toarray()[...,3]>127).sum())
    KH=326.; HX,HY=960.,566.
    def pieces(s): return s.places(("pieces21",),lambda: {q:Piece21(q,s.KH) for q in CC9})
    def plan_home(s):
        """when every piece arrives: the five that never fit come first and slowly, then faster and faster; Mexico and Jamaica are the last"""
        def f():
            a,b=st("fly_home"); O=sorted([q for q in CC9 if q not in("mx","jm")],key=lambda q:-TL.load([q])[q]["km2"]); first=["ru","ca","cn","br","us"]; O=first+[q for q in O if q not in first]; t1=a+1.05; T=[t1+.92*i for i in range(5)]; n=len(O)-5; te=W("l4","One hundred")-.55; t=T[-1]+.55; gaps=np.array([.50*.945**i for i in range(n)]); gaps=np.maximum(gaps,.022); lo,hi=.2,3.
            for _ in range(40): m=(lo+hi)/2; z=np.maximum(.50*m*.94**np.arange(n),.021).sum(); (lo,hi)=(m,hi) if z<te-t else (lo,m)
            z=t+np.cumsum(np.maximum(.50*lo*.94**np.arange(n),.021)); return list(zip(O+["mx","jm"],T+list(z)+[W("l4","One hundred"),W("l4","One hundred",0.,1)]))
        return s.places(("plan home",),f)
    def seabase(s,c,dark=0.):
        """ocean, empty places and the land that belongs to no country of the list"""
        m=s.m0; k=s.KH
        def f():
            q=surf(int(1920*m),int(1080*m)); g=q.getCanvas(); g.scale(m,m); g.drawRect(skia.Rect.MakeWH(1920,1080),skia.Paint(Shader=rad(960,540,1150,(("#123A9A",1,0),("#0A1F63",1,.6),("#050D33",1,1))))); g.translate(s.HX,s.HY); z=skia.Path(); z.addPoly([skia.Point(float(x)*k,float(y)*k) for x,y in frame()],True); g.drawPath(z,skia.Paint(AntiAlias=True,Shader=rad(0,-60,930,(("#2F7BE6",1,0),("#1F5FC6",1,.6),("#154596",1,1))))); g.save(); g.clipPath(z,skia.ClipOp.kIntersect,True)
            for lo in range(-180,181,30): l=np.stack([np.full(61,L0+lo),np.linspace(-90,90,61)],1); e=ee(l)*k; w=skia.Path(); w.addPoly([skia.Point(*map(float,v)) for v in e],False); g.drawPath(w,P("#FFFFFF",.13,1.6))
            for la in range(-60,61,30): l=np.stack([np.linspace(L0-180,L0+180,61),np.full(61,la)],1); e=ee(l)*k; w=skia.Path(); w.addPoly([skia.Point(*map(float,v)) for v in e],False); g.drawPath(w,P("#FFFFFF",.13,1.6))
            g.restore(); D=W21(); H=skia.Path(); [[H.addPath(BO.path([[r*k for r in v]])) for v in P2] for P2 in D["ee"].values()]; H.setFillType(skia.PathFillType.kWinding); g.drawPath(H,P("#FFFFFF",.9,4.)); g.drawPath(H,P("#0A1F55")); [[g.drawPath(BO.path([[r*k for r in v]]),P("#3A5CA8",.9,1.1)) for v in P2] for P2 in D["ee"].values()]; [[g.drawPath(BO.path([[r*k for r in v]]),P("#B9C7DF")) for v in P2] for _,P2,_ in D["rest"]]; g.drawPath(z,P("#9CC6FF",.9,4)); return q.makeImageSnapshot()
        c.save(); M_=c.getTotalMatrix(); c.scale(1/m,1/m); c.drawImageRect(s.places(("sea21",round(m,3)),f),skia.Rect.MakeWH(1920*m,1080*m),LN); c.restore()
    def world(s,c,t,upto=None):
        """every piece that has arrived, and those that are on their way"""
        PL=s.plan_home(); X=s.pieces(); fl=[]; n=0; last=None
        c.save(); c.translate(s.HX,s.HY)
        for j,(q,T) in enumerate(PL):
            if t>=T: X[q].draw(c); n+=1; last=(q,T); u=t-T; u<.30 and [c.drawPath(p,P("#FFFFFF",.8*(1-u/.30))) for p,_ in X[q]._end]
            elif t>T-s.fd(j): fl.append((j,q,T))
        for j,q,T in reversed(fl):
            d=s.fd(j); u=(t-T+d)/d; g=rnd21(j+300); k=X[q]; z0=1.+.9*(j<5)*.35+.5*min(1.,3/(1+k.km2/4e5)); x0=(g[0]-.5)*1500; y0=640+120*g[1]; e=ease(u); x=x0+(k.at[0]-x0)*e; y=y0+(k.at[1]-y0)*e-170*math.sin(PI*u)*(1-.4*u); rot=(g[2]-.5)*5.*(1-e); z=z0+(1-z0)*e+.35*math.sin(PI*u); w=max(0.,(u-.62)/.38); L=k.shape(w,x,y,rot,z)
            for p,_ in L[:1]: c.save(); c.translate(10*(1-u)+2,24*(1-u)+3); c.drawPath(p,P("#000418",.38)); c.restore()
            for p,v in L: c.drawPath(p,v); c.drawPath(p,TL.pen("#0A1638",.5,2.4)); c.drawPath(p,TL.pen("#FFFFFF",.97,1.5))
        c.restore(); return n,last,PL
    def fd(s,j): return 1.0 if j<5 else .85 if j<60 else .75
    def cam(s,c,x,y,z): c.translate(960,540); c.scale(z,z); c.translate(-x,-y)
    def do_fly_home(s,c,t,a,b):
        u=ease((t-a)/.5); s.seabase(c); n,last,PL=s.world(c,t); k=n; z=1+.10*(math.exp(-9*(t-last[1])) if last else 0); v=min(1.,(t-a)/.3)
        rr(c,24,22,330,196,30,"#0A1030",.82*v); rr(c,24,22,330,196,30,GOLD,.9*v,4.); c.save(); c.translate(189,104); c.scale(z,z); text(c,str(k),0,50,146,GOLD,v,900,out=6); c.restore(); text(c,"COUNTRIES",189,198,34,"#FFFFFF",v,900)
        if last and last[0] in("ru","ca","cn","br","us"): q,T=last; w=pop(t,T,.2)*(1-sm(t,T+.72,.15)) if q!="us" else pop(t,T,.2)*(1-sm(t,T+.9,.15)); w>0 and (c.save(),c.translate(960,1020),c.scale(w,w),text(c,nice(q).upper()+" FITS!",0,20,96,GOLD,1,900,out=18),c.restore())
        for q,T in PL[-2:]:
            if t>=T: X=s.pieces()[q]; d=t-T; x,y=s.HX+X.at[0],s.HY+X.at[1]; ringmark(c,x,y,46 if q=="mx" else 22,t,GOLD,min(1.,d/.2),6.); text(c,nice(q).upper(),x+(-60 if q=="mx" else 40),y+(84 if q=="mx" else 44),44,"#FFFFFF",min(1.,d/.2),900,"r" if q=="mx" else "l",out=10)
        if t>PL[-1][1]: shout(c,"ALL 195!",960,540,250,t,PL[-1][1]+.25,b+2,GOLD,-3); 
        confetti(c,t,PL[-1][1]+.2,1.,9,150)
    def do_earth(s,c,t,a,b):
        tp=AT["l7"]-.25; t6=AT["l6"]-.1; e=ease((t-tp)/.7); c.save(); zx=1+1.75*e; X=960+(1080-960)*e; Y=540+(930-540)*e; s.cam(c,X,Y,zx); m0=s.m0; s.seabase(c); s.world(c,t)
        px,py=1085.,922.; g=pop(t,tp+.25,.3); g>0 and peng(c,px,py,74*g,t,say=lips(t,"Q")); c.restore(); qx,qy=960+(px+18-X)*zx,540+(py-66-Y)*zx; e>.5 and s.bubb(c,t,"Q",qx+30,qy-20,54,18,1)
        confetti(c,t,s.plan_home()[-1][1]+.2,1.,9,150)
        if e<.3: shout(c,"THE LAND ON EARTH",960,54,92,t,a+.15,W("l5","because",-.05),GOLD); shout(c,"195 OF 195",960,1030,84,t,a+.3,W("l5","because",-.05),"#FFFFFF"); shout(c,"EVERY PIECE IS WHERE IT BELONGS",960,54,80,t,W("l5","because",-.05),t6); shout(c,"THE PUZZLE IS FINISHED!",960,54,96,t,t6,tp,GOLD)
        e<.5 and s.duo(c,t,120.,330.,1072.,216.,cards=False,gk_=dict(cheer=.7*(t<AT["l5"]),look=(.5,.5))); e<.5 and s.bubb(c,t,"G",140.,812.,40,19,1)
    # ======================================================================== the end
    def do_table(s,c,t,a,b):
        """the first box of every country"""
        sky21(c,t,("#3550C8","#1A2878","#0A1140"),960.,540.); shout(c,"THE FIRST BOX THAT LET YOUR COUNTRY IN",960,46,66,t,a+.05,b+1,GOLD); L=s.places(("table21",),s.tableplan)
        for x,y,w,h,kind,q,d in L:
            u=pop(t,a+.15+d,.18)
            if u<=0: continue
            c.save(); c.translate(x+w/2,y+h/2); c.scale(u,u); c.translate(-w/2,-h/2)
            if kind: rr(c,1,2,w-6,h-3,9,GOLD); f=fit(q,h*.66,900,w-16); text(c,q,(w-6)/2,h/2+f*.36,f,INK,1,900)
            else: f=h*.60; fimg(c,q,f*.86,h/2,f*.98,f*1.5,1.,1.4); nm=nice(q); text(c,nm,f*1.85,h/2+f*.36,fit(nm,f,800,w-f*1.85-8),"#FFFFFF",1,800,"l")
            c.restore()
    def tableplan(s):
        NMB=dict(race="AUSTRALIA / USA",never="ONLY ON EARTH"); it=[]
        for g in RO21+["never"]:
            M=[q for b_ in (("aus","usa") if g=="race" else (g,)) for q in(SETS[b_] if g!="never" else ()) if FIRST[q]==g]; M=list(dict.fromkeys(M)) if g!="never" else ["ca","cn","br","ru"]; it.append((1,(NMB.get(g) or B21[g][0]),g)); it+=[(0,q,g) for q in M]
        C=9; x0,x1,y0,y1=14.,1910.,92.,1068.; R=-(-(len(it)+6)//C); cw=(x1-x0)/C; h=(y1-y0)/R; o=[]; col=row=0; gi=-1
        for j,(k,q,g) in enumerate(it):
            if k and row>=R-1: col+=1; row=0      # a headline never stands alone at the lower edge
            if k: gi+=1
            o.append((x0+col*cw,y0+row*h,cw,h,k,q,.09*gi)); row+=1
            if row>=R: col+=1; row=0
        assert col<C or (col==C and row==0),(col,row,R); return o
    def do_bye(s,c,t,a,b):
        """one Vatican fits inside the Vatican"""
        sky21(c,t,("#FFD65A","#E8932A","#7A3A0A"),960.,520.); t1=W("m3","One",-.02); A,z,q=s.places(("vat",),s.vatican); c.save(); c.translate(960,520); c.save(); c.translate(0,18); c.drawPath(z,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.2,.05,0,.5),MaskFilter=blur(16))); c.restore(); c.drawPath(z,P("#4A2408")); c.drawPath(z,P("#FFFFFF",1,9))
        td=t1-.34; u=(t-td)/.34
        if u>0: v=min(1.,u); y=-780*(1-v*v); d=t-t1; sq=1+.05*math.exp(-9*d)*math.cos(32*d) if d>0 else 1.; c.save(); c.translate(0,y); c.scale(2-sq,sq); A.draw(c,lw=3.5); d>0 and d<.25 and c.drawPath(A.path,P("#FFFFFF",.8*(1-d/.25))); c.restore()
        c.restore(); shout(c,"HOW MANY VATICANS FIT|INSIDE THE VATICAN?".split("|")[0],960,70,96,t,a+.1,t1,"#FFFFFF"); shout(c,"INSIDE THE VATICAN?",960,176,96,t,W("m2","inside",-.05),t1,GOLD); shout(c,"1 COUNTRY!",960,110,180,t,t1,b+2,GOLD); confetti(c,t,t1+.05,1.,12,120)
        gut(c,300,1040,470,t,say=lips(t,"G"),mood=1.,look=(.6,.3),shock=.9*(t>AT["m4"]-.1),arms=.5*(t<t1)); mth(c,1620,1040,470,t,say=lips(t,"M"),mood=.9,look=(-.6,.3),point=.9*(t1-.2<t<t1+1.4)); s.bubb(c,t,"G",330.,520.,46,16,1); s.bubb(c,t,"M",1590.,540.,46,16,-1)
    def vatican(s):
        r=np.asarray(TL.own()["va"][0][0],float); p=TL.proj(r,r.mean(0)); p=p-TL.centroid(p); k=560/max(np.ptp(p,axis=0)); p=p*k; T=dict(P=[[p]],km2=.49,c=r.mean(0),M=np.zeros(2),R=1.); z=skia.Path(); z.addPoly([skia.Point(float(x),float(y)) for x,y in p],True); b=z.getBounds(); A=TL.Art("sm",1.); A.c="va"; A.path=z; A.box=(b.left(),b.top(),b.right(),b.bottom()); A.paint=[(z,skia.Paint(AntiAlias=True,Shader=BO.sheet(BO.flag("va"),A.box,"va",None)))]; A.edge=None; return A,z,k
RA_=((770.,505.),(600.,470.)); RU_=((1540.,505.),(700.,470.))
def rnd21(j): return np.random.default_rng(900+j).random(4)
def peng(c,x,y,h,t,say=0.):
    """a penguin that stands on the ice, feet at x,y"""
    c.save(); c.translate(x,y); c.rotate(4*math.sin(t*3.2)); c.scale(h,h); K="#1B2340"
    for sg in(-1,1): el(c,sg*.13,-.02,.11,.045,"#FF9A3C"); c.save(); c.translate(sg*.30,-.52); c.rotate(sg*(-18-16*abs(math.sin(t*6))*(say>.05)-6*math.sin(t*2.2))); el(c,0,.17,.075,.24,K); c.restore()
    el(c,0,-.42,.32,.40,K); el(c,0,-.36,.235,.32,"#FFFFFF"); c.drawCircle(0,-.80,.225,P(K)); [el(c,sg*.085,-.795,.10,.115,"#FFFFFF") for sg in(-1,1)]; el(c,0,-.73,.14,.085,"#FFFFFF"); [c.drawCircle(sg*.082,-.81,.040,P("#10152C")) for sg in(-1,1)]; [c.drawCircle(sg*.082-.012,-.823,.013,P("#FFFFFF")) for sg in(-1,1)]; o=.07*say
    c.drawPath(skia.Path().moveTo(-.07,-.745).lineTo(.07,-.745).lineTo(0,-.665-o*.3).close(),P("#FFA83C")); o>.01 and c.drawPath(skia.Path().moveTo(-.045,-.712).lineTo(.045,-.712).lineTo(0,-.66+o).close(),P("#E07B1E")); c.restore()
