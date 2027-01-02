"""A child's bike with training wheels, seen from its right side (it rolls to +x). Wheels, chain and pedals turn by themselves with the way it has rolled.
One unit of the bike: 20-inch wheels (radius 1.05 here), cranks .59, 32:20 teeth. Near pedal: the one at the camera's side."""
from party import *
def rod(name,a,b,r,m,n=14): return mesh(name,*tube([a,lin3(a,b,.5),b],r,n),m)
def lin3(a,b,u): return tuple(p+(q-p)*u for p,q in zip(a,b))
def hoop(name,R,r,m,n=72,k=12): a=np.arange(n)/n*math.tau; V,F=tube(np.stack([R*np.cos(a),0*a,R*np.sin(a)],1),r,k,True); return mesh(name,V,F,m)
def wheel3(name,R,tyre,spokes=14):
    k=R/1.05; w=mat("rimw","#F6F7FB",.25,metal=.25,coat=.6); d=mat("tyre","#262A36",.75); s=mat("spoke","#D5DBE8",.25,metal=.7); o=[hoop("ty",R-tyre,tyre,d),hoop("rm",R-2*tyre-.02*k,.05*k,w)]
    for i in range(spokes): a=i/spokes*math.tau; o.append(rod("sp",(.10*k*math.cos(a+.5),(.06 if i%2 else -.06)*k,.10*k*math.sin(a+.5)),((R-2*tyre)*math.cos(a),0,(R-2*tyre)*math.sin(a)),.014*k,s,6))
    h=lathe("hub",[(0,-.14*k),(.11*k,-.14*k),(.11*k,.14*k),(0,.14*k)],s,20); h.rotation_euler=(math.pi/2,0,0); o.append(h); a=.9; c=box("refl",((R-.42*k)*math.cos(a),-.05*k,(R-.42*k)*math.sin(a)),(.24*k,.06,.13*k),mat("refl","#FF8A1F",.3,emit=.5),.02); c.rotation_euler=(0,-a,0); o.append(c); return group(name,o)
