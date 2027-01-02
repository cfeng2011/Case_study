"""The lockstitch: the needle (its eye is at the tip) pushes the top thread through the cloth and leaves a loop when it rises; the point of the turning hook catches the loop and carries it around the whole lower spool, which sits loosely in its frame; then the loop is pulled tight around the lower thread."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.16
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
TWO=math.tau; ZT,ZB,ZM=1.24,.90,1.07; ZC,RB,RH=-2.40,1.0,1.75; ST=.95; EYE=.40; WB=.34      # cloth top, bottom, middle; spool: center, radius; radius of the hook's point; stitch; eye above the tip; half the spool's width
TH=.062                                                                          # thread
def smooth(P,K,win=7):
    P=np.asarray(P,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; s=np.linspace(0,d[-1],K); X=np.stack([np.interp(s,d,P[:,i]) for i in range(3)],1)
    for _ in range(3): Y=np.pad(X,((win//2,win//2),(0,0)),"edge"); Z=np.stack([np.convolve(Y[:,i],np.ones(win)/win,"valid") for i in range(3)],1); Z[0]=X[0]; Z[-1]=X[-1]; X=Z
    return X
def cyc(t):
    """how many stitches are done at the time t, with the fraction: the whole machine hangs on this number"""
    cd,a_,tip,push,back,grab,arou,only,tigh,fact=[Q(k) for k in("cd","a_","tip","push","back","grab","arou","only","tigh","fact")]; NA=round(1.5*(cd-.1)); N=NA
    K=[(0,0),(cd-.1,NA),(a_+.30,N),(a_+.85,N+.385),(a_+1.25,N+.50),(a_+1.85,N+.677),(a_+2.35,N+.93),(tip-.30,N+1.),(tip+.05,N+1.08),(push,N+1.08),(push+1.2,N+1.30),(back+.15,N+1.30),(back+1.15,N+1.385),(grab+.15,N+1.385),(grab+1.0,N+1.455),(arou+.1,N+1.475),(arou+1.55,N+1.632),(only+1.9,N+1.640),(tigh+.1,N+1.655),(tigh+1.15,N+1.90),(tigh+1.7,N+2.)]
    if t>=fact-.1: return N+2.+4.*max(0,t-max(fact-.1,tigh+1.7))
    for (a,x),(b,y) in zip(K,K[1:]):
        if a<=t<b: u=(t-a)/(b-a); return x+(y-x)*(u if a==0 else u*u*(3-2*u)*.6+.4*u)
    return K[-1][1]
def tipz(p):
    c=lambda a,b,u: a+(b-a)*(1-math.cos(math.pi*u))/2
    return c(2.,-1.36,p/.30) if p<.30 else c(-1.36,-1.16,(p-.30)/.085) if p<.385 else c(-1.16,2.,(p-.385)/.415) if p<.80 else 2.
def build():
    global needle,bar,hookg,bob,red,blue,sts,cl,panel,fr,qh
    room(wall=8.,z=-5.9); lights(2500,800,key=(-7,-12,11),size=6); area("low",(3,-11,-5),(0,0,-2),6,420,"#FFE9D6"); teal=mat("teal","#17A096",.45,spec=.5,coat=.3); cream=mat("cream","#F4EEE2",.45,spec=.5,coat=.3); st=mat("steel","#DCE2EA",.22,metal=.8,spec=.6); gold=mat("gold","#FFB81F",.28,metal=.55,spec=.6,coat=.4); dk=mat("dark","#34404F",.4,metal=.5)
    rd=mat("redt","#F0182F",.5,spec=.3); bl=mat("bluet","#1F6BFF",.5,spec=.3)
    box("base",(0,3.1,-2.6),(13,3.4,6.70),teal,.12); [box("plate",(s*3.02,1.25,.82),(5.48,2.5,.12),st,.02) for s in(-1,1)]
    cl=[box("c1",(0,1.25,(ZB+ZM)/2),(13,2.5,ZM-ZB-.006),mat("cl1","#FFE08A",.9),.03),box("c2",(0,1.25,(ZT+ZM)/2),(13,2.5,ZT-ZM-.006),mat("cl2","#C9F0D2",.9),.03)]
    box("head",(0,.45,5.85),(1.9,2.3,3.9),cream,.28); box("arm",(4.,.75,6.3),(7.,1.7,2.4),cream,.28); box("stripe",(3.9,-.115,6.3),(5.6,.03,.34),teal,.0); box("col",(6.1,1.3,3.),(1.7,2.2,7.),cream,.25)
    n=lathe("nd",[(0,0),(.035,.10),(.085,.30),(.10,.55),(.10,2.62)],st,24); ey=ball("eye",(0,-.085,EYE),.060,mat("hole","#10151D",.6),20,scale=(.75,.5,1.7)); ey2=ball("eye2",(0,.085,EYE),.060,mat("hole"),20,scale=(.75,.5,1.7)); b=lathe("nb",[(0,2.6),(.20,2.6),(.23,2.64),(.23,7.)],st,24); needle=group("needle",[n,ey,ey2,b])
    # the spool: two clear discs, blue thread between them
    cf=mat("clear","#DDF1FF",.12,emit=.10,alpha=.30,spec=.7); rim=mat("rim","#F2F8FF",.35,emit=.08,coat=.3); o=[]
    for s in(-1,1):
        for r0,r1 in((.86,RB),(.16,.36)): d=lathe("fl",[(r0,-.035),(r1,-.035),(r1,.035),(r0,.035),(r0,-.035)],rim,64); d.rotation_euler=(math.pi/2,0,0); d.location=(0,s*WB,0); o.append(d)
        for k in range(6): a=k*TWO/6; b_=box("sp",(.62*math.cos(a),s*WB,.62*math.sin(a)),(.62,.055,.13),rim,.02); b_.rotation_euler=(0,-a,0); o.append(b_)
    q=lathe("coil",[(.22,-.30)]+[(.26+.085*i+.03*(i%2),-.30) for i in range(8)]+[(.88+.035*(i%2),-.28+.07*i) for i in range(9)]+[(.22,.30)],bl,64); q.rotation_euler=(math.pi/2,0,0); hb=lathe("hub",[(0,-.40),(.20,-.40),(.20,.40),(0,.40)],mat("hubm","#F2F8FF",.4),32); hb.rotation_euler=(math.pi/2,0,0); ho=lathe("hubh",[(0,-.415),(.10,-.415),(0,-.40)],mat("hole"),24); ho.rotation_euler=(math.pi/2,0,0); bob=group("bob",o+[q,hb,ho])
    # the hook: a turning plate behind, and a curved finger with a point that reaches around the spool
    pl=lathe("hp",[(0,-.05),(1.60,-.05),(1.66,0),(1.60,.05),(0,.05)],dk,72); pl.rotation_euler=(math.pi/2,0,0); pl.location=(0,.90,0);
    V=[];F=[]; n_=40
    for i in range(n_+1):
        u=i/n_; a=math.radians(-96+96*u); k=(1-u)**.75; y1=.24+.66*k; y0=.24-.34*min(1,k*1.5)*(1-.25*(1-k)); th=.03+.13*min(1,(1-u)*4); ro=RH+.05; ri=ro-th
        for r,y in((ri,y0),(ro,y0),(ro,y1),(ri,y1)): V.append((r*math.cos(a),y,r*math.sin(a)))
    for i in range(n_):
        for j in range(4): a,b=4*i+j,4*i+(j+1)%4; F.append((a,b,b+4,a+4))
    F+=[(3,2,1,0),(4*n_,4*n_+1,4*n_+2,4*n_+3)]; fi=crisp(mesh("fi",V,F,gold),35); bolts=[ball("bo",(.95*math.cos(a),.83,.95*math.sin(a)),.10,gold,16) for a in(0,TWO/3,2*TWO/3)]; hookg=group("hookg",[pl,fi]+bolts); hookg.location=(0,0,ZC)
    K=260; red=mesh("red",*tube(np.stack([np.linspace(0,1,K),np.zeros(K),np.zeros(K)],1),TH,12),rd); blue=mesh("blue",*tube(np.stack([np.linspace(0,1,90),np.zeros(90),np.zeros(90)],1),TH,12),bl)
    def stitch():
        y=-.05; up=smooth([(ST-.05,y,ZT+.05),(.16,y,ZT+.06),(.05,y,ZT),(.035,y,ZM-.03),(-.035,y,ZM-.03),(-.05,y,ZT),(-.05,y,ZT+.05)],70,5); lo=smooth([(ST-.05,y,ZB-.05),(.16,y,ZB-.06),(.05,y-.04,ZB),(.02,y-.06,ZM+.05),(-.02,y-.02,ZM+.05),(-.05,y,ZB),(-.05,y,ZB-.05)],70,5); return group("st",[mesh("su",*tube(up,TH,10),rd),mesh("sl",*tube(lo,TH,10),bl)])
    sts=[stitch() for _ in range(7)]
    panel=group("panel",[box("pn",(0,-1.35,-2.62),(13,.2,6.64),teal,.08),box("pn2",(0,-1.47,-2.40),(3.5,.06,3.5),mat("teal2","#0E7E77",.5),.35)])
    fr=[Friend("yellow",-2.75,1.35,ZT+.74,.74),Friend("green",2.75,1.35,ZT+.74,.74,lean=-.25)]
def pose(t):
    cd,a_,tip,push,back,grab,arou,only,tigh,one,fact=[Q(k) for k in("cd","a_","tip","push","back","grab","arou","only","tigh","one_","fact")]; P=cyc(t); p=P%1.; zt=tipz(p); ze=zt+EYE; f=ST*sm(p,.90,.10); fb=[1.2,3.6,6.3,9.2,12.3,15.5,18.6,21.9,25.2,28.4,31.]
    needle.location=(0,0,zt); phi=90+720*(p-.385); hookg.rotation_euler=(0,-math.radians(phi),0)
    lo=sm(t,only-.1,.3)*(1-sm(t,tigh-.25,.3)); bx,bz=.07*lo*math.sin(t*11),.10*lo*abs(math.sin(t*8)); by=0; bob.location=(bx,by,ZC+bz); bob.rotation_euler=(0,lo*.12*math.sin(t*9),0)
    # finished stitches
    for k,o in enumerate(sts): x=ST*k+f; o.location=(x,0,0); v=(k>=1 or p>=.90) and x<5.6; [show(c,v) for c in o.children]
    x0=(ST if p<.90 else f)-.05; y=-.05; top=[(x0,y,ZT+.05)]; eyeF,eyeB=(0,-.13,ze),(0,.13,ze); up=[(0,-.14,ze+.22),(0,-.14,zt+2.5),(0,-.18,4.4)]; hole=lambda s,yy:[(s*.045,yy,ZT+.03),(s*.045,yy,ZB-.02)]; E=None
    if p>=.385 and p<.90:
        if p<.677: a=math.radians(phi-6); E=np.array([(RH-.06)*math.cos(a),.24-.14*min(1,(phi-90)/50),ZC+(RH-.06)*math.sin(a)]); G=sm(phi,105,60)
        else:
            v=(p-.677)/(.90-.677); a=math.radians(294+116*min(1,v/.5)); e1=np.array([(RH+.02)*math.cos(a),.1*(1-min(1,v/.5)),ZC+(RH+.02)*math.sin(a)]); u=sm(v,.5,.5); E=e1*(1-u)+np.array([0,-.05,ZM-.03])*u; G=1-sm(v,.42,.4)
        S=np.array([0,0,ZB-.02]); B=lambda s:min(1,s/.34)*min(1,(1-s)/.16); leg=lambda s0,sg,y0:[tuple(S*(1-s)+E*s+np.array([s0*.045*(1-s),(y0*(1-s))+sg*G*B(s),0])) for s in np.linspace(0,1,15)[1:-1]]
        A=top+[(.14,y,ZT+.06)]+hole(1,-.03)+leg(1,-.56,-.03)+[tuple(E)]; Z=leg(-1,.60,.06)[::-1]
        if ze<ZB-.10 and p<.60: Z=Z if p>.47 else Z[:5]; A+=(Z if p>.47 else [])+[eyeB,eyeF]+up
        else: A+=Z+hole(-1,.05)[::-1]+[eyeB if ze>ZT+.1 else (-.05,.10,max(ze,ZT+.06)),eyeF if ze>ZT+.1 else (-.03,-.05,max(ze,ZT+.1))]+up
    elif p>=.90 or ze>ZT+.06: A=top+[(x0*.55,y,lerp(ZT+.05,ze,.30)),eyeB,eyeF]+up
    else:
        b=sm(p,.30,.085)*(.44 if p>=.30 else 0); A=top+[(.14,y,ZT+.06),(.03,.06,ZT+.02),(.0,.12,ZB-.02)]+([(0,.14+.55*b,ze+(ZB-ze)*.60),(0,.14+b,ze+.30),(0,.14+.62*b,ze+.06)] if b>0 else [(0,.13,(ze+ZB)/2)])+[eyeB,eyeF]+up
    move(red,tube(smooth(A,260),TH,12)[0])
    xh=(ST if p<.90 else f)-.05; c,s=math.cos(math.radians(62)),math.sin(math.radians(62)); qx=np.array([.94*c+bx,-.36,ZC+.94*s+bz]); top_=np.array([xh,y,ZB-.05]); L=[tuple(top_)]
    if p>=.677 and p<.90 and E is not None:
        xl=qx[0]+(top_[0]-qx[0])*(E[2]-qx[2])/(top_[2]-qx[2])
        if E[0]<xl or v>.72: L+=[(E[0]+.10,y,min(E[2]+.02,ZB-.05)),(E[0]+.03,y-.02,E[2]+.09 if E[2]>ZB-.3 else E[2]+.05)]+([(E[0]-.05,y,ZB-.08)] if E[2]>ZB else [])
    L+=[tuple(qx),(.97*math.cos(math.radians(80))+bx,-.25,ZC+.90*math.sin(math.radians(80))+bz)]; move(blue,tube(smooth(L,90,5),TH,12)[0])
    # the cover with the question mark goes away
    g=sm(t,a_-.05,.45); panel.location=(-12*g*g,0,-1.0*g); [show(o,g<1) for o in panel.children]
    jy=lambda d:sum(hop(t,T_+d,.34,.30) for T_ in(a_+.5,a_+.9,one+.1,one+.5,fact+1.6,fact+2.0)); wob=.05*max(0,math.sin(P*TWO)) if (t<cd or t>fact) else 0; fear=sm(t,Q("how_"),.3)*(1-sm(t,a_,.2))
    for i,q in enumerate(fr): s_=1-2*i; q.pose(t,q.p,(.75*s_,-.55 if t>a_ else -.2),.95-1.5*fear,jy(.1*i)+wob,[b+.6*i for b in fb])
    # camera
    z0=sm(t,a_-.05,.6)*(1-sm(t,fact-.35,.6)); za=sm(t,tip-.45,.55)*(1-sm(t,push+.1,.9)); zl=sm(t,push+.1,.9)*(1-sm(t,grab+.75,.8)); zs=sm(t,tigh+.25,.9)*(1-sm(t,fact-.35,.6)); zw=max(0,z0-za-zl-zs); r=max(0,1-za-zl-zs-zw); az=math.radians(14*r+27*(zw+zs)+24*za+34*zl); el=math.radians(13*r+14*zw+13*za+12*zl+13*zs); w=math.exp(math.log(7.9)*r+math.log(5.3)*zw+math.log(4.0)*za+math.log(3.5)*zl+math.log(4.2)*zs)
    A=np.array([0,0,-.62])*r+np.array([0,0,-1.42])*zw+np.array([.1,0,1.30])*za+np.array([-.05,0,-.15])*zl+np.array([.35,0,.15])*zs; camera(tuple(A+22.*np.array([-math.sin(az)*math.cos(el)+.03*math.sin(t*.35),-math.cos(az)*math.cos(el),math.sin(el)])),tuple(A),w)
    anchor("eye",(0,-.13,ze)); anchor("q",(0,-1.5,-2.40)); anchor("bob",(0,-.4,ZC)); anchor("loop",(0,.55,ze+.3)); anchor("top",(0,-.1,2.6)); anchor("bot",(.55,-.36,-1.2)); anchor("st",(f,-.1,ZT)); anchor("bl",(-1.9,0,ZC)); anchor("br",(1.9,0,ZC)); anchor("b0",(0,0,ZC-1.9)); anchor("red",(-.0,-.1,3.0)); anchor("pnl",(0,-1.5,.0)); anchor("hk",(RH*math.cos(math.radians(phi)),.2,ZC+RH*math.sin(math.radians(phi))))
if __name__=="__main__": build(); run(pose)
