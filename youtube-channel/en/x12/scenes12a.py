"""x12, the first scenes: India and one hundred countries, the ring, Bob on the scale, round one"""
from base12 import *
def shake(t,hits):
    """the picture trembles after a hard landing"""
    d=sum(a*math.exp(-7*(t-h)) for h,a in hits if 0<=t-h<.7); return d*math.sin(t*71),d*math.cos(t*59)
def keys(t,K,d=.9):
    """camera: [(second, zoom, x, y)], moves take d seconds"""
    z,x,y=K[0][1:4]
    for q in K[1:]: u=ease((t-q[0])/(q[4] if len(q)>4 else d)); z,x,y=math.exp(math.log(z)+(math.log(q[1])-math.log(z))*u),x+(q[2]-x)*u,y+(q[3]-y)*u
    return z,x,y
_BABY={}
def baby(c,x,y,r,a=1.):
    """a baby from India"""
    if "b" not in _BABY:
        q=surf(200,200); g=q.getCanvas(); g.clear(skia.ColorTRANSPARENT); flag(g,fl9(CCI["in"]),100,108,80,0.,0.,.14,1.,.8); face(g,100,104,80,mood=.6,big=1.35,sep=.34); g.drawCircle(100,150,24,P("#FF7AB8")); g.drawCircle(100,150,24,P("#FFFFFF",1,5)); g.drawCircle(100,150,10,P("#FFFFFF")); p=skia.Path().moveTo(100,30).cubicTo(86,8,112,-4,116,14).cubicTo(118,24,106,26,104,18); g.drawPath(p,P("#5A3A12",1,7)); _BABY["b"]=q.makeImageSnapshot().withDefaultMipmaps()
    k=r/80; c.drawImageRect(_BABY["b"],skia.Rect.MakeXYWH(x-100*k,y-108*k,200*k,200*k),SP,skia.Paint(Alphaf=a))
