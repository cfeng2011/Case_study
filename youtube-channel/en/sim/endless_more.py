"""Extra scenes of the infinity rounds. Only the long quiz has them (sections y1 … y8)."""
from endless import *
# ---- infinitely many buses with infinitely many guests each: count along the diagonals
def _zigzag(n):
    o=[]; d=0
    while len(o)<n: o+=[(r,d-r) for r in (range(d,-1,-1) if d%2==0 else range(d+1))]; d+=1
    return o[:n]
def buses(s,c,t):
    T=s.T; y=T.start("y"); g=T.at("y","Count them",.05); Q=118; x0,y0=262,190; n=max(0.,(t-g)*9.5); O=_zigzag(150); done={p:i for i,p in enumerate(O[:int(n)+1]) if n>0}; X=lambda k,a=1.:x0+k*Q+(1-a)*1100; Y=lambda r:y0+r*Q
    for r in range(8):
        a=e(t,y+.15+.13*r,.45)
        if a>0: rr(c,24+(1-a)*1100,Y(r)-52,1300,104,24,"#D9A72B" if r%2==0 else "#C08F1C"); text(c,f"bus {r+1}",48+(1-a)*1100,Y(r)+15,42,BG,1,800,"l"); [face(c,X(k,a),Y(r),41,(.13*r+.02)%1) for k in range(8) if (r,k) not in done]
    if n>1: p=skia.Path(); p.addPoly([skia.Point(X(k),Y(r)) for r,k in O[:int(n)+1]],False); c.drawPath(p,P("#FFFFFF",.9,9))
    for (r,k),i in done.items():
        z=pop(n,i,.8)
        if z>0 and r<8 and k<8: balls(c,[[X(k),Y(r)]],43*z,rain([.47],.62)); text(c,str(i+1),X(k),Y(r)+14,(42 if i<99 else 34)*z,BG)
    rr(c,-20,-20,1120,128,0,"#0B1022"); text(c,"∞ buses with ∞ guests" if n<=0 else "their room numbers",540,82,72,YEL)
RHotel.disp=[("one quarter","one quarter")][:0]; RHotel.more="∞ buses? *Still fits.*"; RHotel.bonus=buses; RHotel.bonus_sound=lambda s:[(s.T.at("y","Count them",.05)+i/9.5,"mar",note(4+i%15),.4,math.sin(i)*.5) for i in range(int((s.T.last-s.T.at("y","Count them",.05))*9.5))]+[(s.T.start("y")+.3+.13*r,"clack",500.+40*r,.4,.3) for r in range(8)]
# ---- the snowflake's area
def area(s,c,t):
    T=s.T; y=T.start("y"); k=max(0.,(t-y-.25)/.7); n=int(k); p=max(.001,sm(k-n,0,.75)); f=lambda n:8/5-3/5*(4/9)**n; A=lerp(f(n),f(n+1),p) if n<7 else 1.6; x,yc,R=425,545,385
    s.flake(c,x,yc,R,min(6,n+1),p if n<6 else 1,0,1,5); c.save(); c.translate(x,yc); c.scale(R,R); c.drawPath(kpath(0),P(YEL,1,9/R)); c.restore(); g=e(t,T.at("y","It never",-.1),.5); c.drawCircle(x,yc,R+12,P(TEAL,g,7))
    text(c,"area",920,430,56,DIM,1,600); text(c,f"× {min(1.6,A):.2f}",920,530,92,YEL,1,800,"c",7)
