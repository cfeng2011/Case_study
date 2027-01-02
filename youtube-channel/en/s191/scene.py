"""5 cats catch 5 mice in 5 minutes; 100 cats need 5 minutes for 100 mice, too: every cat has its own mouse. 10 x 10 fields with one cat and one mouse each."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
CW,CD=1.03,1.78; N=10; EL=math.radians(39)
T1=Q("minutes",2.4)+.30; HOW=Q("how",3.)-.05; GO=Q("go",8.); T2=Q("justf",10.)+.12; W0=Q("one",11.4)-.25; T3=Q("mouse",13.6)+.25; ALL=Q("withh",14.4)-.10; T4=Q("once",17.)+.10; XX=Q("so",18.)-.20
POP=HOW+.05
def weld(name,objs):
    """many parts become one mesh"""
    bpy.context.view_layer.update(); V=[];F=[];M=[];I=[];S=[]; k=0
    for o in objs:
        d=o.data; n=len(d.vertices); P=np.zeros(n*3,np.float32); d.vertices.foreach_get("co",P); A=np.array(o.matrix_world); V.append(P.reshape(-1,3)@A[:3,:3].T+A[:3,3]); q=[]
        for m in d.materials:
            if m not in M: M.append(m)
            q.append(M.index(m))
        for p in d.polygons: F.append([v+k for v in p.vertices]); I.append(q[p.material_index] if q else 0)
        k+=n; bpy.data.objects.remove(o)
    o=mesh(name,np.concatenate(V),F,M,mi=I); d=o.data; bpy.data.objects.remove(o); return d
FUR=[("#FF9A3D","#FFF1DC","#D96A12"),("#8E9BB5","#F1F4FA","#5E6B87"),("#FFF6E8","#FFFFFF","#F0B45E"),("#3A3F55","#F4F6FC","#20243A"),("#F2C48D","#FFF6E6","#C98A45")]
def cat(c,happy):
    f=mat("fur"+c[0],c[0],.75,sheen=.35,spec=.2,emit=.05); b=mat("bel"+c[1],c[1],.8,sheen=.3,emit=.04); d=mat("str"+c[2],c[2],.8,sheen=.2); pk=mat("earp","#FF9DB4",.7); wh=mat("eyew","#FFFFFF",.25,coat=.5); bl=mat("pupil","#0B1020",.2,coat=.6); O=[]
    O+=[ball("b",(0,.12,.30),1.,f,30,(.30,.33,.33)),ball("b",(0,-.045,.28),1.,b,24,(.205,.20,.25))]
    ta=.58; fw=np.array([0,-math.cos(ta),math.sin(ta)]); up=np.array([0,math.sin(ta),math.cos(ta)]); rt=np.array([1.,0,0]); C=np.array([0,-.06,.76]); at=lambda x,y,z: tuple(C+x*rt+y*fw+z*up); R=(math.pi*0-ta,0,0)
    h=ball("h",tuple(C),1.,f,36,(.315,.275,.275)); h.rotation_euler=R; O.append(h)
    for s in(-1,1):
        for r,hh,y,m in((.115,.25,-.01,f),(.070,.17,.055,pk)): e=lathe("ear",[(0,-.05),(r,-.05),(r*.62,hh*.45),(.02,hh),(0,hh)],m,20); e.scale=(1,.55,1); e.rotation_euler=(-ta,s*.30,0); e.location=at(s*.175,y,.20); O.append(e)
        if happy: O.append(mesh("lid",*tube([tuple(np.array(at(s*.125,.285,.02))+.075*math.cos(a)*rt+.07*math.sin(a)*up) for a in np.linspace(.15,math.pi-.15,9)],.018,7),bl))
        else: O+=[ball("e",at(s*.125,.205,.045),.098,wh,20),ball("p",at(s*.118,.275,.015),.058,bl,16)]
        O.append(ball("mz",at(s*.055,.245,-.095),.085,b,16)); O+=[mesh("wk",*tube([at(s*.12,.29,-.09+.01*q),at(s*.25,.28,-.07+.035*q),at(s*.37,.23,-.07+.06*q)],[.008,.007,.004],5),wh) for q in(-1,1)]; O.append(ball("pw",(s*.125,-.25,.065),1.,b,16,(.085,.125,.07)))
    O.append(ball("ns",at(0,.325,-.045),.036,pk,12)); O+=[ball("st",at(x,.03,.262-.03*abs(x)*8),1.,d,10,(.018,.10,.028)) for x in(-.065,0,.065)]
    P=[(.16,.36,.07),(.33,.42,.09),(.46,.38,.20),(.49,.32,.37),(.43,.27,.50)]; u=np.linspace(0,1,13); q=np.stack([np.interp(u,np.linspace(0,1,5),[p[i] for p in P]) for i in range(3)],1); q=(np.vstack([q[:1],q[:-1]])+q+np.vstack([q[1:],q[-1:]]))/3; O.append(mesh("tl",*tube(q[:10],.055,10),f)); O.append(mesh("tl",*tube(q[9:],[.056,.055,.05,.03],10),d)); O.append(ball("tt",tuple(q[9]),.055,d,10))
    return weld("cat",O)
def mouse(c,held):
    g=mat("mo"+c,c,.8,sheen=.3,emit=.04); pk=mat("earp"); bl=mat("pupil"); O=[ball("b",(0,.06,.14),1.,g,24,(.135,.20,.14)),ball("h",(0,-.13,.17),1.,g,22,(.11,.125,.11)),ball("n",(0,-.262,.165),.026,pk,10)]
    for s in(-1,1):
        e=ball("e",(s*.095,-.08,.285),1.,g,16,(.085,.03,.085)); e.rotation_euler=(-.45,0,s*.25); i=ball("i",(s*.093,-.105,.285),1.,pk,14,(.056,.02,.056)); i.rotation_euler=(-.45,0,s*.25); O+=[e,i]
        O.append(ball("y",(s*.045,-.222,.215),.026,bl,10) if not held else mesh("y",*tube([(s*.045-.028,-.232,.222-.010*s),(s*.045+.028,-.232,.222+.010*s)],.011,6),bl))
    O.append(mesh("t",*tube([(0,.24,.07),(.05,.33,.05),(-.03,.43,.05),(.03,.53,.055)],[.022,.018,.015,.010],8),pk)); return weld("mouse",O)
def build():
    global CELL,cats,mice,CM,MM,XY,DL,five,ctr,bg_
    reset("#9FC3FF",.62,expo=.30); mesh("base",[(-60,-60,-.20),(60,-60,-.20),(60,60,-.20),(-60,60,-.20)],[(0,1,2,3)],mat("base","#8C9CF5",.9,"wall",spec=.1),[(-12,-12),(12,-12),(12,12),(-12,12)]); sun("sun",(.45,.55,-1.),3.3,9,"#FFF2DC"); area("fill",(-9,-16,14),(0,0,0),12,900,"#D5E2FF")
    CM=[(cat(c,False),cat(c,True)) for c in FUR]; MM=[(mouse(c,False),mouse(c,True)) for c in("#B4BED0","#D6B99B","#F3F0EA")]; A_=box("c",(0,0,0),(CW-.07,CD-.07,.20),mat("cel0","#49CDB0",.7,sheen=.2),.06,3); B=box("c",(0,0,0),(CW-.07,CD-.07,.20),mat("cel1","#7FE3CB",.7,sheen=.2),.06,3); cd=(A_.data,B.data); [bpy.data.objects.remove(o) for o in(A_,B)]
    rg=np.random.default_rng(4); XY=[];CELL=[];cats=[];mice=[];DL=[]; five=[];
    for j in range(N):
        for i in range(N):
            x,y=(i-4.5)*CW,(j-4.5)*CD; k=len(XY); XY.append((x,y)); CELL.append(put(bpy.data.objects.new("cell",cd[(i+j)%2])))
            inr=j==4 and 2<=i<=6 and True; five.append(j==4 and 3<=i<=7); ci=(0,1,3,2,4)[i-3] if five[-1] else int(rg.integers(0,5)); mi=(0,0,1,0,2)[i-3] if five[-1] else int(rg.choice([0,0,1,2])); c=put(bpy.data.objects.new("cat",CM[ci][0])); c["k"]=ci; m=put(bpy.data.objects.new("mouse",MM[mi][0])); m["k"]=mi; cats.append(c); mice.append(m); DL.append(math.hypot((i-5),(j-4)*1.15)*.085+rg.uniform(0,.05))
    ctr=45
def caught(t,i):
    """1 while the mouse of field i is held"""
    o=0.
    for a,b,w in((T1,HOW+.05,five[i]),(T2,W0+.05,True),(T3,ALL+.05,i==ctr),(T4,XX-.02,True)):
        if w: q=(i*7)%10*.012*(0 if five[i] and a==T1 else 1); o=max(o,min(1.,max(0,(t-a-q+.13)/.26)) if t<b else 1-sm(t,b,.30))
    return o
def pop_(t,t0):
    u=(t-t0)/.34
    return 0. if u<=0 else 1. if u>=1 else 1+2.2*(u-1)**3+1.2*(u-1)**2
def pose(t):
    bye=sm(t,XX-.05,.01)
    for i,(x,y) in enumerate(XY):
        p=1. if five[i] else pop_(t,POP+DL[i]); p*=1. if i==ctr else 1-sm(t,W0+.02+.02*((i*7)%10),.28)+(pop_(t,ALL+.05+DL[i]*.8) if t>ALL else 0); on=p>.01; c,m,f=cats[i],mice[i],CELL[i]; [show(o,on) for o in(c,m,f)]
        if not on: continue
        g=caught(t,i); hp=4*g*(1-g); ph=i*2.399; w=2.6; lx,ly=.27*math.sin(w*t+ph),.16*math.sin(2*w*t+ph*1.7); vx,vy=.27*w*math.cos(w*t+ph),.32*w*math.cos(2*w*t+ph*1.7); hd=math.atan2(vx,-vy); k=sm(g,.35,.65)
        f.location=(x,y,-.10-.6*(1-p)); f.scale=(p,p,p); mx,my=lerp(x+lx,x-.02,k),lerp(y-.40+ly,y-.44,k); hd=math.atan2(math.sin(hd),math.cos(hd))*(1-k); bob=.03*abs(math.sin(9*t+ph))*(1-k); m.location=(mx,my,bob); m.rotation_euler=(0,0,hd); m.scale=(1.28*p,1.28*p,1.28*p*(1-.25*hp)); m.data=MM[m["k"]][1 if g>.6 else 0]
        near=min([abs(a-.13-t) if t<a-.13 else 9 for a,z in((T1,five[i]),(T2,True),(T3,i==ctr),(T4,True)) if z]+[9]); cr=max(0,1-near/.5)*(g<.02); yaw=.5*math.atan2(mx-x,1.)*(1-g); wig=.07*cr*math.sin(38*t+i)
        jz=(.62 if i!=ctr or not W0<t<ALL else .20)*hp; br=.012*math.sin(2.2*t+ph); c.location=(x+.0*g+wig*.6,lerp(y+.30,y+.15,g),jz); c.rotation_euler=(-.18*hp,0,yaw+wig); z=(1-.17*cr+br)*(1+.10*hp); c.scale=(p*(1+.07*cr),p*(1+.07*cr),p*z); c.data=CM[c["k"]][1 if g>.75 else 0]
        gone=XX+.10+.45*((i*37)%100)/100
        if t>XX: q=1-sm(t,gone,.22); show(c,q>.02); c.scale=(c.scale[0]*max(q,.01),c.scale[1]*max(q,.01),c.scale[2]*max(q,.01)); c.location.z+=.9*(1-q)
    # camera: five - all - one - all
    a=sm(t,HOW-.05,1.15); b=sm(t,W0,.75); d=sm(t,ALL,1.0); al=a*(1-b)+d; l=math.log; W=math.exp((1-a)*l(5.45)+al*l(12.3-4.6*sm(t,XX+.2,4.8))+b*(1-d)*l(3.05)); y5=XY[ctr][1]; cx,cy=XY[ctr]; tx=b*(1-d)*cx+(1-a)*XY[45][0]*1.; ty=(1-a)*(y5-.1)+b*(1-d)*(cy-.12)+al*(-.05-.5*sm(t,XX+.2,4.8)); tz=(1-a)*.45+b*(1-d)*.62
    dist=2.6*W+1.5; sw=.05*math.sin(.35*t); to=np.array([tx,ty,tz]); camera(tuple(to+dist*np.array([math.sin(sw)*math.cos(EL),-math.cos(sw)*math.cos(EL),math.sin(EL)])),tuple(to),W)
    anchor("c",(cx,cy+.3,1.0)); anchor("m",(cx,cy-.45,.0))
if __name__=="__main__": build(); run(pose)
