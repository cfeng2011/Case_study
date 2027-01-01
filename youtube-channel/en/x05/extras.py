"""x05, part 2: what happens at the single countries. behind(c,t) is drawn behind the balls, before(c,t) in front of them, over(c,t) on top of everything."""
from parade import *
import base as F
E4=F.other("extras4","extras")      # twin(), ring(), top() of x04
W,E_,Z_,AT,TS,CY,PI=F.W,F.E_,F.Z_,F.AT,F.TS,F.CY,math.pi
tag,arrow,dash,bubble,person=F.tag,F.arrow,F.dash,F.bubble,F.person
BYE=E4.BYE; LD=F.LD
RK=[{q["c"]:195-i for i,q in enumerate(sorted(F.LA,key=lambda q:q[k]))} for k in("d0","d")]
def rnd(pts,r):
    """polygon with round corners"""
    o=skia.Path(); n=len(pts)
    for i in range(n):
        a,b,c_=(np.array(pts[(i+k)%n],float) for k in(-1,0,1)); u=(a-b)/np.linalg.norm(a-b); v=(c_-b)/np.linalg.norm(c_-b); p,q=b+u*r,b+v*r; o.moveTo(*map(float,p)) if i==0 else o.lineTo(*map(float,p)); o.quadTo(float(b[0]),float(b[1]),float(q[0]),float(q[1]))
    return o.close()
def nth(n): return f"{n}{'th' if 10<=n%100<=20 else {1:'st',2:'nd',3:'rd'}.get(n%10,'th')}"
def hat(c,x,y,r,g,rot=0.):
    """cowboy hat, its brim at x,y; r: radius of the ball"""
    c.save(); c.translate(x,y); c.rotate(math.degrees(rot)); c.scale(r*g,r*g); c.drawPath(skia.Path().moveTo(-.34,.02).cubicTo(-.33,-.42,-.20,-.52,-.10,-.44).quadTo(0,-.36,.10,-.44).cubicTo(.20,-.52,.33,-.42,.34,.02).close(),P("#9A5F2E")); c.drawPath(skia.Path().moveTo(-.345,-.02).lineTo(.345,-.02).lineTo(.337,-.10).lineTo(-.337,-.10).close(),P("#4A2A14")); c.drawPath(skia.Path().moveTo(-.72,-.10).quadTo(-.40,.12,0,.10).quadTo(.40,.12,.72,-.10).quadTo(.46,.22,0,.20).quadTo(-.46,.22,-.72,-.10).close(),P("#B8763C")); c.restore()
def crown(c,x,y,r,g,rot=0.):
    c.save(); c.translate(x,y); c.rotate(math.degrees(rot)); c.scale(r*g,r*g); c.drawPath(skia.Path().moveTo(-.34,.06).lineTo(-.40,-.30).lineTo(-.18,-.12).lineTo(0,-.40).lineTo(.18,-.12).lineTo(.40,-.30).lineTo(.34,.06).quadTo(0,.14,-.34,.06).close(),P("#FFC83D")); [c.drawCircle(X,Y,.045,P(q)) for X,Y,q in((-.40,-.32,"#FF5A8C"),(0,-.43,"#5ACBFF"),(.40,-.32,"#FF5A8C"))]; c.drawPath(skia.Path().moveTo(-.345,.0).quadTo(0,.09,.345,.0),P("#E09A1E",1,.05)); c.restore()
