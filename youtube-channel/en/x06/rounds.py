"""x06, part 4: the five rounds: what the camera does, what the two bet, which planets are pointed at; intro, battle and winner of every round"""
from hud import *
from birth import Birth
I=IX
# the moments of the cameras: (word, eater, eaten, seconds before, after, width, height of the camera)
def near(k,ph,a,b,pre=2.2,post=1.3,w=850,e=.42,n=0,off=.0): return (W(k,ph,off,n),I[a],I[b] if b else None,pre,post,w,e)
def fin(k,ph,a,b,n,w,off=.15): q=near(k,ph,a,b,2.4,1.,w,off=off); return q[:4]+(TS[f"w{n}"]+1.3-q[0],)+q[5:]      # the last bite: the camera stays until the winner is shown
def cams():
    return dict(
    r1=[near("b1","Brazil","br","ug",.9,1.2,620,.45),near("b3","Germany","tn","de",1.8,.9,640,.95,off=.35),near("b8","DR Congo","cd","ma",1.5,1.1,820,off=.1),near("b11","United","gb","bb",1.5,1.2,820,off=.3),near("b5","ate","zw","it",1.8,1.9,560,.45,off=.15),near("b13","eats","dk","km",1.9,1.6,760),near("b16","gone","gb","mg",2.6,2.0,820,off=.1),near("b18","eats","dk","cd",2.0,1.5,900),fin("b23","Goodbye","gb","dk",1,1080)],
    r2=[near("d1","eats","ca","cd",1.5,1.2,820,off=.15),near("d5","gulp","br","cn",3.0,1.6,900),near("d8","eats","us","va",1.3,2.6,560,off=.15),near("d9","gone","br","au",2.4,1.2,1000),near("d11","eats","br","id",2.2,1.2,1100,off=.15),near("d15","eats","ru","ca",2.3,1.4,1050,off=.15),near("d19","eats","ru","us",2.4,1.8,1150,off=.15),fin("d24","Bye","br","ru",2,1120)],
    r3=[near("f1","eats","in","it",1.6,1.5,760,off=.15),near("f5","eats","cn","us",2.1,1.6,900,off=.15),(Z_("f8")+.95,None,None,1.35,1.7,620,.40),near("f14","eats","in","ng",2.0,1.3,1000,off=.15),near("f15","eats","cn","br",2.0,1.3,1050,off=.15),near("f16","eats","in","id",2.1,1.3,1050,off=.15),near("f17","eats","in","ru",2.1,1.3,1100,off=.15),fin("f25","eats","in","cn",3,1120)],
    r4=[near("h1","gone","us","de",1.4,.8,900,off=.1),near("h5","eats","cn","gb",1.9,1.5,900,off=.15),near("h8","eats","it","nl",2.0,1.8,600,off=.15),near("h9","eats","ru","it",1.9,1.9,640,off=.15),near("h15","eats","us","id",2.4,1.6,1150,off=.15),fin("h19","eats","us","cn",4,1120)],
    r5=[near("j2","San Marino","tv","sm",2.6,1.4,860),near("j3","Liech","tv","li",1.7,1.2,900),near("j4","Marshall","tv","mh",1.9,1.2,950,off=.1),near("j8","eats","va","nr",1.9,1.2,950,off=.15),near("j11","Tuvalu","va","tv",2.8,1.8,1200)])
TINT={1:(("#05071C","#0D1238","#1B1A52"),("#3B3BC9","#8E3E9A","#1E6FC9")),2:(("#03120F","#08302C","#0F4A3C"),("#1E9A7A","#2B6FC9","#3BC98E")),3:(("#140618","#35103A","#571B4A"),("#C93B9A","#7A3BC9","#C95A3B")),4:(("#0F0B03","#33260A","#55400F"),("#C99A2B","#C95A1E","#8E7A3B")),5:(("#030F1C","#0A2C4E","#124A78"),("#1E9AC9","#3B5BC9","#3BC9B8"))}
def build(pn):
    C=cams(); o={}
    for n in range(1,6): o[n]=Battle(f"r{n}",C[f"r{n}"],az=(.3,-.5,.9,-1.2,.4)[n-1],el=.55,least=(820,980,980,980,980)[n-1],sky=4+n,tint=TINT[n],must=pn[n])
    return o