RSnow.disp=RSnow.disp+[("one point six","1.6")]; RSnow.more="Area: *never past 1.6×*"; RSnow.bonus=area; RSnow.bonus_sound=lambda s:[(s.T.start("y")+.25+.7*i+.05*j,"mar",note(5+2*i+j*2),.35,j*.3) for i in range(6) for j in range(2)]
# ---- ten books far
def tower(s,c,t):
    T=s.T; y=T.start("y"); w=T.at("y","The tower",-.15); g=sm(t,w,.4); L=((3,"227"),(4,"1,674"),(5,"12,367"),(6,"91,380"),(7,"675,214"),(8,"4,989,191"),(9,"36,865,412"),(10,"272,400,600"))
    if g<1:
        c.saveLayerAlpha(None,int(255*(1-g)))
        for i,(k,n) in enumerate(L): a=e(t,y+.1+.24*i,.3); hot=i==7; yy=170+i*108; text(c,f"{k} books far",90,yy,62,YEL if hot else FG,a,800,"l"); text(c,n,985,yy,72 if hot else 62,YEL if hot else FG,a,800,"r")
        c.restore()
    if g>0:
        c.saveLayerAlpha(None,int(255*g)); X,Y,R=400,730,265; balls(c,[[X,Y]],R,np.array([0xFF3F7FE0],np.uint32)); h=R*5448/6371*sm(t,w+.3,1.3); c.drawLine(X,Y-R+4,X,Y-R-h,P(YEL,1,9)); c.drawCircle(X,Y-R-h,9,P("#FFFFFF")); text(c,"Earth",X,Y+24,70,FG,1,800,"c",7); text(c,"5,448 km",X+44,Y-R-h*.45,88,YEL,e(t,w+.9,.3),800,"l",7); text(c,"with books 2 cm thick",X+44,Y-R-h*.45+60,42,DIM,e(t,w+1.2,.3),600,"l"); c.restore()
RStack.disp=RStack.disp+[("two hundred seventy-two million","272 million"),("five thousand","5,000")]; RStack.more="10 books far: *272 million*"; RStack.bonus=tower; RStack.bonus_sound=lambda s:[(s.T.start("y")+.1+.24*i,"mar",note(4+i*2),.45,0) for i in range(8)]+[(s.T.at("y","The tower",.15)+.09*i,"mar",note(4+i),.35,0) for i in range(14)]
# ---- light on stretching space
def galaxy(c,x,y,r,rot,col):
    glow(c,x,y,r*1.5,col,.5)
    for arm in(0,math.pi):
        for i in range(46): q=(i+1)/46; a=rot+arm+3.6*q; c.drawCircle(x+r*q*math.cos(a),y+.62*r*q*math.sin(a),max(1.6,r*.085*(1.15-q)),P("#FFFFFF" if i%3==0 else col,.95))
    c.drawCircle(x,y,r*.17,P("#FFF3D0"))
def light(s,c,t):
    T=s.T; y=T.start("y"); D=T.last-y-.9; u=max(0.,min(1.,(t-y-.2)/D)); a_=1+11*u; L=350*a_; z=min(1.,800/L); x0,x1,Y=140,140+L*z,560; f=math.log(1+11*u)/math.log(12); x=x1-(x1-x0)*f
    for i in range(1,12): X=lerp(x0,x1,i/12); c.drawLine(X,Y-46,X,Y+46,P("#33467F",1,4))
    c.drawLine(x0,Y,x1,Y,P("#33467F",1,4)); galaxy(c,x0,Y,100,t*.5,"#8FA6FF"); galaxy(c,x1,Y,100,-t*.5,"#FF9FC2"); text(c,"us",x0,Y+140,56,FG); 
    q=skia.Path(); q.addPoly([skia.Point(X,Y-26*math.sin((X-x)*.16+t*9)*math.sin(math.pi*max(0,min(1,(X-x+10)/150)))) for X in np.linspace(x-10,min(x1,x+140),50)],False); f<1 and (c.drawPath(q,P(YEL,1,8)),glow(c,x,Y,90,YEL,.8),c.drawCircle(x,Y,13,P("#FFFFFF")))
    g=e(t,T.at("y","Space keeps",-.1),.3); label(c,"space stretches",540,300,84,FG,g); arrow(c,470,360,300,360,DIM,g,8); arrow(c,610,360,780,360,DIM,g,8); text(c,f"distance × {a_:.1f}",540,850,72,YEL)
    if f>=1: h=pop(t,y+.2+D,.35); glow(c,x0,Y,230*h,YEL,.7); label(c,"it gets here",560,960,84*h,TEAL)
