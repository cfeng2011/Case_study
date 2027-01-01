"""x18, third part: Pluto comes back; the table; good-bye"""
from scenes18b import *
RS_=2333.; PB=1188.3; PF=2*PB; KM=196/PF           # Russia, Pluto as a ball, Pluto rolled out flat (km); points per kilometer
def disc(c,x,y,R,t,a=1.,k=None,rot=0.):
    """a flat round piece of Pluto's skin"""
    if R<1 or a<=0: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(R/100,R/100); c.save(); c.clipPath(skia.Path().addCircle(0,0,100),skia.ClipOp.kIntersect,True); skin(c,13,t); c.restore(); c.drawCircle(0,0,100,P("#0B1030",.9*a,4.)); c.restore(); k and labf(c,k,x,y,R*.62,"#FFFFFF",1.)
def probe(c,x,y,s_,t):
    """New Horizons: a golden triangle with a large dish"""
    c.save(); c.translate(x,y); c.scale(s_,s_); c.rotate(4*math.sin(t*2)); pol(c,[(-46,26),(30,34),(44,-4),(-24,-16)],"#D9A13B"); pol(c,[(-46,26),(30,34),(28,46),(-44,38)],"#9A6A1E"); [ln(c,-46+22*i,27+2.4*i,-40+22*i,-14+3*i,"#F6CF74",2) for i in range(4)]; box(c,40,2,64,15,"#3A3F52",1,5); [ln(c,46+12*i,2,46+12*i,17,"#8A93AD",3) for i in range(5)]; ln(c,-4,-16,-4,-40,"#C9D2E4",5); c.drawPath(skia.Path().moveTo(-56,-66).quadTo(-4,-18,48,-66).close(),P("#F4F7FF")); c.drawPath(skia.Path().moveTo(-56,-66).quadTo(-4,-80,48,-66).quadTo(-4,-54,-56,-66).close(),P("#C4CDE0")); ln(c,-4,-62,-4,-92,"#FFFFFF",3); c.drawCircle(-4,-94,5,P("#FF4D5E")); c.restore()
def shades(c,x,y,w):
    """the glasses of somebody who has won"""
    c.save(); c.translate(x,y); c.scale(w/16,w/16); R_=lambda a,b,d,h,k="#0A0C14": c.drawRect(skia.Rect.MakeXYWH(a,b,d,h),skia.Paint(Color4f=C4(k),AntiAlias=False)); R_(-8,-2,16,1); R_(-7,-1,6,1); R_(1,-1,6,1); R_(-6,0,5,1); R_(2,0,4,1); R_(-5,1,3,1); R_(3,1,2,1); [R_(a,b,1,1,"#FFFFFF") for a,b in((-6,-1),(-5,0),(-4,-1),(-3,0),(2,-1),(3,0),(4,-1),(5,0))]; c.restore()