MEAS={1:None,2:"area",3:"people",4:"money",5:None}
class Rounds:
    def setup(s):
        i=lambda k,p,o=0.: W(k,p,o)
        bets=dict(G=[(i("o3","Italy"),I["it"],""),(i("b8","DR Congo"),I["cd"],""),(i("b10","go",.1),I["dk"],""),(i("b12","United",.1),I["gb"],""),(i("b14","Denmark"),I["dk"],""),(i("b22","United"),I["gb"],""),(TS["i2"],None,""),(i("c2","Russia"),I["ru"],""),(TS["i3"],None,""),(i("e2","China"),I["cn"],""),(i("e2","India"),I["in"],""),(W("e2","China",0.,1),I["cn"],""),(TS["i4"],None,""),(i("g2","United"),I["us"],""),(TS["i5"],None,""),(i("i2","Italy"),I["it"],"")],
                  M=[(TS["i2"],None,""),(i("c5","against Russia"),I["ru"],"not"),(TS["i3"],None,""),(i("e3","India"),I["in"],""),(TS["i4"],None,""),(i("g3","Me"),I["us"],""),(TS["i5"],None,""),(i("i3","Vatican"),I["va"],"")])
        score=[(0,0,0),(W("d25","One point"),0,1),(W("f26","Two to"),0,2),(W("h20","One point"),1,3)]+([(W("j25","Never"),4,3)] if "j25" in AT else [])
        A=[("G","cheer",W("o3","Italy"),Z_("o3"),1.),("G","arms",W("o5","Boring"),Z_("o5"),1.),("M","point",W("o4","I'm Math"),Z_("o4"),1.),("G","arms",W("a2","So"),Z_("a2"),1.),("M","point",AT["a1"]+1.6,Z_("a1"),.8),("G","sad",W("b5","ate"),Z_("b6")+1.,1.),("G","cheer",AT["b14"],Z_("b14"),1.),("G","cheer",AT["b22"],Z_("b22"),1.),("G","cheer",AT["c2"],Z_("c2"),1.),("M","point",AT["c3"],Z_("c3"),1.),("G","cheer",AT["c4"],Z_("c4"),1.),("M","point",AT["c5"],Z_("c5"),1.),("G","sad",AT["d4"],Z_("d4")+.5,1.),("G","shock",AT["d6"],Z_("d6"),1.),("G","shock",AT["d10"],Z_("d10"),1.),("G","cheer",AT["d16"],Z_("d16")+.4,1.),("G","cheer",AT["d20"],Z_("d20")+.5,1.),("G","sad",AT["d23"],Z_("d23")+2.,1.),("M","cheer",AT["d25"],Z_("d25"),1.),
           ("G","sad",AT["f2"],Z_("f2"),1.),("G","cheer",AT["f4"],Z_("f4"),1.),("G","cheer",AT["f6"],Z_("f6"),.8),("G","arms",AT["f7"],Z_("f7"),1.),("M","shock",AT["f8"],Z_("f8")+1.4,1.),("G","shock",Z_("f8"),AT["f9"]+1.5,1.),("M","point",AT["f9"],Z_("f10"),.9),("G","shock",AT["f11"],Z_("f11")+1.,1.),("M","cheer",AT["f12"],Z_("f12")-1.5,.7),("G","sad",AT["f18"],Z_("f18")+.5,1.),("G","sad",AT["f22"],Z_("f22")+1.,1.),("M","cheer",AT["f26"],Z_("f26"),1.),
           ("M","point",AT["g1"],Z_("g1"),.9),("G","cheer",AT["g2"],Z_("g2"),1.),("G","shock",AT["g4"],Z_("g4"),.8),("G","cheer",AT["h4"],Z_("h4")+.3,1.),("M","point",AT["h7"],Z_("h7"),.8),("G","cheer",AT["h8"],Z_("h8")+1.2,1.),("G","sad",W("h9","eats"),Z_("h10")+1.,1.),("M","shock",AT["h13"],Z_("h13"),.9),("G","shock",AT["h14"],Z_("h14"),1.),("G","cheer",AT["h16"],Z_("h16")+.8,1.),("M","cheer",AT["h20"],Z_("h20"),.8),("G","cheer",AT["h20"],Z_("h20"),1.),
           ("M","point",AT["i1"],Z_("i1"),.9),("M","shock",AT["i3"],Z_("i3"),.9),("G","cheer",AT["j1"],Z_("j1")+.3,1.),("M","shock",W("j22","Oh"),Z_("j22")+3.,1.),("G","cheer",AT["j23"],Z_("j25"),1.)]
        s.birth=Birth(); s.duo=Duo(bets,score,A); s.pn={1:[],2:[],3:[],4:[],5:[]}; p=lambda n,k,ph,c_,d=1.6,tx=None,q=0: s.pn[n].append((W(k,ph,-.05,q),W(k,ph,-.05,q)+d,I[c_],tx))
        p(1,"b1","Brazil","br",1.3); [p(1,"b3",a,b,1.) for a,b in(("Germany","de"),("India","in"),("Mexico","mx"),("Russia","ru"))]; p(1,"b5","Zimbabwe","zw",2.2); p(1,"b5","Zimbabwe","it",1.2); p(1,"b8","DR Congo","cd",1.6); p(1,"b9","Denmark","dk",1.8); p(1,"b11","United","gb",1.8); p(1,"b13","Denmark","dk",1.8); p(1,"b16","Madagascar","mg",2.6); [p(1,"b17",a,b,4.) for a,b in(("United","gb"),("Denmark","dk"),("DR Congo","cd"),("Zimbabwe","zw"),("Saint Kitts","kn"))]; [p(1,"b19",a,b,6.) for a,b in(("Denmark","dk"),("United","gb"),("Zimbabwe","zw"))]
        p(2,"d5","Brazil","br",4.); p(2,"d5","China","cn",3.); p(2,"d8","Vatican","va",1.1); p(2,"d17","Luxembourg","lu",6.); p(2,"d21","Mongolia","mn",5.); p(2,"d21","Brazil","br",3.)
        p(3,"f1","Italy","it",.9); p(3,"f20","Ethiopia","et",4.5); p(3,"f23","Luxembourg","lu",4.)
        p(4,"h3","Still","it",1.8); p(4,"h8","Italy","it",2.6); p(4,"h9","Italy","it",1.); p(4,"h12","Indonesia","id",5.)
        p(5,"j1","Luxembourg","lu",1.); p(5,"j2","Tuvalu","tv",3.); p(5,"j6","It hasn","it",3.4); p(5,"j13","Italy","it",5.); [p(5,"j17",a,b,1.6) for a,b in(("Switzerland","ch"),("Botswana","bw"))]; p(5,"j18","Tajikistan","tj",1.2); p(5,"j19","Two","it",30.); s.pn[5].append((AT["j16"],AT["j19"],I["it"],None))
        s.hole=(Z_("f8")+.10,Z_("f8")+1.35); s.B=build(s.pn); s.H={n:Hud(b) for n,b in s.B.items()}
    def pins(s,n,t): return [(i,tx or SN[i],min(1.,(t-a)/.15,(b-t)/.25)) for a,b,i,tx in s.pn[n] if a<=t<b]
    # ---------------------------------------------------------------- the intro of a round
    def size0(s,n,t):
        """sizes grow from the last round's to the new ones"""
        if n==1: a=TS["i1"]; return np.array([float(sm(t,a+.05+.9*((i*73)%N_)/N_,.35)) for i in range(N_)])*1.
        k={2:("c1","heavier"),3:("e1","same"),4:("g1","earns"),5:("i1","Vatican City")}[n]; u=float(sm(t,W(*k)-.3,1.1)); r=s.B[n].r.A[0,:,2].astype(float); r0=s.B[n-1].r.A[0,:,2].astype(float) if n>2 else np.full(N_,25.9); return (r0+(r-r0)*u)/np.maximum(r,1e-6)
    def intro(s,c,t,n):
        B,H=s.B[n],s.H[n]; a=TS["i%d"%n]; u=t-a; go=W({1:"a3",2:"c6",3:"e4",4:"g5",5:"i6"}[n],"Three"); cam=B.cam(t); B.sc.draw(c,t,cam,tint=B.tint,grow=s.size0(n,t),top=0 if n==1 else 8,pins=s.pins(n,t),sunr=B.sunr,calm=1.)
        z=1-float(sm(t,go-.35,.6)); q=float(sm(t,a+1.25,.5)); A_,B_=TITLE[n]
        if q<1: c.drawRect(skia.Rect.MakeWH(1920,1080),P(INK,.50*(1-q)*min(1.,max(0.,u+.1)/.2))); c.save(); k=min(1.,u/.25); k*=1+.25*math.sin(k*PI); c.translate(960*(1-q)+40*q,470*(1-q)+34*q); g=k*(1-q)+.3*q; c.scale(g,g); text(c,A_,0,-70,90,CYAN,1-q,800); text(c,B_,0,70,fit(B_,190,900,1500),"#FFFFFF",1-q,900); c.restore()
        H.badge(c,q); s.card(c,t,n); s.duo.draw(c,t,z); says(c,t,(),150+150*z+(225+235*z)*.30,1074-(225+235*z)*1.03,38+8*z)
        for j,(w,tx) in enumerate((("Three","3"),("Two","2"),("One","1"))): k={1:"a3",2:"c6",3:"e4",4:"g5",5:"i6"}[n]; t0=W(k,w); big(c,tx,960,470,330,t,t0,t0+.62,GOLD)
    def card(s,c,t,n):
        """small explanations during the intros"""
        def stat(k,ph,n_,tx,x,y,end,col=GOLD,sz=120):
            t0=W(k,ph,-.05)
            if t0<=t<end: u=min(1.,(t-t0)/.22); g=u*(1+.25*math.sin(u*PI)); a=min(1.,(end-t)/.2); w=max(tw(n_,sz,900),tw(tx,38,800))+70; rr(c,x-w/2,y-sz*.95,w,sz*1.05+74,26,INK,.74*a); c.save(); c.translate(x,y); c.scale(g,g); text(c,n_,0,0,sz,col,a,900); c.restore(); text(c,tx,x,y+56,38,"#FFFFFF",a,800)
        if n==1:
            stat("a1","one in a","1 : 195","your chance",960,330,W("a1","That's like")); k=W("a1","flipping"); e=Z_("a1")+.6
            if k<=t<e:
                for i in range(8): u=(t-k-.22*i)/.3; g=min(1.,max(0.,u)); w_=abs(math.cos((1-g)*9)); x=960+(i-3.5)*112; a=min(1.,(e-t)/.25)*(1. if i<7 else .45); u>0 and (c.save(),c.translate(x,330-60*math.sin(g*PI)),c.scale(1,max(.08,w_)),c.drawCircle(0,0,47,P("#B8791A",a)),c.drawCircle(0,-3,45,P("#FFC83D",a)),c.drawCircle(0,-3,35,P("#F2A62E",a,3)),text(c,"H",0,16,52,"#7A4B08",a,900),c.restore())
        if n==2: stat("c3","almost","39%","Russia wins",960,330,W("c5","No")); stat("c5","Russia loses","61%","Russia loses",960,330,Z_("c5")+.3,RED)
        if n==3: stat("e1","India and China","35%","of all people: India + China",960,330,Z_("e1")+.5)
        if n==4: stat("g1","the United","$31 trillion","The USA in one year: more than the 181 poorest together",960,330,Z_("g1")+.5); stat("g3","They win","52%","The USA wins",960,330,Z_("g3")+.3)
        if n==5: stat("i3","three hundred","334 × heavier","Vatican City vs. Italy",960,330,Z_("i3")+.4)
    # ---------------------------------------------------------------- the battle
    def battle(s,c,t,n):
        B,H=s.B[n],s.H[n]; cam=B.cam(t); hole=0.; dark=0.; cut=s.birth.on(t) if n==4 else 0.
        if cut>=1: s.birth.draw(c,t); H.board(c,t,1.); s.duo.draw(c,t,0.,1.,dead=lambda i:B.dead[i]); return
        if n==3: B.sc.fear=float(sm(t,AT["f8"]-.05,.3))*(t<s.hole[0]+1.3); hole=float(sm(t,s.hole[0]+.55,.6)); dark=float(sm(t,s.hole[0]+.5,1.0))*.55
        R=B.sunr*(1+(.35*math.sin(min(1.,max(0.,(t-s.hole[0])/.55))*PI)-.72*float(sm(t,s.hole[0]+.5,.5))) if n==3 else 1)
        B.sc.zones=((-200,-100,400,430),(1430,-100,2200,640),(-200,840,430,1200),(1480,840,2200,1200),(420,985,1500,1300,1)); B.sc.draw(c,t,cam,tint=B.tint,top=5,names=34,pins=s.pins(n,t),sunr=R,hole=hole,dark=dark)
        if n==3: s.hole_(c,t,cam)
        a=1-float(sm(t,B.b+.1,.3)); H.badge(c,a); H.five(c,t,a); H.count(c,t,a); H.board(c,t,a); H.bites(c,t,a*(1-cut)); s.extra(c,t,n,cam)
        if cut>0: c.saveLayerAlpha(None,int(255*cut)); s.birth.draw(c,t); c.restore(); H.board(c,t,1.)
        s.duo.draw(c,t,0.,1.,dead=lambda i:B.dead[i]); says(c,t,(),150+225*.30,1074-225*1.03,38)
        for i,w,t0 in s.bites_(n):
            if t0<=t<t0+.62: big(c,w,*i(t),96,t,t0,t0+.62,"#FFFFFF",rot=-8)
        a0=B.a; big(c,"EAT!",960,470,330,t,W({1:"a3",2:"c6",3:"e4",4:"g5",5:"i6"}[n],"Eat"),W({1:"a3",2:"c6",3:"e4",4:"g5",5:"i6"}[n],"Eat")+.9,RED)
    def bites_(s,n):
        """comic words at the biggest bites"""
        if not hasattr(s,"_bw"): s._bw={}
        if n not in s._bw:
            B=s.B[n]; L=[]; last=-9
            for e in B.ev:
                if e.kind==0 and (e.mb>.055 or e.left==1) and e.f-last>1.1: last=e.f; w=("CHOMP!","GULP!","CRUNCH!","NOM!")[len(L)%4]; L.append(((lambda e: lambda t: s.at(B,t,e.a))(e),w,e.f+.03))
            s._bw[n]=L
        return s._bw[n]
    def at(s,B,t,i):
        v=B.sc.V.get(i,(960,520,100)); return v[0]+v[2]*.55,max(120,v[1]-v[2]*1.12)
    def hole_(s,c,t,cam):
        a,b=s.hole; sx,sy,sk,_=[float(v) for v in cam(0.,0.)]
        u=(t-a-.55)/.7
        if 0<=u<1: c.drawCircle(sx,sy,60+1500*u,P("#FFFFFF",.55*(1-u)**2,26*(1-u)+2)); c.drawRect(skia.Rect.MakeWH(1920,1080),P("#FFFFFF",.75*(1-min(1,u*2.2))**2))
    def extra(s,c,t,n,cam):
        """what a round needs on top: questions, shares of the last ones, the kingmaker"""
        def row(items,t0,t1,y=1034,x=960,sz=40):
            if not t0<=t<t1: return
            a=min(1.,(t-t0)/.2,(t1-t)/.2); w=sum(tw(q,sz,800)+60 for _,q,_ in items)+40*(len(items)-1); X=x-w/2
            for i,q,col in items: m=tw(q,sz,800)+60; rr(c,X-10,y-sz*.95,m+20,sz*1.45,sz*.5,INK,.72*a); chip(c,i,X+20,y-sz*.20,24,a); text(c,q,X+56,y,sz,col,a,800,"l"); X+=m+40
        if n==1: s.physics(c,t,cam); row([(I["dk"],"48.7%","#FFFFFF"),(I["gb"],"39.0%","#FFFFFF"),(I["zw"],"12.3%",GOLD)],W("b19","Denmark"),AT["b20"]+.1); row([(I["gb"],"39.0% + 12.3% = 51.3%",GOLD),(I["dk"],"48.7%","#FFFFFF")],AT["b20"]+.15,Z_("b21")+1.)
        if n==2: row([(I["ru"],"48.5%",GOLD),(I["br"],"48.4%","#FFFFFF")],W("d19","Forty"),Z_("d20")); row([(I["ru"],"48.7%","#FFFFFF"),(I["br"],"48.4%","#FFFFFF"),(I["mn"],"3.0%",GOLD)],W("d21","Mongolia"),W("d22","gets")+.1); row([(I["br"],"51.3%",GOLD),(I["ru"],"48.7%","#FFFFFF")],W("d22","gets")+.15,Z_("d24")-.3)
        if n==3:
            row([(I["cn"],"46.6%",GOLD),(I["in"],"46.5%","#FFFFFF")],W("f19","Forty"),AT["f20"]); row([(I["cn"],"46.6%","#FFFFFF"),(I["in"],"46.5%","#FFFFFF"),(I["et"],"6.9%",GOLD)],W("f20","Ethiopia"),W("f21","India")+.1); q0=W("f10","So,"); q1=AT["f12"]; q2=Z_("f12")+.4
            if q0<=t<q2:
                a=min(1.,(t-q0)/.2,(q2-t)/.25)
                for j,(l,tx,ph) in enumerate((("A","They get sucked in","A:"),("B","They fly away","B:"),("C","Nothing happens","C:"))):
                    t0=W("f10",ph); u=min(1.,max(0.,(t-t0)/.2)); ok=j==2 and t>=q1+.1; no=j<2 and t>=q1+.1; x=430+j*360+170; 
                    if u>0: rr(c,x-172,936,344,74,20,GREEN if ok else INK,(.95 if ok else .76)*a*u*(.5 if no else 1)); rr(c,x-164,944,58,58,15,GOLD if not ok else "#FFFFFF",a*u*(.5 if no else 1)); text(c,l,x-135,990,46,INK,a*u,900); text(c,tx,x-94,986,fit(tx,32,800,250),"#FFFFFF",a*u*(.5 if no else 1),800,"l")
                w0=Z_("f11")
                if w0<=t<q1: k=(t-w0)/(q1-w0); c.drawArc(skia.Rect.MakeXYWH(915,820,90,90),-90,360*(1-k),False,P(GOLD,a,12))
            if W("f9","six")<=t<Z_("f9")+.5: tag_(c,"6 km wide (4 miles)",*[float(v) for v in cam(0.,0.)][:2],t,W("f9","six"),Z_("f9")+.5)
        if n==4: row([(I["us"],"46.2%","#FFFFFF"),(I["cn"],"46.4%","#FFFFFF"),(I["id"],"6.8%",GOLD)],W("h12","Indonesia"),W("h15","eats")+.1); row([(I["us"],"53.1%",GOLD),(I["cn"],"46.4%","#FFFFFF")],W("h15","eats")+.15,Z_("h16")+.5)
        if n==5: row([(I["va"],"94.3%","#FFFFFF"),(I["it"],"0.04%",GOLD)],W("j14","Zero"),Z_("j15")+.4)
    def physics(s,c,t,cam):
        """round one explains: everybody pulls on everybody; inside = faster; Mercury and Earth"""
        B=s.B[1]; V=B.sc.V; a,b=W("b2","pulls",-.1),W("b2","And because",.1)
        if a<t<b:
            g=min(1.,(t-a)/.4,(b-t)/.3); A=B.sc.A; J=[i for i in V]; X=np.array([A[i,:2] for i in J]); D_=np.hypot(X[:,None,0]-X[None,:,0],X[:,None,1]-X[None,:,1]); lim=75+70*float(sm(t,a,1.)); p=1-((t*1.6)%1)
            for i,j in zip(*np.where(np.triu(D_<lim,1))): f=(1-D_[i,j]/lim)**.8; (x0,y0,_),(x1,y1,_)=V[J[i]],V[J[j]]; c.drawLine(x0,y0,x1,y1,P("#9FF0FF",.95*f*g,2.+4.5*f))
        a,b=W("b7","inside",-.15),W("b7","Mercury",-.05)
        if a<t<b:
            g=min(1.,(t-a)/.3,(b-t)/.25); A0,A1=B.r.at(B.st(t)),B.r.at(B.st(t)+.02)
            for i,(x,y,q) in V.items():
                if A0[i,3]<0 or A1[i,3]<0 or q<7: continue
                vx,vy=(A1[i,0]-A0[i,0])/.02,(A1[i,1]-A0[i,1])/.02; v=math.hypot(vx,vy); L=.40*v**1.5/16*g; u,w,_,_=cam(A0[i,0]+vx/v*(L+A0[i,2]),A0[i,1]+vy/v*(L+A0[i,2])); u,w=float(u),float(w); l=math.hypot(u-x,w-y)
                if l<q+10: continue
                ux,uy=(u-x)/l,(w-y)/l; h=min(1.,max(0.,(v-190)/230)); col=GOLD if h>.45 else "#8FB4FF"; z=9+9*h; c.drawLine(x+ux*q,y+uy*q,u-ux*z,w-uy*z,P(col,g,4+4*h)); c.drawPath(skia.Path().moveTo(u+ux*6,w+uy*6).lineTo(u-ux*z*1.5-uy*z,w-uy*z*1.5+ux*z).lineTo(u-ux*z*1.5+uy*z,w-uy*z*1.5-ux*z).close(),P(col,g))
            t1=W("b7","Closer",-.05); u=min(1.,max(0.,(t-t1)/.2)); u>0 and (rr(c,960-330,920,660,96,30,INK,.84*g*u),big(c,"INSIDE = FASTER",960,986,68,t,t1,b,GOLD))
        a,b=W("b7","Mercury",-.12),Z_("b7")+.30
        if a<t<b:
            g=min(1.,(t-a)/.25,(b-t)/.25); k=g*(1+.10*math.sin(g*PI)); c.save(); c.translate(960,770); c.scale(k,k); rr(c,-420,-235,840,470,36,"#0B1238",.93*g); rr(c,-420,-235,840,470,36,"#8FA2FF",.5*g,3); c.save(); c.translate(-165,0)
            for R in(88,178): c.drawOval(skia.Rect.MakeLTRB(-R,-R,R,R),P("#8FA8FF",.35*g,2.5))
            T0=t-a; sun(c,0,0,42,t,look=(.2,-.1),glad=.7)
            for nm,R,r,per_,im in(("Mercury",88,17,88/365.25*4.2,s.birth.tx["w_mimas"]),("Earth",178,27,4.2,s.birth.tx["earth"])):
                w=-PI/2+2*PI*T0/per_; n_=int(T0/per_*36); [c.drawCircle(R*math.cos(w-.17*j),-R*math.sin(w-.17*j),r*.5*(1-j/13),P("#FFFFFF",.28*(1-j/13)*g)) for j in range(1,13)]; globe(c,im,R*math.cos(w),-R*math.sin(w),r,t,.2,0,None,0,1.15,.3); face(c,R*math.cos(w),-R*math.sin(w),r,look=(-math.sin(w),.4*math.cos(w)),mood=1.)
            c.restore()
            for y,nm,d,t1,col,per_ in((-112,"Mercury","88 days",W("b7","eighty"),"#D9CDBD",88/365.25*4.2),(98,"Earth","365 days",W("b7","a whole"),"#7FC4FF",4.2)):
                text(c,nm,235,y-18,44,col,g,800); u=float(sm(t,t1-.05,.2)); text(c,d,232,y+44,57,GOLD,g*u,900); text(c,f"lap {int(T0/per_)+1}",235,y+92,34,"#FFFFFF",.85*g,700)
            c.restore()
    # ---------------------------------------------------------------- the winner
    def winner(s,c,t,n):
        B,H=s.B[n],s.H[n]; a=TS["w%d"%n]; u=t-a; i=B.win; cam=B.cam(t); A=s.pos(B,t); z=float(sm(t,a-.1,.9)); r=max(A[i,2],1.); w=max(520.,11.5*r) if r>20 else 260.; x,y=A[i,0]*z,A[i,1]*z; cam=Cam(cam.x*(1-z)+x,cam.y*(1-z)+y,math.exp(math.log(cam.span)*(1-z)+math.log(w)*z),cam.el*(1-z)+.34*z,cam.az,620.); B.sc.draw(c,t,cam,tint=B.tint,top=0,sunr=B.sunr,calm=1.,hole=1. if n==3 else 0.)
        if i in B.sc.V:
            X,Y,R=B.sc.V[i]; k=min(1.,max(0.,(u-.25)/.3)); k and crown(c,X,Y-R*.80-(1-k)**2*500,R*1.05,1.,-7); c.save(); g=pop(t,a+.35,.3); g>0 and (c.translate(960,190),c.scale(g,g),text(c,fit_(NAME[i].upper()),0,0,fit(NAME[i].upper(),120,900,1100),GOLD,1,900),text(c,f"WINS ROUND {n}",0,78,58,"#FFFFFF",1,900)); c.restore()
        confetti(c,t,a+.25,seed=n); s.list(c,t,n); s.duo.draw(c,t,.55*z); says(c,t,(),150+150*.55+(225+235*.55)*.30,1074-(225+235*.55)*1.03,42)
    def pos(s,B,t): return B.sc.state(t,B.st(t))[0]
    def list(s,c,t,n):
        """the last eight"""
        B=s.B[n]; a=TS["w%d"%n]+.5; L=sorted(range(N_),key=lambda i:B.place[i])[:8]
        for j,i in enumerate(L):
            u=min(1.,max(0.,(t-a-.07*j)/.25)); y=190+j*52; x=34-360*(1-u)**2
            if u>0: rr(c,x,y-22,330,44,12,INK,.62*u); text(c,str(j+1),x+26,y+10,28,GOLD if j==0 else "#C8D2F5",u,900); chip(c,i,x+66,y,16,u); text(c,SN[i],x+92,y+10,fit(SN[i],27,800,225),"#FFFFFF",u,800,"l")
def fit_(x): return x
def tag_(c,tx,x,y,t,t0,t1,sz=40): a=min(1.,(t-t0)/.2,(t1-t)/.2); w=tw(tx,sz,800); X,Y=x+150,y-130; c.drawLine(x+24,y-20,X-10,Y+20,P(GOLD,a,4)); rr(c,X-20,Y-sz*.95,w+40,sz*1.45,sz*.45,INK,.8*a); text(c,tx,X,Y+2,sz,GOLD,a,800,"l")
