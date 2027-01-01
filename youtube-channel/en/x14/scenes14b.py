"""x14, part 3: moons, suns, stars, orange, white, blue, red; the last flag and the bill"""
from scenes14a import *
BRS=json.load(open(H14+"/brstars.json")); PEN=[(0,0),(392,243),(146,243),(376,478),(0,478)]
def egg(c,x,y,r,k,t):
    """the white of an egg around a round sun"""
    if k<=.02: return
    p=skia.Path(); n=10; Q=[(r*k*q*(1+.02*math.sin(t*4+i))*math.cos(i*math.tau/n),r*k*q*(1+.02*math.sin(t*4+i))*math.sin(i*math.tau/n)) for i,q in enumerate((1.62,1.45,1.70,1.40,1.60,1.50,1.72,1.42,1.58,1.47))]; m=[((Q[i][0]+Q[i-1][0])/2,(Q[i][1]+Q[i-1][1])/2) for i in range(n)]; p.moveTo(*m[0]); [p.quadTo(*Q[i],*m[(i+1)%n]) for i in range(n)]; p.close(); c.save(); c.translate(x,y); h=skia.Path(p); h.addCircle(0,0,r*.985); h.setFillType(skia.PathFillType.kEvenOdd); sh=skia.Paint(Color4f=skia.Color4f(0,0,.05,.35),AntiAlias=True,MaskFilter=blur(12)); c.save(); c.translate(6,12); c.drawPath(h,sh); c.restore(); c.drawPath(h,rg_(0,0,r*1.7,("#FFFFFF",0),("#FFFFFF",.75),("#DCE4F4",1))); c.drawPath(h,P("#7A4A1E",.85,5)); c.drawOval(skia.Rect.MakeXYWH(-r*.55,-r*.66,r*.46,r*.28),P("#FFFFFF",.60)); c.restore()