RRope.more="Light does *the same*"; RRope.bonus=light; RRope.bonus_sound=lambda s:[(s.T.start("y")+.2+.21*i,"mar",note(18-i%17),.3,.8-.04*i) for i in range(int((s.T.last-s.T.start("y")-1.1)/.21))]+[(s.T.last-.7,"bell",note(12+2*i),.35,-.5) for i in range(2)]
# ---- the inside of a horn full of paint
def inside(s,c,t):
    T=s.T; y=T.start("y"); z=T.at("y","With a layer",-.1); Z=10**min(9.6,2.4*max(0,t-z)); s.wet=("#FF8A3D","#FFC38F"); v=sm(t,y+.1,1.5); s.horn(c,Z,1/max(.02,v),None,t,640); s.wet=RHorn.wet
    r=.1/(2.73*Z); q=f"{r*100:.1f} cm" if r>=.01 else f"{r*1000:.1f} mm" if r>=1e-3 else f"{r*1000:.3f} mm" if r>=1e-6 else f"{r*1e9:.0f} nanometers" if r>=1e-9 else "one atom" if r>1e-10*.6 else "less than an atom"
    if t>z: a=e(t,z,.3); R=s.R0/2.73; yy=540; arrow(c,860,yy,s.CX+8+R,yy,YEL,a,8); tag(c,q,"thick here",YEL,a)
    text(c,"?",870,640,220+14*math.sin(t*6),YEL,e(t,T.at("y","isn't the inside",-.05),.3)*(1-sm(t,z-.35,.25)))