class SceneC(SceneB):
    def setup(s):
        super().setup(); a,b=st("duel"); T=T_["EAT"]["r14"][2][0]; s.R14=Run(13,["ru"],[(T,"ru")],a,st("zero")[1],None,None,196.,start=-2333-1.15*PF-PF); s.R14.f=None
    def space(s,c,t): draw(c,13,300+t*3,t)
    def pluto(s,c,x,y,R,t,**k): lp=lips(t,"L"); k.setdefault("say",lp); thing(c,13,x,y,R,t,**k)
    def rus(s,c,x,t,king=True,**k):
        R=RS_*KM; ball(c,IX9["ru"],x,G-R,R,t,mood=k.pop("mood",1.),look=k.pop("look",(-.9,.1)),**k); s.label(c,"ru",x,G,R,1.,area=False) if not king else crown(c,x,G-2*R-4,150,1.,3*math.sin(t*2.4))
    def do_hello(s,c,t,a,b):
        s.space(c,t); R=PB*KM; u=min(1.,(t-a)/1.25); v=u*u; x=250+(620-250)*v; r=2+(R-2)*v; bo=max(0.,t-a-1.25); y=(150+(G-R-150)*v) if u<1 else G-R-90*abs(math.sin(bo*5.2))*math.exp(-2.6*bo); s.rus(c,1390,t,look=(-.9,.5-.4*u)); c.drawLine(x-70*(1-u)-1,y-60*(1-u),x,y,P("#FFF3D0",.6*(1-u),6)) if u<1 else None; u>=1 and c.drawOval(skia.Rect.MakeLTRB(x-.6*R,G-4,x+.6*R,G+8),P("#02040F",.4)); s.pluto(c,x,y,r,t,look=(.5,.1) if t<AT["q2"] else (-.5,-.3),sy=1-.12*math.exp(-9*bo)*(u>=1),hats=True)
        big(c,"ROUND 14",880,48,40,t,a+.1,b,GOLD,out=9); big(c,"ONE DWARF PLANET",880,124,92,t,W("q2","Pluto",-.05),b,"#FFFFFF",out=16); s.medals(c,t,13); s.saynum(c,t,"L",905,x+.62*R,G-2*R-6,46,18); s.dash(c,t,1,[]); s.crew(c,t,gk_=dict(cheer=.8) if t>AT["q2"] else dict(mood=1.,cheer=.6*(t<AT["q1"])))
    def do_myth(s,c,t,a,b):
        s.space(c,t); R=PB*KM; z=W("q3","until",-.1); s.rus(c,1390,t,look=(-.9,.1) if t<z else (-.8,.9),mood=1. if t<z else -.3); u=(t-z-.1)/2.9; X=-160+2260*u; Y=330-70*math.sin(PI*min(1,max(0,u))); s.pluto(c,620,G-R,R,t,look=(0.9*math.cos(.6),.8) if t<z else ((X-620)/700,.9))
        for j,(x,y,ro,w) in enumerate(((300,300,-5,.0),(790,280,4,.55),(925,490,-3,1.1))):
            g=pop(t,W("q3","You")+.25+w,.22,.25)*max(0.,min(1.,(z+.15-t)/.25))
            if g>0: c.save(); c.translate(x,y); c.rotate(ro); c.scale(g,g); rr(c,-235,-92,470,184,16,"#FFFFFF"); rr(c,-235,-92,470,40,16,"#DDE4F2"); c.drawRect(skia.Rect.MakeXYWH(-235,-66,470,14),P("#DDE4F2")); [c.drawCircle(-212+24*i,-72,8,P(k)) for i,k in enumerate(("#FF5F57","#FEBC2E","#28C840"))]; rr(c,-130,-84,340,24,12,"#FFFFFF"); text(c,"FUN FACT",0,-20,26,"#8A94AE",1,800); text(c,"Russia is bigger",0,24,42,"#15204A",1,900); text(c,"than Pluto!",0,68,42,"#15204A",1,900); c.restore()
        if u>0:
            m=max(0.,min(1.,1-abs(u-.33)/.14))
            if m>0: [c.drawLine(X,Y+30,620+sg*R,G-R,P("#7FFFD4",.8*m,4)) for sg in(-1,1)]; pol(c,[(X,Y+30),(620-R,G-R),(620+R,G-R)],"#7FFFD4",.16*m)
            u<1.05 and probe(c,X,Y,1.35,t); w=W("q3","measured",-.15); q=pop(t,w,.2,.2); q>0 and (c.drawLine(620-R*q,G-2*R-34,620+R*q,G-2*R-34,P("#7FFFD4",1,6)),[c.drawLine(620+sg*R*q,G-2*R-46,620+sg*R*q,G-2*R-22,P("#7FFFD4",1,6)) for sg in(-1,1)],labf(c,"2,377 km",620,G-2*R-72,44,"#7FFFD4",q)); big(c,"NEW HORIZONS, JULY 14, 2015",960,92,66,t,W("q3","a spaceship",-.1),b,"#FFFFFF",out=14)
        big(c,"THE INTERNET SAYS...",960,92,80,t,a+.1,z,GOLD,out=15); s.dash(c,t,1,[]); s.crew(c,t)
    def do_vote2(s,c,t,a,b):
        rays(c,t,960,600,"#15103F","#1D1753"); R=PB*KM; big(c,"WHO IS BIGGER?",960,110,128,t,a+.05,b,GOLD,out=20); r1=RS_*KM*1.25; r2=R*1.25; g=760; u=pop(t,W("q4","Russia",-.12),.25,.2); v=pop(t,W("q4","Pluto",-.12),.25,.2); w=(ask("last")[0]<t<ask("last")[1])
        if u>0: ball(c,IX9["ru"],560,g-r1*u-(14*abs(math.sin(t*6)) if w else 0),r1*u,t,mood=1.,look=(.9,0)); labf(c,"A",560-r1-60,g-r1*1.5,96,GOLD,u); labf(c,"RUSSIA",560,g+44,56,"#FFFFFF",u)
        if v>0: s.pluto(c,1360,g-r2*v-(14*abs(math.sin(t*6+1)) if w else 0),r2*v,t,look=(-.9,.2)); labf(c,"B",1360+r1*.62+60,g-r1*1.5,96,GOLD,v); labf(c,"PLUTO",1360,g+44,56,"#FFFFFF",v)
        p,q=ask("last"); ring(c,t,p,q,960,500,86); s.talk(c,t)
    def do_peel(s,c,t,a,b):
        rays(c,t,960,600,"#15103F","#1D1753"); R=132.; g=700.; x0=250.; t1=W("q5","like",-.15); t2=W("q5","exactly",-.35); big(c,"LET'S PEEL PLUTO!",960,130,112,t,a+.05,W("q5","The skin",-.1),GOLD,out=18); big(c,"THE SKIN OF A BALL",960,92,84,t,W("q5","The skin",-.1),b,"#FFFFFF",out=15); big(c,"= 4 CIRCLES",960,202,100,t,W("q5","four",-.12),b,GOLD,out=17); T4=[t1+.25+.42*i for i in range(4)]; n=sum(t>=z for z in T4); bare=n==4
        sh=5*math.sin(t*60)*(a+.2<t<T4[3])
        if bare: z=min(1.,(t-T4[3])/.3); c.save(); c.translate(x0,g); c.scale(1,1-.10*math.exp(-8*(t-T4[3]))*math.cos(25*(t-T4[3]))); c.drawCircle(0,-R,R,rg_(-40,-R-50,R*1.7,"#FFF4F2","#FFC9CC","#D98A97")); c.drawCircle(0,-R,R,P("#0B1030",.9,5)); k=R/100; [el(c,X*k,-R+2*k,16*k,9*k,"#FF6F8A",.75) for X in(-34,66)]; [(c.drawCircle(X*k,-R-26*k,25*k,P("#FFFFFF")),c.drawCircle(X*k,-R-26*k,25*k,P("#0B1030",1,4)),c.drawCircle(X*k+7*k*math.sin(t*9),-R-20*k,15*k,P("#12162E")),c.drawCircle(X*k+7*k*math.sin(t*9)-5*k,-R-26*k,5*k,P("#FFFFFF"))) for X in(-6,46)]; qd(c,[(4*k,-R+34*k),(20*k,-R+(24+4*math.sin(t*30))*k),(38*k,-R+34*k)],"#0B1030",5.); c.restore(); big(c,"BRRR!",x0,g-2*R-50,52,t,T4[3]+.25,b,"#9FE0FF",out=11,rot=-6)
        else: s.pluto(c,x0+sh,g-R,R,t,fear=.8 if t>t1-.2 else 0.,look=(.6,.3),m=.2 if t>t1 else 0.); [qd(c,[(x0+sh+R*.2*i,g-2*R+10),(x0+sh+R*(.5+.2*i),g-2*R-50),(x0+sh+R*(.9+.2*i),g-1.6*R)],"#F6E3C4",12) for i in range(n)]
        for i in range(4):
            u=ease((t-T4[i])/.5)
            if u<=0: continue
            X=620+i*288; y=g-R; xx=x0+(X-x0)*u; yy=y-150*math.sin(PI*u); disc(c,xx,yy,R*(.4+.6*u),t,1.,None,420*(1-u)); k=pop(t,max(t2+.2+.17*i,T4[i]+.5),.2,.4); k>0 and labf(c,str(i+1),xx,yy,110,"#FFFFFF",k)
        s.talk(c,t)
    def duelstage(s,c,t,a):
        """the four pieces roll together to one large round Pluto, as wide as its skin is large"""
        r=s.R14; z=ease((t-a-.15)/.75); C,px=r.view(t); E=r._a(r.E,t); x=EX+(E-C)*px; R=PF*px
        if z<1:
            s.space(c,t); xr=EX+(r.x["ru"]-C)*px; ball(c,IX9["ru"],xr,G-RS_*px,RS_*px,t,mood=-.2,look=(-1,.2),fear=.3); s.label(c,"ru",xr,G,RS_*px,1.,area=False); [disc(c,(620+i*288)+(x-(620+i*288))*z,(G-R)+(-60)*math.sin(PI*z)+0*i,132+(R*.5-132)*z,t,1.,None,360*z) for i in range(4)]; return x,G-R,R
        return s.stage(c,t,r,names=True,area=False,land=13,eater=dict(sx=1+.12*math.exp(-7*(t-a-.9))*math.cos(24*(t-a-.9)),sy=1-.12*math.exp(-7*(t-a-.9))*math.cos(24*(t-a-.9))) if t-a<2 else {})
    def do_duel(s,c,t,a,b):
        x,y,R=s.duelstage(c,t,a); r=s.R14; s.title(c,t,13,a,a+.05,b); s.medals(c,t,13); s.facts(c,t,20,236,490,[(W("q6","Pluto",-.1),13,"PLUTO","17,744,000 km²",GOLD),(W("q6","Russia",-.1),"ru","RUSSIA","17,098,000 km²","#FFFFFF")],b,34); s.dash(c,t,1,r.ch); s.crew(c,t,gk_=dict(shock=.6,mood=-.5) if t>W("q6","Russia") else {})
    def do_zero(s,c,t,a,b):
        r=s.R14; w=W("q8","Now",-.05); ga=ease((t-w)/.55); K={}; x,y,R=s.stage(c,t,r,names=False,area=False,land=13,eater=dict(look=(.2,-.1)) if t>AT["q8"] else {}); n_=W("q7","Nobody",-.1)
        big(c,"0 COUNTRIES LEFT",1240,230,104,t,n_,b,RED,out=18,rot=-3); t>AT["q8"] and s.saynum(c,t,"L",1290,x+.72*R,y-.5*R,54,22,x0=900.); ga>0 and shades(c,x+.24*R,y-.27*R-(1-ga)*560,1.18*R); s.medals(c,t,13); s.dash(c,t,1,r.ch); s.crew(c,t,gk_=dict(mood=-1.,shock=1.) if t<AT["q8"] else dict(mood=.2))
    # --- the end ------------------------------------------------------------------------------------------------------------------
    def do_table(s,c,t,a,b):
        rays(c,t,960,500,"#0E1A52","#122163"); big(c,"WHAT ATE YOUR COUNTRY?",960,44,58,t,a+.05,b,GOLD,out=12); CO=["#2E9E4E","#A04BD0","#138C74","#5B6B7E","#B0782E","#3C8FC6","#3B3690","#B5303C","#2F6FA8","#C23A4C","#1B7A3C","#C98522","#5FA6CC","#9A7656"]
        for m,i in enumerate(ALPH9):
            cc,rw=m%13,m//13; x=78+cc*146.5; y=108+rw*48.; u=pop(t,a+.03*rw+.008*cc,.18,.15)
            if u<=0: continue
            q=CC9[i]; n=D18.WHO[q]; rr(c,x-71,y-21,142,42,9,CO[n],.62*min(1.,u)); cardf(c,q,x-49,y,38*u,1.,sh=False,h=27*u); nm=SHORT9.get(NM9[i],NM9[i]); z=min(16.5,70/(tw(nm,100,700)/100)); text(c,nm,x-26+min(70.,tw(nm,z,700))/2,y+5.5,z,"#FFFFFF",min(1.,u),700); thing(c,n,x+56,y,12.5*u,t,0.,hats=False)
        if not talking(t,"M",.02,.32) and t>AT["s1"]:
            for n in range(14): X=392+(n%7)*216; Y=906+(n//7)*92; u=pop(t,Z_("s1")+.34+.03*n,.2,.2); u>0 and (thing(c,n,X+24,Y,25*u,t,0.,hats=False),text(c,TH[n][1].replace("ONE ",""),X+60+min(146,tw(TH[n][1].replace("ONE ",""),21,800))/2,Y-3,min(21.,146/(tw(TH[n][1].replace("ONE ",""),100,800)/100)),"#FFFFFF",1,800),text(c,f"ate {len(MEAL[n])}",X+60+tw(f"ate {len(MEAL[n])}",21,800)/2,Y+24,21,GOLD,1,800))
        s.talk(c,t,card=False)
    def do_bye(s,c,t,a,b):
        draw(c,13,400+t*12,t); big(c,"WHO SHOULD BE HUNGRY NEXT?",960,86,92,t,W("s2","And",-.1),b,GOLD,out=16); big(c,"WHAT ATE YOUR COUNTRY?",960,86,92,t,a+.05,W("s2","And",-.1),"#FFFFFF",out=16); z=W("s3","Next",-.1); hug=ease((t-z)/.5); xp=1010-70*hug; s.pluto(c,xp,G-150,150,t,look=(-.8,.1),sy=1-.02*math.sin(t*8)*hug); shades(c,xp+.24*150,G-150-.27*150,177); gut(c,660+75*hug,G+6,330,t,say=lips(t,"G"),mood=1.,look=(.9,.1),cheer=.9*hug,arms=.3); mth(c,1390,G+6,330,t,say=lips(t,"M"),look=(-.6,.1),point=.9 if t>W("s2","Tell",-.1) and t<Z_("s2")+.3 else 0.)
        for i,(x,nm) in enumerate(((1700,"?"),(1846,"?"),(120,"?"),(290,"?"))): u=pop(t,W("s2","And",.2)+.15*i,.25,.3); R=(66,56,62,74)[i]; u>0 and (c.drawCircle(x,G-R-10*abs(math.sin(t*4+i)),R*u,P("#0D1030")),c.drawCircle(x,G-R-10*abs(math.sin(t*4+i)),R*u,P("#FFFFFF",.35,3)),text(c,nm,x,G-R*.62-10*abs(math.sin(t*4+i)),R*1.15*u,GOLD,1,900))
        if hug>0: [heart_(c,(xp+700)/2+(-90+60*i)+14*math.sin(t*3+i),G-330-((t-z)*90+i*37)%230,15+4*(i%3),"#FF6F9A",max(0.,1-(((t-z)*90+i*37)%230)/230)*hug) for i in range(5)]
        s.saynum(c,t,"M",1330,1370,G-318,44,24); s.saynum(c,t,"G",640,690,G-326,46,20); u=pop(t,W("s2","Tell",-.1),.25,.2); u>0 and (c.save(),c.translate(960,958),c.scale(u,u),rr(c,-470,-56,940,112,56,"#FFFFFF"),text(c,"WRITE YOUR COUNTRY IN THE COMMENTS",0,16,40,"#15204A",1,900),c.restore())
