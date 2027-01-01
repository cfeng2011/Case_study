"""x05, part 3: the opening (Canada and India, the heap of all 195, the question, a piece of land for everybody) and the ending (seven against 188, all people on one ball)."""
from parade import *
import base as F
E4=F.other("ends4","ends"); W,E_,Z_,AT,TS,CY,PI=F.W,F.E_,F.Z_,F.AT,F.TS,F.CY,math.pi
tag,arrow,bubble,person=F.tag,F.arrow,F.bubble,F.person; BYE=E4.BYE; HOP_=.40; LD=F.LD
SHIRT="#FFC83D #FF5A8C #5ACBFF #6CF0A0 #FF9F6B #B78CFF #FFFFFF #F2545B".split(); SKIN="#F2BF92 #C68642 #8D5524 #E0AC69 #FFDBAC #5C3A21".split(); LEG="#22306B #3A2A2A #14532D #4A1D5C".split()
def guy(c,x,y,h,i,ph=0.,rot=0.): person(c,x,y,h,ph,SHIRT[i%8],LEG[i%4],rot,SKIN[(i*5+i//7)%6])
def rnd(pts,r): return skia.Path().addPoly([skia.Point(*p) for p in pts],True)
def cam(eye,to,f,cx=960,cy=540,roll=0.):
    """matrix of the ground plane (metres: x to the right, z away from us) for a camera at eye looking at to; and a function for single points (x,height,z) → (screen x, y, pixels per metre)"""
    e_,t_=np.array(eye,float),np.array(to,float); z=t_-e_; z/=np.linalg.norm(z); x=np.cross([0,1,0],z); x/=np.linalg.norm(x); y=np.cross(z,x); R=np.stack([x,-y,z])      # picture x, picture y down, depth
    T=-R@e_; K=np.array([[f,0,cx],[0,f,cy],[0,0,1.]]); H=K@np.stack([R[:,0],R[:,2],T],1); H/=max(1e-6,abs(H[2,2])); m=skia.Matrix(); m.setAll(*[float(v) for v in H.ravel()])
    def pt(X,Y,Z): q=R@np.array([X,Y,Z],float)+T; return cx+f*q[0]/q[2],cy+f*q[1]/q[2],f/max(1e-6,q[2])
    return m,pt
PW,PD=155.63,105.      # the piece of land of one person: 16,341 m2 = 2.29 soccer fields
def pitch(c,i):
    """one piece of land at the origin: two soccer fields and 29 % of a third one"""
    for k in range(3):
        x0=k*68.; w=min(68.,PW-x0); c.save(); c.clipRect(skia.Rect.MakeXYWH(x0,0,w,PD),skia.ClipOp.kIntersect,True)
        for j in range(10): c.drawRect(skia.Rect.MakeXYWH(x0,j*10.5,68,10.6),P(("#4FAE4B","#459F43")[(j+i)%2]))
        l=P("#FFFFFF",.92,.55); c.drawRect(skia.Rect.MakeXYWH(x0+2.2,2.2,63.6,100.6),l); c.drawLine(x0+2.2,52.5,x0+65.8,52.5,l); c.drawCircle(x0+34,52.5,9.15,l); c.drawCircle(x0+34,52.5,.7,P("#FFFFFF"))
        for y,s_ in((2.2,1),(102.8,-1)): c.drawRect(skia.Rect.MakeLTRB(x0+13.85,min(y,y+s_*16.5),x0+54.15,max(y,y+s_*16.5)),l); c.drawRect(skia.Rect.MakeLTRB(x0+24.85,min(y,y+s_*5.5),x0+43.15,max(y,y+s_*5.5)),l); c.drawArc(skia.Rect.MakeXYWH(x0+34-9.15,y+s_*11-9.15,18.3,18.3),37 if s_>0 else 217,106,False,l)
        c.restore()
class Ends:
    def ballf(s,c,k,x,y,R,t,i=0,look=(0,0),mood=1.,say=0.,brow=0.,big=1.,roll=None,ex=1.,blush=0.,fac=True):
        r=.05*math.sin(t*2+i) if roll is None else roll; F.flag(c,F.fl(k),x,y,R,r,.13*look[0],.2,ex); fac and R>13 and face(c,x,y,R,look,mood,1. if ((t+i*.41)%3.1)<.12 else 0.,big,brow,say,blush=blush,roll=r)
    # ---- the heap of all 195 ----
    def heap(s,c,t,u,cy=590,pop0=None,al=1.,skip=None):
        """u: frame of pack.npz"""
        if not hasattr(s,"_pk"): z=np.load(F.D+"/pack.npz"); s._pk=(z["P"],z["r0"],z["r1"],[int(v) for v in z["N"]])
        P_,r0,r1,(N0,N1,N2)=s._pk; u=min(max(u,0),len(P_)-1.001); i=int(u); f=u-i; p=P_[i]*(1-f)+P_[i+1]*f; v=min(1,max(0,(u-N0+1)/N1)); v=v*v*(3-2*v); r=r0*(1-v)+r1*v; s._hp={}
        for j in np.argsort(r):
            k=F.LA[j]["c"]; g=1. if pop0 is None else pop(t,pop0+.5*((j*73)%195)/195,.35)
            if g>0: x,y=960+p[j,0]*.95,cy+p[j,1]*.95; R=float(r[j]*g*.95); s._hp[k]=(x,y,R)
            if g>0 and k!=skip: s.ballf(c,k,x,y,R,t,j,mood=(1. if r1[j]>=r0[j] else 1-1.6*v),brow=(0 if r1[j]>=r0[j] else .8*v),say=.5*(0<v<1))
        return v
    def intro(s,c,t):
        q1,q2,q3,q4,q5,q6=(AT["q%d"%i] for i in range(1,7)); s.sky.draw(c,t,t*26)
        if t<q5+.05: s.duo(c,t)
        if q5-.05<=t<W("q6","On the map",.35):
            a=1-sm(t,W("q6","Russia",-.55),.6); c.saveLayerAlpha(None,int(255*a)) if a<1 else c.save(); m=W("q5","one hundred",.10); u=10+max(0,t-m)*60+20*(t>m); v=s.heap(c,t,u if t>m else 10,586,q5-.05,1.,"ru" if t>q6 else None); title=("Land on the map","Same land for every person"); g=pop(t,q5,.35)
            for i,x in enumerate(title): b=(1-sm(v,.25,.3)) if i==0 else sm(v,.35,.3); b>0 and tag(c,x,960,76,56,YEL if i else "#FFFFFF",b*min(1,g))
            c.restore()
        if t>=q6: s.quest(c,t)
    def duo(s,c,t):
        q1,q2,q3,q4,q5=(AT["q%d"%i] for i in range(1,6)); by=905; zz=lerp(1.30,1.,sm(t,Z_("q3")-.15,1.1)); c.save(); c.translate(960,by); c.scale(zz,zz); c.translate(-960,-by); floor(c,by,col=("#39459E","#141A4B","#070A22")); K_=.25; m0=Z_("q3")+.12; u=(t-m0)/.95; w=0 if u<0 else 1 if u>1 else u*u*(3-2*u); w2=w if u<1 else 1+.03*math.exp(-(t-m0-.95)*6)*math.sin((t-m0)*22); ca,ind=LD["ca"],LD["in"]; out=1-sm(t,q5-.35,.35)
        for k,q,x,t0 in(("ca",ca,600,-.35),("in",ind,1330,W("q1","And this",-.34))):
            f=(t-t0)/.34; 
            if f<0: continue
            R=(q["d0"]*(1-w2)+q["d"]*w2)/2*K_; fall=max(0,1-f*f) if f<1 else 0; y=by-R-fall*1000; z=t-t0-.34; sq=1-.16*math.exp(-z*8)*math.cos(z*24) if z>0 else 1.05; hurt=k=="ca" and t>m0; joy=k=="in" and t>m0; shk=.06*math.sin(t*46)*(0<u<1.1); hp=(t-W("q1","Canada" if k=="ca" else "India"))/HOP_; y-=36*4*hp*(1-hp) if 0<hp<1 and t>t0+.5 else 0
            c.save(); c.translate(0,0); shadow(c,x,by,R,.9*(1-fall)); c.translate(x,by); c.scale(1/math.sqrt(sq),sq); c.translate(-x,-by); s.ballf(c,k,x,y,R,t,1 if k=="ca" else 2,look=((.5,0) if k=="ca" else (-.5,0)) if q2-.2<t<q3 else (0,0),mood=(-.9 if hurt else 1.),brow=(.9 if hurt else 0),say=(.8 if 0<hp<1.3 and t>t0+.4 else .6*(0<u<1.2)),big=1.25 if hurt or joy else 1.,roll=.05*math.sin(t*2)+shk,blush=.5*joy,fac=True); c.restore()
            a=sm(t,t0+.34,.25)*out; lx=x; text(c,("Canada","India")[k=="in"],lx,by+72,60,"#FFFFFF",a,800,out=6)
            # people: one figure for 42 million
            p0=W("q2","But India",-.1) if k=="in" else W("q2","Canada",-.1); n=35 if k=="in" else 1
            for i in range(n):
                g=pop(t,p0+(.35+1.9*i/35 if k=="in" else .2),.25)*out
                if g<=0: continue
                if n==1: fa,rr0=0.,0.; fb=0.
                else:
                    row=i%35; A=16; fa,rr0=((-1.38+2.76*row/(A-1),0.) if row<A else (-1.30+2.60*(row-A)/(35-A-1),46.)); fb=-1.22+2.44*((i*16+(i>=A)*1)%35)/34 if 0 else -1.22+2.44*(sorted(range(35),key=lambda j:(-1.38+2.76*j/15 if j<A else -1.30+2.60*(j-A)/18)).index(i))/34
                f=fa*(1-w)+fb*w; r=(R+rr0*(1-w))-3; X=x+r*math.sin(f); Y=y+R-R-r*math.cos(f) if 0 else y-r*math.cos(f); jump=8*abs(math.sin(t*5+i*1.7))*(joy or t<m0); guy(c,X+math.sin(f)*jump,Y-math.cos(f)*jump,66*g,i*3+1,t*6+i if joy else 0.,f)
        c.restore(); px=lambda x: 960+(x-960)*zz; py=lambda y: by+(y-by)*zz
        a=sm(t,W("q2","three times"),.25)*BYE(t,q3+.1)
        if a>0: g=pop(t,W("q2","three times"),.35); c.save(); c.translate(px(600),92); c.scale(g,g); tag(c,"3 × the land",0,0,72,F.GROW,a); c.restore()
        a=sm(t,W("q2","thirty-five"),.25)*BYE(t,q3+.1)
        if a>0: g=pop(t,W("q2","thirty-five"),.35); c.save(); c.translate(px(1330),330); c.scale(g,g); tag(c,"35 × the people",0,0,72,"#FF8AC4",a); c.restore()
        a=sm(t,p0+.2,.3)*out*(t>p0) if 0 else sm(t,W("q2","Canada"),.3)*out
        if a>0: guy(c,770,1066,58,4); text(c,"= 42 million people",800,1052,36,"#DCE4FF",a,700,"l",out=4)
        a=sm(t,W("q3","Is that"),.25)*BYE(t,W("q3","Let's")+.05); g=pop(t,W("q3","Is that"),.35); a>0 and (c.save(),c.translate(1330,330),c.scale(g,g),tag(c,"Fair?",0,0,110,YEL,a),c.restore())
        g=pop(t,W("q3","exactly",-.1),.35)*BYE(t,q5-.1)
        if g>0: c.save(); c.translate(960,84); c.scale(g,g); tag(c,"Same land for every person",0,0,66,YEL); c.restore()
        g=pop(t,E_("q4","Canada")+.15,.3)*out; g>0 and bubble(c,"No, I'm sorry!",600,by-ca["d"]*K_-78,52,1,g)
    def quest(s,c,t):
        q6=AT["q6"]; a=sm(t,q6-.05,.3); g=sm(t,W("q6","Russia",-.50),.6); by=560; h0=getattr(s,"_hru",None)
        if h0 is None: import look; q_=look.surf(64,36); s.heap(q_.getCanvas(),0.,1e9,586); h0=s._hru=s._hp["ru"]
        z=(t-W("q6","Russia"))/HOP_; y=300-40*4*z*(1-z)*(0<z<1); (s.ballf(c,"ru",lerp(h0[0],960,g),lerp(h0[1],y,g),lerp(h0[2],205,g),t,1,look=(0,.7) if t>W("q6","Where") else (0,0),say=.8*(0<z<1.2)),)
        b=sm(t,W("q6","On the map"),.25); b>0 and tag(c,"1st on the map",960,565,54,"#FFFFFF",b)
        g0=pop(t,W("q6","Guess"),.3)*BYE(t,W("q6","On the map")+.1); g0>0 and (c.save(),c.translate(960,760),c.scale(g0,g0),tag(c,"Guess first!",0,0,110,YEL),c.restore())
        text(c,"Same land for every person: how big is Russia now?",960,680,52,YEL,sm(t,W("q6","Where"),.3),800,out=6)
        for i,(x,ph) in enumerate((("3rd place","In third"),("9th place","in ninth"),("25th place","twenty-fifth"))):
            g=pop(t,W("q6",ph,-.05),.33)
            if g>0: X=400+560*i; c.save(); c.translate(X,850); c.scale(g,g); rr(c,-230,-78,460,156,48,"#0A1030",.88); rr(c,-230,-78,460,156,48,"#5468C8",1,4) if 0 else None; c.drawCircle(-172,0,42,P(YEL)); text(c,"ABC"[i],-172,20,54,"#0A1030",1,800); text(c,x,48,21,fit(x,62,800,330),"#FFFFFF",1,800); c.restore()
        s.ring(c,t,Z_("q6")+.08,1.5,1500,300,64)
    # ---- a piece of land for everybody ----
    def share_(s,c,t):
        a0=TS["sA"]; t1=W("a1","and share"); t2=W("a1","That makes"); t3=W("a1","for you"); t4=W("a1","for your"); t5=W("a1","for every single"); t6=Z_("a1")
        if t<t2+.25:
            s.sky.draw(c,t,t*26); q=F.pic("quilt",1); qh=F.pic("quilt_h",1); R=330*e(t,a0-.1,.6)*(1+.35*sm(t,t2-.55,.8)); zx=lerp(960,960,0); globe(c,q,zx,560,max(1,R),.5*(t-a0),.12,0,qh,.10,1.05,.85); text(c,"all the land of all 195 countries",960,104,62,"#FFFFFF",sm(t,W("a1","all the land"),.3)*BYE(t,t1+.1),800,out=8); rg=np.random.default_rng(3); n=int(150*sm(t,t1,1.3))      # people land on it
            for i in range(n): f=rg.uniform(0,2*PI); q_=rg.uniform(.2,1)**.5; o=t1+1.25*i/150; v=min(1,max(0,(t-o)/.35)); r=R*q_*.94; x,y=960+r*math.cos(f),560+r*math.sin(f); guy(c,x,y-500*(1-v*v),44,i,0,0) if v>0 else None
            text(c,"8.2 billion people",960,104,70,YEL,sm(t,t1+.15,.3)*BYE(t,t2+.1),800,out=8)
        b=sm(t,t2-.1,.35)
        if b>0:
            c.saveLayerAlpha(None,int(255*b)); X0,Z0=PW/2,PD/2; u=sm(t,t2+.05,2.3); v=sm(t,t4-.15,1.5); v2=sm(t,t5-.1,1.6); H=math.exp(lerp(math.log(2.4),math.log(112),u))*(1+.9*v+1.6*v2); back_=H*lerp(3.0,.92,u); tx=X0+lerp(0,PW*.55,v)-PW*.25*v2; tz=Z0+lerp(0,PD*.30,v)+PD*.25*v2; hy=lerp(1.1,0,u); m,pt=cam((tx,H+hy*.3,tz-back_),(tx,hy,tz),1180,960,lerp(700,600,u)); c.drawRect(skia.Rect.MakeWH(1920,1080),grad(0,0,0,1080,(("#7CC0F5",1,0),("#DDF2FF",1,.45),("#DDF2FF",1,1)))); c.save(); c.concat(m); near=tz-back_+1.5; c.drawRect(skia.Rect.MakeLTRB(-3000,near,3000,9000),P("#8BC77A")); G=10.
            for i in range(-4,6):
                for j in range(-2,9):
                    x,z=i*(PW+G),j*(PD+G)
                    if z<near-PD or (u<.35 and (i or j)) : continue
                    if z<near: continue
                    c.save(); c.translate(x,z); c.drawRect(skia.Rect.MakeXYWH(-2.2,-2.2,PW+4.4,PD+4.4),P("#F4E6B8")); pitch(c,i+j); c.restore()
            if near>0 or 1:      # the plot we stand on can reach behind the camera: draw only what is in front of it
                c.save(); c.clipRect(skia.Rect.MakeLTRB(-3000,near,3000,9000),skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeXYWH(-2.2,-2.2,PW+4.4,PD+4.4),P("#F4E6B8")); pitch(c,0); c.restore()
            c.restore(); who=[((0,0),"you",t3,YEL),((1,0),"your neighbor",t4,"#FFFFFF"),((0,1),"a baby",t5,"#FF8AC4")]; rg=np.random.default_rng(2)
            for i in range(-4,6):
                for j in range(8,-1,-1):
                    X,Y,k=pt(i*(PW+G)+X0,0,j*(PD+G)+Z0)
                    if -60<X<1980 and Y<1140 and (u>.3 or (i,j)==(0,0)): h=1.75*(.45 if (i,j)==(0,1) else 1.); guy(c,X,Y,max(h*k,13 if (i,j)!=(0,0) else 15),(i*7+j*3)%23+(0 if (i,j)!=(0,0) else 4)); (i,j)==(0,0) and h*k>90 and s.look_(c,X,Y,h*k,t)
            for (i,j),n_,t0,col in who:
                g=pop(t,t0,.3)
                if g>0: X,Y,k=pt(i*(PW+G)+X0,0,j*(PD+G)+Z0); arrow(c,X,Y-96*g,X,Y-max(18,1.9*k)-8,col,7,g); tag(c,n_,X,Y-112,46,col,g)
            a=sm(t,W("a1","more than"),.3); tag(c,"2.3 soccer fields for every person",960,104,64,YEL,a); text(c,"16,341 m² each",960,178,40,"#15204A",a*sm(t,W("a1","soccer"),.3),800); c.restore()
    def look_(s,c,x,y,h,t):
        """face of the person who is seen from close up"""
        c.save(); c.translate(x,y-.90*h); c.scale(h,h); [c.drawCircle(q*.042,-.005,.014 if (t%2.9)>.12 else .004,P("#1B1030")) for q in(-1,1)]; c.drawArc(skia.Rect.MakeXYWH(-.05,-.01,.10,.075),20,140,False,P("#7A2030",1,.014)); c.restore()
    # ---- the ending ----
    def packs(s):
        if not hasattr(s,"_two"):
            z=np.load(F.D+"/two.npz"); s._two=[(z["P%d"%i],z["r%d"%i],[str(q) for q in z["c%d"%i]]) for i in(0,1)]
        return s._two
    def finale(s,c,t):
        m3,z1,z2,z3,z4,z5=AT["m3"],AT["z1"],AT["z2"],AT["z3"],AT["z4"],AT["z5"]; s.sky.draw(c,t,t*26)
        if t<z1: s.scale_(c,t)
        elif t<z5-.25: s.crowd(c,t)
        else:
            a=sm(t,z5-.25,.35); z=np.load(F.D+"/pack.npz") if not hasattr(s,"_pk") else None; m=z5+.45; u=10 if t<m else 30+(t-m)*60/1.15; v=s.heap(c,t,u,592,z5-.45); tag(c,"Land on the map",960,76,56,"#FFFFFF",a*(1-sm(v,.25,.3))); tag(c,"Same land for every person",960,76,56,YEL,sm(v,.35,.3)*BYE(t,W("z5","Tell")+.05)); g=pop(t,W("z5","Tell"),.35); g>0 and (c.save(),c.translate(960,76),c.scale(g,g),tag(c,"Did your country grow or shrink?",0,0,62,F.GROW),c.restore())
    def scale_(s,c,t):
        """seven against 188 on a balance"""
        t0=TS["sZ"]; dn=W("m3","have more",-.1); v=e(t,dn,.9); wob=.35*math.exp(-max(0,t-dn-.5)*2.6)*math.sin(max(0,t-dn-.5)*7); ang=math.radians(9.5)*(v+wob*(t>dn+.5)); cx,cy=960,250; L=520; c.drawLine(cx,cy,cx,1000,P("#C9D4FF",1,18)); c.drawPath(skia.Path().moveTo(cx-170,1030).quadTo(cx,960,cx+170,1030).close(),P("#8FA2E0")); dx,dy=L*math.cos(ang),L*math.sin(ang); c.drawLine(cx-dx,cy+dy,cx+dx,cy-dy,P("#E6ECFF",1,16)); c.drawCircle(cx,cy,22,P(YEL))
        for i,(sx,sy) in enumerate(((cx-dx,cy+dy),(cx+dx,cy-dy))):
            P_,r,cs=s.packs()[i]; py=sy+560; wd_=330; [c.drawLine(sx,sy,sx+q*wd_,py,P("#AEBBEA",.9,5)) for q in(-1,1)]; c.drawPath(skia.Path().moveTo(sx-wd_,py).quadTo(sx,py+110,sx+wd_,py).close(),P("#DDE5FF")); c.drawLine(sx-wd_-8,py,sx+wd_+8,py,P("#FFFFFF",1,8)); a0=t0+.05+.15*i
            for j in np.argsort(-r):
                f=min(1,max(0,(t-a0-.9*((j*37)%len(r))/len(r))/.4)); x,y=sx+P_[j,0],py+P_[j,1]-4-900*(1-f*f); f>0 and s.ballf(c,cs[j],x,y,float(r[j]),t,j,say=.5*(i==0 and t>dn),mood=1. if i==0 or t<dn else .2)
            b=sm(t,W("m3","the last seven") if i==0 else W("m3","all the others"),.3); tag(c,("7 countries","188 countries")[i],sx,max(56,sy-130),54,"#FFFFFF",b); tag(c,("4.20 billion people","3.98 billion people")[i],sx,max(124,sy-62),42,(F.GROW,"#FFC4E1")[i],b)
    def crowd(s,c,t):
        """all people on one ball, one square metre for each"""
        z1,z2,z3,z4=AT["z1"],AT["z2"],AT["z3"],AT["z4"]; gq=sm(t,z2-.1,.7)*(1-sm(t,z3-.05,.5)); cx,cy=960-430*gq-230*sm(t,z3+.05,.6),570; im=F.pic("crowd",1); stand=W("z1","What if all",-.1); gr=e(t,z1-.05,.8); rot=.10*(t-z1); R=300*(1-.06*gq); Rb=R*gr; fl=sm(t,stand,.9)
        if t<stand+.9 and gr>0: globe(c,F.pic("quilt",1),cx,cy,Rb,rot,.12,0,F.pic("quilt_h",1),.10,1.05,.85)
        if fl>0: globe(c,im,cx,cy,Rb*(1+.012*math.sin(t*9)*(t<stand+1.4)),rot,.12,0,None,0,1.08,.25,(0,0,0,0),(0,0,0,0),fl)
        if t>=stand:      # the ones at the edge are seen from the side
            n=64
            for i in range(n):
                f=i/n*2*PI+rot*.55; g=pop(t,stand+.25+.9*((i*29)%n)/n,.3)
                if g>0: r=R-7+4*abs(math.sin(t*5+i*1.3)); guy(c,cx+r*math.sin(f),cy-r*math.cos(f),54*g,i*3+2,0.,f)
        g=pop(t,W("z1","One more"),.35)*BYE(t,W("z1","What if nobody")+.1); g>0 and (c.save(),c.translate(960,150),c.scale(g,g),tag(c,"One more question",0,0,100,YEL),c.restore())
        tag(c,"8.2 billion people, 1 m² each",960,100,64,"#FFFFFF",sm(t,W("z1","with one"),.3)*BYE(t,z2+.05)); tag(c,"How wide is this ball?",960,100,64,YEL,sm(t,W("z2","How wide"),.3)*BYE(t,z3+.05))
        for i,(n_,ph) in enumerate((("Europe","As wide as Europe"),("France","as wide as France"),("London","as wide as London"))):
            g=pop(t,W("z2",ph,-.03),.33)*(1-sm(t,z3+.1,.3) if i<2 else 1-sm(t,z3-.02,.1))
            if g>0: X,Y=1330,330+230*i; c.save(); c.translate(X,Y); c.scale(g,g); rr(c,-300,-95,780,190,50,"#0A1030",.88); c.drawCircle(-225,0,46,P(YEL)); text(c,"ABC"[i],-225,21,58,"#0A1030",1,800); text(c,n_,-145,24,68,"#FFFFFF",1,800,"l"); s.icon(c,i,330,0); c.restore()
        s.ring(c,t,Z_("z2")+.05,1.5,cx,cy,70)
        a=sm(t,z3,.25)*BYE(t,TS["end"])
        if a>0:
            g=pop(t,z3,.35); c.save(); c.translate(960,112); c.scale(g,g); tag(c,"51 km: as wide as London",0,0,76,F.GROW); c.restore(); u=sm(t,W("z3","Fifty"),.4); y=cy+R+92; u>0 and (arrow(c,cx-R*u,y,cx+R*u,y,YEL,8,u,True),tag(c,"51 km",cx,y+66,52,YEL,u)); s.icon(c,2,1450,480,2.4*pop(t,z3+.1,.4)); text(c,"London",1450,690,58,"#FFFFFF",sm(t,z3+.1,.3),800,out=6)
        a=sm(t,z4-.05,.3)
        if a>0:      # a car all around
            r=R+66; f=-.6+(t-z4)*1.05; pe=P("#FFFFFF",.55*a,5); pe.setPathEffect(skia.DashPathEffect.Make([26,20],0)); c.drawCircle(cx,cy,r,P("#2A3260",a,30)); c.drawCircle(cx,cy,r,pe); c.save(); c.translate(cx+(r+10)*math.sin(f),cy-(r+10)*math.cos(f)); c.rotate(math.degrees(f)); c.scale(1.5,1.5); rr(c,-40,-26,80,22,9,"#FF5A5F",a); c.drawPath(skia.Path().moveTo(-24,-25).lineTo(-14,-44).lineTo(16,-44).lineTo(27,-25).close(),P("#FF5A5F",a)); c.drawPath(skia.Path().moveTo(-17,-27).lineTo(-10,-39).lineTo(0,-39).lineTo(0,-27).close(),P("#CDEBFF",a)); c.drawPath(skia.Path().moveTo(4,-27).lineTo(4,-39).lineTo(13,-39).lineTo(20,-27).close(),P("#CDEBFF",a)); [c.drawCircle(X,-5,9,P("#15204A",a)) or c.drawCircle(X,-5,4,P("#C9D4FF",a)) for X in(-22,22)]; c.restore(); tag(c,"160 km around|= 2 hours by car",1450,850,52,"#FFFFFF",a)
    def icon(s,c,i,x,y,z=1.):
        if z<=0: return
        c.save(); c.translate(x,y); c.scale(z,z)
        if i==0:
            if not hasattr(s,"_eu"): s._eu=[F.shape(q,0,0,1.,10.,52.) for q in "esp prt gbr irl fra bel nld lux deu che ita aut dnk cze pol swe nor hrv svn hun svk bih srb fin est lva ltu blr ukr rou bgr grc alb mkd mne mda isl".split() if q in F.SHP()]
            c.scale(.034,.034); [c.drawPath(p,P("#7CC86B" if j%2 else "#93D37C")) for j,p in enumerate(s._eu)]
        elif i==1:
            if not hasattr(s,"_f1"): s._f1=F.shape("fra",0,0,1.,2.45,46.6)
            c.scale(.145,.145); c.drawPath(s._f1,P("#7CC86B")); c.drawPath(s._f1,P("#FFFFFF",.8,14))
        else:      # clock tower, wheel, dome, tower bridge
            A,B="#D9B26A","#8FA2D0"; c.drawLine(-105,62,105,62,P("#DCE4FF",1,5)); rr(c,-88,-38,24,100,2,A); c.drawPath(skia.Path().moveTo(-90,-38).lineTo(-76,-76).lineTo(-62,-38).close(),P("#6E5A30")); c.drawCircle(-76,-24,9,P("#FFFFFF")); c.drawLine(-76,-24,-76,-30,P("#15204A",1,1.6)); c.drawLine(-76,-24,-72,-22,P("#15204A",1,1.6)); c.drawCircle(-22,14,40,P("#DCE4FF",1,5)); [c.drawLine(-22,14,-22+40*math.cos(q),14+40*math.sin(q),P("#DCE4FF",.55,1.6)) for q in np.arange(12)*PI/6]; c.drawLine(-22,14,-40,62,P("#DCE4FF",1,5)); c.drawLine(-22,14,-4,62,P("#DCE4FF",1,5)); [c.drawCircle(-22+40*math.cos(q),14+40*math.sin(q),4.5,P("#FF8AC4")) for q in np.arange(12)*PI/6]
            for X in(40,86): rr(c,X-9,-22,18,84,2,B); c.drawPath(skia.Path().moveTo(X-10,-22).lineTo(X,-52).lineTo(X+10,-22).close(),P("#5E6FA8"))
            c.drawLine(40,2,86,2,P("#C9D4FF",1,6)); c.drawLine(24,40,104,40,P("#C9D4FF",1,7)); c.drawPath(skia.Path().moveTo(22,40).quadTo(30,18,40,-4),P("#7FE3FF",1,4)); c.drawPath(skia.Path().moveTo(104,40).quadTo(96,18,86,-4),P("#7FE3FF",1,4))
        c.restore()
