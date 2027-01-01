"""x18, second part: thirteen rounds and the two questions"""
from scenes18a import *
class SceneB(SceneA):
    def do_c1(s,c,t,a,b):
        def more(c,t,r,xe,y,R): s.facts(c,t,20,236,440,[(W("c3","Vatican",-.1),"va","VATICAN",km2(AREA["va"]),"#FFFFFF"),(W("c3","Monaco",-.1),"mc","MONACO",km2(AREA["mc"]),"#FFFFFF"),(W("c3","together",-.1),0,"THE PARK",km2(TH[0][3]),GOLD)],r.bonk-.1,34)
        s.round(c,t,0,more)
    def do_c2(s,c,t,a,b):
        def more(c,t,r,xe,y,R): s.facts(c,t,20,236,440,[(W("d3","San",-.1),"sm","SINCE THE YEAR","301","#FFFFFF"),(W("d3","Eaten",-.1),1,"SINCE THE YEAR","1971",GOLD)],b,36)
        s.round(c,t,1,more)
    def do_c3(s,c,t,a,b):
        def more(c,t,r,xe,y,R): s.facts(c,t,20,236,470,[(W("e3","seagrass",-.1),2,"ONE PLANT","200 km²",GOLD),(W("e3","copying",-.1),2,"ITS AGE","4,500 YEARS","#FFFFFF")],b,36)
        s.round(c,t,2,more)
    def do_c4(s,c,t,a,b):
        q0=W("f4","The plan",-.1); q1=s.DE["sg"]; z=W("f7","Sixty",-.1)
        def more(c,t,r,xe,y,R):
            s.facts(c,t,20,236,470,[(q0,"sg","PLAN FOR 2030",km2(766),"#FFFFFF"),(W("f4","The airport",-.1),3,"THE AIRPORT",km2(776),GOLD)],q1+.9,34); s.facts(c,t,20,236,470,[(W("f6","By",-.1),"bh","BAHRAIN","787 km²",GREEN),(W("f6","By",.15),3,"THE AIRPORT","776 km²",GOLD)],W("f7","Bahrain",-.1),34); s.facts(c,t,20,236,470,[(W("f7","builds",-.1),"bh","TODAY","787 km²",GREEN),(W("f7","this",-.1),3,"THE AIRPORT","776 km²",GOLD),(z,"bh","IN 1964","663 km²",RED)],b,34)
        s.round(c,t,3,more)
    def do_c5(s,c,t,a,b): s.round(c,t,4)
    def do_c6(s,c,t,a,b):
        m=W("h4","melt",-.25)
        def more(c,t,r,xe,y,R):
            if t>m:
                u=ease((t-m)/2.2); c.drawOval(skia.Rect.MakeLTRB(xe-R*(.5+1.0*u),G-3,xe+R*(.5+.75*u),G+20*u+6),P("#3FA9E8",.85)); c.drawOval(skia.Rect.MakeLTRB(xe-R*(.3+.8*u),G+1,xe+R*(.1+.3*u),G+9*u+3),P("#C9F0FF",.7))
                for i,(x,v,ph) in enumerate(rnd(611,9,(-.8,.8),(.7,1.3),(0,1))): z=((t-m)*1.2*v+ph)%1; X=xe+x*R; Y=y+R*(.45+.3*abs(x))+z*z*150; Y<G and c.drawPath(skia.Path().moveTo(X,Y-13).quadTo(X+9,Y+3,X,Y+7).quadTo(X-9,Y+3,X,Y-13).close(),P("#7FD4FF",1))
        mel=ease((t-m)/2.2) if t>m else 0.; s.round(c,t,5,more,eater=dict(sy=1-.10*mel,sx=1+.05*mel,look=(.2,-.5)) if mel>0 else {})
        t>W("h3","Stay",-.1) and t<s.RUN[5].ch[0][0]-.4 and s.hot(c,t)
    def hot(s,c,t):
        """the sun burns over Jamaica"""
        r=s.RUN[5]; C,px=r.view(t); x=EX+(r.x["jm"]-C)*px; R=r.r["jm"]*px
        if x-R>1900: return
        y=G-2*R-96; u=pop(t,W("h3","hot",-.15),.25,.3); u>0 and ([ln(c,x+48*u*math.cos(w+t),y+48*u*math.sin(w+t),x+66*u*math.cos(w+t),y+66*u*math.sin(w+t),GOLD,8) for w in [i*PI/5 for i in range(10)]],c.drawCircle(x,y,38*u,P("#FFD95A")),c.drawCircle(x,y,38*u,P("#F29A1F",1,5)))
    # --- the city --------------------------------------------------------------------------------------------------------------
    def q7(s,c,t,a,b):
        rays(c,t,690,480,"#1B1650","#241D66"); c.drawCircle(1620,600,330,rg_(1620,600,330,"#8E6BFF","#3C2E9A","#1F1959")); s.quiz(c,t,a,b,"i1",[("HOW MANY COUNTRIES","How many"),("CAN ONE CITY EAT?","can one")],("6","16","46"),("six","sixteen","forty"),2,"quiz","j1"); sil(c,6,1620,640-20*abs(math.sin(t*2.2)),205,t); big(c,"ROUND 7",1620,980,64,t,a+.1,b,GOLD,out=13); big(c,"ONE CITY",1620,1040 if False else 905,70,t,W("i1","only one",-.1),b,"#FFFFFF",out=14)
    def do_quiz(s,c,t,a,b): s.q7(c,t,a,b+9)
    def do_c7(s,c,t,a,b):
        z=s.RUN[6].t0
        if t<z: s.q7(c,t,TS["quiz"],z+1.); return
        def more(c,t,r,xe,y,R):
            s.facts(c,t,20,236,470,[(W("j1","On paper",-.1),6,"ITS PEOPLE","32 MILLION",GOLD)],W("j2","Next",.3),36); s.facts(c,t,20,236,470,[(W("j3","It's",-.1),"at","AUSTRIA",km2(AREA["at"]),GREEN),(W("j3","only",.1),6,"THE CITY",km2(TH[6][3]),GOLD)],W("j4","Denmark",-.05),34)
        s.round(c,t,6,more)
    def do_c8(s,c,t,a,b):
        def more(c,t,r,xe,y,R): s.facts(c,t,20,236,478,[(W("k4","No",-.1),7,"TEXAS",km2(TH[7][3]),GOLD),(W("k4","European",-.1),"fr","EU, THE BIGGEST",km2(AREA["fr"]),"#FFFFFF")],b,34)
        s.round(c,t,7,more)
    def do_c9(s,c,t,a,b):
        def more(c,t,r,xe,y,R):
            s.facts(c,t,20,236,470,[(W("l1","about",-.1),8,"ITS PEOPLE","ABOUT 40",GOLD)],r.ch[0][0]-.3,36); s.facts(c,t,20,236,470,[(W("l2","Nigeria",-.1),"ng","PEOPLE","242,000,000","#FFFFFF"),(W("l2","Eaten",-.1),8,"PEOPLE","40",GOLD)],r.bonk-.1,36); s.facts(c,t,20,236,478,[(W("l3","by",-.1),"eg","EGYPT",km2(AREA["eg"]),GREEN),(W("l3","by",.1),8,"THE PARK",km2(TH[8][3]),GOLD)],b,34)
        s.round(c,t,8,more)
    def do_c10(s,c,t,a,b):
        def more(c,t,r,xe,y,R): s.facts(c,t,20,214,490,[(W("m4","Most",-.1),"sa","WEBSITES","2,149,690 km²",RED),(W("m4","Greenland",-.1),9,"GREENLAND",km2(TH[9][3]),GOLD),(W("m4","the United",-.1),"sa","THE UN",km2(AREA["sa"]),GREEN)],b,32)
        s.round(c,t,9,more)
    # --- twelve left -----------------------------------------------------------------------------------------------------------
    def do_vote(s,c,t,a,b):
        rays(c,t,960,700,"#1A1046","#23175C"); c.drawRect(skia.Rect.MakeLTRB(0,760,1920,1080),lg(0,760,0,1080,"#41289A","#170C3C")); big(c,"12 COUNTRIES LEFT",960,84,104,t,a+.05,b,"#FFFFFF",out=17); big(c,"WHO WILL BE THE LAST ONE?",960,196,70,t,W("v1","Which",-.1),b,GOLD,out=14); L=ROW[-12:]; k=1846/(2*sum(RK[q] for q in L)*1.02); x=36.
        for j,q in enumerate(L):
            R=RK[q]*k; x+=R*1.02; z=pop(t,a+.25+.07*j,.25,.2)
            if z>0: pk=s.pick(t); me=pk and pk[1]==q and t>W("v2","India"); y=760-R*z-(.18*R*abs(math.sin(t*6+j)) if me or(ask("vote")[0]<t<ask("vote")[1]) else 0); me and c.drawCircle(x,y,R+9,P(GOLD,1,8)); ball(c,IX9[q],x,y,R*z,t,mood=.9,look=(.6*math.sin(t*.9+j),.2)); nm=NM18[q]; big_=R>78; (text(c,nm,x,760-2*R-16-.18*R,min(30.,1.96*R/(tw(nm,100,800)/100)),"#FFFFFF",min(1.,z),800,out=6) if big_ else (c.save(),c.translate(x+4,760-2*R-16-.18*R),c.rotate(-42),text(c,nm,tw(nm,26,800)/2,8,26,"#FFFFFF",min(1.,z),800,out=6),c.restore()))
            x+=R*1.02
        p,q_=ask("vote"); ring(c,t,p,q_,960,400,74); s.talk(c,t)
    def do_c11(s,c,t,a,b):
        def more(c,t,r,xe,y,R): s.facts(c,t,20,236,478,[(W("n3","Almost",-.1),"in","PEOPLE","1,476,000,000","#FFFFFF")],W("n4","Okay",-.1),36); s.facts(c,t,20,236,478,[(W("n4","The Amazon",-.1),"br","60% OF THE FOREST IS IN","BRAZIL",GOLD)],b,34)
        s.round(c,t,10,more)
    def do_c12(s,c,t,a,b):
        def more(c,t,r,xe,y,R): z=W("o4","Only",-.1); s.facts(c,t,20,214,478,[(z+.18*i,q,NM18[q],km2(AREA[q]),"#FFFFFF") for i,q in enumerate(("ru","ca","us","cn"))]+[(W("o4","this",-.1),11,"THE SAHARA",km2(TH[11][3]),GOLD)],b,30)
        s.round(c,t,11,more)
    def do_c13(s,c,t,a,b):
        z=W("p2","Russia",-.05); z2=W("p3","Wait",-.1); r=s.RUN[12]
        def more(c,t,r,xe,y,R):
            C,px=r.view(t); x=EX+(r.x["ru"]-C)*px; Rr=r.r["ru"]*px
            if z<t: k=pop(t,W("p2","wins",-.15),.3,.4); k>0 and crown(c,x,G-2*Rr-6,170*k,1.,5*math.sin(t*3)); confetti(c,t,W("p2","wins",-.1),1. if t<z2 else max(0.,1-(t-z2)/.5)); big(c,"RUSSIA WINS!",1290,330,96,t,W("p2","wins",-.1),z2,GOLD,out=17,rot=-4); big(c,"ROUND 14?",1290,330,104,t,W("p3","fourteen",-.15),b,"#FFFFFF",out=18,rot=-3)
        s.round(c,t,12,more,hide=())