class SceneB(SceneA):
    def grid6(s,c,t,I,t1,rows,w,rings={},ys=None,badge=None,gapx=424):
        """flags side by side in rows, each at its word: I = [(flag, second)]"""
        o={}; j=0
        for r,n in enumerate(rows):
            for q in range(n):
                f,t0=I[j]; j+=1; X=685+(q-(n-1)/2)*gapx; Y=ys[r]
                if not t0<=t<t1+.16: continue
                k=pop(t,t0,.22,.3)*(1-ease((t-t1)/.16)); cloth(c,f,X,Y,w*k,t+j,.020); nm=UP9[IX9[f]]; s.lab(c,nm,X,Y+w*.375+38,fit(nm,44,900,w*1.06),"#FFFFFF",k); o[f]=(X,Y,w*k)
                if f in rings: cx,cy,rr__=rings[f]; s.mark(c,o[f],cx,cy,rr__,t,t0+.16,t1,w=6.)
                if badge: z=pop(t,t0+.20,.2,.4)*(1-ease((t-t1)/.16)); icon(c,badge,X+w*.43,Y-w*.33,w*.30*z,1.,10*math.sin(t*3+j))
        return o
    def cardin(s,c,t,k,**kw): s.base(c,t,veil=.45*fade(t,CARD[k][0],CARD[k][2]+.2,.2,.3),**kw); s.orders(c,t)
    # ------------------------------------------------------------------ 4: moons
    def do_r_moon(s,c,t,a,b,_): G=talking(t,"G",.02,.3); s.cardin(c,t,"moon",g=dict(shock=.6*bool(G),brow=-.6*bool(G),mood=.1 if G else 1.,arms=.7*bool(G)))
    def do_g_moon(s,c,t,a,b,_):
        tm=CARD["moon"][2]; T_=[W("d3",w,-.10) for w in("Türkiye","Tunisia","Pakistan","Malaysia","Algeria")]; v=max(.45 if t<tm else 0.,ease((t-tm)/.3)); s.base(c,t,veil=v,bob=dict(look=(-1.,-.2)),g=dict(look=(-.8,.5))); s.orders(c,t); s.grid6(c,t,list(zip(("tr","tn","pk","my","dz"),T_)),b-.14,(3,2),370,dict(tr=(240,240,132),tn=(300,240,112),pk=(395,243,150),my=(118,137,104),dz=(318,240,130)),(350,790),"moon")
    def do_palau(s,c,t,a,b,_):
        G=talking(t,"G",.02,.2); no=AT["d5"]-.04; fm=W("d5","full moon",-.05); s.base(c,t,veil=1.,g=dict(cheer=.9*(t<no-.05),mood=1. if t<no else -.6,look=(-.9,.5),shock=.5*(t>fm),brow=0. if t<no else -.8),bob=dict(look=(-1.,-.2)),m=dict(point=.9*(t>=no))); F=s.hero(c,t,"pw",a,b-.15); X,Y,k=s.on(F,280,240) if F else (0,0,1); R=143*k
        if F is None: return
        q=t<fm; tx="THE SUN?" if q else "FULL MOON"; t0=W("d4","the sun",-.05) if q else fm
        if t<no+.5: t>=t0 and s.lab(c,"THE SUN?",685,1016,74,GOLD,pop(t,t0,.2,.3)); t>=no and cross(c,685,1016,58,min(1.,(t-no)/.1),16.)
        t>=fm and s.lab(c,"THE FULL MOON",685,1014,80,"#FFF3B0",pop(t,fm,.2,.35)*(1-ease((t-b+.15)/.15)))
        if t>=fm:      # craters appear on it for a moment
            z=min(1.,(t-fm)/.4); c.save(); c.clipPath(skia.Path().addCircle(X,Y,R),skia.ClipOp.kIntersect,True); [(c.drawCircle(X+dx*R,Y+dy*R,r*R*z,P("#D9A800",.55)),c.drawCircle(X+dx*R+r*R*.12,Y+dy*R+r*R*.14,r*R*.82*z,P("#FFE45C",.9))) for dx,dy,r in((-.40,-.30,.20),(.28,-.48,.13),(.36,.20,.23),(-.20,.42,.16),(.02,-.05,.09),(-.58,.18,.08),(.10,.66,.10))]; c.restore()
        s.mark(c,F,280,240,150,t,a+.5,b-.15)
    def do_nepal(s,c,t,a,b,_):
        s.base(c,t,veil=1.,bob=dict(look=(-1.,-.2)),m=dict(point=.8)); w=1120.; F=s.hero(c,t,"np",W("d7","Nepal",-.12),b-.15,w,x=900.,y=575.,name="",amp=.010)
        if F is None: return
        s.lab(c,"NEPAL",1010,190,92,"#FFFFFF",pop(t,W("d7","Nepal",-.05),.2,.3)); t5=W("d7","five corners",-.35)
        for j,(cx,cy) in enumerate(PEN):
            z=pop(t,t5+.13*j,.18,.5)
            if z>0 and t<W("d7","With a moon"): X,Y,k=s.on(F,cx,cy); c.drawCircle(X,Y,42*z,P("#050818")); c.drawCircle(X,Y,36*z,P(GOLD)); text(c,str(j+1),X,Y+17*z,48*z,INK,1,900)
        s.mark(c,F,96,182,62,t,W("d7","a moon",-.05),b,GOLD,9.); s.mark(c,F,96,348,74,t,W("d7","a sun",-.05),b,"#FFFFFF",9.); big(c,"5 CORNERS",1010,300,78,t,t5+.2,W("d7","With a moon"),GOLD,900,.2,out=14); big(c,"MOON + SUN",1010,300,78,t,W("d7","a moon",-.05),b,GOLD,900,.2,out=14)
    def do_e_moon(s,c,t,a,b,_): s.base(c,t)
    # ------------------------------------------------------------------ 5: suns
    def do_r_sun(s,c,t,a,b,_): s.cardin(c,t,"sun")
    def do_g_sun(s,c,t,a,b,_):
        t2=W("e3","Eleven",-.12); t3=W("e4","And on",-.12); G=talking(t,"G",.02,.3); s.base(c,t,veil=ease((t-a)/.25),bob=dict(look=(-1.,-.2),brow=-.7 if t>=AT["e5"]-.1 else .15),g=dict(arms=.8*bool(G),look=(-.8,.5))); s.orders(c,t); F=s.hero(c,t,"jp",W("e2","Japan",-.12),t2-.06)
        if F: X,Y,k=s.on(F,320,240); egg(c,X,Y,143*k,pop(t,W("e2","like an",-.05),.3,.25),t)
        if t2<=t<t3: big(c,"11 MORE SUNS",685,178,76,t,W("e3","Eleven",-.05),t3-.06,GOLD,900,.2,out=14)
        s.grid6(c,t,[("mk",W("e3","North",-.10)),("bd",W("e3","Bangladesh",-.10)),("ph",W("e3","The Phil",-.10))],t3-.06,(3,),396,dict(mk=(320,240,88),bd=(285,240,168),ph=(152,238,106)),(580,),"sun"); ta=W("e4","a face",-.10); F=s.hero(c,t,"ar",t3,b-.15); s.look14(c,t,F,"ar",ta,b-.15,985,700,270,(320,240,31)); s.mark(c,F,320,240,72,t,t3+.5,ta,w=7.)
    def do_e_sun(s,c,t,a,b,_): s.base(c,t)
    # ------------------------------------------------------------------ 6: stars
    def do_r_star(s,c,t,a,b,_): s.cardin(c,t,"star")
    def do_quiz1(s,c,t,a,b,_):
        G=talking(t,"G",.02,.3); r1=AT["f4"]+.55; fv=s.places("fvq",lambda:("cn","br","au")); s.base(c,t,veil=ease((t-a)/.25),bob=dict(look=(-1.,-.2)),g=dict(shock=.6*bool(G),mood=-.9 if G else 1.,brow=-.8*bool(G),arms=.8*bool(G),look=(-.8,.5)),m=dict(point=.9*(t>=AT["f4"])))
        t2=W("f3","But who",-.18); s.hero(c,t,"us",W("f3","The USA",-.12),t2,sub="50 STARS",ts=W("f3","fifty",-.08))
        if t<t2: return
        if t<r1+.1:
            pic=lambda c_,t_,j,f: cloth(c_,fv[j],0,10,300,t_+j,.02,f); s.quiz(c,t,t2,r1+.1,"f3",[("USA: 50 STARS",W("f3","The USA",-.05) and "The USA"),("WHO COMES SECOND?","But who")],("CHINA","BRAZIL","AUSTRALIA"),("A: China","B: Brazil","Or C"),1,"star","f4",pic,(40,112,1326,1050))
        else:      # count them
            q=ease((t-r1-.1)/.5); w=900+1500*q; F=(685,582,w); k=w/640; c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(20,96,1346,1068),34,34),skia.ClipOp.kIntersect,True); cx,cy=320,240+22*q; c.save(); c.translate(685,582); c.scale(k,k); c.translate(-cx,-cy); fdraw(c,"br"); c.restore(); t0=W("f4","twenty-seven",-.10); n=0; O=sorted(BRS,key=lambda z:(z[0]))
            for j,(x,y,r) in enumerate(O):
                u=t-t0-.040*j
                if u<0: continue
                n+=1; X,Y=685+(x-cx)*k,582+(y-cy)*k; cap=abs(x-322.6)<1 and abs(y-332.7)<1; hi=cap and t>=W("f4","one for the capital",-.05); z=1+1.2*max(0.,1-u/.2); c.drawCircle(X,Y,(r*k+9)*z*(1.5 if hi else 1),P(RED if hi else GOLD,min(1.,u/.08),9. if hi else 5.)); hi and arrow(c,X+210,Y+62,X+50,Y+14,RED,11.);
            c.restore(); n and s.lab(c,f"{n} STARS",685,178,112,GOLD if n==27 else "#FFFFFF",1+.06*math.sin(min(1.,max(0.,(t-t0-1.08)/.3))*PI)); t>=W("f4","one for every",-.05) and t<W("f4","and one",-.05) and s.lab(c,"26 STATES",685,980,86,"#FFFFFF",pop(t,W("f4","one for every",-.05),.2,.3)); t>=W("f4","and one",-.05) and s.lab(c,"26 STATES + 1 CAPITAL",685,980,80,"#FFFFFF",1)
    def do_e_star(s,c,t,a,b,_): s.base(c,t); big(c,"45 FLAGS",685,500,170,t,W("f6","Forty",-.05),b+.3,GOLD,900,.2,-3,out=30); big(c,"IN ONE BITE!",685,670,110,t,W("f6","in one",-.05),b+.3,"#FFFFFF",900,.2,-3,out=22)
    # ------------------------------------------------------------------ 7: orange; the cheese
    def do_r_orange(s,c,t,a,b,_): s.cardin(c,t,"orange")
    def do_g_orange(s,c,t,a,b,_): G=talking(t,"G",.02,.3); s.base(c,t,veil=ease((t-a)/.25),bob=dict(look=(-1.,-.2)),g=dict(shock=.6*bool(G),mood=-.9 if G else 1.,brow=-.8*bool(G),arms=.8*bool(G),look=(-.8,.5))); s.orders(c,t); s.grid6(c,t,[("ie",W("g2","Ireland",-.10)),("ci",W("g2","Ivory",-.10)),("am",W("g2","Armenia",-.10)),("in",W("g3","India",-.12))],b-.14,(2,2),470,{},(330,800),"orange",560)
    def do_e_orange(s,c,t,a,b,_): s.base(c,t)
    def do_cheese(s,c,t,a,b,_):
        t0=W("g4","cheese",-.05); no=W("g5","no cheese",-.05); q=AT["g6"]-.05; G=talking(t,"G",.02,.3); s.base(c,t,veil=.45*fade(t,t0,b-.2,.2,.3),g=dict(shock=.9*(t>=AT["g5"]-.1 and t<q),mood=.1 if t>=AT["g5"]-.1 else 1.,brow=-.9 if t>=AT["g5"]-.1 else 0.,look=(.9,.7) if t>=q else (.5,.9)),bob=dict(brow=.15 if t<no else -.8,smile=1. if t<no else -.5,look=(-.7,-.9) if t>=AT["g5"]-.1 else (-.6,-.4)),m=dict(look=(-1.,0.),point=.9*(t>=q),brow=.5 if False else 0.) if False else dict(look=(-1.,0.),point=.9*(t>=q)))
        if t>=t0: k=pop(t,t0,.24,.3)*(1-ease((t-b+.25)/.2)); c.save(); c.translate(685,545); c.scale(k,k); w,h=900,430; rr(c,-w/2+8,-h/2+14,w,h,40,"#02040F",.55); rr(c,-w/2,-h/2,w,h,40,"#FFF6E2"); rr(c,-w/2+14,-h/2+14,w-28,h-28,30,"#D8281C",.8,4.); icon(c,"cheese",-222,0,330,1. if t<no else .5); text(c,"CHEESE",176,24,84,"#1A1030",1. if t<no else .5,900); stamp(c,0,0,620,t,no,-11); c.restore()
        t>=AT["g5"]-.1 and s.sweat(c,1434+92,880,t,1.15); t>=q and s.lab(c,"?",1770+70,790,96,GOLD,pop(t,q+.05,.2,.4))
    # ------------------------------------------------------------------ 8: white
    def do_r_milk(s,c,t,a,b,_): s.cardin(c,t,"milk",m=dict(shock=.8*(t>=AT["h2"]-.05),mood=-.4 if t>=AT["h2"]-.05 else .8),g=dict(shock=.6*(t>=W("h2","white",-.05)),look=(-.8,.5)))
    def do_g_milk(s,c,t,a,b,_):
        t2=AT["h4"]-.12; G=talking(t,"G",.02,.3); s.base(c,t,veil=ease((t-a)/.25)*(1-ease((t-t2)/.25)),bob=dict(look=(-1.,-.2)),g=dict(shock=.9*bool(G),mood=-.9 if G else 1.,brow=-.9*bool(G),arms=.9*bool(G),look=(-.9,.5))); s.orders(c,t); s.grid6(c,t,list(zip(("gb","fr","it","ru","id","kr"),[W("h3",w,-.10) for w in("The UK","France","Italy","Russia","Indonesia","South")])),t2,(3,3),372,{},(330,790)); big(c,"52 OF 71!",685,560,190,t,W("h4","almost",-.05),b+.3,"#FFFFFF",900,.2,-3,out=32)
    def do_e_milk(s,c,t,a,b,_): s.base(c,t)
    # ------------------------------------------------------------------ 9: blue
    def do_guess(s,c,t,a,b,_): q0,q1=ask("blueberries"); s.base(c,t,g=dict(look=(-.9,.5)),m=dict(point=.9*(t<q0))); t>=W("i1","Which",-.05) and s.lab(c,"WHO SURVIVES?",1620,700,50,GOLD,pop(t,W("i1","Which",-.05),.2,.3)); ring(c,t,q0,q1,BOXC[0],BOXC[1],62)
    def named(s,t,K,base=None):
        """the flags stand out when they are named: K = [(flag, from, to)]"""
        D={IX9[q]:(x,y) for q,x,y in K}
        def f(i,T):
            h=base(i,T) if base else 0.
            if i in D: x,y=D[i]; h=max(h,(1+1.0*min(1.,max(0.,(T-x)/.14))*min(1.,max(0.,(y-T)/.2))) if x<=T<y else 0.)
            return h
        return f
    def do_r_blueberries(s,c,t,a,b,_):
        T_=[W("i3",w,-.08) for w in("Ukraine","Sweden","Colombia","Romania","Chad")]+[b+.3]; K=[(q,T_[j],T_[j+1] if j<3 else b+.3) for j,q in enumerate(("ua","se","co","ro","td"))]; s.base(c,t,veil=.45*fade(t,*[CARD["blueberries"][j] for j in(0,2)],.2,.3),extra=s.named(t,K,s.hit),bob=dict(look=(-1.,-.2))); s.orders(c,t)
        if t>=T_[3]:      # the two that look the same
            A,B=[MAIN.place(IX9[q],t) for q in("td","ro")]; z=min(1.,(t-T_[3]-.1)/.3); z>0 and arrow(c,A[0],A[1]+A[2]*.52,A[0]+(B[0]-A[0])*z,A[1]+A[2]*.52+(B[1]-A[1])*z,CYAN,7.,0.) ; z>0 and s.lab(c,"=",(A[0]+B[0])/2,(A[1]+B[1])/2,110,CYAN,pop(t,T_[4],.2,.4))
    def do_e_blueberries(s,c,t,a,b,_): s.base(c,t)
    # ------------------------------------------------------------------ 10: red
    def do_eight(s,c,t,a,b,_):
        N=("be","de","lt","gn","ml","bj","cg","jm"); T_=[W("j1",w,-.08) for w in("Belgium","Germany","Lithuania","Guinea","Mali","Benin","the Republic","Jamaica")]+[b+.2]; s.base(c,t,extra=s.named(t,[(q,T_[j],T_[j+1]) for j,q in enumerate(N)]),g=dict(look=(-.9,.5),cheer=.8*(t>=T_[7])))
    def do_r_ketchup(s,c,t,a,b,_): s.cardin(c,t,"ketchup",g=dict(look=(-.9,.6),mood=1.,cheer=.5*(t>SCAN[9])))
    def do_e_ketchup(s,c,t,a,b,_):
        """one after the other; Jamaica trembles"""
        J=LEFT[-1][0]; x=9*math.sin(t*47)*min(1.,max(0.,(t-EA[9])/1.)); c.save(); s.hall14(c,t); MAIN.draw(c,t,LEFT[9],s.hit,s.dimw(t),skip=(J,)); p=MAIN.place(J,t); small14(c,J,p[0]+x*.5,p[1],p[2],1.,x*.25,0.,None); text(c,"JAMAICA",p[0]+x*.5,p[1]+p[2]*.375+p[2]*.15,fit("JAMAICA",p[2]*.14,800,p[2]),"#FFFFFF",1,800); c.restore(); s.slips(c,t); s.right(c,t,g=dict(look=(-.9,.5),shock=.5,mood=.3))
    def do_win(s,c,t,a,b,_):
        k=ease((t-a)/.3); s.hall14(c,t); c.save(); X,Y=685,565; u=t*.25; c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(20,96,1346,1068),34,34),skia.ClipOp.kIntersect,True); [(c.save(),c.translate(X,Y),c.rotate(360*i/14+u*40),c.drawPath(skia.Path().moveTo(0,0).lineTo(1100,-110).lineTo(1100,110).close(),P("#FFD24A",.16*k)),c.restore()) for i in range(14)]; c.restore(); cloth(c,"jm",X,Y,907+40*math.sin(min(1.,(t-a)/.4)*PI),t,.022*k); c.restore(); t>=W("j4","the last",-.05) and s.lab(c,"1 SURVIVOR",X,Y+392,74,"#FFFFFF",pop(t,W("j4","the last",-.05),.2,.3)); tj=W("j4","Jamaica",-.08); t>=tj and (s.lab(c,"JAMAICA",X,Y-372,118,GOLD,pop(t,tj,.22,.35)),crown(c,X+20,Y-340-95,0.01)); s.slips(c,t); s.right(c,t,g=dict(cheer=1.,jump=.14*abs(math.sin(t*8)),look=(-.8,.5)),m=dict(cheer=.5),bob=dict(lid=.35,look=(-.6,-.2))); s.lay.setdefault("cf",0); confetti(c,t,tj,1.,5,170)
    def do_bill(s,c,t,a,b,_):
        """Bob is full; the bill"""
        s.hall14(c,t); cloth(c,"jm",685,565,907,t,.022); s.slips(c,t); tb=AT["j5"]; k=pop(t,a+.15,.3,.2); c.save(); c.translate(685,600+700*(1-min(1.,k))); c.rotate(-2.5+.8*math.sin(t*1.7)); w,h=560,840; rr(c,-w/2+10,-h/2+16,w,h,14,"#02040F",.55); rr(c,-w/2,-h/2,w,h,14,"#FFFDF4"); text(c,"BLACK HOLE DINER",0,-h/2+58,40,"#1A1030",1,900); c.drawLine(-w/2+30,-h/2+84,w/2-30,-h/2+84,P("#1A1030",.6,3))
        for j,d in enumerate(ORDER):
            if t<a+.35+.07*j: break
            y=-h/2+124+j*58; icon(c,d,-w/2+62,y,50); text(c,NAMES[d],-w/2+104,y+10,27,"#1A1030",1,800,"l"); text(c,f"{len(GONE[j])}",w/2-44,y+12,34,"#D8281C",1,900,"r")
        y=h/2-102; c.drawLine(-w/2+30,y-4,w/2-30,y-4,P("#1A1030",.6,3)); t>=a+1.15 and (text(c,"TOTAL",-w/2+40,y+60,50,"#1A1030",1,900,"l"),text(c,"194 FLAGS",w/2-40,y+60,50,"#D8281C",1,900,"r")); c.restore(); s.right(c,t,g=dict(cheer=.5,look=(.3,.7)),m=dict(look=(-1.,.2),brow=0.) if False else dict(look=(-1.,.2)),bob=dict(lid=.45,look=(-.5,-.6),brow=-.1,tools=0.)); confetti(c,t,W("j4","Jamaica",-.08),max(0.,1-(t-a)/1.2),5,170)
BOXC=(1606.,812.)