class Extras(E4.Extras):
    def moods(s):
        N=s.N; z=lambda k,*v: N[k].ev.extend(v); s.hide={}; L=F.T_["DUR"]
        s.WHEN=dict(va=(W("va","Fewer",-.1),.5),mc=(W("mc","to fourteen",-.05),.9),mv=(W("mv","they're",-.05),.5),mt=(W("mv","five",-.05),.5),sr=(W("sr","Also",-.05),.8),bh=(W("bh","Almost",-.1),.6),mn=(W("mn","Nobody",-.05),1.0),sg=(W("sg","Singapore",.30),1.1),nl=(W("nl","More",-.05),.7),kz=(W("kz","Here",-.05),.8),au=(W("au","fewer",-.10),.9),ca=(W("ca","From second",.10),1.0),jp=(W("jp","Here",-.05),.7),ru=(W("ru","only",-.10),1.0),bd=(W("bd","Bangladesh",.20),1.1),cn=(W("cn","is as",-.10),.9))
        s.WHEN["is"]=(W("is","Only",-.10),.9); s.WHEN["gw"]=(W("gw","No",-.1),.2); s.WHEN["in"]=(W("in","India",.20),1.2); s.LONG=dict(mc=1.6,mv=.4,mt=.4,sr=.5,bh=.5,mn=1.5,sg=3.,nl=.8,kz=1.2,au=1.,ca=1.6,jp=1.,ru=1.6,bd=3.,cn=-.2,us=1.5,ag=-.2,by=-.2,ch=-.5,es=-.2,fr=.0,gb=.3,br=-.2,ng=-.2,pk=-.2,id=-.2); s.LONG["is"]=.8; s.LONG["in"]=2.; s.UP=dict(nl=.55,es=0.)
        z("gw",(W("gw","Before"),W("gw","After"),dict(look=(-.8,0.))),(W("gw","After"),W("gw","No"),dict(look=(.8,0.))),(W("gw","No"),Z_("gw"),dict(mood=.0,brow=.5,look=(0.,0.)))); z("ba",(W("ba","most average"),Z_("ba"),dict(hop=1,blush=.5,say=.5)))
        z("dk",(W("sg","Denmark"),Z_("sg"),dict(mood=-.3,brow=.9,look=(1.,-.2),big=1.2))); z("fi",(W("sg","Finland"),Z_("sg"),dict(mood=-.3,brow=.9,look=(1.,-.2),big=1.2))); z("no",(W("sg","Norway"),Z_("sg"),dict(mood=-.3,brow=.9,look=(1.,-.2)))); z("sg",(W("sg","Bigger"),Z_("sg"),dict(hop=1,say=.5,blush=.5)),(W("s2","Janus"),Z_("s2"),dict(look=(1.,0.),blush=.4)))
        for a,b,k,ph in(("ag","phobos","ag","Phobos"),("by","ch","by","The same"),("es","enceladus","es","Enceladus"),("br","tethys","br","Tethys"),("ng","dione","ng","Dione"),("pk","ariel","pk","Ariel"),("id","charon","id","Charon"),("cn","triton","cn","Triton")): t0=W(k,ph,.25); z(a,(t0,Z_(k)+.3,dict(look=(1.,0.),blush=.5))); z(b,(t0,Z_(k)+.3,dict(look=(-1.,0.),blush=.5)))
        z("nl",(W("nl","still"),Z_("nl")+.4,dict(say=1.,hop=1,blush=.7))); z("tx",(W("au","Texas"),Z_("au"),dict(look=(-.9,0.),big=1.2)),(W("a2","Please"),Z_("a2")+.5,dict(look=(0.,0.),mood=1.,say=.6,hop=1,blush=.6))); z("ca",(W("ca","thirty"),Z_("ca")+.3,dict(mood=-.9,brow=-1.))); z("ye",(W("ca","Yemen"),Z_("ca")+.3,dict(hop=1,say=.9,blush=.6,look=(-1.,0.))))
        z("gb",(W("fr","This time"),Z_("fr")+.4,dict(hop=1,say=.8,blush=.5,look=(-.8,0.)))); z("fr",(W("fr","A very"),W("fr","This time"),dict(look=(1.,0.),mood=-.2,brow=-.7)),(W("fr","This time"),Z_("fr")+.4,dict(look=(1.,-.1),mood=-.8,brow=-.9))); z("ru",(W("ru","only",.9),Z_("ru"),dict(mood=-.5,brow=-.7)),(W("bd","look"),Z_("bd"),dict(look=(1.,0.),mood=-.3,big=1.2,brow=.8))); z("bd",(W("bd","But it"),Z_("bd")+.2,dict(hop=1,say=.8,blush=.6)),(W("m1","everybody"),Z_("m1"),dict(look=(0.,-.9),say=.4)))
        z("pluto",(W("c1","Two"),W("c1","Until"),dict(look=(1.,0.))),(W("in","bigger than"),Z_("in"),dict(look=(1.,0.),big=1.2))); z("in",(W("in","bigger"),Z_("in")+.3,dict(hop=1,say=.8,blush=.6)),(AT["m2"],Z_("m2"),dict(look=(-.5,-.9)))); z("triton",(AT["m2"],Z_("m2"),dict(look=(-.2,-.9)))); z("cn",(AT["m2"],Z_("m2"),dict(look=(0.,-.9)))); z("jp",(W("jp","top"),Z_("jp")+.2,dict(hop=1,say=.9,blush=.6))); z("us",(W("us","Number"),Z_("us"),dict(blush=.3)))
        o=s.p.order; s.pos={q.k:i for i,q in enumerate(o)}; w=sorted([(q.wake,LD[q.k]["p"]) for q in o if q.kind=="flag"]); a=np.cumsum([0]+[p for _,p in w]); s.share=a/a[-1]
    def quake(s,t): return sum(f*math.exp(-max(0,t-s.N[k].wake)*7)*math.sin((t-s.N[k].wake)*72) for k,f in(("is",9),("mn",12),("kz",9),("au",12),("ca",13),("ru",17),("sr",7),("cn",6)) if 0<=t-s.N[k].wake<1)
    def rank(s,c,t,t0,t1,k,t2,x=960,y=150):
        """place on the map, place here"""
        a=sm(t,t0,.25)*BYE(t,t1)
        if a<=0: return
        g=pop(t,t0,.35); A,B=RK[0][k],RK[1][k]; w=760; c.save(); c.translate(x,y); c.scale(g,g); rr(c,-w/2,-92,w,164,40,"#0A1030",.86*a); text(c,"on the map",-225,-44,30,"#BFD0FF",a,700); text(c,nth(A),-225,40,80,"#FFFFFF",a,800); v=sm(t,t2,.25)*a
        if v>0: arrow(c,-70,10,70,10,YEL,9,v); text(c,"by people",225,-44,30,"#BFD0FF",v,700); z=1+.25*math.exp(-max(0,t-t2)*6); c.save(); c.translate(225,40); c.scale(z,z); text(c,nth(B),0,0,80,F.GROW if B<A else F.SHRINK if B>A else YEL,v,800); c.restore()
        c.restore()
    def badge(s,c,t,t0,t1,txt,k,col=YEL,up=150,sz=46):
        g=pop(t,t0,.35)*BYE(t,t1)
        if g>0 and k in s.V: x,y=s.top(k); w=max(tw(q,sz,800) for q in txt.split("|"))/2+sz; c.save(); c.translate(min(1880-w,max(415+w,x)),max(70,y-up)); c.scale(g,g); tag(c,txt,0,0,sz,col); c.restore()
    def top(s,k): x,y,R=s.V[k]; d=s.S[k]; return x,s.p.by-2*R*d.k-d.y*2*R
    # ---- behind the balls ----
    def behind(s,c,t):
        V,by=s.V,s.p.by
        if "nl" in V:      # a windmill and tulips
            g=pop(t,W("nl","More",.55),.45)
            if g>0:
                x,_,R=V["nl"]; d=s.S["nl"]; c.save(); c.translate(x,by-d.y*2*R-R*2*d.sq*d.k+R*.03); c.rotate(math.degrees(d.roll)); c.scale(R*g*.95,R*g*.95)
                for i,(X,col) in enumerate(((-.44,"#FF5A5F"),(-.33,"#FFC83D"),(-.22,"#FF7AB8"),(.25,"#FF7AB8"),(.36,"#FF5A5F"),(.47,"#FFC83D"))): y=.11*abs(X)**1.1*2.2*abs(X); c.drawLine(X,y+.05,X,y-.09,P("#3FA34D",1,.018)); c.drawOval(skia.Rect.MakeXYWH(X-.032,y-.155,.064,.085),P(col))
                c.drawPath(skia.Path().moveTo(-.13,.04).lineTo(-.085,-.36).lineTo(.085,-.36).lineTo(.13,.04).close(),P("#9C4A2E")); c.drawPath(skia.Path().moveTo(-.11,-.35).lineTo(0,-.49).lineTo(.11,-.35).close(),P("#3A2A2A")); c.drawRect(skia.Rect.MakeXYWH(-.035,-.10,.07,.13),P("#FFE7B0")); c.save(); c.translate(0,-.37); c.rotate(t*62)
                for i in range(4): c.rotate(90); c.drawRect(skia.Rect.MakeXYWH(.02,-.055,.36,.085),P("#FFFFFF",.95)); c.drawLine(0,0,.40,0,P("#4A3526",1,.022)); [c.drawLine(.08+j*.075,-.055,.08+j*.075,.03,P("#8A97B4",1,.008)) for j in range(4)]
                c.restore(); c.drawCircle(0,-.37,.03,P("#2A1E1A")); c.restore()
        if "sr" in V:      # rainforest
            g=pop(t,W("sr","mostly"),.5); d=s.S["sr"]
            if g>0 and d.al>0:
                x,_,R=V["sr"]; R=R*d.k; c.save(); c.translate(x,by-R); c.rotate(math.degrees(d.roll)); rg=np.random.default_rng(8)
                for i in range(23): f=-1.15+2.3*i/22+rg.normal(0,.02); h=(.20+.10*rg.random())*g; c.save(); c.rotate(math.degrees(f)); c.translate(0,-R*.99); c.scale(R,R); c.drawLine(0,.03,0,-h*.55,P("#6B4526",1,.022)); [c.drawCircle(X*h,-h*(.62+Y),h*.33,P(q)) for X,Y,q in((-.20,0,"#1E7A3C"),(.20,.02,"#2A9A4C"),(0,.22,"#3FB85C"))]; c.restore()
                c.restore()
        a=sm(t,W("es","hidden"),.5)*BYE(t,Z_("es")+.8,.6)
        if a>0 and "enceladus" in V:      # water from the cracks
            x,_,R=V["enceladus"]; rg=np.random.default_rng(5)
            for i in range(150): ph,an,sp,sz=rg.random(),rg.uniform(-.55,.55),rg.uniform(.8,1.6),rg.uniform(.012,.035); u=(t*.75+ph)%1.; X=x+R*(math.sin(an*.55)*.8+an*sp*u*1.1); Y=by-2*R+R*.06-R*sp*(1.15*u-.55*u*u); c.drawCircle(X,Y,R*sz*(1+1.6*u),skia.Paint(Color4f=skia.Color4f(.80,.94,1.,.75*a*(1-u)**1.2),AntiAlias=True))
        s.orbit(c,t,0)
    def orbit(s,c,t,front):
        """a little moon that circles Bangladesh: the first half behind the ball, the second in front"""
        a=sm(t,W("m1","everybody",-.1),.35)*BYE(t,Z_("m1")+.35)
        if a>0 and "bd" in s.V:
            x,_,R=s.V["bd"]; g=(t-W("m1","everybody"))*2.6-.6; z=math.sin(g)
            if (z>0)==bool(front): w,h=F.wd("moon"); X=x+math.cos(g)*R*1.55; Y=s.p.by-R-z*-R*.30; r=R*.24*(1+.18*z)*a; globe(c,w,X,Y,r,0,.1,0,h,.08,1.05,.1); face(c,X,Y,r,(0,0),1.,0.,1.1,0,.3)
    # ---- in front of the balls ----
    def before(s,c,t):
        V,by=s.V,s.p.by; s.orbit(c,t,1)
        g=pop(t,W("a2","Please",-.05),.4)*BYE(t,AT["ne"]+1.2)
        if g>0 and "tx" in V: x,y=s.top("tx"); R=V["tx"][2]; d=s.S["tx"]; hat(c,x+R*.06,y+R*.14-60*(1-min(1,g)),R*.92,min(1.1,g),.06+d.roll)
        g=pop(t,W("fr","wins",-.05),.4)*BYE(t,Z_("fr")+1.6)
        if g>0 and "gb" in V: x,y=s.top("gb"); R=V["gb"][2]; crown(c,x,y+R*.06,R*.95,g,s.S["gb"].roll)
        g=pop(t,W("in","number one",.0),.4)*(t>s.N["in"].wake+1.2)*BYE(t,AT["m2"]+.4) if "in" in V else 0
        if g>0: x,y=s.top("in"); R=V["in"][2]; crown(c,x,y+R*.05,R*.80,pop(t,s.N["in"].wake+1.25,.4)*BYE(t,AT["m2"]+.4),s.S["in"].roll)
        for a,b,k,ph,txt in(("ag","phobos","ag","Phobos","same size: 22 km"),("sg","janus","s2","Janus","same size: 178 km"),("by","ch","by","The same","9.1 million people each"),("es","enceladus","es","Enceladus","507 km and 504 km"),("br","tethys","br","Tethys","1,052 km and 1,062 km"),("ng","dione","ng","Dione","1,112 km and 1,123 km"),("pk","ariel","pk","Ariel","1,152 km and 1,158 km"),("id","charon","id","Charon","1,219 km and 1,212 km"),("cn","triton","cn","Triton","same size: 2,705 km")): s.twin(c,a,b,t,W(k,ph,.45),Z_(k)+.9,txt,CY)
    # ---- on top of everything ----
    def over(s,c,t):
        V,by=s.V,s.p.by; wk=lambda k: s.N[k].wake
        if "mc" in V: s.badge(c,t,W("mc","nobody"),Z_("mc")+.7,"Grows the most!","mc",F.GROW,175,52)
        if "mn" in V: s.badge(c,t,W("mn","Nobody",.4),Z_("mn")+.6,"Shrinks the most!","mn",F.SHRINK,210,52)
        if "ba" in V: s.badge(c,t,W("ba","It's"),Z_("ba")+.6,"The most average|country on Earth","ba",YEL,230,50)
        for ph,a,b in(("Before","Before","After"),("After","After","No diff")):
            g=pop(t,W("gw",ph),.28)*BYE(t,W("gw",b) if b!="No diff" else W("gw","No"),.10)
            if g>0 and "gw" in V: x,y=s.top("gw"); c.save(); c.translate(x,y-150); c.scale(g,g); tag(c,a,0,0,72,"#FFFFFF" if a=="Before" else YEL); c.restore()
        a=sm(t,W("sg","Bigger",-.1),.25)*BYE(t,Z_("sg")+.35)
        if a>0:      # whom Singapore overtakes
            rr(c,1020,36,860,214,36,"#0A1030",.84*a); text(c,"smaller than Singapore",1450,86,36,"#BFD0FF",a,700)
            for i,(k,ph,n) in enumerate((("dk","Denmark","Denmark"),("fi","Finland","Finland"),("no","Norway","Norway"),("nz","New Zealand","New Zealand"))):
                g=pop(t,W("sg",ph,-.05),.32)*a
                if g>0: x=1130+213*i; F.flag(c,F.fl(k),x,152,46*g,.05*math.sin(t*3+i),0,.2); face(c,x,152,46*g,(-.6,.6),-.5,0,1.15,.8,0); text(c,n,x,234,28,"#FFFFFF",g,700)
        a=sm(t,W("j1","traffic"),.25)*BYE(t,AT["ss"]+.1)
        if a>0:      # warning sign
            g=pop(t,W("j1","traffic"),.35); c.save(); c.translate(1100,128); c.scale(g,g); txt="10 to 12 million people each"; sz=54; w=tw(txt,sz,800); rr(c,-w/2-180,-84,w+240,150,44,"#0A1030",.88*a); X=-w/2-95; c.drawPath(rnd([(X-62,44),(X+62,44),(X,-62)],14),P("#FFC21F",a)); c.drawPath(rnd([(X-46,35),(X+46,35),(X,-44)],8),P("#15204A",a,7)); text(c,"!",X,28,66,"#15204A",a,800); text(c,txt,-w/2+18,11,sz,"#FFFFFF",a,800,"l"); c.restore(); bl=(t*2.2)%1<.5; [c.drawCircle(x,128,26,P("#FF9F1F",a*(1. if on else .25))) for x,on in((1100-w/2-225,bl),(1100+w/2+105,not bl))]
        for k,t0,t2,t1 in(("kz",W("kz","ninth"),W("kz","number"),Z_("kz")+.35),("ca",W("ca","From second"),W("ca","thirty"),W("ca","Even",.5)),("jp",W("jp","On the"),W("jp","top"),Z_("jp")+.5),("ru",W("ru","The biggest"),W("ru","number"),Z_("r2")+.1),("bd",W("bd","But it has"),W("bd","more people"),Z_("bd")+.3),("us",W("us","Number"),W("us","number three"),Z_("us")+.3)): s.rank(c,t,t0,t1,k,t2,1180 if k!="jp" else 1180)
        if "ru" in V:      # the winner of the question
            g=pop(t,W("r2","ninth"),.35)*BYE(t,Z_("r2")+.25)
            if g>0:
                c.save(); c.translate(1180,300); c.scale(g,g); tag(c,"Answer B",0,0,64,F.GROW); c.restore(); rg=np.random.default_rng(6); u=t-W("r2","ninth")
                for i in range(120): vx,vy=rg.normal(0,420),rg.uniform(-900,-200); x=1180+vx*u; y=300+vy*u+900*u*u; c.save(); c.translate(x,y); c.rotate(rg.uniform(0,360)+u*rg.uniform(-500,500)); c.drawRect(skia.Rect.MakeXYWH(-8,-5,16,10),P(("#FFD23F","#FF5A8C","#5ACBFF","#6CF0A0")[i%4],max(0,1-u/1.6))); c.restore()
        a=sm(t,W("bd","It would"),.25)*BYE(t,W("bd","But it has")+.1)
        if a>0 and "ru" in V: tag(c,"land of Russia = 116 × Bangladesh",1180,160,50,"#FFFFFF",a)
        a=sm(t,W("fr","rivalry"),.3)*BYE(t,Z_("fr")+.7)
        if a>0 and "fr" in V and "gb" in V:
            xf,yf=s.top("fr"); xg,yg=s.top("gb"); y=min(yf,yg)-(70 if t<W("fr","wins",-.1) else 70+50*sm(t,W("fr","wins",-.1),.3)); v=sm(t,W("fr","by half"),.25); tag(c,"69.0 million",xf,y,50,"#FFFFFF",a); tag(c,"69.5 million",xg,y,50,F.GROW if v>0 else "#FFFFFF",a); text(c,"vs",(xf+xg)/2,y,44,YEL,a,800,out=6)
        a=sm(t,W("c1","Two"),.3)*BYE(t,AT["cn"]-.1)
        if a>0:
            tag(c,"Who is number one?",1480,130,60,YEL,a)
            for i,(k,x) in enumerate((("cn",1330),("in",1630))): g=pop(t,W("c1","Two",.25+.15*i),.35)*a; F.flag(c,F.fl(k),x,275,88*g,.06*math.sin(t*2.4+i),0,.2); face(c,x,275,88*g,(1 if i==0 else -1,0),.8,0,1.1,-.3,.3)
            g=pop(t,W("c1","China"),.3)*BYE(t,AT["cn"]-.1); g>0 and tag(c,"until 2023",1330,420,40,"#FFFFFF",g)
