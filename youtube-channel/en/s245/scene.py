"""How much one pencil can write: the sheets pile up under it while it gets shorter and shorter, 26 volunteers watch, and at the end there is a whole novel and still a stub."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.34
from pencil import *; from places import rslab
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["ten_","note_","cd","go","a_","penn","vol","copi","just","hund","stub","ever","lose","total"]
ten_,note_,cd,go,a_,penn,vol,copi,just,hund,stub,ever,lose,total=[Q(k,1e6) for k in E_]
TAU=math.tau; AH=.30; TN=.30; PL=5.25; LAST=3.97; PX,PY=1.15,-.75; PW,PH=3.5,4.3; NL=13; EW=hund+1.15
def rnd(i,k): return float(np.sin(i*12.9898+k*78.233)*43758.5453%1)
def words(t):
    """how many words are written"""
    if t<penn-.2: return 250*min(10.,(t/max(.1,ten_))*9 if t<ten_ else 9+min(1,(t-ten_)))+ (0 if t<note_ else 9000*sm(t,note_-.1,1.3))
    return 100388*max(0.,min(1.,(t-copi)/(EW-copi)))**1.6
def build():
    global pc,page,lines,pile,slide,book,fr,bar,leaf
    room(wall=10.6,z=-3.4,col="#FFFFFF",wtex="wall",frames=False); lights(2500,700,size=5); board(10.4,8.6); pw=mat("paper","#FFFDF6",.85,spec=.15); pe=mat("pedge","#E9E2D0",.9,spec=.1); w=wood("cedar",sc=(5.,.4,5.)); ink=mat("ink","#3A4050",.7,spec=.2); stl=mat("ferr","#C9D2E0",.25,metal=.85); er=mat("rub","#FF8FA8",.7)
    pc=Sharp("p",6,AH,.10,PL,mat("pc","#FFC21F",.32,spec=.5,coat=.5),w,TN,N=72,K=6,K2=3); pc.cut(0.); show(pc.g,False); pc.cap=[lathe_y("f",[(0,PL-.02),(.325,PL-.02),(.325,PL+.34),(0,PL+.34)],stl,28),lathe_y("e",[(0,PL+.32),(.295,PL+.32),(.295,PL+.56),(.21,PL+.66),(0,PL+.68)],er,28)]; [setattr(o,"parent",pc.o) for o in pc.cap]
    pile=box("pile",(PX,PY,.5),(PW,PH,1.),pe,0); page=box("page",(PX,PY,.01),(PW,PH,.03),pw,0); slide=[box("sl%d"%i,(0,0,0),(PW,PH,.03),pw,0) for i in range(3)]; lines=[mesh("ln%d"%i,*tube([(.01*j,0,0) for j in range(90)],.022,5),ink) for i in range(NL)]
    rd=mat("cover","#D7263D",.5,coat=.4); gd=mat("gold","#FFC93C",.3,metal=.6,emit=.12); book=group("book",[box("bp",(0,0,.60),(2.25,3.15,1.02),pe,.02),box("bc1",(0,0,.055),(2.45,3.35,.11),rd,.03),box("bc2",(0,0,1.165),(2.45,3.35,.11),rd,.03),box("bs",(-1.17,0,.61),(.14,3.35,1.22),rd,.05),box("lab",(.05,.35,1.225),(1.55,1.25,.03),mat("labm","#FFF3D6",.7),.02),box("g1",(.05,1.35,1.225),(1.95,.07,.03),gd,.01),box("g2",(.05,-1.35,1.225),(1.95,.07,.03),gd,.01)]+[box("gl%d"%i,(.05,.62-.27*i,1.245),(1.15-.25*(i==2),.085,.02),mat("dkl","#5A2A33",.7),.01) for i in range(3)])
    steel=mat("bleach","#8A6BE0",.6); [box("row%d"%i,(0,5.25+1.0*i,-1.3+.85*i),(11.5,1.0,2.2),steel,.06) for i in range(3)]
    co=["yellow","mint","pink","green","orange","purple","red","blue","sand"]; fr=[]
    for i in range(26): r=0 if i<9 else 1 if i<18 else 2; k=i if r==0 else i-9 if r==1 else i-18; n=9 if r<2 else 8; fr.append(Friend(co[(i*4+r)%9],(k-(n-1)/2)*.98,5.1+1.0*r,-.20+.85*r+.44,.44,hat=None))
    show(pc.o,True)
def scrib(i,u,seed):
    """line i of a page, u = how far it is written (0..1)"""
    x0=PX-PW/2+.35; L=PW-.7-(.9*rnd(seed,i) if i%5==4 else .1*rnd(seed,i)); y=PY+PH/2-.45-i*(PH-.85)/(NL-1); s=np.minimum(np.linspace(0,1,90),max(1e-3,u)); gap=.5+.5*np.sign(np.sin(s*L*5.2+rnd(seed,i)*6)+.75); return np.stack([x0+L*s,y+.055*np.sin(s*L*26+i)*gap+.03*np.sin(s*L*47),0*s],1)
def pose(t):
    W=words(t); fast=t>penn-.2; n=W/250; H=.02+(.0045*min(n,12) if t<note_ else .054+.42*sm(t,note_-.1,1.3))*(1-sm(t,a_-.1,.3)) if not fast else .03+1.62*(W/100388)
    if a_-.1<t<=penn-.2: H=.03
    # the page under the pencil: written line by line, in fast motion page after page
    sp=.95 if not fast else .95+7.*sm(t,copi,1.2)*(1-sm(t,EW-.5,.5)); ph=Ph(t); pgn=math.floor(ph); u=ph-pgn; L_=u*NL; cur=min(NL-1,int(L_)); z=H+.03; q=min(1,u*NL*.0+1); idle=t>EW
    for i,o in enumerate(lines): f=1. if (i<cur or idle) else (L_-cur if i==cur else 0.); show(o,f>.02); P_=scrib(i,f,pgn); P_[:,2]=z; move(o,tube(P_,.022,5)[0])
    page.location=(PX,PY,H+.005); pile.scale=(1,1,max(.02,H)); pile.location=(PX,PY,max(.02,H)/2); tipx=scrib(cur,L_-cur if not idle else 1.,pgn)[-1]
    # sheets that fly onto the pile
    rate=0 if t<note_ else (9 if t<note_+1.1 else 0) if not fast else 7.*sm(t,copi-.1,.6)*(1 if t<EW-.15 else 0)
    for i,o in enumerate(slide): v=((t*rate/3+i/3)%1) if rate>.5 else 2; on=v<1 and rate>.5; show(o,on); e_=1-(1-v)**2; o.location=(PX+(1-e_)*6.5,PY-.2*(1-e_),H+.06+1.1*(1-e_)**1.2+.012*i); o.rotation_euler=(0,-.55*(1-e_),.35*(1-e_))
    # the pencil gets shorter
    used=LAST*(W/100388 if fast else .012*min(n,10)/10+.05*sm(t,note_,1.2)); pc.cut(used); fa=sm(t,stub-.35,.6); wr=1-fa; lean=Matrix.Rotation(.36,4,"Y")@Matrix.Rotation(-.26,4,"X"); jig=.05*math.sin(t*31)*wr*(0 if cd+.1<t<go else 1)
    tip=np.array([tipx[0],tipx[1]+jig,z+.02+.02*abs(math.sin(t*31))]); M=Matrix.Translation(tuple(tip))@lean@Matrix.Rotation(math.pi/2,4,"X")@Matrix.Rotation(.2*t,4,"Y")@Matrix.Translation((0,-used,0))
    if fa>0:      # laid down in front of the pile; later it rolls over the edge of the table
        p0=np.array(tip); p1=np.array([-.25,-3.18,AH*1.10+.02]); g=max(0.,t-lose+.10); dy=1.5*g*g+.25*g; fz=max(0.,dy-1.05); p=p0*(1-fa)+p1*fa+np.array([0,-dy,1.5*math.sin(math.pi*fa)-3.2*fz]); lay=Matrix.Rotation(math.radians(-97),4,"Z")@Matrix.Rotation(dy/AH,4,"Y"); qq=(lean@Matrix.Rotation(math.pi/2,4,"X")).to_quaternion().slerp(lay.to_quaternion(),fa) if g<=0 else lay.to_quaternion(); M=Matrix.Translation(tuple(p))@qq.to_matrix().to_4x4()@Matrix.Translation((0,-used,0))
    pc.o.matrix_basis=M; [show(o,True) for o in pc.o.children]; show(pc.g,False); t<lose+1.5 or [show(o,False) for o in pc.o.children]
    # the novel
    d=drop(t,a_+.02,6.,.30); bo=sm(t,penn-.35,.45); b2=sm(t,stub+.0,.01); on=d<50; g=max(0.,t-lose-.32); dy=5.5*g*g; fz=max(0.,dy-2.3); book.location=(-2.35,-.75-dy,(d if on else 9)-3.*fz); book.rotation_euler=(min(1.2,.55*fz),0,.10); [show(o,on and dy<9) for o in book.children]
    # 26 volunteers
    v=sm(t,penn-.35,.7); J0=sum(hop(t,a_+d_,.3,.3) for d_ in(.30,.66))
    for i,f in enumerate(fr):
        wave=.45*max(0,math.sin((t-copi)*5.2-f.p[0]*.9))**3*(copi<t<hund+.1); cheer=hop(t,hund+.55+.05*(i%7),.36,.38)+hop(t,hund+1.0+.05*(i%7),.36,.38); sad=sm(t,lose+.35,.3); up=1. if i<9 else pop_(t,penn-.30+.028*(i-9)); f.pose(t,(f.p[0],f.p[1]+.9*(1-up),f.p[2]-1.5*(1-up)),(max(-1,min(1,(PX-f.p[0])*.2)) if t<stub else -.6,-.7),1.-1.9*sad,(wave+cheer+J0*.4)*(1-sad),[2.1+.37*i,7.3+.29*i,13.1+.31*i,18.4+.23*i,23.3+.19*i],on=up>.02)
    # camera
    z1=sm(t,penn-.45,1.)*(1-sm(t,stub-.35,.8)); z2=sm(t,stub-.35,.8)*(1-sm(t,ever+.1,.9)); el=math.radians(40-9*z1-4*z2-8*sm(t,ever+.1,.9)); w=8.3-.3*sm(t,0,1.2)+.25*z1-3.0*z2; A=np.array([.15+.60*(1-sm(t,a_-.2,.6)),-.35,1.05])+z1*np.array([-.1,.9,.55])+z2*np.array([.35,-2.15,-.35])+sm(t,ever+.1,.9)*np.array([-.1,.9,.55]); camera(tuple(A+26.*np.array([.03*math.sin(t*.4),-math.cos(el),math.sin(el)])),tuple(A),w)
    anchor("pile",(PX+.3,PY-PH/2,H)); anchor("book",(-2.3,-2.2,1.3)); anchor("stub",(-.95,-2.4,.9)); anchor("top",(PX-.35,PY+2.75,H))
def pop_(t,T,d=.34): u=min(1,max(0,(t-T)/d)); return 0 if u<=0 else 1+2.7*(u-1)**3+1.7*(u-1)**2
def Ph(t):
    """pages written since the beginning (smooth): slow, and fast while the novel is copied"""
    if t<cd: return .05+t*.16
    a=.05+cd*.16+min(t-cd,go-cd)*.05
    if t<copi: return a+max(0,min(t,a_)-go)*.05+(0 if t<penn-.2 else 1-(a%1)+1e-3)
    b=math.floor(a+max(0,a_-go)*.05)+1; v=min(t,EW)-copi; return b+.35*v+1.15*max(0,v-.4)**1.6
if __name__=="__main__": build(); run(pose)