RHorn.more="A layer *thinner than an atom*"; RHorn.bonus=inside; RHorn.bonus_sound=lambda s:[(s.T.start("y")+.1+.09*i,"mar",note(3+i//2),.3,0) for i in range(16)]+[(s.T.at("y","With a layer")+.17*i,"mar",note(20-i//2),.28,0) for i in range(int((s.T.last-s.T.at("y","With a layer")-.4)/.17))]
# ---- take out the last ball instead of the lowest one
def tie_v(s,T): s.S2=getattr(s,"S2",None) or Vase(seed=3,last=True); a=T.at("y","take out the last",.0); s.K2=[(T.start("y"),.25),(T.at("y","Same ten",0),s.S2.d["t0"][2]),(T.at("y","And now",.2),s.S2.dur-.1),(T.last,s.S2.dur-.1)]
def lifo(s,c,t):
    T=s.T; S=s.S2; K=s.K2; u=K[-1][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<b: u=x+(y-x)*max(0,t-a)/(b-a); break
    f=S.fr(u,len(S.d["X"])); X=S.d["X"][f]; A=S.d["A"][f]>0; w=S.WL; p=skia.Path(); p.moveTo(w[0][0],w[0][1]); p.lineTo(w[0][2],w[0][3]); p.lineTo(w[1][2],w[1][3]); p.lineTo(w[1][0],w[1][1]); q=skia.Path(p); q.close(); c.drawPath(q,P("#13204A")); I=np.nonzero(A&(X[:,1]>-60))[0]
    if len(I): balls(c,X[I]+0.,S.r,S.col[I]); [text(c,str(i+1),float(X[i,0]),float(X[i,1])+9,28 if i<99 else 23,BG) for i in I if X[i,1]>-30]
    c.drawPath(p,P("#C9D4F5",.95,12)); text(c,"OUT",905,150,56,TEAL)
    for i,(to,ox,oy) in enumerate(S.d["out"]):
        if u>=to: g=sm(u,to,.42) if t<K[2][0] else 1; a,b=818+(i%3)*87,215+(i//3)*76; x,y=lerp(ox,a,g),lerp(oy,b,g)-math.sin(math.pi*g)*200*(g<1); balls(c,[[x,y]],32,S.col[i*10+9:i*10+10]); text(c,str(i*10+10),x,y+11,31 if i<9 else 26,BG)
    n=T.at("y","And now",.1); k=int(np.searchsorted(S.d["t0"],u,"right")); text(c,"round",905,830,44,DIM,1,600); text(c,"∞" if t>=n else str(max(1,min(S.ROUNDS,k))),905,910,88,YEL); g=pop(t,T.at("y","infinitely many",-.05),.35); label(c,"∞ left",440,640,170*g,TEAL,min(1,g))
RVase.more="Take out the last: *∞ left*"; RVase.tie2=tie_v; RVase.bonus=lifo; RVase.bonus_sound=lambda s:s.mapped([(float(t),"mar",note(4+int(x//90)),min(.4,v/3600),(x-440)/500) for t,x,v in s.S2.d["E"]]+[(float(q[0]),"bell",note(10+i%5),.28,.6) for i,q in enumerate(s.S2.d["out"])],s.K2)
# ---- every price has a twin
def twins(s,c,t):
    T=s.T; a0=T.at("y","Zero point two",-.05); b=T.at("y","Every price",-.05); L=(("$0.25","$0.24999…",a0),("$5","$4.999…",b),("$9.99","$9.98999…",b+.45),("$100","$99.999…",b+.9))
    for i,(p,q,t0) in enumerate(L):
        g=pop(t,t0,.35); y=235+i*205
        if g<=0: continue
        c.save(); c.translate(300,y); c.rotate(-3+2*math.sin(t*2.2+i)); c.scale(g,g); r=skia.Path(); r.moveTo(-205,0); r.lineTo(-140,-72); r.lineTo(175,-72); r.lineTo(175,72); r.lineTo(-140,72); r.close(); c.drawPath(r,P(PAL[i])); c.drawCircle(-140,0,15,P("#0B1022")); text(c,p,28,30,fit(p,88,800,270),BG); c.restore()
        h=e(t,t0+.5,.3); text(c,"=",548,y+34,100,FG,h); text(c,q,812,y+32,fit(q,96,800,430),TEAL,h,800,"c",6)
RNines.disp=RNines.disp+[("Zero point two four, nine, nine, nine","0.24999…"),("one quarter","one quarter")]; RNines.more="Every price has *a twin*"; RNines.bonus=twins; RNines.bonus_sound=lambda s:[(q+.05*j,"mar",note(8+2*i+2*j),.45,-.3+.2*i) for i,q in enumerate((s.T.at("y","Zero point two",-.05),s.T.at("y","Every price",-.05),s.T.at("y","Every price",.4),s.T.at("y","Every price",.85))) for j in range(2)]
# ================================================================ four more rounds for the long version (12 questions)
def hilbert3(n):
    """8^n cell centers of the unit cube in the order in which the three-dimensional curve visits them (Skilling's method)"""
    N=1<<(3*n); k=np.arange(N); X=np.zeros((N,3),np.int64)
    for b in range(n):
        for d in range(3): X[:,d]|=((k>>(3*b+2-d))&1)<<b
    t=X[:,2]>>1; X[:,2]^=X[:,1]; X[:,1]^=X[:,0]; X[:,0]^=t; q=2
    while q!=1<<n:
        p=q-1
        for i in(2,1,0):
            m=(X[:,i]&q)>0; X[m,0]^=p; z=(X[:,0]^X[:,i])&p; z[m]=0; X[:,0]^=z; X[:,i]^=z
        q<<=1
    return (X+.5)/(1<<n)
_H3={}
def cube(s,c,t):
    T=s.T; y=T.start("y"); b=T.at("y","One line",-.05); d=T.at("y","and it fills",-.05); L=((y-.1,2,17,max(.4,b-y-.5)),(b,3,10,max(.5,d-b-.2)),(d,4,6.5,1.5)); i=max(k for k,q in enumerate(L) if t>=q[0] or k==0); t0,n,w,du=L[i]
    if n not in _H3: _H3[n]=hilbert3(n)
    p=_H3[n]-.5; N=len(p); up=max(.02,min(1,(t-t0)/du)); a=.55*t+.4; ca,sa=math.cos(a),math.sin(a); ce,se=math.cos(.5),math.sin(.5)
    def view(q): x=q[:,0]*ca-q[:,1]*sa; z=q[:,0]*sa+q[:,1]*ca; y_=q[:,2]; Y=y_*ce+z*se; Z=z*ce-y_*se; k=1500/(2.6+Z); return np.stack([540+x*k,540-Y*k],1),Z
    E=np.array([[x,y_,z] for x in(-.5,.5) for y_ in(-.5,.5) for z in(-.5,.5)]); e2,ez=view(E); G=[(i,j) for i in range(8) for j in range(i) if abs(E[i]-E[j]).sum()==1]
    [c.drawLine(*map(float,e2[i]),*map(float,e2[j]),P("#5870AD",.35,4)) for i,j in G if ez[i]+ez[j]>0]
    v,Z=view(p); m=max(1,int((N-1)*up)); o=np.argsort(-(Z[:m]+Z[1:m+1])); v=v.tolist()
    for j in o.tolist(): f=j/N; g=.55+.45*(.87-Z[j])/1.74; c.drawLine(*v[j],*v[j+1],P(hsv(f*.86,.62,g),1,w*(1.25-.35*Z[j])))
    up<1 and c.drawCircle(*v[m],w*1.1,P("#FFFFFF")); [c.drawLine(*map(float,e2[i]),*map(float,e2[j]),P("#8FA6E8",.55,4)) for i,j in G if ez[i]+ez[j]<=0]
RLine.more="One line *fills a whole cube*"; RLine.bonus=cube; RLine.bonus_sound=lambda s:[(s.T.start("y")+.055*i,"mar",note(4+(i*5)%17),.24,math.sin(i*.8)*.7) for i in range(int((s.T.last-s.T.start("y")-.4)/.055))]
# ---- one plus, two minus: half of the sum
def half(s,c,t):
    T=s.T; y=T.start("y"); D=[]; V=[0.]; p,q=1,2
    while len(D)<s.N: D.append(p); V.append(V[-1]+1/p); p+=2; [(D.append(-q),V.append(V[-1]-1/q)) for q in(q,q+2)]; q+=4
    D,V=D[:s.N],np.array(V[:s.N+1]); u=max(0,t-y-.1); n=min(s.N,u*4.6 if u<3 else 13.8+(u-3)**2*60); k=int(n); off=max(0,min(n,24)-8.5)
    for i,d in enumerate(D[:30]): z=pop(t,y+.05+.045*min(i,12),.25); s.card(c,d,62+106*(i-off),92,z,1,1. if i==k-1 and n<24 else 0)
    s.Y=lambda v:890-600*v; h=T.at("y","exactly half",-.1); g=e(t,h,.3); yy=s.Y(.34657); pn=P(YEL,g,6); pn.setPathEffect(skia.DashPathEffect.Make([18,16],0)); g>0 and c.drawLine(50,yy,1030,yy,pn); s.sums(c,V,D,k)
    if g>0: rich(c,"0.69 ÷ 2 = *0.35*",540,1010,104,g)
    elif k: text(c,f"{V[k]:.2f}",840,560,130,FG,1,800,"c",9)
    del s.Y
RShuffle.more="1 plus, 2 minus: *exactly half*"; RShuffle.bonus=half; RShuffle.bonus_sound=lambda s:[(s.T.start("y")+.1+i/4.6,"mar",note(9 if i%3==0 else 6-i%3),.4,0) for i in range(14)]+[(s.T.start("y")+3.1+.045*i,"mar",note(8-i%3),.2,0) for i in range(40)]+[(s.T.at("y","exactly half"),"bell",note(12),.35,.3)]
# ---- infinitely many jumps
def loophole(s,c,t):
    T=s.T; q=s.Q; a=T.at("y","infinitely many",-.05); b=T.at("y","Then one",.1); d=T.at("y","makes it",.35); g=T.at("y","And the whole",.0); w=sm(t,a,max(1.,d-a)); gone=sm(t,g,1.1)
    for y in range(5,-5,-1):
        for x in range(-5,6): rr(c,s.X(x)-q/2+3,s.Y(y)-q/2+3,q-6,q-6,14,"#1D2C5E" if y<1 else "#4A3A12" if (y,x)==(5,0) and t<d else "#111A38")
    c.drawLine(45,515,1035,515,P(YEL,1,7)); rg=np.random.default_rng(5).random((5,11))
    for k in range(5):
        for x in range(-5,6):      # the army thins out from far away to the middle
            r=(abs(x)+k)/9; z=1-sm(w,.75*(1-r)+.15*rg[k,x+5],.18); z=min(z,1); m=max(0,1-z); y=-k
            z>0 and face(c,s.X(x)*(1-.35*m)+540*.35*m,s.Y(y)-120*m-5*abs(math.sin(t*5+x)),35*z,.47,0)
    for i in range(26):           # jumps, faster and faster
        u=((t-a)*(.9+.05*i)+i*.137)%1; ph=(i*.618)%1; f=sm(t,a,.3)*(1-sm(t,d-.2,.4))
        if f>0: x0=540+(ph-.5)*900*(1-u); y0=lerp(900,s.Y(4),u); c.drawCircle(x0,y0-60*abs(math.sin(u*9)),9,P(YEL,f*.8))
    h=sm(t,d-.3,.45); h>0 and (glow(c,540,s.Y(5),190*h,YEL,.8),face(c,540,lerp(s.Y(3),s.Y(5),h)-40*math.sin(math.pi*h),42,.13,0))
    label(c,"∞ jumps",540,300,120*pop(t,a,.35),YEL,1-sm(t,d-.35,.2)); t>g+.2 and label(c,"army: 0",540,760,110*pop(t,g+.4,.35),TEAL)
RArmy.more="∞ jumps: *one makes it*"; RArmy.bonus=loophole; RArmy.bonus_sound=lambda s:[(s.T.at("y","infinitely many")+2.4*(1-.93**i)/(1-.93**45),"mar",note(4+(i*5)%13),.3,math.sin(i)*.6) for i in range(45)]+[(s.T.at("y","makes it",.1)+.07*i,"bell",note(10+2*i),.4,0) for i in range(3)]
# ---- on would be fine, off would be fine
def both(s,c,t):
    T=s.T; a=T.at("y","If it was on",-.05); b=T.at("y","If it was off",-.05); d=T.at("y","The question",-.05); Y,H=s.TY,s.BH; m=560; X=lambda q:s.X0+(m-s.X0)*q/2; on=1. if a<=t<b else 0.; s.bulb(c,on if t>=a else 0,1. if t<a or t>=d else 0.)
    rr(c,s.X0,Y,s.X1-s.X0,H,0,"#0D1428")
    for i in range(9): x0,x1=X(2-2.**(1-i)),X(2-2.**-i); c.drawRect(skia.Rect.MakeLTRB(x0,Y,x1,Y+H),P("#FFD34D" if i%2==0 else "#3A4C86")); x1-x0>70 and text(c,"on" if i%2==0 else "off",(x0+x1)/2,Y+H*.66,46 if i>1 else 54,BG if i%2==0 else FG)
    if a<=t<d: z=t<b; g=sm(t,a if z else b,.35); c.drawRect(skia.Rect.MakeLTRB(m,Y,lerp(m,s.X1,g),Y+H),P("#FFD34D" if z else "#3A4C86")); text(c,"on" if z else "off",(m+s.X1)/2,Y+H*.66,70,BG if z else FG,g); u=pop(t,(a if z else b)+.45,.3); u>0 and (c.drawCircle(905,330,74*u,P(TEAL)),c.drawPath((lambda p:(p.addPoly([skia.Point(905-32*u,332),skia.Point(905-8*u,332+26*u),skia.Point(905+36*u,332-28*u)],False),p)[1])(skia.Path()),P(BG,1,16)))
    elif t>=d: text(c,"?",(m+s.X1)/2,Y+H*.8,110+8*math.sin(t*6),YEL)
    c.drawRect(skia.Rect.MakeLTRB(s.X0,Y,s.X1,Y+H),P("#5870AD",1,4,0)); c.drawLine(m,Y-34,m,Y+H+14,P(FG,1,8)); text(c,"2:00",m,Y+H+66,54,YEL); text(c,"0:00",s.X0,Y+H+62,46,DIM,1,600,"l")
RLamp.more="Both would fit. *Still no answer.*"; RLamp.bonus=both; RLamp.bonus_sound=lambda s:[(s.T.at("y","If it was on"),"clack",1500.,.9,0),(s.T.at("y","If it was off"),"clack",900.,.9,0),(s.T.at("y","If it was on",.45),"mar",note(12),.5,0),(s.T.at("y","If it was off",.45),"mar",note(12),.5,0)]
