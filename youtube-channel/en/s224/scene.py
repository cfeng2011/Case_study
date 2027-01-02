"""A hole straight through the Earth: 38 minutes to the other side, fastest in the middle, no speed at the edge. Then five straight tunnels of different lengths: everybody needs about the same time. All motions are computed with the real density of the Earth (PREM), see fall.py."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
import party; party.RX=-.30
from party import *
import onebox as ob
from fall import tunnel
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
EL=math.radians(13); CAM=np.array([0,-math.cos(EL),math.sin(EL)]); UP=np.array([0,math.sin(EL),math.cos(EL)]); T0=np.array([0,0,-.10]); RE=2.95; TWO=math.tau
HW=.58; FR=.50; WG=math.radians(63); A0,A1=-math.pi/2+WG,1.5*math.pi-WG      # half the width of the hole, radius of the friend; the piece cut out of the Earth in front is twice WG wide
ARC=[(-1,28,78,"mint"),(1,24,114,"pink"),(-1,112,160,"orange"),(1,123,168,"purple")]      # the other tunnels: on the left or right cut, from, to (degrees from the top), who falls
TT=[tunnel(180.)]+[tunnel(b-a) for _,a,b,_ in ARC]
def face(side,deg,r=1.,out=0.):
    """a place on the left (-1) or right (1) cut of the Earth, out: in front of it"""
    az=A0 if side>0 else A1; n=np.array([math.sin(az),-math.cos(az),0])*side; d=math.radians(deg); return np.array([RE*r*math.sin(d)*math.cos(az),RE*r*math.sin(d)*math.sin(az),RE*r*math.cos(d)])+n*out
def spot(th,az,r=1.): th,az=math.radians(th),math.radians(az); return np.array([math.sin(th)*math.cos(az),math.sin(th)*math.sin(az),math.cos(th)])*RE*r
def along(k,m):
    """how far along tunnel k after m minutes: 1 start, -1 other end"""
    T,S,_=TT[k]; p=2*T[-1]; m=m%p; return float(np.interp(m if m<=T[-1] else p-m,T,S/S[0]))
def lava(name,a,b,k,sc=2.2):
    """two colours flowing into each other, glowing"""
    m=mat(name,a,.75,emit=k,spec=.25); T=m.node_tree; N=T.nodes; L=T.links; c=N.new("ShaderNodeTexCoord"); z=N.new("ShaderNodeTexNoise"); z.inputs["Scale"].default_value=sc; z.inputs["Detail"].default_value=5.; r=N.new("ShaderNodeMapRange"); r.inputs["From Min"].default_value=.36; r.inputs["From Max"].default_value=.66; x=N.new("ShaderNodeMix"); x.data_type="RGBA"; x.inputs[6].default_value=lin(a); x.inputs[7].default_value=lin(b); I=N["Principled BSDF"].inputs
    L.new(c.outputs["Object"],z.inputs["Vector"]); L.new(z.outputs[0],r.inputs[0]); L.new(r.outputs[0],x.inputs[0]); L.new(x.outputs[2],I["Base Color"]); L.new(x.outputs[2],I["Emission Color"]); return m
def skin(m,top=(38.,-36.),n=110):
    """the surface with the place `top` (latitude, longitude) at the top, without the piece in front and without the hole"""
    la,lo=map(math.radians,top); t=np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)]); e=np.cross((0,0,1),t); e/=np.linalg.norm(e); b=np.cross(t,e); V=[];F=[];uv=[];P_={}; h=math.asin(HW/RE)
    for i in range(n+1):
        for j in range(n+1):
            az=A0+(A1-A0)*i/n; th=h+(math.pi-2*h)*j/n; q=np.array([math.sin(th)*math.cos(az),math.sin(th)*math.sin(az),math.cos(th)]); V.append(tuple(q*RE*1.003)); d=q[2]*t-q[1]*b+q[0]*e; P_[(i,j)]=(math.atan2(d[1],d[0])/TWO+.5,math.asin(max(-1,min(1,d[2])))/math.pi+.5)
    for i in range(n):
        for j in range(n): f=[(i,j),(i,j+1),(i+1,j+1),(i+1,j)]; u=[P_[k] for k in f]; x0=u[0][0]; F.append([a*(n+1)+c for a,c in f]); uv+=[(x-round(x-x0),y) for x,y in u]
    return mesh("skin",V,F,m,uv)
def build():
    global fr,low,many,tubes
    reset("#16245C",.70,expo=.42); ob.stars(240,6,26,15,20); lights(1700,520,key=(-7,-12,10),size=7); area("low",(1,-13,-9),(0,0,-1),7,420,"#FFC79A"); skin(mat("earthm","#FFFFFF",.5,"earth",spec=.3,coat=.3,emit=.10))
    L=[(0.,.192,"#FFE36A","#FFC437",1.25),(.192,.546,"#FFB02C","#FF8A1C",.85),(.546,.895,"#F0602A","#C93C1E",.50),(.895,.962,"#A8301F","#86241C",.30),(.962,1.,"#6A4634","#523226",.06)]      # inner core, outer core, lower and upper mantle, crust (drawn thicker)
    for a,b,c,d,k in L:
        r0,r1=a*RE,b*RE; f1=math.acos(HW/r1) if r1>HW else None
        if f1 is None: continue
        o=[(r1*math.cos(f),r1*math.sin(f)) for f in np.linspace(f1,-f1,64)]
        if r0>HW: f0=math.acos(HW/r0); o+=[(r0*math.cos(f),r0*math.sin(f)) for f in np.linspace(-f0,f0,64)]
        sectors("lay",[(o,lava("lv"+c,c,d,k))],A0,A1,step=math.radians(7.5))
    z=math.sqrt(RE*RE-HW*HW); az=np.linspace(A0,A1,41); V=[((HW-.012)*math.cos(a),(HW-.012)*math.sin(a),s*z) for s in(1,-1) for a in az]; mesh("bore",V,[(i,i+1,i+42,i+41) for i in range(40)],mat("bore","#1B2A5C",.5,emit=.16)); gl=mat("edgem","#FFF0B8",.4,emit=1.7)
    for a in(A0,A1): mesh("edge",*tube([(HW*math.cos(a),HW*math.sin(a),z),(HW*math.cos(a),HW*math.sin(a),-z)],.030,8),gl)
    for s in(1,-1): mesh("rimr",*tube([(HW*math.cos(a),HW*math.sin(a),s*(z+.01)) for a in az],.05,8),mat("rimm","#F4EEE2",.6))
    g1=mat("leaf","#3FBF6A",.8); g2=mat("trunk","#8A5A33",.8); hs=mat("hs","#F4EEE2",.7); rf=mat("rf","#E8483F",.7)      # trees and houses
    for i,(th,a,k) in enumerate(((27,-25,"h"),(38,-32,"t"),(33,8,"t"),(50,-30,"t"),(62,-31,"h"),(30,140,"t"),(40,206,"t"),(36,170,"h"),(52,208,"h"),(63,206,"t"),(44,60,"t"),(80,-33,"t"),(88,210,"t"),(118,-34,"t"),(128,-31,"h"),(140,-36,"t"),(112,211,"h"),(124,208,"t"),(150,-25,"t"))):
        o=[box("tk",(0,0,.07),(.07,.07,.18),g2),lathe("tc",[(.20,.14),(.12,.38),(.14,.36),(0,.72)],g1,16)] if k=="t" else [box("hb",(0,0,.13),(.34,.28,.28),hs),mesh("hr",[(-.22,-.18,.27),(.22,-.18,.27),(.22,.18,.27),(-.22,.18,.27),(0,-.18,.47),(0,.18,.47)],[(0,1,4),(1,2,5,4),(2,3,5),(3,0,4,5)],rf,smooth=False)]
        q=group("deco",o); p=spot(th,a); q.location=tuple(p); q.rotation_mode="QUATERNION"; q.rotation_quaternion=Vector(p).to_track_quat("Z","Y")
    fr=Friend("yellow",0,0,0,FR); low=Friend("pink",0,0,0,FR*.94,lean=-.28); many=[Friend("yellow",0,0,0,.34)]+[Friend(c,0,0,0,.34) for *_,c in ARC]; tubes=[]
    for s,a,b,c in ARC:
        n=face(s,0,0.,1.); p,q=face(s,a,.985),face(s,b,.985); u=(q-p)/np.linalg.norm(q-p); v=np.cross(n,u); L_=np.linalg.norm(q-p); h=.25; cut=lambda y:np.clip(sorted(np.roots([u@u,2*u@(p+y*h*v),(p+y*h*v)@(p+y*h*v)-(RE*1.006)**2]).real),-.14,L_+.14); E_=[cut(y) for y in np.linspace(-1,1,17)]; V=[tuple(e[x]*u+y*h*v+(.035+.02*(1-y*y))*n) for x in(0,1) for y,e in zip(np.linspace(-1,1,17),E_)]; o=[mesh("tun",V,[(i,i+1,i+18,i+17) for i in range(16)],mat("tunm","#1B2A5C",.5,emit=.16))]+[mesh("tunl",*tube([tuple(cut(y)[0]*u+y*h*v+.045*n),tuple(cut(y)[1]*u+y*h*v+.045*n)],.028,8),gl) for y in(-1,1)]; tubes.append((o,p,q,n))
def fall_(t):
    """(minutes on the clock, where: 1 top … -1 bottom, minutes/second) of the friend at second t: down, rewind, down again in slow motion, and all the way back"""
    go,a_,mph,zero,miss,wild=[Q(k) for k in("go","a_","mph","zero","miss","wild")]; H=TT[0][0][-1]; j=go+.30; e_=a_+.12; r0=Q("midw")-.95; r1=r0+.50; w0=Q("midw")-.35; c1=mph+.62; z1=zero+.50; m0=miss+.20; m1=wild-.05
    if t<j: return 0.,1.
    if t<e_: m=H*(t-j)/(e_-j); return m,along(0,m)
    if t<r0: return H,-1.
    if t<r1: u=sm(t,r0,r1-r0); m=H*(1-u); return m,along(0,m)
    if t<w0: return 0.,1.
    if t<c1: m=H/2*(t-w0)/(c1-w0); return m,along(0,m)
    if t<z1: m=H/2+H/2*(t-c1)/(z1-c1); return m,along(0,m)
    if t<m0: return H,-1.
    m=min(H,H*(t-m0)/(m1-m0)); return H+m,along(0,H+m)
def up_friend(f,t,pos,look,mood,blinks,deg=0.,scale=1.,on=True,turn=0.):
    """a friend at pos, its head turned away from the top by deg"""
    f.h.scale=f.m.scale=(1,1,1); [setattr(e[2],"scale",(1,1,1)) for e in f.eyes]; f.pose(t,(0,0,0),look,mood,0.,blinks,turn=turn,on=on); ob.tilt(f,Matrix.Translation(tuple(pos))@Matrix.Rotation(math.radians(deg),4,"Y")@Matrix.Scale(scale,4))
def pose(t):
    go,a_,zero,miss,wild,race=[Q(k) for k in("go","a_","zero","miss","wild","race")]; bl=[1.3,3.9,6.2,9.5,13.3,17.2,20.7,25.1,28.8,32.4,36.]; m,s=fall_(t); top=RE+FR*.55
    # he stands beside the hole, jumps in, and then follows the computed fall
    st=spot(21.5,203,1.)+np.array([0,0,FR*.90]); u=max(0,min(1,(t-go+.12)/.42)); P0=np.array([0,0,s*top])
    if t<go+.30: P0=st*(1-u)+np.array([0,0,top])*u+np.array([0,0,1.])*(1.7*u*(1-u)+.10*abs(math.sin(t*6.5))*(u==0)*(t>Q("howl")-.1)+hop(t,-.06,.50,.95)+hop(t,.50,.34,.36))
    fear=sm(t,Q("howl"),.3)*(1-sm(t,go+.1,.1)); lk=(.9,-1.0) if t<go else (0,-.9) if t<a_ else (-.8,-.1) if t<Q("midw")-.9 else (0,-.8) if t<Q("zero") else (-.8,-.1) if t<miss else (0,-.8); md=1.-1.6*fear if t<go+.3 else .9 if s<-.96 else -.6 if t<a_ else -.5+1.4*sm(t,Q('mph')+.3,.4)*(t<Q('back')+.4) if t<zero else -.6; sm_=1-sm(t,wild-.12,.22)
    up_friend(fr,t,P0,lk,md,bl,-9.*(1-u) if t<go+.3 else 0.,max(.01,sm_),sm_>.02)
    jy=sum(hop(t,T_,.36,h) for T_,h in((a_+.15,.34),(a_+.56,.24))); gone=sm(t,wild-.2,.25); rw=sm(t,Q('midw')-.95,.1)*(1-sm(t,Q('midw')-.45,.1)); th=180-21.5; up_friend(low,t,spot(th,203,1.+(FR*.86+jy)/RE),(-.9,.5) if t<a_ else (-.9,-.2),1.,[b+.5 for b in bl],180+12,max(.01,1-gone),gone<1)
    # the other tunnels and the race
    H=TT[0][0][-1]; m2=0. if t<race else H*(t-race)/2.5
    for i,(o,p,q,n) in enumerate(tubes):
        g=sm(t,wild+.05+.12*i,.40); [show(y_,g>.01) for y_ in o]
        for y_ in o: y_.location=tuple(p); y_.scale=(max(.001,g),)*3
    for i,f in enumerate(many):
        T=TT[i][0][-1]; u=along(i,min(m2,T)); r=max(.01,sm(t,wild+.30+.10*i,.25))
        if i==0: P_=np.array([0,-.30,u*(RE+.25)])
        else: o,p,q,n=tubes[i-1]; P_=(p+q)/2+(p-q)/2*u*(1+.5/np.linalg.norm(p-q)*max(0,abs(u)-.9)*10)+n*.34
        up_friend(f,t,P_,(0,-.4),1.,[b+.31*i for b in bl],0.,r,r>.02); anchor(f"m{i}",(0,-.2,0) if i==0 else tuple((p+q)/2+n*.2))
    # camera: close at the edge of the hole, the whole Earth, then along with the friend through the middle, and the whole Earth again
    c=1-sm(t,min(.34,Q("how0")-.1),1.45) if t<8 else 0.; q_=sm(t,wild-.35,.7); A=(T0+np.array([0,0,-.55])*q_)*(1-c)+np.array([-.35,0,RE+.10])*c; w=math.exp(math.log(7.9+.15*q_)*(1-c)+math.log(4.9)*c); k=sm(t,Q("midw")-.45,.7)*(1-sm(t,zero+.05,.8)); A=A*(1-k)+np.array([.86,0,float(np.clip(P0[2],-RE-.1,RE+.1))-.15])*k; w=math.exp(math.log(w)*(1-k)+math.log(4.5)*k); sw=.05*math.sin(t*.35); camera(tuple(A+21.*np.array([math.sin(sw)*math.cos(EL),-math.cos(sw)*math.cos(EL),math.sin(EL)])),tuple(A),w)
    anchor("me",tuple(P0)); anchor("mid",(0,-.1,0)); anchor("top",(0,-.1,RE)); anchor("bot",(0,-.1,-RE)); anchor("lon",tuple(face(-1,28,1.06,.1))); anchor("nyc",tuple(face(-1,78,1.06,.1))); anchor("hl",(-HW,-.2,P0[2])); anchor("hr",(HW,-.2,P0[2]))
if __name__=="__main__": build(); run(pose)
