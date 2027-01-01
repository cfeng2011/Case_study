"""x04, part 2: what happens at the single countries. behind(c,t) is drawn behind the balls, before(c,t) in front of them, over(c,t) on top of everything. s.V[k] = (x, middle y, radius) of the balls in the picture, s.S[k] their state."""
from parade import *
import base as F
W,E_,Z_,AT,TS,CY,PI=F.W,F.E_,F.Z_,F.AT,F.TS,F.CY,math.pi
tag,arrow,dash,bubble,person,panel,shape=F.tag,F.arrow,F.dash,F.bubble,F.person,F.panel,F.shape
BYE=lambda t,b,d=.25: 1-sm(t,b-d,d)
class Extras:
    num={}; hide={}
    def moods(s):
        """extra moods of single balls: N[k].ev = [(from, to, {…})]"""
        N=s.N; z=lambda k,*v: N[k].ev.extend(v)
        z("mt",(W("mt","asteroid"),W("mt","Sorry"),dict(mood=-.5,brow=-.8,look=(.8,.75),big=1.25)),(W("mt","Sorry"),Z_("mt")+.5,dict(mood=-.9,brow=-1.,blush=.8,look=(0.,-.5)))); z("ad",(W("b2","twin"),W("b2","Both"),dict(look=(1.,0.),big=1.15)),(W("b2","Both"),Z_("b2"),dict(blush=.6))); z("deimos",(W("b2","Both"),Z_("b2"),dict(look=(-1.,0.),blush=.5,hop=1)))
        z("phobos",(W("b4","potato"),W("b4","No off",.5),dict(mood=-.8,brow=1.,say=.0)),(W("b4","No off",.5),Z_("b4")+1.,dict(mood=.2,look=(-.9,.1),brow=.3))); z("jm",(W("jm","Usain"),Z_("jm"),dict(look=(.4,.9),say=.5))); z("ls",(W("ls","inside"),W("ls","Finally"),dict(mood=-.6,brow=-.7,look=(0.,.9))),(W("ls","Finally"),Z_("ls")+.3,dict(hop=1,say=.8,blush=.5)))
        z("be",(W("be","Space"),W("be","So close"),dict(look=(0.,1.),big=1.15)),(W("be","So close"),AT["md"]+2.,dict(mood=-.9,brow=-.9))); z("md",(W("md","makes"),Z_("md")+.6,dict(say=.9,hop=1,blush=.5))); z("ch",(W("ch","only four"),Z_("ch"),dict(look=(0.,-.9)))); z("nl",(W("nl","first time"),W("nl","not flat"),dict(look=(0.,-1.),big=1.25,mood=.2)),(W("nl","not flat"),Z_("nl")+.9,dict(say=1.,hop=1,blush=.7)))
        for a,b,k in(("hr","tg","hr"),("kr","janus","kr"),("np","bd","np"),("ph","it","ph"),("ar","ceres","ar")): t0=W(k,dict(hr="Two",kr="As far",np="As planets",ph="Almost",ar="They")[k]); z(a,(t0,Z_(k)+.3,dict(look=(1. if s.N[a].x<s.N[b].x else -1.,0.),blush=.5))); z(b,(t0,Z_(k)+.3,dict(look=(-1. if s.N[a].x<s.N[b].x else 1.,0.),blush=.5,hop=1)))
        z("amalthea",(W("d0","red"),Z_("d0"),dict(say=.3))); z("hyperion",(W("d3","sponge"),W("d3","That's"),dict(mood=-.2,big=1.25,look=(0.,.8))),(W("d3","not me"),Z_("d3")+.5,dict(mood=-.5,brow=.8)))
        z("de",(W("d4","which"),AT["jp"],dict(look=(1.,0.))),(W("jp","By"),Z_("jp")+.4,dict(mood=-.5,brow=-.5))); z("jp",(W("d4","Japan",.5),AT["jp"],dict(look=(-1.,0.))),(AT["jp"],Z_("jp")+.4,dict(hop=1,say=1.,blush=.5))); z("mimas",(W("es","This one"),W("es","And that"),dict(say=.3)),(W("es","And that"),Z_("es"),dict(look=(1.,0.))),)
        z("fr",(W("fr","Bonjour"),Z_("fr")+.5,dict(hop=1,say=1.,blush=.6))); z("proteus",(W("fr","France"),Z_("fr")+.5,dict(look=(1.,0.)))); z("tx",(W("e1","And yes"),W("e1","Texas is not"),dict(look=(0.,1.),mood=.6)),(W("e1","Texas is not"),W("e1","Please"),dict(mood=-.6,brow=1.,big=1.15)),(W("e1","Please"),Z_("e1")+.6,dict(look=(-.9,.2),mood=.1,brow=.8))); z("miranda",(W("e1","Miranda"),W("e1","And yes"),dict(look=(-1.,0.),hop=1)))
        z("cl",(W("cl","Rolled"),Z_("cl")+.4,dict(blush=.6))); z("enceladus",(W("e2","sprays"),Z_("e2"),dict(mood=1.,say=.7,big=1.1))); z("id",(AT["id"]-.2,W("id","finally"),dict(al=.0)),(W("id","finally",.25),Z_("id")+.5,dict(hop=1,say=.8))); z("gl",(W("gl","As a planet"),Z_("gl")+.5,dict(mood=-.3,brow=-.6))); z("in",(W("in","more"),Z_("in")+.4,dict(say=.8,hop=1,blush=.6)))
        for i,k in enumerate("tethys dione ariel umbriel charon iapetus oberon rhea".split()): z(k,(N[k].wake,N[k].wake+.5,dict(say=.6)))
        z("au",(W("au","Titania"),Z_("au"),dict(look=(1.,0.),blush=.4))); z("titania",(W("au","Titania"),Z_("au"),dict(look=(-1.,0.),blush=.4))); [z(k,(W("cn","Almost"),W("cn","But"),dict(mood=.2,brow=.5,look=(d,0.)))) for k,d in(("cn",1.),("us",1.),("ca",-1.))]; z("ca",(W("cn","without"),Z_("cn")+.4,dict(mood=-.9,brow=-1.,k=.938,shake=.02)))
        z("pluto",(W("f5","waiting"),AT["ru"],dict(look=(-.9,.1),mood=.5)),(W("ru","Just"),AT["g2"],dict(blush=.6,look=(-1.,0.)))); z("ru",(W("ru","Two"),W("ru","And"),dict(say=.4)),(W("ru","Just"),Z_("ru"),dict(look=(1.,0.),mood=-.2)),(AT["g1"],Z_("g1")+.2,dict(hop=1,say=.8)),(W("g2","How many"),AT["g3"],dict(look=(0.,-.9),mood=.2))); z("moon",(W("g4","bigger"),Z_("g4")+.4,dict(say=.5,look=(-.8,-.1))))
        s.num={k:"? km" for k in("de","jp")}
    def top(s,k): x,y,R=s.V[k]; d=s.S[k]; return x,s.p.by-2*R*d.k-d.y*2*R
    def twin(s,c,a,b,t,t0,t1,txt,col=YEL,up=54,sz=42,la=0):
        """bracket over two balls"""
        g=pop(t,t0,.32)*BYE(t,t1)
        if g<=0 or a not in s.V or b not in s.V: return
        (xa,ya),(xb,yb)=s.top(a),s.top(b); y=min(ya,yb)-up; ya-=la; p=P(col,min(1,g),6); xm=(xa+xb)/2; w=abs(xb-xa)/2*min(1,g); y0=lerp(ya,y,min(1,g)); c.drawPath(skia.Path().moveTo(xm-w,(ya if xa<xb else yb)-16).lineTo(xm-w,y+18).arcTo(skia.Point(xm-w,y),skia.Point(xm-w+18,y),18).lineTo(xm+w-18,y).arcTo(skia.Point(xm+w,y),skia.Point(xm+w,y+18),18).lineTo(xm+w,(yb if xa<xb else ya)-16),p); c.save(); c.translate(xm,y-8); c.scale(g,g); tag(c,txt,0,-12,sz,col); c.restore()
    def ring(s,c,t,t0,d=1.5,x=960,y=170,r=54):
        """countdown"""
        if not t0-.1<t<t0+d: return
        u=(t-t0)/d; c.drawCircle(x,y,r,P("#0A1030",.85)); c.drawCircle(x,y,r,P("#FFFFFF",.25,9)); c.drawArc(skia.Rect.MakeLTRB(x-r,y-r,x+r,y+r),-90,360*(1-max(0,u)),False,P(YEL,1,9)); text(c,str(max(1,math.ceil(3*(1-max(0,u))))),x,y+20,56,"#FFFFFF",1,800)
    # ---- behind the balls ----
    def behind(s,c,t):
        V,by=s.V,s.p.by
        a=sm(t,W("be","Space"),.4)*BYE(t,Z_("md")+1.6)
        if a>0 and "be" in V: y=by-100*s.px; u=e(t,W("be","Space"),.8); c.drawRect(skia.Rect.MakeLTRB(0,y-260,1920,y),grad(0,y-260,0,y,((CY,0,0),(CY,.16*a,1)))); dash(c,0,y,1920*u,y,CY,a,5,26,14); tag(c,"space starts at 100 km",1560,y-62,42,CY,a)
        a=sm(t,W("in","more"),.3)*BYE(t,W("f2","gap"))
        if a>0 and "in" in V: x,_,R=V["in"]; r=500*s.px; y=by+4; [dash(c,x+q*r,by-2*R-60,x+q*r,by,YEL,a,5) for q in(-1,1)]; arrow(c,x-r+6,by-2*R-40,x+r-6,by-2*R-40,YEL,6,a,True); tag(c,"1,000 km",x,by-2*R-62,44,YEL,a)
        # Nepal's mountains stand on the ball
        if "np" in V: 
            g=pop(t,W("np","highest"),.45)
            if g>0: x,_,R=V["np"]; d=s.S["np"]; c.save(); c.translate(x,by-d.y*2*R-R*2*d.sq+R*.05); c.scale(R*g,R*g); [c.drawPath(skia.Path().moveTo(X-w,.10).lineTo(X,-h).lineTo(X+w,.10).close(),P("#6E7FA0")) or c.drawPath(skia.Path().moveTo(X-w*.45,-h*.50+.02).lineTo(X,-h).lineTo(X+w*.45,-h*.50+.02).lineTo(X+w*.16,-h*.40).lineTo(X,-h*.54).lineTo(X-w*.18,-h*.38).close(),P("#FFFFFF")) for X,w,h in((-.36,.20,.20),(.34,.22,.24),(-.12,.25,.33),(.14,.24,.44))]; c.restore()
        if "nl" in V:      # a windmill and tulips
            g=pop(t,W("nl","Netherlands",.1),.45)
            if g>0:
                x,_,R=V["nl"]; d=s.S["nl"]; c.save(); c.translate(x,by-d.y*2*R-R*2*d.sq+R*.03); c.rotate(math.degrees(d.roll)); c.scale(R*g*.95,R*g*.95)
                for i,(X,col) in enumerate(((-.44,"#FF5A5F"),(-.33,"#FFC83D"),(-.22,"#FF7AB8"),(.25,"#FF7AB8"),(.36,"#FF5A5F"),(.47,"#FFC83D"))): y=.11*abs(X)**1.1*2.2*abs(X)+.0; c.drawLine(X,y+.05,X,y-.09,P("#3FA34D",1,.018)); c.drawOval(skia.Rect.MakeXYWH(X-.032,y-.155,.064,.085),P(col))
                c.drawPath(skia.Path().moveTo(-.13,.04).lineTo(-.085,-.36).lineTo(.085,-.36).lineTo(.13,.04).close(),P("#9C4A2E")); c.drawPath(skia.Path().moveTo(-.11,-.35).lineTo(0,-.49).lineTo(.11,-.35).close(),P("#3A2A2A")); c.drawRect(skia.Rect.MakeXYWH(-.035,-.10,.07,.13),P("#FFE7B0")); c.save(); c.translate(0,-.37); c.rotate(t*62)
                for i in range(4): c.rotate(90); c.drawRect(skia.Rect.MakeXYWH(.02,-.055,.36,.085),P("#FFFFFF",.95)); c.drawLine(0,0,.40,0,P("#4A3526",1,.022)); [c.drawLine(.08+j*.075,-.055,.08+j*.075,.03,P("#8A97B4",1,.008)) for j in range(4)]
                c.restore(); c.drawCircle(0,-.37,.03,P("#2A1E1A")); c.restore()
        a=sm(t,W("e2","sprays"),.5)*BYE(t,Z_("e2")+.8,.6)
        if a>0 and "enceladus" in V:      # water from the cracks
            x,_,R=V["enceladus"]; rg=np.random.default_rng(5)
            for i in range(150): ph,an,sp,sz=rg.random(),rg.uniform(-.55,.55),rg.uniform(.8,1.6),rg.uniform(.012,.035); u=(t*.75+ph)%1.; X=x+R*(math.sin(an*.55)*.8+an*sp*u*1.1); Y=by-2*R+R*.06-R*sp*(1.15*u-.55*u*u); c.drawCircle(X,Y,R*sz*(1+1.6*u),skia.Paint(Color4f=skia.Color4f(.80,.94,1.,.75*a*(1-u)**1.2),AntiAlias=True))
        a=sm(t,W("ar","asteroid"),.5)*BYE(t,AT["in"]+1.)
        if a>0:      # the belt
            rg=np.random.default_rng(3)
            for i in range(46): x=(rg.uniform(0,2300)-t*rg.uniform(14,46))%2300-180; y=330+150*math.sin(x/420.)+rg.normal(0,46); r=rg.uniform(5,24); c.save(); c.translate(x,y); c.rotate(t*rg.uniform(-40,40)); c.drawPath(skia.Path().addPoly([skia.Point(r*math.cos(j)*q,r*math.sin(j)*q) for j,q in zip(np.linspace(0,5.5,8),rg.uniform(.75,1.15,8))],True),P(("#8A7564","#A18D7A","#6E5D50")[i%3],a)); c.restore()
    # ---- in front of the balls ----
    def before(s,c,t):
        V,by,px=s.V,s.p.by,s.px
        if "va" in V:
            x,_,R=V["va"]; a=sm(t,W("va","as high"),.3)*BYE(t,W("va","and you"))
            if a>0 and "esb" in V: y=by-.374*px; dash(c,x-R*.2,y,V["esb"][0]+.06*px,y,YEL,a); tag(c,"374 m",x,y-34,44,YEL,a)
            a=sm(t,W("va","walk"),.2)*BYE(t,AT["mc"]-.1)
            if a>0:
                u=sm(t,W("va","walk"),AT["mc"]-W("va","walk")-.5); g=PI*.5+2*PI*u; c.drawArc(skia.Rect.MakeLTRB(x-R-16,by-2*R-16,x+R+16,by+16),90,360*u,False,P(YEL,a,7)); X,Y=x+math.cos(g)*R,by-R+math.sin(g)*R; person(c,X,Y,62,t*15,rot=g+PI/2); tag(c,"15 minutes",x,by-2*R-96,48,YEL,a*sm(t,W("va","fifteen"),.2))
        if "mc" in V and "burj" in V:
            x,_,R=V["mc"]; a=sm(t,W("mc","Almost"),.3)*BYE(t,AT["nr"]+.2)
            if a>0: y=by-.802*px; dash(c,x-R*.2,y,V["burj"][0]+.05*px,y,YEL,a); tag(c,"802 m",x,y-34,44,YEL,a)
        if "kn" in V and "everest" in V:
            x,_,R=V["kn"]; a=sm(t,W("kn","already"),.3)*BYE(t,W("kn","We need",.2))
            if a>0: y=by-9.115*px; dash(c,x,y,V["everest"][0]+1.5*px,y,YEL,a); tag(c,"9.1 km",x,y-34,44,YEL,a)
        if "mt" in V:      # the asteroid
            a=sm(t,W("mt","asteroid",-.35),.2)*BYE(t,AT["gd"]+.3)
            if a>0:
                x,_,R=V["mt"]; u=e(t,W("mt","asteroid",-.35),.7); X,Y=lerp(x+1100,x+R*1.9,u),lerp(-420,by-R*3.55+6*math.sin(t*2),u); q=skia.Path(); c.save(); c.translate(X,Y); c.rotate(-38)
                for w,col,al_,L in((1.,"#FF5A2E",.55,3.0),(.78,"#FF9A3D",.75,2.3),(.5,"#FFE08A",.9,1.6)): f=1+.06*math.sin(t*31+w*9); c.drawPath(skia.Path().moveTo(0,-R*w).cubicTo(R*L*.5,-R*w*.95,R*L*.8*f,-R*w*.25,R*L*f,0).cubicTo(R*L*.8*f,R*w*.25,R*L*.5,R*w*.95,0,R*w).close(),skia.Paint(Color4f=skia.Color4f(*[int(col[i:i+2],16)/255 for i in(1,3,5)],al_*a),AntiAlias=True,MaskFilter=blur(R*.09)))
                c.restore(); w,h=F.wd("phobos"); globe(c,w,X,Y,R,.6,.2,t*.25,h,.33,.72,.05,(.06,.05,.03,2.),(0,0,0,0),a); g=pop(t,W("mt","asteroid",.3),.3)*a; g>0 and tag(c,"about 10 km",X-R-170,Y+10,44,YEL,g)
        s.twin(c,"ad","deimos",t,W("b2","Both"),AT["lc"]+.1,"12 km = 12 km")
        if "jm" in V:
            a=sm(t,W("jm","Usain",-.1),.2)*BYE(t,AT["qa"]+.1)
            if a>0: x,_,R=V["jm"]; u=sm(t,W("jm","Usain"),Z_("jm")-W("jm","Usain")); g=PI*.5+2*PI*u; c.drawArc(skia.Rect.MakeLTRB(x-R-14,by-2*R-14,x+R+14,by+14),90,360*u,False,P(YEL,a,7)); person(c,x+math.cos(g)*R,by-R+math.sin(g)*R,74,t*26,"#FFD83D","#1E8A4C",g+PI/2+.18,"#7A4B2E"); tag(c,"about 4 hours",x,by-2*R-106,46,YEL,a*sm(t,W("jm","about four"),.2))
        if "ch" in V:      # four Luxembourgs are as wide as one Switzerland
            x,_,R=V["ch"]; r=R/4*1.002
            for i in range(4):
                u=t-W("ch","only four",.16*i); z=pop(t,W("ch","only four",.16*i),.25)*BYE(t,Z_("c3")+.2)
                if z>0: X=x-R+r*(2*i+1); Y=by-r-max(0,.9*r*4*(u/.3)*(1-u/.3)) if u<.3 else by-r; shadow(c,X,by,r,z); F.flag(c,F.fl("lu"),X,Y,r*z,0,0,.2); face(c,X,Y,r*z,(0,.3),1.,0,1.,0,.3)
            a=sm(t,W("ch","only four",.5),.3)*BYE(t,AT["c3"]+.3); a>0 and (arrow(c,x-R,by-2*R-34,x+R,by-2*R-34,YEL,6,a,True),tag(c,"4 × as wide",x,by-2*R-60,44,YEL,a))
        s.twin(c,"hr","tg",t,W("hr","Two"),AT["lv"]+.1,"200 meters apart"); s.twin(c,"janus","kr",t,W("kr","As far"),AT["is"]+.2,"same size!"); s.twin(c,"np","bd",t,W("np","As planets"),AT["tn"]+.2,"same size!",up=110); s.twin(c,"ph","it",t,W("ph","Almost"),AT["om"]+.1,"almost twins"); s.twin(c,"ceres","ar",t,W("ar","They"),AT["in"]-.1,"about 1 km apart"); s.twin(c,"au","titania",t,W("au","Titania",.35),AT["br"]+.1,"twins")
        if "hyperion" in V:
            g=pop(t,W("d3","sponge",-.05),.35)*BYE(t,AT["la"]+.1)
            if g>0:
                x,y=s.top("hyperion"); c.save(); c.translate(x+250,y-60); c.rotate(-8+5*math.sin(t*2)); c.scale(g,g); rr(c,-96,-58,192,128,26,"#D9A520"); rr(c,-96,-70,192,128,26,"#FFD94A"); rg=np.random.default_rng(4); [c.drawOval(skia.Rect.MakeXYWH(X,Y,w,w*.72),P("#C99312",.9)) for X,Y,w in zip(rg.uniform(-82,58,17),rg.uniform(-58,28,17),rg.uniform(10,27,17))]; c.restore()
        if "de" in V and "jp" in V:
            a=sm(t,W("d4","which"),.3)*BYE(t,AT["jp"]+.02); [text(c,"?",s.top(k)[0],s.top(k)[1]-44+8*math.sin(t*4+i),120,YEL,a,800,out=6) for i,k in enumerate(("de","jp"))] if a>0 else None; s.twin(c,"de","jp",t,W("jp","By"),AT["zw"]+.1,"10 km apart")
            g=pop(t,AT["jp"]+.05,.35)*BYE(t,AT["zw"]+.6)
            if g>0: x,y=s.top("jp"); c.save(); c.translate(x,y+10); c.scale(g,g); c.drawPath(skia.Path().moveTo(-58,0).lineTo(-66,-62).lineTo(-32,-32).lineTo(0,-76).lineTo(32,-32).lineTo(66,-62).lineTo(58,0).close(),P(YEL)); c.drawRect(skia.Rect.MakeXYWH(-58,-14,116,14),P("#E09A1A")); c.restore()
            s.num["de"]="337 km" if t>AT["jp"] else "? km"; s.num["jp"]="347 km" if t>AT["jp"] else "? km"
        if "mimas" in V and "es" in V:
            g=pop(t,W("es","moon"),.3)*BYE(t,AT["th"]+.1); x,y=s.top("mimas"); g>0 and (c.save(),c.translate(x,y-50),c.scale(g,g),tag(c,"a moon",0,0,48,CY),c.restore()); g=pop(t,W("es","no moon"),.3)*BYE(t,AT["th"]+.1); x,y=s.top("es"); g>0 and (c.save(),c.translate(x,y-50),c.scale(g,g),tag(c,"no moon",0,0,48,"#FF8A80"),c.restore())
        if "fr" in V: x,y=s.top("fr"); bubble(c,"Bonjour!",x+40,y-6,48,1,pop(t,W("fr","Bonjour"),.3)*BYE(t,AT["ke"]+.25))
        if "tx" in V:
            x,y=s.top("tx"); R=V["tx"][2]; d=s.S["tx"]; g=pop(t,s.N["tx"].wake+.2,.35)
            if g>0 and R>30: c.save(); c.translate(x,y+R*.13); c.rotate(math.degrees(d.roll)-4); c.scale(R*g,R*g); c.drawOval(skia.Rect.MakeXYWH(-.74,-.13,1.48,.25),P("#7A4A22")); c.drawPath(skia.Path().moveTo(-.40,-.02).cubicTo(-.40,-.35,-.34,-.58,-.18,-.56).cubicTo(-.08,-.55,-.05,-.47,0,-.47).cubicTo(.05,-.47,.08,-.55,.18,-.56).cubicTo(.34,-.58,.40,-.35,.40,-.02).close(),P("#9C6231")); c.drawPath(skia.Path().moveTo(-.405,-.13).quadTo(0,-.05,.405,-.13).lineTo(.405,-.03).quadTo(0,.06,-.405,-.03).close(),P("#4A2A12")); c.restore()
            s.twin(c,"tx","miranda",t,W("e1","as big"),W("e1","And yes"),"471 km = 472 km",up=150,la=112); bubble(c,"Shh!",x+60,y-96,52,1,pop(t,W("e1","Please"),.3)*BYE(t,AT["zm"]+.2))
        if "cl" in V:      # Chile, unrolled, at the same scale
            a=sm(t,W("cl","more"),.35)*BYE(t,W("cl","Rolled",.55),.1)
            if a>0:
                x,y,R=V["cl"]; u=sm(t,W("cl","Rolled"),.55); k=1-u; X,Y=lerp(960,x,u),lerp(290,y,u); c.save(); c.translate(X,Y); c.scale(max(.02,k),max(.02,k)); p=F.shape("chl",0,0,px,-71.5,-36.5,rot=PI/2,big=14); c.drawPath(p,skia.Paint(Color4f=skia.Color4f(0,0,0,.4*a),AntiAlias=True,MaskFilter=blur(8))); b=p.getBounds(); c.drawPath(p,grad(b.left(),0,b.right(),0,(("#D52B1E",a,0),("#D52B1E",a,.40),("#FFFFFF",a,.40),("#FFFFFF",a,.72),("#1B4FC0",a,.72),("#1B4FC0",a,1)))); arrow(c,b.left(),b.bottom()+46,b.right(),b.bottom()+46,YEL,6,a,True); tag(c,"4,300 km",0,b.bottom()+62,50,YEL,a); c.restore()
        if "id" in V:      # islands fly together
            a=sm(t,AT["id"]-.35,.3)*BYE(t,W("id","finally",.42),.12)
            if a>0:
                x,y,R=V["id"]; u=sm(t,W("id","finally",-.1),.45)
                if not hasattr(s,"_isl"): F.shape("idn",0,0,1,118,-2); z=[(i,len(r)) for i,r in enumerate(F.SH["idn"])]; z.sort(key=lambda q:-q[1]); s._isl=[F.shape("idn",0,0,1.,118,-2,only=i) for i,_ in z[:130]]
                k=1120/5200.
                for i,p in enumerate(s._isl): b=p.getBounds(); cx,cy=b.centerX()*k,b.centerY()*k; c.save(); c.translate(lerp(960+cx,x,u),lerp(238+cy+6*math.sin(t*2+i),y,u)+90*math.sin(PI*u)*math.sin(i*2.4)); c.rotate(u*200*math.sin(i*1.7)); z=k*(1-.55*u); c.scale(z,z); c.translate(-b.centerX(),-b.centerY()); c.drawPath(p,P("#E8112D" if i%2 else "#FFFFFF",a)); c.drawPath(p,P("#5A0A18",.6*a,6)); c.restore()
                tag(c,"17,000 islands",1480,110,52,YEL,a*(1-u)*sm(t,W("id","Seventeen"),.3))
        for i,k in enumerate("tethys dione ariel umbriel charon iapetus oberon rhea".split()):
            if k in V: g=pop(t,s.N[k].wake+.06,.3)*BYE(t,W("au","Titania")); x,y=s.top(k); g>0 and (c.save(),c.translate(x,y-58),c.scale(g,g),c.drawCircle(0,0,36,P(CY)),text(c,str(i+1),0,17,48,"#0A1030",1,800),c.restore())
        a=sm(t,W("cn","Almost"),.25)*BYE(t,W("cn","But"))
        if a>0 and "cn" in V and "ca" in V: x0,y0=s.top("cn"); x1,y1=s.top("ca"); y=min(y0,y1)-52; arrow(c,x0,y,x1,y,YEL,6,a,True); tag(c,"almost a tie",(x0+x1)/2,y-26,46,YEL,a)
        if "ca" in V:
            u=(t-W("cn","without"))/1.9; x,y,R=V["ca"]; s.num["ca"]=size(1782.76+(1672.63-1782.76)*sm(t,W("cn","without",.25),1.3))+(" without lakes" if t>W("cn","without",.9) and t<AT["ru"] else "") if W("cn","without",.25)<t<AT["f5"]+.6 else "1,783 km"
            if 0<u<1.2:
                rg=np.random.default_rng(9)
                for i in range(90): v=u*1.25-rg.random()*.45; an=rg.uniform(-PI*.95,-PI*.05); q=rg.uniform(.7,1.3); w=rg.uniform(5,15); 0<v<1 and c.drawCircle(x+math.cos(an)*R*(1+1.1*v*q),y+math.sin(an)*R*(1+1.1*v*q)+R*1.5*v*v,w*(1-.4*v),P("#4FB4FF",.9*(1-v**3)))
            g=pop(t,W("cn","fourth"),.3)*BYE(t,AT["f5"]+.4); x,y=s.top("ca"); g>0 and (c.save(),c.translate(x,y-50),c.scale(g,g),tag(c,"4th place",0,0,50,"#FF8A80"),c.restore())
        if "ru" in V and t<AT["ru"]+.4: a=sm(t,AT["f5"],.4)*BYE(t,AT["ru"]+.35); x,y=s.top("ru"); text(c,"?",x,y+V["ru"][2]*1.28+10*math.sin(t*3.2),V["ru"][2]*.9,YEL,a,800,out=8)
        s.twin(c,"ru","pluto",t,W("ru","Just"),AT["g2"]-.1,"44 km apart")
        if "ru" in V:      # twenty Switzerlands in a row
            x,_,R=V["ru"]; r=57.3175*px; n=20; X0=x-r*n
            g=pop(t,W("g2","Switzerland",-.1),.35)*BYE(t,AT["g3"]+.02)
            if g>0: X=x; F.flag(c,F.fl("ch"),X,by-r,r*g,0,0,.2); k=r*3.4; c.drawCircle(X,by-r,r*1.9,P(YEL,g,5)); tag(c,"Switzerland",X,by-r*3.-10,38,YEL,g)
            for i in range(n):
                u=pop(t,AT["g3"]+.12+.045*i,.2)*BYE(t,AT["g4"]+.1)
                if u>0: X=X0+r*(2*i+1); F.flag(c,F.fl("ch"),X,by-r,r*u,0,0,.2)
            a=sm(t,AT["g3"]+1.0,.25)*BYE(t,AT["g4"]+.05); a>0 and arrow(c,X0,by-2*r-20,X0+2*r*n,by-2*r-20,YEL,6,a,True)
    # ---- on top: cards ----
    def over(s,c,t):
        a=sm(t,W("ls","completely"),.3)*BYE(t,W("ls","Finally",.25))
        if a>0:      # South Africa with the hole
            X,Y,w,h=560,34,640,330; panel(c,X,Y,w,h,a); cx,cy=X+w/2-70,Y+h/2+4; p=shape("zaf",cx,cy,.168,24.9,-28.6); p2=shape("lso",cx,cy,.168,24.9,-28.6); c.drawPath(p,P("#1F8A4C",a)); c.drawPath(p,P("#FFFFFF",.8*a,3)); c.drawPath(p2,P("#2F5BD0",a)); c.drawPath(p2,P("#FFFFFF",a,4)); k=1+.06*math.sin(t*6); text(c,"South Africa",cx-46,cy-22,34,"#FFFFFF",a,800,out=3); arrow(c,cx+226,cy+70,cx+94,cy+24,YEL,6,a); text(c,"Lesotho",cx+236,cy+112,40,YEL,a,800,out=3)
        a=sm(t,W("ch","sixteen"),.3)*BYE(t,W("ch","But its",.2))
        if a>0:      # sixteen pieces of land
            X,Y=730,44; panel(c,X,Y,460,292,a); n=int(min(16,max(0,(t-W("ch","sixteen"))/.055))); z=56
            for i in range(n): x,y=X+36+i%4*(z+3),Y+24+i//4*(z+3); c.drawImageRect(F.fl("lu"),skia.Rect.MakeXYWH(x,y,z,z),SP,P("#FFFFFF",a))
            text(c,"16 ×",X+370,Y+122,72,YEL,a,800); text(c,"the land",X+370,Y+172,36,"#FFFFFF",a,700)
        a=sm(t,W("c3","to be"),.3)*BYE(t,Z_("c3")+.3)
        if a>0:
            X,Y=560,40; panel(c,X,Y,800,250,a); z=62; u=sm(t,W("c3","four times"),.35); c.drawCircle(X+98,Y+165,31,P("#4FA8FF",a)); text(c,"1 × as wide",X+98,Y+232,31,"#C9D6FF",a,700); c.drawCircle(X+290,Y+134,62,P("#4FA8FF",a)); text(c,"2 × as wide",X+290,Y+232,31,"#C9D6FF",a,700); arrow(c,X+392,Y+134,X+462,Y+134,"#FFFFFF",7,a*u); [rr(c,X+490+i%2*(z+6),Y+66+i//2*(z+6),z,z,9,"#6CCB5F",a*pop(t,W("c3","four times",.12*i),.2)) for i in range(4) if t>W("c3","four times",.12*i)]; text(c,"4 ×",X+706,Y+130,70,YEL,a*u,800); text(c,"the land",X+706,Y+176,34,"#FFFFFF",a*u,700)
        s.ring(c,t,Z_("d4")+.05,1.15)
        a=sm(t,W("mn","everybody"),.3)*BYE(t,AT["ir"]+.25)
        if a>0:
            X,Y=640,36; panel(c,X,Y,640,262,a); n=int(min(60,max(0,(t-W("mn","everybody"))/.022)))
            for i in range(n): x,y=X+22+i%12*50,Y+20+i//12*36; rr(c,x,y,45,31,4,"#4FB04A" if (i%12+i//12)%2 else "#5FC257",a); c.drawRect(skia.Rect.MakeXYWH(x+3,y+3,39,25),P("#FFFFFF",.85*a,1.4)); c.drawLine(x+22.5,y+3,x+22.5,y+28,P("#FFFFFF",.85*a,1.4)); c.drawCircle(x+22.5,y+15.5,5,P("#FFFFFF",.85*a,1.4))
            person(c,X+320,Y+128,82,t*3); text(c,"60 soccer fields for every person",X+320,Y+238,35,YEL,a,800)
        a=sm(t,W("gl","maps"),.3)*BYE(t,AT["cd"]+.2)
        if a>0:      # Greenland on a Mercator map, then at its real size
            X,Y,w,h=520,18,880,330; panel(c,X,Y,w,h,a); u=sm(t,W("gl","As a planet"),.9); k=150
            if not hasattr(s,"_af"): F.shape("zaf",0,0,1,0,0); NO="fra chl idn grl iot shn myt reu syc mus cpv com esp prt gbr irl bel nld lux deu che ita aut dnk cze pol swe nor hrv svn hun svk bih srb aus".split(); AFR=[q for q in F.SH if q not in NO and not q.endswith("_holes")]; s._af=[F.shape(q,0,0,k,merc=True) for q in AFR]; s._gl=F.shape("grl",0,0,k,merc=True); s._gt=F.shape("grl",0,0,k/6371.,-41.,72.)
            c.save(); c.translate(X+560,Y+170); [c.drawPath(p,P("#E0A94B",a)) for p in s._af]; text(c,"Africa",46,-22,40,"#FFFFFF",a,800,out=3); c.restore(); b=s._gl.getBounds(); c.save(); c.translate(X+220,Y+h/2-22)
            if u<1: q=(1-.0*u); c.save(); c.scale(1-.73*u,1-.73*u); c.translate(-b.centerX(),-b.centerY()); c.drawPath(s._gl,P("#F4F8FF",a)); c.restore()
            else: g=s._gt.getBounds(); c.save(); c.translate(-g.centerX(),-g.centerY()); c.drawPath(s._gt,P("#F4F8FF",a)); c.restore()
            text(c,"Greenland",0,(158 if u<.5 else 84),40,"#FFFFFF",a,800,out=3); c.restore(); text(c,"on many maps" if u<.5 else "real size",X+w-26,Y+h-24,40,YEL,a*abs(1-2*u),800,"r")
        a=sm(t,W("g1","your gut"),.25)*BYE(t,AT["g2"]-.1)
        if a>0: g=pop(t,W("g1","your gut"),.35); c.save(); c.translate(960,150); c.scale(g,g); tag(c,"Gut: right      ",0,24,78,"#6CF0B0",a); c.drawPath(skia.Path().moveTo(172,2).lineTo(200,30).lineTo(254,-36),P("#6CF0B0",a,15)); c.restore()
        a=sm(t,W("g2","four hundred"),.3)*BYE(t,AT["g4"]-.1)
        if a>0:
            u=t>AT["g3"]; w_=t>W("g3","Because"); two=t>W("g2","How many"); tag(c,"20 × 20 = 400 × the land" if w_ else "400 × the land",lerp(960,560,sm(t,W("g2","How many"),.3)),100,58,YEL if w_ and t<W("g3","Because")+.4 else "#FFFFFF",a); b=sm(t,W("g2","How many"),.25)*a; b>0 and tag(c,"? × as wide" if not u else "20 × as wide",1390,100,58,YEL,b)
        s.ring(c,t,Z_("g2")+.05,1.45,1745,100,56)
