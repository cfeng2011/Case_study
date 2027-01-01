"""x10, part 3b: round 3 (sandwiches, Spain, Saudi Arabia), the question, round 4 continent by continent"""
from scenes10a import *
SAND={"np":("cn","in"),"bt":("cn","in"),"mn":("ru","cn"),"md":("ua","ro"),"li":("at","ch"),"ad":("fr","es"),"uy":("br","ar"),"mx":("bz","gt"),"ma":("es","dz"),"nl":("de","be"),"se":("fi","no")}
for q_,(a_,b_) in SAND.items(): assert {a_,b_}=={x for x in neigh.NB[q_] if neigh.RND[x]>(2,9)},q_      # exactly these two are left at the beginning of round 3
SW1=[("np",W("c2","Nepal",-.04)),("bt",W("c2","Bhutan",-.04)),("mn",W("c2","Mongolia",-.04)),("md",W("c2","Moldova",-.04)),("li",W("c2","Liech",-.04)),("ad",W("c2","Andorra",-.04))]; SW2=[("uy",W("c3","Uruguay",-.04)),("mx",W("c3","Mexico",-.04)),("ma",W("c3","Morocco",-.04)),("nl",W("c3","The Neth",-.04)),("se",W("c3","Sweden",-.04))]; BITE=W("c3","Twenty",-.10)
DSP=DG.copy(); DSP[IX9["pt"]]=W("c5","Portugal",.45); DSP[IX9["ad"]]=W("c5","Andorra",.45); DSP[IX9["ma"]]=W("c5","Morocco",.45)
DSA=DG.copy(); [DSA.__setitem__(IX9[c_],W("c6","Now",-.25)+.16*n) for n,c_ in enumerate(("kw","qa","ae","ye","om"))]
DBR=DG.copy(); DFR=DG.copy()
V["spain"]=Glide([(st("spain")[0]-.3,-3.5,39.5,2100),(Z_("c5")-.4,-3.5,39.5,2400),(st("spain")[1]+.3,-3.5,39.5,2400)],.3); V["saudi"]=Glide([(st("saudi")[0]-.3,45,24,1500),(Z_("c6"),45,24,1750),(Z_("c6")+1.2,40,20,520),(Z_("c7")+1,60,15,470)],.3)
V["q"]=Glide([(st("quiz","q")[0]-.5,20,20,470),(W("d2","In round",0.),80,20,470)],.4)
k="e2"; V["sam"]=Glide([(st("sam")[0]-.3,-62,-10,560),(Z_("e1"),-64,-20,900),(W(k,"Gone",.3),-69,-20,960),(W(k,"Colombia"),-66,0,1060),(W(k,"Paraguay"),-58,-12,980),(W(k,"Argentina"),-64,-26,960),(W(k,"Peru"),-68,-16,980),(Z_(k)+.6,-60,-14,960)],.28)
V["guiana"]=Glide([(st("guiana")[0]-.3,-28,26,620),(Z_("e5"),-28,26,640),(W("e6","But French",.2),-28,26,660),(W("e6","right next",-.1),-52.5,3.6,5200),(W("e6","Brazil!"),-52.5,3.2,5600),(Z_("e6"),-52.5,3.2,5600),(AT["e7"]+.6,-57,-12,900),(Z_("e7")+1,-57,-14,960)],.28)
k="f1"; V["asia"]=Glide([(st("asia")[0]-.3,85,24,760),(W(k,"India"),84,22,1000),(W(k,"Gone",.35),84,21,1060),(W(k,"Vietnam"),103,17,1350),(W(k,"Laos",.30),98,21,1200),(W(k,"Iraq",-.05),43,33,1500),(Z_(k)+.8,43,33,1300)],.20)
k="g2"; V["europe"]=Glide([(st("europe")[0]-.3,14,50,1150),(Z_("g1"),12,49.5,1380),(W(k,"Belgium"),8,50,1500),(W(k,"Latvia"),22,54,1450),(W(k,"Greece"),22,43,1500),(Z_(k)+.3,16,46,1450),(W("g4","France"),5,46.5,1500),(Z_("g5"),8,46.5,1500),(W("g6","Hungary"),14,46.5,1550),(Z_("g10"),17,49,1500),(Z_("g10")+1,14,50,1100)],.30)
k="h1"; V["africa"]=Glide([(st("africa")[0]-.3,15,5,620),(W(k,"Ghana"),8,8,860),(W(k,"Egypt"),22,18,880),(W(k,"Nigeria"),16,12,880),(W(k,"Kenya"),26,6,880),(W(k,"Sudan"),24,8,900),(W(k,"Tanzania"),26,0,900),(W(k,"DR Congo"),22,-6,900),(W(k,"South Africa"),22,-16,900),(Z_(k)+.3,22,-18,940),(W("h2","Botswana"),23.5,-22.5,1750),(AT["h5"],23.5,-22.3,1900),(Z_("h5")+.6,20,0,700)],.25)
SA_=[c_ for c_ in neigh.C if c_ in "ar bo br cl co gy py pe sr ve".split()]; AS_="kh in th vn ps il jo la mm pk iq sy".split(); EU_=[c_ for c_ in neigh.C if KR[c_]==4 and c_ not in AF and c_ not in SA_ and c_ not in AS_]; assert len(SA_)==10 and len(AS_)==12 and len(EU_)==25 and sum(KR[c_]==4 for c_ in neigh.C)==85
def cover(im,x,y,w,h):
    """the part of a flag that fills w x h"""
    iw,ih=im.width(),im.height(); k=min(iw/w,ih/h); return skia.Rect.MakeXYWH((iw-w*k)/2,(ih-h*k)/2,w*k,h*k)
