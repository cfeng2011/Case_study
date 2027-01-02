"""The paint of a sharpened pencil ends in a wave: a round cone cut into six flat sides. The edges stick out, so along them the cone takes off more paint. A round pencil gets a straight line, one with three sides three giant waves."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from pencil import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
TWO=math.tau; T0=np.array([0,.2,1.75]); H=5.0; AH=.86; TN=.345; RL=.24; CH=AH/math.cos(math.pi/6)      # height, half the flat-to-flat size, slope of the cone, lead
def build():
    global hexa,roun,tria,cone,blade,ringg,lines,fr,pts
    room(wall=9.6); lights(2500,640,size=5); board(10.4,8.6); box("matt",(0,0,.03),(8.6,6.6,.08),mat("matc","#1F6F8F",.75),.04); w=wood("cedar",sc=(5.,.4,5.)); pc=lambda n,c:mat(n,c,.32,spec=.5,coat=.5)
    hexa=Sharp("hx",6,AH,RL,H,pc("pye","#FFC21F"),w,TN); roun=Sharp("ro",0,.84,RL,H,pc("pbl","#2F7BEA"),w,TN); tria=Sharp("tr",3,.60,RL,H,pc("pre","#F2404F"),w,TN)
    cone=mesh("cone",*conemesh(3.55),mat("ghost","#BFE6FF",.15,emit=.25,alpha=.20,spec=.6)); st=mat("steel","#DCE2EA",.22,metal=.8,spec=.6); q=3.35; x1=q*TN; blade=group("blade",[mesh("bl",[(.03,-.035,-.1),(x1+.03,-.035,-q),(x1+.34,-.035,-q+.10),(.34,-.035,0),(.03,.035,-.1),(x1+.03,.035,-q),(x1+.34,.035,-q+.10),(.34,.035,0)],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],st,smooth=False)])
    ringg=ring("rg",AH*1.0,.030,mat("ringm","#FFFFFF",.4,emit=1.6),96,10); gl=mat("glow2","#E0001C",.5,emit=.45); lines=[mesh("ed",*tube([(CH*math.cos(k*TWO/6),CH*math.sin(k*TWO/6),0),(CH*math.cos(k*TWO/6),CH*math.sin(k*TWO/6),-H+.05)],.040,8),gl) for k in range(6)]; pts=[ball("pt",(0,0,0),.095,gl,20) for _ in range(6)]
    fr=[Friend("green",-2.75,5.9,.35,1.2),Friend("pink",2.75,5.9,.35,1.2,lean=-.28)]
def conemesh(h,n=72): V=[(0,0,0)]+[(h*TN*math.cos(k*TWO/n),h*TN*math.sin(k*TWO/n),-h) for k in range(n)]; return V,[(0,1+k,1+(k+1)%n) for k in range(n)]
def stand(g,x,rot,z=H+.07): g.matrix_basis=Matrix.Translation((x,0,z))@Matrix.Rotation(rot,4,"Z")@Matrix.Rotation(-math.pi/2,4,"X")
def pose(t):
    go,a_,six,stic,cuts,more,sixw,rond,thre,gian=[Q(k) for k in("go","a_","six","stic","cuts","more","sixw","rond","thre","gian")]; bl=[1.3,3.9,6.6,9.3,12.4,15.9,19.2,22.3,25.6,28.7]
    # the middle pencil: sharp, then a new one that is sharpened, then it makes room
    new=sm(t,six-.30,.30); zq=drop(t,six+.0,3.2,.32); ya=0. if t<six-.02 else -CH/TN-.25+(CH/TN+.25)*max(0,min(1,(t-cuts-.35)/(sixw-.10-cuts-.35)))
    z=H+.07+(7.*new**2 if t<six-.02 else (zq if zq<50 else 9.)); rot=t*.75 if t<six-.02 else .52+.35*math.sin((t-six)*.8) if t<cuts else .52+.35*math.sin((cuts-six)*.8)+(t-cuts)*1.1; gone=sm(t,rond-.25,.45); stand(hexa.o,0,rot,z); hexa.cut(ya); [show(o,True) for o in hexa.o.children]
    gl=(t<six) or (t>cuts+.5); show(hexa.g,gl and ya>-CH/TN)
    # the cone and its blade
    on=cuts-.1<t<sixw+.55; u=sm(t,cuts-.1,.35)*(1-sm(t,sixw+.05,.45)); zt=H+.07-ya+2.2*(1-u); cone.location=(0,0,zt); blade.location=(0,0,zt); blade.rotation_euler=(0,0,-t*11.); show(cone,on); [show(o,on) for o in blade.children]
    # from above: the edges stick out of the circle
    k=sm(t,stic-.15,.3)*(1-sm(t,cuts+.1,.3)); ringg.location=(0,0,H+.09); ringg.scale=(1,1,1); show(ringg,six+.55<t<cuts+.35)
    for i,(o,p) in enumerate(zip(lines,pts)):
        f=-rot-0.; a=i*TWO/6; o.location=(0,0,H+.07); o.rotation_euler=(0,0,rot); q=sm(t,stic+.07*i-.1,.25)*(1-sm(t,cuts+.15,.3)); o.scale=(1,1,max(.001,q)); show(o,q>0); b=a+rot; p.location=(CH*math.cos(b),CH*math.sin(b),H+.07); p.scale=(max(.001,q),)*3; show(p,q>0)
    # round and with three sides
    for o,x,T in((roun,-2.45,rond-.25),(tria,2.50,thre-.20)):
        d=drop(t,T,3.2,.34); v=d<50; stand(o.o,x,(t-T)*.95 if o is roun else .52+(t-T)*.95,H+.07+(d if v else 0)); h_=max(o.R)/TN; o.cut(-h_-.1+(h_+.1)*sm(t,T+.42,1.0 if o is roun else 1.15)); [show(c,v) for c in o.o.children]; show(o.g,v and t>T+.55)
    pk=sm(t,rond-.35,.5); J=lambda d:sum(hop(t,T_+d,.36,.42) for T_ in(a_+.25,a_+.65,gian+.35,gian+.75)); fear=sm(t,Q("isy")-.05,.3)*(1-sm(t,a_,.2))
    for i,f in enumerate(fr): s_=1-2*i; f.pose(t,(f.p[0]*(1-pk)+(-1.24,1.26)[i]*pk,f.p[1],f.p[2]),(.85*s_,-.25) if t<six else (.8*s_,-.1) if pk<.5 else (-.9*s_ if i==0 and t<thre else .9*(1 if i else 1),-.35),1.-1.7*fear if t<a_+.2 else 1.,J(.10*i),[b+.5*i for b in bl])
    # camera: close to the wave, the whole pencil, from above, and the three together
    z1=1-sm(t,Q("isy")-.1,.7); z2=sm(t,stic-.45,.6)*(1-sm(t,cuts-.25,.7)); z3=.55*sm(t,cuts,.8)*(1-sm(t,rond-.45,.6)); el=math.radians(33-9*z1+34*z2-7*z3); A=T0*(1-max(z1,z2,z3))+(np.array([0,0,2.85])*z1+np.array([0,0,4.75])*z2+np.array([0,0,2.75])*z3)*(max(z1,z2,z3)/max(1e-6,z1+z2+z3)); w=math.exp(math.log(7.9)*(1-z1-z2-z3)+math.log(4.6)*z1+math.log(4.1)*z2+math.log(4.6)*z3); camera(tuple(A+21.*np.array([.02*math.sin(t*.3),-math.cos(el),math.sin(el)])),tuple(A),w)
    anchor("tip",(0,0,H)); anchor("wav",(0,-AH,H-AH/TN)); anchor("h0",(0,-AH,.1)); anchor("r0",(-2.45,-.8,.1)); anchor("t0",(2.50,-.8,.1)); anchor("rw",(-2.45,-.84,H-.84/TN)); anchor("tw",(2.5,-.6,H-.6/TN))
if __name__=="__main__": build(); run(pose)