class SceneA(Show12):
    def answers(s,c,t,n,a=1.):
        """A, B, C at the left edge: crossed out as soon as the number is passed"""
        for j,(q,v) in enumerate((("A",56),("B",106),("C",156))):
            x,y=92.,470.+92*j; out=n>v; win=n==156 and v==156; rr(c,x-76,y-36,152,72,18,"#1E8F5A" if win else "#26305F",(.92 if not out else .55)*a); rr(c,x-76,y-36,152,72,18,GREEN if win else "#9FB0FF",(.9 if not out else .35)*a,4); c.drawCircle(x-46,y,21,P(GOLD,a*(1 if not out else .45))); text(c,q,x-46,y+10,29,INK,a*(1 if not out else .6),900); text(c,str(v),x+24,y+15,42,"#FFFFFF",a*(1 if not out else .45),900); out and c.drawLine(x-70,y,x+70,y,P(RED,a,7))
    def do_drop(s,c,t,a,b,al_):
        q=SIM["open"]; tL=.27; z,x,y=keys(t,[(0,1.30,640,600),(W("o2","And these",-.3),1.06,1010,560),(W("o4","What",-.2),1.,960,540)]); dx_,dy_=shake(t,[(tL,16)]); M=W("o5","And at",-.15); d=.62*ease((t-M)/.4); H=W("o5","So how",-.1); d=max(d,.55*fade(t,H,M,.3,.3))
        c.save(); s.see(c,z,x+dx_,y+dy_); s.hall(c,t); pos,th,J=s.rig(c,t,q,over=lambda p: None); wh=W("o4","What",-.1); s.pair(c,t,shock=ease((t-wh)/.15)*(t<Z_("o4")+.6),mg=-.4 if t>wh else .8,ag=1. if wh<t<Z_("o4") else .3*(lips(t,"G")>0),lookg=(.9,-.35),lookm=(.8,-.35) if t<wh else (-.6,-.3)); c.restore(); d>0 and c.drawRect(skia.Rect.MakeWH(1920,1080),P("#050310",d))
        n=int(sum(v<=t for v in LO12.values())); s.board(c,t,"INDIA",f"{n} COUNTR{'Y' if n==1 else 'IES'}",IND,CUM[n],a=ease((t-W("o1","One point",-.1))/.35))
        for k,v,w_ in(("Ten",10,.95),("Fifty",50,1.0),("One hundred",100,1.7)): t0=W("o3",k,.02); big(c,str(v),1480,500,190,t,t0,t0+w_,GOLD,out=34)
        big(c,"HOW MANY COUNTRIES",960,470,118,t,H,M,out=26); big(c,"DOES IT TAKE TO BEAT INDIA?",960,600,98,t,W("o5","does it",-.05),M,GOLD,out=22); big(c,"WRITE DOWN YOUR GUESS!",960,760,64,t,W("o5","Write",-.05),M,"#FFFFFF",out=16)
        if t>M: u=pop(t,M+.1,.35,.2); cone(c,960,-20,960,230,"#FFE9A0",.9*min(1.,u)); X,Y=960,620+10*math.sin(t*2.2); c.drawCircle(X,Y,96*u,P("#FFFFFF")); c.drawCircle(X,Y,88*u,skia.Paint(AntiAlias=True,Shader=rad(X-30,Y-36,150*max(u,.01),(("#FFF3A8",1,0),("#FFC21F",1,.5),("#E07A00",1,1))))); text(c,"?",X,Y+46*u,130*u,"#FFFFFF",1,900,out=18); big(c,"AT THE END,",960,300,70,t,M,b,out=18); big(c,"1 PERSON DECIDES EVERYTHING",960,395,92,t,W("o5","one single",-.05),b,GOLD,out=22)
    def champ(s,c,t,pos,a=1.,i=0,g=1.):
        if i in pos: x,y,r=pos[i]; belt(c,x,y+r*.64,r/172*g,a)
    def do_intro(s,c,t,a,b,al_):
        q=SIM["ring"]; L_=W("r1","In the left",-.25); H=W("r1","the heavy",-.1); O=AT["r2"]-.30; z,x,y=keys(t,[(a,2.25,800,880),(L_,1.62,500,690),(O,1.,960,540)],.7)
        c.save(); s.see(c,z,x,y); s.hall(c,t,l0=1.+1.2*(L_<t<O),l1=1.); g=pop(t,H,.3,.3); pos,th,J=s.rig(c,t,q,over=lambda p: s.champ(c,t,p,min(1.,g),0,g)); s.pair(c,t,bow_=True,lookg=(0,-.1) if t<L_ else (-.9,-.3),ag=.8*(lips(t,"G")>0),say=False); mic(c,800-4,905,1.15); c.restore()
        big(c,"LADIES AND GENTLEMEN!",960,190,104,t,AT["r1"],L_+.1,GOLD,out=24)
        if L_<t<O+.2: big(c,"INDIA",1330,420,190,t,W("r1","India",-.03),O+.2,ORA,out=34); big(c,"THE HEAVYWEIGHT CHAMPION",1330,580,66,t,H,O+.2,out=16); big(c,"OF THE WORLD",1330,662,66,t,W("r1","of the world",-.03),O+.2,out=16)
        s.board(c,t,"INDIA","CHALLENGERS",IND,0,a=ease((t-O)/.35)); big(c,"1 PERSON = 1 POINT",960,520,112,t,W("r2","One person",-.05),b-.05,out=26); big(c,"MORE PEOPLE WINS",960,650,84,t,W("r2","The side",-.05),b-.05,GOLD,out=20)
    def do_bob(s,c,t,a,b,al_):
        q=SIM["ring"]; th,_,_,_,_,_=q.at(t); J=jars(th); X1,Y1=J[1][0],J[1][1]-HH-88; on=ease((t-AT["r3"]+.25)/(tSIT-AT["r3"]+.25)) if t<tUP else 1-ease((t-tUP)/.55); hop=150*math.sin(PI*on)*(t<tUP); X0,Y0=1790.,210.; x=X0+(X1-X0)*on; y=Y0+(Y1-Y0)*on-hop; dx_,dy_=shake(t,[(tSIT+.20,26)]); z,cx,cy=keys(t,[(a,1.,960,540),(tUP+.3,1.,960,540)])
        c.save(); s.see(c,z,cx+dx_,cy+dy_); s.hall(c,t); F=max(0.,min(1.,(t-tSIT)/.1))*(t<tUP+.5); pos,_,_=s.rig(c,t,q,fear=lambda i,k:F,over=lambda p: s.champ(c,t,p)); s.pair(c,t,shock=F,ag=1. if tSIT<t<tUP else .2,mg=-.6 if F else .8,lookg=(.9,-.6),lookm=(.8,-.6)); R=74+44*on; s.bobb(c,t,x,y,R,look=(-.6,.3) if t<tSIT else (-.3,.2),smile=1. if t<AT["r5"]-.1 else -.3,lid=.1 if t<AT["r5"]-.1 else .4); c.restore()
        e=tSIT+.15<t<tUP; s.board(c,t,"INDIA","BOB" if t>tSIT else "CHALLENGERS",IND,None if t>tSIT and t<tUP+.3 else 0,pv=1. if e else 0.); e and text(c,"ERROR",1160,16+118,64,RED if (t*5)%1<.6 else "#FFFFFF",1,900); big(c,"TOO HEAVY!",945,470,98,t,tSIT+.25,tUP,RED,out=24,rot=-6)
    def do_vatican(s,c,t,a,b,al_):
        q=SIM["small"]; z,x,y=keys(t,[(a,1.,960,540),(AT["a1"]+.3,3.6,1470,700)],1.1); K=AT["a2"]-.15; K2=AT["a3"]-.1; c.save(); s.see(c,z,x,y); s.hall(c,t); pos,th,J=s.rig(c,t,q); s.pair(c,t); s.names_(c,t,q,pos,[(1,W("a1","Vatican",.30))],58,life=3.4,nr=True,z=z); c.restore(); n,v=count1(t); s.board(c,t,"INDIA",f"{n} COUNTR{'Y' if n==1 else 'IES'}",IND,v)
        big(c,"ROUND 1",960,430,190,t,AT["a1"]-.1,AT["a1"]+1.0,GOLD,out=34); big(c,"THE SMALL ONES",960,580,92,t,W("a1","the small",-.05),AT["a1"]+1.25,out=22); big(c,"880 PEOPLE",1330,930,92,t,W("a1","with eight",-.05),K,GOLD,out=22); t>W("a1","with eight") and t<K and text(c,"(drawn bigger, or you wouldn't see it)",1330,1020,34,"#DCE4FF",.9,700)
        if t>K:
            u=ease((t-K)/.25); c.drawRect(skia.Rect.MakeWH(1920,1080),P("#0B0726",.93*u)); i=CCI["va"]; s.orb(c,"va",330,470,190*u,t,mood=.8 if t<K2 else -.5,look=(.8,.1),rim="#FFFFFF"); text(c,"VATICAN CITY",330,770,62,"#FFFFFF",u,900); text(c,"880 PEOPLE",330,850,62,GOLD,u,900); p=min(1.,max(0.,(t-W("a2","how many",-.1))/(Z_("a2")-.1-W("a2","how many",-.1)))); m=int(880*p+.5); x0,y0=668.,232.
            for j in range(m): X=x0+(j%40)*29.6; Y=y0+(j//40)*29.6; baby(c,X,Y,13.6)
            text(c,f"{m} BABIES",1040,990,76,"#FFFFFF",u,900); text(c,f"BORN IN INDIA IN {int(20*p)} MINUTES",1246,150,58,GOLD,u,900); cx,cy=1690,965; c.drawCircle(cx,cy,74,P("#FFFFFF",u)); c.drawCircle(cx,cy,74,P("#8FA2FF",u,8)); c.drawArc(skia.Rect.MakeLTRB(cx-58,cy-58,cx+58,cy+58),-90,120*p,True,P(ORA,.75*u)); [c.drawLine(cx+62*math.sin(k*PI/6),cy-62*math.cos(k*PI/6),cx+70*math.sin(k*PI/6),cy-70*math.cos(k*PI/6),P(INK,u,5)) for k in range(12)]; c.drawLine(cx,cy,cx+56*math.sin(2*PI*p/3),cy-56*math.cos(2*PI*p/3),P(INK,u,8)); c.drawCircle(cx,cy,7,P(INK,u))
            t>K2 and (gut(c,150,1066,190,t,say=lips(t,"G"),mood=-.8,brow=-.6,look=(.8,-.5),arms=.8),s.bubb(c,t,"G",330,950,38,30))
    def do_tiny(s,c,t,a,b,al_):
        q=SIM["small"]; E=AT["a5"]-.25; z,x,y=keys(t,[(a,3.6,1470,700),(W("a4","Number twenty",-.3),2.9,1470,690),(W("a4","Number fifty",-.4),2.4,1460,670),(E,1.,960,540,.6)],1.2); c.save(); s.see(c,z,x,y); s.hall(c,t); pos,th,J=s.rig(c,t,q); s.pair(c,t,mg=-.5 if t>E else .8,ag=1.*(t>E),lookg=(.8,-.3)); N_=[(n,LND[n]-.02) for n in(2,3,4,5,24,33,50)]; s.names_(c,t,q,pos,N_,50,life=1.25,nr=True,z=z); c.restore(); n,v=count1(t); s.board(c,t,"INDIA",f"{n} COUNTRIES",IND,v); big(c,"ONLY 2%",960,430,150,t,W("a4","two percent",-.05),b,RED,out=30)
    def do_quiz(s,c,t,a,b,al_):
        s.hall(c,t,dim=.5); s.quiz(c,t,a,b,"a6",[("HOW MANY COUNTRIES","How many"),("BEAT INDIA?","to beat")],("56","106","156"),("A: fifty","B: one","Or C"),2,"small","a11",box=(70,80,1310,960)); s.pair(c,t,1520.,1765.,1066.,270.); s.bobb(c,t,1640.,300.,92.,look=(-.6,.3))
    def do_climb(s,c,t,a,b,al_):
        q=SIM["small"]; T0=tTIP; z,x,y=keys(t,[(a,1.,960,540),(W("a7","Mongolia",-1.),1.28,1130,600),(W("a7","That",-.2),1.,960,540),(AT["a11"]-.1,1.22,1120,610,.8),(T0+.25,1.,960,540,.7)]); dx_,dy_=shake(t,[(T0+.02,14)]); c.save(); s.see(c,z,x+dx_,y+dy_); s.hall(c,t,l1=1.+.8*(t>T0)); pos,th,J=s.rig(c,t,q,over=lambda p: s.champ(c,t,p)); G9=AT["a9"]-.1<t<Z_("a9")+.3; win=t>T0+.3
        s.pair(c,t,ag=1. if G9 or win else .3*(lips(t,"G")>0),cg=1.*win,cm=.6*win,mg=1. if win else .3,lookg=(.85,-.5),lookm=(.8,-.5),jump=abs(math.sin(t*6))*.5*win); NM_=[65,76,79,97,106,132,141,144,148,149,152,155,156]; s.names_(c,t,q,pos,[(n,LND[n]-.32) for n in NM_],52,life=1.35,nr=True,z=z); c.restore(); n,v=count1(t); s.board(c,t,"INDIA",f"{n} COUNTRIES",IND,v); s.answers(c,t,n,min(1.,max(0.,(1.16-z)/.1)))
        h=W("a7","That",-.05); k=W("a7","And together",-.05); e=AT["a8"]-.15
        if h<t<e+.2: f=fade(t,h,e+.2); big(c,"97 = HALF OF ALL COUNTRIES",960,290,70,t,h,e+.2,out=18)
        if k<t<e+.2:
            u=pop(t,k,.25,.15)*min(1.,(e+.2-t)/.15); c.save(); c.translate(960,560); c.scale(u,u); panel(c,-235,-165,470,330,1.,28,ba=.95); text(c,"97 COUNTRIES",0,-108,42,BLU,1,900); text(c,"268 MILLION",0,-52,50,"#FFFFFF",1,900); c.drawLine(-180,-22,180,-22,P("#8FA2FF",.6,3)); s.orb(c,"id",-150,74,56,t,look=(.5,-.3)); text(c,"INDONESIA",58,60,42,ORA,1,900); text(c,"286 MILLION",62,118,46,"#FFFFFF",1,900); c.restore()
        big(c,"NOT EVEN A QUARTER",960,290,66,t,W("a8","Not even",-.05),AT["a9"]-.1,out=18); big(c,"HALFWAY THERE!",960,290,76,t,W("a10","Halfway",-.05),W("a10","Australia",-.05),GOLD,out=20); big(c,"IT'S MOVING!",960,290,76,t,W("a10","It's moving",-.05),W("a10","One hundred fifty",-.1),GREEN,out=20); big(c,"98%!",960,290,110,t,W("a10","Ninety-eight",-.05),AT["a11"]-.05,GOLD,out=26); win and confetti(c,t,T0+.3)
        big(c,"156!",960,420,210,t,T0+.35,AT["a13"]-.15,GREEN,out=38); r=AT["a13"]
        if t>r: big(c,"156 COUNTRIES AGAINST 1",960,290,78,t,r,b,out=20); f=W("a13","That's four",-.1); [(s.orb(c,("ng","br","de","jp","in")[j],700+130*j,440,54*pop(t,f+.07*j,.2,.3),t,rim=BLU if j<4 else ORA,look=(0,0)) if t>f+.07*j else None) for j in range(5)]; big(c,"4 OUT OF 5 COUNTRIES",960,565,66,t,f,b,GOLD,out=18)
