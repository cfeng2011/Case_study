"""How the lead gets into a pencil: no drilled hole, but two flat pieces of wood with grooves, glued together around eight leads and cut into eight pencils."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from pencil import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
T0=np.array([0,.2,1.55]); N=8; PW=.76; TH=.34; L=4.8; Y0,Y1=-2.4,2.4; RG=.125; Z0=.10; ZS=Z0+TH; AP=.30      # pitch, thickness of a board, length; groove; height of the seam; half the flat-to-flat size
COL=["#F2404F","#FF8A1F","#FFC21F","#39B864","#2FB7C9","#3B6FE0","#8A54E0","#FF6FB0"]; XP=[(i-(N-1)/2)*PW for i in range(N)]
HK=1.95; PS=math.radians(-24)      # the pencil at the start: scale, turned to the right
def boardprof(up):
    """outline of a board with eight half-round grooves"""
    w=N*PW/2+.10; s=1 if up else -1; o=[(-w,0)]
    for x in XP: o+=[(x-RG*math.cos(a),s*RG*math.sin(a)) for a in np.linspace(0,math.pi,11)]
    o+=[(w,0),(w,s*TH),(-w,s*TH)]; return o if up else o
def build():
    global hook,up_,bot,ld1,drill,low,upp,fill,leads,glue,cut1,cut2,pens,shells,fr,seam
    room(wall=9.6); lights(2500,640,size=5); board(10.4,8.6); box("matt",(0,0,.03),(8.6,6.6,.08),mat("matc","#1F6F8F",.75),.04); w=wood("cedar"); gr=graphite(); st=mat("steel","#DCE2EA",.26,metal=.72,spec=.6); ye=mat("pye","#FFC21F",.35,spec=.5,coat=.4); wh=mat("glu","#FFFFFF",.18,spec=.7,coat=.8,emit=.10)
    # the pencil at the start: two halves and the lead, tip at the back
    a=.32; r=.115; LL=2.75; up_=group("hup",half("hu",a,r,LL,ye,w,True)+[]); bot=group("hlo",half("hl",a,r,LL,ye,w,False)); ld1=lead("hld",r*.98,LL+.015,gr); hook=group("hook",[up_,bot,ld1]); hook.scale=(HK,)*3; hook.rotation_mode="XYZ"
    # a drill
    hx=np.linspace(0,1,90); h=[mesh("dr",*tube([(.115*math.cos(u*TWO*5+k*math.pi),1.5*u,.115*math.sin(u*TWO*5+k*math.pi)) for u in hx],.062,8),st) for k in(0,1)]; drill=group("drill",h+[lathe_y("dc",[(0,1.72),(.10,1.50),(.10,0),(.10,-.05)],st),lathe_y("dk",[(.16,0),(.30,-.12),(.38,-.55),(.38,-.95),(0,-.95)],mat("dark","#232B40",.45)),lathe_y("db",[(.36,-.95),(.62,-1.05),(.66,-2.6),(0,-2.7)],mat("drb","#E5433B",.4,coat=.4))])
    # boards, fillers in the grooves, leads, glue
    low=slab("low",[(x,z) for x,z in boardprof(False)],L,w); upp=slab("upp",boardprof(True),L,w); fill=[slab("fi",[(RG*1.0*math.cos(a),-RG*1.0*math.sin(a)) for a in np.linspace(0,math.pi,11)],L,w) for _ in XP]; leads=[lathe_y("ld",[(0,-L/2+.012),(RG*.985,-L/2+.012),(RG*.96,L/2+.02),(0,L/2+.02)],gr,20) for _ in XP]
    e=[-N*PW/2-.08]+[x for p in XP for x in(p-RG-.03,p+RG+.03)]+[N*PW/2+.08]; glue=[box("gl",((e[i]+e[i+1])/2,0,0),(e[i+1]-e[i],L-.06,.018),wh,0) for i in range(0,len(e),2)]
    # the two cutters
    ra=mat("cutr","#E5433B",.4,coat=.4); tx=lambda o:setattr(o,"rotation_euler",(0,math.pi/2,0)) or o
    cut1=group("cut1",[tx(lathe("ax",[(0,-3.75),(.13,-3.75),(.13,3.75),(0,3.75)],st,20))]+[slab("gear",[((.62 if k%2 else .52)*math.cos(k*TWO/36),(.62 if k%2 else .52)*math.sin(k*TWO/36)) for k in range(36)],.20,st,.0) for _ in XP]+[tx(lathe("hubc",[(0,-.17),(.30,-.17),(.30,.17),(0,.17)],ra,24)) for _ in XP])
    for o,x in zip(cut1.children[1:1+N],XP): o.rotation_euler=(0,0,math.pi/2); o.location=(x,0,0)
    for o,x in zip(cut1.children[1+N:],XP): o.location=(x,0,0)
    pr=[(.0,-N*PW/2-.05),(.80,-N*PW/2-.05)]
    for x in XP: pr+=[(.80,x-PW/2+.02),(.52,x-AP*.55),(.52,x+AP*.55),(.80,x+PW/2-.02)]
    pr+=[(.80,N*PW/2+.05),(0,N*PW/2+.05)]; cut2=group("cut2",[tx(lathe("vc",pr,st,48)),tx(lathe("ax",[(0,-3.9),(.13,-3.9),(.13,3.9),(0,3.9)],ra,20))]+[box("kn",(x,.66*math.cos(k*TWO/10),.66*math.sin(k*TWO/10)),(PW*.5,.05,.05),mat("dark"),0) for x in XP for k in range(10)])
    # eight pencils without paint, and the paint
    pens=[]; shells=[]; sm_=mat("seam","#8A4F22",.8); k=1.018
    for x,c in zip(XP,COL):
        o=half("pu",AP,RG,L-.04,w,w,True,tip=False)+half("pl",AP,RG,L-.04,w,w,False,tip=False); pens.append(group("pen",o)); m=mat("pc"+c,c,.35,spec=.5,coat=.5); sh=half("su",AP*k,RG,L-.06,m,w,True,tip=False)+half("sl",AP*k,RG,L-.06,m,w,False,tip=False); [show(q,False) for q in(sh[1],sh[3])]; shells.append(group("she",[sh[0],sh[2]]))
    c=AP/math.cos(math.pi/6); seam=[[box("sea",(s*(c+RG)/2,(L-.04)/2,0),(c-RG-.01,L-.03,.016),sm_,0) for s in(-1,1)] for _ in XP]
    for g,q in zip(pens,seam):
        for o in q: o.parent=g
    fr=[Friend("yellow",-2.5,5.9,.35,1.2),Friend("green",2.5,5.9,.35,1.2,lean=-.28)]
TWO=math.tau
def wipe(t,t0,d): return max(0.,min(1.,(t-t0)/d))
def yscale(o,s,full=L,y1=Y1,mid=True):
    """keeps the back end, shortens from the front; s: what is left"""
    s=max(1e-4,s); o.scale=(1,s,1); o.location.y=y1-(full*s/2 if mid else full*s)
def pose(t):
    dri,howq,go,a_,take,groo,lead_,glu,cutb,eigh,look,line_=[Q(k) for k in("dri","howq","go","a_","take","groo","lead_","glu","cutb","eigh","look","line_")]; bl=[1.3,3.7,6.1,9.0,12.2,15.7,19.1,22.4,25.5,28.9]
    # the pencil at the start
    on=t<take+.1; q=sm(t,take-.35,.35); op=sm(t,a_-.02,.55); dx=np.array([math.sin(-PS),math.cos(PS),0]); ctr=np.array([-.55,-2.15,.72]); hook.location=tuple(ctr+np.array([7.5*q*q,0,.3*op])); hook.rotation_euler=(0,0,PS); show_all(hook,on); bob=.05*math.sin(t*2.)
    c0=.32/math.cos(math.pi/6); be=-math.radians(118+4*math.sin(t*2.2))*op; up_.location=(-c0+c0*math.cos(be)-.10*op,0,-c0*math.sin(be)+.10*op); up_.rotation_euler=(0,be,0); ld1.location=(0,0,(.07+.5*bob)*op)
    # the drill: comes, touches nothing, and has to go
    u=sm(t,.10,.75)*(1-sm(t,dri+.62,.32)); don=t<dri+1.05; show_all(drill,don); tipy=-2.05-2.6*(1-u)+.05*math.sin(t*31)*u; drill.scale=(1.35,)*3; M=Matrix.Translation(tuple(ctr))@Matrix.Rotation(PS,4,"Z")@Matrix.Translation((0,(tipy)*1.,0))@Matrix.Rotation(t*26,4,"Y")@Matrix.Scale(1.35,4); drill.matrix_world=M
    # lower board, grooves
    P=t>=take-.05 and t<99; zt=drop(t,take+.02,3.4,.34); zt=0. if zt>50 else zt; vis=t>=take+.02; c1=wipe(t,groo+.20,1.15); c2=wipe(t,cutb+.28,1.25); blk=c2<1
    low.location=(0,0,ZS+zt); upz=drop(t,glu+.62,3.2,.34); upv=t>=glu+.62; upp.location=(0,0,ZS+(upz if upv else 0)); show(low,vis and blk); show(upp,upv and blk)
    if c2>0: yscale(low,1-c2); yscale(upp,1-c2)
    else: low.scale=upp.scale=(1,1,1); low.location.y=upp.location.y=0
    for o,x in zip(fill,XP): show(o,vis and c1<1); o.location=(x,0,ZS+zt+.001); yscale(o,1-c1)
    for i,(o,x) in enumerate(zip(leads,XP)): z=drop(t,lead_+.10+.10*i,2.6,.28); show(o,z<50); o.location=(x,0,ZS+(z if z<50 else 0))
    g=wipe(t,glu+.05,.50)
    for o in glue: show(o,g>0 and not(upv and upz<.02)); o.scale=(1,max(1e-4,g),1); o.location=(o.location.x,Y0+.03+(L-.06)*g/2,ZS+.006)
    # cutters
    def roll(G,c,t0,d,R,h):
        v=sm(t,t0-.42,.40)*(1-sm(t,t0+d+.02,.45)); yy=Y0-.1+(L+.5)*c; G.location=(0,yy if 0<c<1 else (Y0-.1-.5*(1-v) if c<=0 else Y0-.1+L+.5+.6*(1-v)),h+4.2*(1-v)); G.rotation_euler=(-(t-t0)*13,0,0); show_all(G,v>.01)
    roll(cut1,c1,groo+.20,1.15,.62,ZS+.62-RG); roll(cut2,c2,cutb+.28,1.25,.8,ZS+.02+.80)
    # pencils: cut free, a little apart, painted
    ap=sm(t,eigh+.25,.45); z_=ZS*(1-ap)+(Z0+AP+.02)*ap
    for i,(g,s,x) in enumerate(zip(pens,shells,XP)):
        pv=c2>0 and t>=cutb; hopp=hop(t,eigh+.30+.07*i,.36,.45); xx=x*(1+.155*ap); g.location=(xx,Y0+.018,z_+hopp); show_all(g,pv); k=wipe(t,eigh+.30+.07*i,.45); s.location=(xx,Y0+.03,z_+hopp); s.scale=(1,max(1e-4,k),1); show_all(s,k>0)
        if pv: leads[i].location=(xx,0,z_+hopp)
    jy=sum(hop(t,T_,.36,.4) for T_ in(a_+.35,a_+.75,eigh+.55,eigh+.95))
    for i,f in enumerate(fr): f.pose(t,(f.p[0],f.p[1],f.p[2]),(.25*(1-2*i),-1.0) if t<look else (.35*(1-2*i),-1.15),(.1-.9*sm(t,howq,.3)*(1-sm(t,a_,.2))) if t<a_+.2 else 1.,jy if i==0 else sum(hop(t,T_+.12,.36,.4) for T_ in(a_+.35,a_+.75,eigh+.55,eigh+.95)),[b+.6*i for b in bl])
    # camera: close at the end of the pencil, the whole table, and down to the end of one pencil
    z1=max(1-sm(t,howq-.15,.6),.66*sm(t,go-.10,.5)*(1-sm(t,take-.45,.5))); z2=sm(t,look-.10,1.0); el=math.radians(33-15*z2+3*z1); c_=np.array([0,-math.cos(el),math.sin(el)]); E3=np.array([XP[3]*1.155,Y0,Z0+AP+.02]); A=T0*(1-z1)*(1-z2)+np.array([-.30,-2.0,1.15])*z1+(E3+np.array([0,0,-.02]))*z2; w=math.exp(math.log(7.9)*(1-z1)*(1-z2)+math.log(5.0)*z1+math.log(1.75)*z2); camera(tuple(A+21.*(c_+np.array([.02*math.sin(t*.3),0,0]))),tuple(A),w)
    anchor("end",tuple(ctr+np.array([0,-.05,0]))); anchor("cy1",(0,Y0+L*c1,ZS)); anchor("cy2",(0,Y0+L*c2,ZS)); cr=AP/math.cos(math.pi/6); [anchor(f"m{i}",(E3[0]+d,Y0+.02,E3[2])) for i,d in enumerate((-cr,-RG,RG,cr))]; anchor("wl",(-N*PW/2,Y0+L*(c1 if t<cutb else c2),ZS+.1)); anchor("wr",(N*PW/2,Y0+L*(c1 if t<cutb else c2),ZS+.1))
def show_all(g,on):
    for o in g.children: show(o,on); show_all(o,on)
if __name__=="__main__": build(); run(pose)