class Bike:
    R=1.05; C=.59; G=1.6; A=(-1.55,1.05); B=(2.25,1.05); BB=(0.,1.02); r1,r2=.25,.40; NL=46
    def __init__(s,col="#F2404F",ped="#FFD23F",train=True):
        f=mat("bk"+col,col,.28,coat=.8); m=mat("bkm","#DCE2EC",.22,metal=.85); dk=mat("bkd","#2A2F3D",.6); A,B,BB=s.A,s.B,s.BB; P3=lambda p,y=0.: (p[0],y,p[1]); S0=(-.62,2.35); S1=(-.80,2.95); H0=(1.80,2.28); H1=(1.58,2.98); o=[]
        o+=[rod("seat",P3(BB),P3(S0),.095,f),rod("down",P3(BB),P3(H0),.115,f),rod("top",P3((-.50,2.02)),P3((1.64,2.78)),.095,f),rod("head",P3(H0),P3(H1),.13,f),rod("post",P3(S0),P3(S1),.06,m)]
        for y in(-.20,.20): o+=[rod("cs",P3(BB,y*.6),P3(A,y),.055,f),rod("ss",P3((-.52,2.10),y*.5),P3(A,y),.05,f),rod("fk",P3(H0,y),P3(B,y),.065,f)]
        o.append(box("crown",P3(H0),(.26,.50,.16),f,.06)); o+=[rod("stem",P3(H1),P3((1.50,3.36)),.06,m)]; bar=[(1.18,-.86,3.42),(1.34,-.66,3.44),(1.50,-.30,3.36),(1.50,.30,3.36),(1.34,.66,3.44),(1.18,.86,3.42)]; o.append(mesh("bar",*tube(bar,.055,12),m)); o+=[rod("grip",(1.20,y*.84,3.42),(.98,y*1.10,3.39),.10,mat("grip","#2F7BFF",.6),14) for y in(-1,1)]; bl=ball("bell",(1.44,-.44,3.50),.14,mat("bellm","#FFD23F",.2,metal=.5,coat=.5),22); o.append(bl)
        sd=ball("sad",(-.84,0,3.02),.34,mat("sad","#2F7BFF",.45,coat=.3),30,(1.35,.78,.36)); o.append(sd); o.append(hoop("bbsh",.13,.07,m,24)); o[-1].location=P3(BB)
        if train:
            for y in(-.70,.70): o+=[rod("tw",P3(A,y*.35),(A[0],y*.92,.36),.045,m,10)]
        s.body=group("bike",o); s.g=s.body; s.wr=wheel3("wr",s.R,.105); s.wf=wheel3("wf",s.R,.105); s.tw=[]; s.wr.parent=s.wf.parent=s.g; s.wr.location=P3(A); s.wf.location=P3(B)
        if train:
            for y in(-.76,.76): w=group("twh",[hoop("t1",.27,.085,dk,40),lathe("t2",[(0,-.05),(.22,-.05),(.22,.05),(0,.05)],mat("twd","#FFD23F",.4,coat=.5),30)]); w.children[1].rotation_euler=(math.pi/2,0,0); w.parent=s.g; w.location=(A[0],y,.355); s.tw.append(w)
        # chainring, cranks, pedals, chain
        a=np.arange(64)/64*math.tau; cr=[hoop("cr",s.r2-.03,.045,m,48,8)]+[rod("arm",(0,0,0),((s.r2-.05)*math.cos(q),0,(s.r2-.05)*math.sin(q)),.035,m,8) for q in np.arange(5)/5*math.tau]; s.cr=group("cring",cr); s.cr.parent=s.g; s.cr.location=P3(BB,-.20); s.cog=group("cog",[hoop("cg",s.r1-.03,.04,m,40,8)]); s.cog.parent=s.g; s.cog.location=P3(A,-.20)
        s.cranks=[]; s.peds=[]
        for y,c in((-1,ped),(1,"#8E98AE")):
            q=group("crank",[rod("ck",(0,y*.30,0),(0,y*.34,-s.C),.060,m,12)]); q.parent=s.g; q.location=P3(BB); s.cranks.append(q); p=group("ped",[box("pd",(0,y*.60,0),(.46,.42,.13),mat("ped"+c,c,.45,coat=.3),.05)]); p.parent=s.g; s.peds.append(p)
        ck=mat("chain","#3A4152",.35,metal=.6); cy=mat("chy","#FFD23F",.35); s.links=[box("lk",(0,0,0),(.105,.05,.055),cy if i%12==0 else ck,.018,2) for i in range(s.NL)]; [setattr(l,"parent",s.g) for l in s.links]
        (x1,z1),(x2,z2)=A,BB; d=math.hypot(x2-x1,z2-z1); be=math.atan2(z2-z1,x2-x1); ac=math.acos((s.r1-s.r2)/d); s.tu,s.tl=be+ac,be-ac; n=lambda c,r,th: np.array([c[0]+r*math.cos(th),c[1]+r*math.sin(th)]); s.seg=[]; p0,p1=n(A,s.r1,s.tu),n(BB,s.r2,s.tu); q0,q1=n(BB,s.r2,s.tl),n(A,s.r1,s.tl); s.Lx=np.linalg.norm(p1-p0); s.L2=s.r2*(s.tu-s.tl); s.L1=s.r1*(s.tl-s.tu+math.tau); s.ends=(p0,p1,q0,q1); s.total=2*s.Lx+s.L2+s.L1
    def belt(s,u):
        """point and direction on the chain at the length u from the top of the cog"""
        u%=s.total; p0,p1,q0,q1=s.ends; P=lambda c,r,th: (c[0]+r*math.cos(th),c[1]+r*math.sin(th),th-math.pi/2)
        if u<s.Lx: q=p0+(p1-p0)*u/s.Lx; return (*q,math.atan2(*(p1-p0)[::-1]))
        u-=s.Lx
        if u<s.L2: return P(s.BB,s.r2,s.tu-u/s.r2)
        u-=s.L2
        if u<s.Lx: q=q0+(q1-q0)*u/s.Lx; return (*q,math.atan2(*(q1-q0)[::-1]))
        u-=s.Lx; return P(s.A,s.r1,s.tl-u/s.r1)
    def psi(s,x,p0): return p0+x/(s.R*s.G)      # angle of the near crank: 0 at the bottom, a quarter turn later it is behind, half a turn: at the top
    def ped(s,x,p0,near=True): a=s.psi(x,p0)+(0 if near else math.pi); return (x+s.BB[0]-s.C*math.sin(a),-.60 if near else .60,s.BB[1]-s.C*math.cos(a))
    def pose(s,x,p0=0.,on=True,z=0.,y=0.,tilt=0.):
        """x: how far it has rolled (and where it stands)"""
        s.g.location=(x,y,z); s.g.rotation_euler=(0,tilt,0); a=s.psi(x,p0)
        for w in(s.wr,s.wf): w.rotation_euler=(0,x/s.R,0)
        for w in s.tw: w.rotation_euler=(0,x/.355,0)
        s.cr.rotation_euler=(0,a,0); s.cog.rotation_euler=(0,a*s.G,0)
        for i,(c,p) in enumerate(zip(s.cranks,s.peds)): q=a+i*math.pi; c.rotation_euler=(0,q,0); p.location=(s.BB[0]-s.C*math.sin(q),0,s.BB[1]-s.C*math.cos(q))
        for i,l in enumerate(s.links): X,Z,d=s.belt(i/s.NL*s.total+a*s.r2); l.location=(X,-.20,Z); l.rotation_euler=(0,-d,0)
        [show(o,on) for o in s.all()]
    def all(s):
        o=[]; st=[s.g]
        while st: q=st.pop(); st+=list(q.children); o.append(q)
        return [q for q in o if q.type=="MESH"]
def path(x0,x1,w=1.05,y0=-1.75,y1=1.35,h=.10,c=("#F7E8C8","#E9D2A6")):
    """stepping plates, so that one can see how far something rolls; top at z=0"""
    n=int((x1-x0)/w); return [box("plate",(x0+(i+.5)*w,(y0+y1)/2,-h/2-.01),(w-.04,y1-y0,h+.02),mat("pl%d"%(i%2),c[i%2],.85),.03,2) for i in range(n)]
class Fist(Glove):
    """a closed hand that holds a rope; turned so that the arm goes to the left (-x); origin: where the rope goes in"""
    def __init__(s,sleeve="#2F7BFF",**k):
        super().__init__(sleeve,**k); w=mat("glove"); [bpy.data.objects.remove(o,do_unlink=True) for o in list(s.g.children) if o.location.z+min(v.co.z for v in o.data.vertices)<.9]; p,q=(.04,-.16,1.50),(.04,-.34,1.20); o=[mesh("rod",*tube([p,q],.20,18),w),ball("rk",p,.20,w,22),ball("rk",q,.20,w,22)]; [setattr(x,"parent",s.g) for x in o]
    def pose(s,at,tilt=0.,on=True,flip=1): x,y,z=at; super().pose((x+1.42*flip,y+.05,z-.34),(0,-math.pi/2*flip+tilt,0),on)