class SceneB(SceneA):
    def bun(s,c,i,w,h,top,nm,sz):
        """half of a roll in the colors of a flag; its flat side at y=0"""
        p=skia.Path()
        if top: p.moveTo(-w/2,0).lineTo(-w/2,-h*.30).cubicTo(-w/2,-h*1.06,-w*.28,-h*1.12,0,-h*1.12).cubicTo(w*.28,-h*1.12,w/2,-h*1.06,w/2,-h*.30).lineTo(w/2,0).close()
        else: p.moveTo(-w/2,0).lineTo(w/2,0).lineTo(w/2,h*.45).cubicTo(w/2,h*.9,w*.42,h,w*.30,h).lineTo(-w*.30,h).cubicTo(-w*.42,h,-w/2,h*.9,-w/2,h*.45).close()
        b=p.getBounds(); im=None if i is None else fl9(i); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); c.drawPaint(P("#E9A550",1)) if im is None else c.drawImageRect(im,cover(im,0,0,b.width(),b.height()),b,SP,None,skia.Canvas.kFast_SrcRectConstraint); c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,b.top()),(0,b.bottom())],[0x55FFFFFF,0x00FFFFFF,0x66201008],[0,.45,1]))); c.restore(); c.drawPath(p,P("#2A1608",.75,4))
        if top: [c.drawOval(skia.Rect.MakeXYWH(w*X-9,-h*Y-4,18,9),P("#FFF6DC",.95)) for X,Y in((-.30,.86),(-.14,.98),(.04,1.00),(.20,.94),(.33,.80),(-.05,.84),(.13,.80))]
        text(c,nm,0,(-h*.50 if top else h*.55)+sz*.36,fit(nm,sz,900,w*.84),"#FFFFFF",1,900,out=sz*.20)
    def sandwich(s,c,q,x,y,w,t,T,out):
        """the country q between its last two neighbors; at second out the filling is gone"""
        z=pop(t,T,.20,.3)
        if z<=0: return
        a,b=SAND[q]; i=IX9[q]; g=ease((t-out)/.16); h=w*.30; mid=w*.19*(1-g); c.save(); c.translate(x,y); c.scale(z,z); c.rotate(1.5*math.sin(t*3+x)); c.save(); c.translate(0,-mid/2); s.bun(c,IX9[a],w,h,True,UP9[IX9[a]],w*.105); c.restore(); c.save(); c.translate(0,mid/2); s.bun(c,IX9[b],w,h*.72,False,UP9[IX9[b]],w*.105); c.restore()
        if g<1: p=skia.Path(); p.moveTo(-w*.55,mid*.30); [p.quadTo(-w*.55+w*1.1*(j+.5)/9,mid*.30+(16 if j%2 else 2),-w*.55+w*1.1*(j+1)/9,mid*.30) for j in range(9)]; p.lineTo(w*.53,-mid*.1).lineTo(-w*.53,-mid*.1).close(); c.drawPath(p,P("#58C44A")); r=skia.Rect.MakeXYWH(-w*.53,-mid*.50,w*1.06,mid*.78); rr_=skia.RRect.MakeRectXY(r,mid*.30,mid*.30); c.save(); c.clipRRect(rr_,skia.ClipOp.kIntersect,True); im=fl9(i); c.drawImageRect(im,cover(im,0,0,r.width(),r.height()),r,SP,None,skia.Canvas.kFast_SrcRectConstraint); c.restore(); c.drawRRect(rr_,P("#FFFFFF",.95,4)); text(c,UP9[i],0,-mid*.11+w*.045,fit(UP9[i],w*.135,900,w*.96),"#FFFFFF",1,900,out=w*.030)
        c.restore()
    def you_burger(s,c,x,y,w,t,T,out):
        """a roll that shows the rule: country 1, YOU, country 2"""
        z=pop(t,T,.24,.3)*(1-ease((t-out)/.14))
        if z<=.01: return
        h=w*.30; mid=w*.19; c.save(); c.translate(x,y); c.scale(z,z); c.rotate(1.5*math.sin(t*3)); c.save(); c.translate(0,-mid/2-8*abs(math.sin((t-T)*5))); s.bun(c,None,w,h,True,"COUNTRY 1",w*.115); c.restore(); c.save(); c.translate(0,mid/2); s.bun(c,None,w,h*.72,False,"COUNTRY 2",w*.115); c.restore()
        p=skia.Path(); p.moveTo(-w*.55,mid*.30); [p.quadTo(-w*.55+w*1.1*(j+.5)/9,mid*.30+(30 if j%2 else 4),-w*.55+w*1.1*(j+1)/9,mid*.30) for j in range(9)]; p.lineTo(w*.53,-mid*.1).lineTo(-w*.53,-mid*.1).close(); c.drawPath(p,P("#58C44A")); rr(c,-w*.53,-mid*.50,w*1.06,mid*.78,mid*.30,RED); rr(c,-w*.53,-mid*.50,w*1.06,mid*.78,mid*.30,"#FFFFFF",.95,7); text(c,"YOU",0,-mid*.11+w*.062,w*.17,"#FFFFFF",1,900,out=w*.030); c.restore()
    def do_two(s,c,t,a,b,al_):
        q=W("c2","That's",-.05); n2=AT["c3"]-.12; big(c,"STUCK BETWEEN TWO COUNTRIES",800,78,80,t,q,b,GOLD,out=10); R=100.
        for L,T0,T1 in((SW1,q,n2),(SW2,n2,b+1)):
            if not T0<=t<T1: continue
            for j,(k,T) in enumerate(L):
                x,y=250+430*(j%3),330+330*(j//3)+(0 if L is SW1 else 0); out=n2-.55+.05*j if L is SW1 else BITE+.05*j; s.sandwich(c,k,x,y,330,t,T,out); u=(t-out)/.34
                if 0<u<1: e=u*u; X,Y=x+(1640-x)*e,y+(240-y)*e-60*math.sin(PI*e); small(c,IX9[k],X,Y,46*(1-.35*e),6*e)
        s.you_burger(c,690,560,660,t,W("c2","everybody",-.05),SW1[0][1]-.12); O=[IX9[c_] for c_ in wave(3,1)]; ar=[BITE+.30+.045*n for n in range(29)]
        for n,i in enumerate(O):
            u=(t-BITE-.02-.045*n)/.42
            if 0<u<1: rg=np.random.default_rng(i); x,y=rg.uniform(-60,500),1120; e=u*u*(1.5-.5*u); small(c,i,x+(1640-x)*e,y+(240-y)*e-200*math.sin(PI*e),44*(1-.3*e),8*e)
        g=.9*min(1.,max(0.,(t-BITE+.15)/.2))*min(1.,max(0.,(BITE+1.75-t)/.2)); bob(c,1640,230,112,t,look=(-.8,-.4),say=lips(t,"B"),gulp=max(g,.8*max(bump(t-(n2-.55+.05*j+.34),.25,.15) for j in range(6))),brow=.5*g,lid=.1); s.hud_low(c,t); t>=BITE and big(c,"29 IN ONE BITE!",1560,480,70,t,BITE+.05,b,RED,out=10,rot=-3); s.callout(c,t,"c1",3)
    def hud_low(s,c,t):
        """the counter on the right when the pictures need the left side"""
        L=left(t); j=int(np.searchsorted(DS,t,side="right")); z=1+.10*math.exp(-(t-DS[j-1])*10); panel(c,1440,620,400,400,1.,34); text(c,f"ROUND {RNO(t)}",1640,690,56,"#FFFFFF",1,900); c.save(); c.translate(1640,820); c.scale(z,z); text(c,str(L),0,54,150,GOLD,1,900); c.restore(); text(c,"LEFT",1640,930,52,"#FFFFFF",1,800); text(c,f"YOU NEED {need(t)}",1640,988,40,"#C9D4FF",1,800)
    def do_spain(s,c,t,a,b,al_):
        s.fall(c,t,V["spain"],s.order("sp",["es"]),"",("es",),board=False,tags=False,floor={"es":50.,"fr":34.}); s.card(c,t,"es",1290,360,600,600,W("c4","Spain",-.05),b+.2,k=3,D=DSP,order=("pt","ad","ma","fr"),sub="4 NEIGHBORS AT THE START"); O=[IX9["es"]]; s.tags(c,t,O,V["spain"],loud=("es",),tofly=False,f1=80.)
    def do_saudi(s,c,t,a,b,al_):
        s.fall(c,t,V["saudi"],s.order("sd",["sa"]),"",("sa",),board=False,tags=False,floor={"sa":50.}); u=Z_("c6")+.45; s.card(c,t,"sa",1290,360,600,690,AT["c6"]-.05,u,k=3,D=DSA,sub="7 NEIGHBORS AT THE START"); s.tags(c,t,[IX9["sa"]],V["saudi"],loud=("sa",),tofly=False,f1=80.); big(c,"98 LEFT",1590,640,150,t,W("c7","Ninety",-.05),b,GOLD,out=14)
    def quiz_q(s,c,t,a,b):
        q=W("d2","In round",-.15); cam=V["q"]
        if t<q: M,R=cam.M(t),cam.R(t); s.world(c,t,M,960,560,R,s.ground(t,None)); big(c,"98 LEFT",960,110,120,t,a+.05,q,GOLD,out=14); s.duo(c,t,210.,470.,1075.,330.,False); s.says(c,t,300.,660.,50,16); s.bob_(c,t,x=1650.,y=300.,R=100.); return
        s.quiz(c,t,q,b,"d2",[("YOU NEED 4 NEIGHBORS","In round"),("HOW MANY ARE LEFT?","How many")],("75","45","13"),("A: sev","B: forty","Or C"),2,"q","d3"); s.duo(c,t,1510.,1750.,1060.,260.); s.says(c,t,1560.,745.,42,14,-1); s.bob_(c,t,x=1640.,y=250.,R=100.); big(c,"SLOW MOTION",960,540,190,t,W("d5","slow",-.05),b+.1,CYAN,out=20,rot=-4)
    # --- round 4 --------------------------------------------------------------------------------------------------
    def do_sam(s,c,t,a,b,al_): s.fall(c,t,V["sam"],s.order("sam",SA_),"SOUTH AMERICA",("cl","co","ve","py","ar","pe","bo"),floor={"br":40.}); s.callout(c,t,"e1",4)
    def quiz_sam(s,c,t,a,b):
        R_=[s.fitcut(IX9[k],330,240) for k in("ec","fr","uy")]
        def pic(c,t,j,f): s.drawcut(c,IX9[("ec","fr","uy")[j]],R_[j],0,-12,1.,f)
        s.quiz(c,t,a,b,"e3",[("WHO IS BRAZIL'S","Now Brazil"),("LAST NEIGHBOR?","But only")],("ECUADOR","FRANCE","URUGUAY"),("A: Ecuador","B: France","Or C"),1,"sam","e4",pic=pic); s.duo(c,t,1510.,1750.,1060.,260.); s.bob_(c,t,x=1640.,y=250.,R=100.)
    def do_guiana(s,c,t,a,b,al_):
        cam=V["guiana"]; M,R=cam.M(t),cam.R(t); fr,br=IX9["fr"],IX9["br"]; cn=count(t); g=s.ground(t,None,4,1. if t>AT["e7"] else 0.,cn); e=1-ease((t-AT["e7"]+.1)/.4); g.dim(.58*e,[fr,br]); big_=t<W("e6","right next",.3); cx=960 if t<AT["e7"]-.1 else 960+(GX-960)*ease((t-AT["e7"]+.1)/.5); s.world(c,t,M,cx,GY+20,R,g); p0,p1=ll(2.4,47.2),ll(-53.1,3.9); A=spot(M,cx,GY+20,R,p0); B=spot(M,cx,GY+20,R,p1)
        u=ease((t-W("e5","That's",-.1))/.7)
        if u>0 and R<1500 and t<AT["e7"]-.2:
            L=Line(np.cross(p0,p1),lola(p0)); w=math.acos(float(p0@p1)); q=trace(M,cx,GY+20,R,L,0.,w*u); pa=P(GOLD,1,9); pa.setPathEffect(skia.DashPathEffect.Make([22,16],-t*70)); c.drawPath(q,P("#0A1030",.6,17)); c.drawPath(q,pa); tag(c,"FRANCE",A[0]+30,A[1]-66,44,"#FFFFFF"); u>.95 and tag(c,"FRENCH GUIANA = FRANCE",B[0]-20,B[1]+66,40,GOLD if t>W("e6","is part",-.1) else "#FFFFFF"); ringmark(c,A[0],A[1],38,t); u>.95 and ringmark(c,B[0],B[1],26,t)
        if R>2500 and t<AT["e7"]: x,y,_=spot(M,cx,GY+20,R,ll(-53.15,4.0)); text(c,"FRANCE",x,y+20,72,"#FFFFFF",1,900,out=14); x,y,_=spot(M,cx,GY+20,R,ll(-52.6,.9)); text(c,"BRAZIL",x,y+20,92,"#FFFFFF",1,900,out=16)
        k="e6"
        for w,nm,km,y,col in(("with Spain","SPAIN",623,900,"#9FB0FF"),("with Brazil","BRAZIL",730,800,GREEN)):
            T=W(k,w,-.05)
            if T<=t<AT["e7"]-.1: q=ease((t-T)/.45); x0=1330; W_=km*.62*q; panel(c,x0-190,y-44,760,88,1.,24,ba=.9); text(c,nm,x0-20,y+15,42,"#FFFFFF",1,900,"r"); rr(c,x0,y-28,W_,56,12,col,1.); text(c,f"{int(km*q)} km",x0+W_-14,y+15,40,INK,1 if W_>150 else 0,900,"r")
        big(c,"FRANCE'S LONGEST BORDER",1520,706,54,t,W(k,"France's longest",-.05),AT["e7"]-.1,GOLD,out=10)
        if t>=AT["e7"]-.1: s.badges(c,t,M,cx,GY+20,R,4,None,cn,floor={"br":46.}); s.eat(c,t,cam,cx,GY+20); s.tags(c,t,[br],cam,cx,GY+20,loud=("br",),tofly=False,f1=84.); t>W("e7","Except",-.1) and ringmark(c,*spot(M,cx,GY+20,R,p1)[:2],26,t); big(c,"SOUTH AMERICA: EMPTY",740,90,80,t,W("e7","South America",-.05),b,RED,out=12)
        s.bob_(c,t); s.duo(c,t); s.says(c,t); t>=AT["e7"]-.1 and s.hud(c,t) if t<W("e7","South America",-.05) else None
    def do_asia(s,c,t,a,b,al_): s.fall(c,t,V["asia"],s.order("as",AS_),"ASIA",("in","vn","th","la","iq"),floor={"in":44.})
    def do_europe(s,c,t,a,b,al_):
        q0,q1=W("g4","It had",-.1),Z_("g5")+.15; f=q0<=t<q1; s.fall(c,t,V["europe"],s.order("eu",EU_),"EUROPE",("be","lv","gr","bg","hr","fr","it","ch","hu","at","ua","de","pl","cz","sk"),board=not f,floor={"fr":36.,"de":36.}); f and s.card(c,t,"fr",1290,360,600,690,q0+.02,q1,k=4)
        if f and t>W("g4","Brazil",-.1): tag(c,"BRAZIL!",1100,300,60,RED)
        big(c,"FROM PORTUGAL TO UKRAINE: EMPTY",650,284,62,t,W("g10","From",-.05),b,RED,out=12)
    def do_africa(s,c,t,a,b,al_):
        q0=W("h2","Botswana",-.05); f=t>=q0; s.fall(c,t,V["africa"],s.order("af",sorted(AF)),"AFRICA",[x[1] for x in HW_],board=not f,floor={"bw":60. if t>W("h2","one single") else 0.}); f and s.card(c,t,"bw",1290,360,600,560,q0,b+.2,k=4); f and s.tags(c,t,[IX9["bw"]],V["africa"],loud=("bw",),tofly=False,f1=84.)
        big(c,"AFRICA FIGHTS THE LONGEST",1000,84,70,t,AT["h1"]+.5,W("h1","Ghana",-.1),GOLD,out=10)
