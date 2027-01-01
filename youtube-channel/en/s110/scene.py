"""Three racers on a ramp: ball, disk, ring; then a marble against a giant ring. Positions come from race.py."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
import party; party.RX=-.50
from race import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R0,W0,RM,RG=.62,.44,.17,1.18; LW=1.30; YAW,PIT=math.radians(47),math.radians(34); EY=np.array([math.sin(YAW)*math.cos(PIT),-math.cos(YAW)*math.cos(PIT),math.sin(PIT)]); CAPS["green"]=CAPS.get("green","#FFC93C")
def turned(name,prof,mats,rule,n=72,closed=False):
    """profile [(radius, y)] turned around the y axis; rule(segment, angle 0..1) gives the material"""
    p=np.array(prof,float); a=np.arange(n)/n*math.tau; m=len(p); V=np.stack([(p[:,0,None]*np.cos(a)).ravel(),np.repeat(p[:,1],n),(p[:,0,None]*np.sin(a)).ravel()],1); F=[];mi=[]
    for i in range(m if closed else m-1):
        for q in range(n): F.append((i*n+q,i*n+(q+1)%n,(i+1)%m*n+(q+1)%n,(i+1)%m*n+q)); mi.append(rule(i,(q+.5)/n))
    o=mesh(name,V,F,mats,mi=mi); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); o.data.shade_auto_smooth(use_auto_smooth=True,angle=math.radians(35)) if hasattr(o.data,"shade_auto_smooth") else None; return o
def racers():
    w=mat("rw","#FFFFFF",.35,coat=.6); rd=mat("rr","#F2404F",.3,coat=.7); ye=mat("ry","#FFC93C",.3,coat=.6); bl=mat("rb","#3D8BFF",.35,coat=.5); b2=mat("rb2","#CFE4FF",.4,coat=.4); go=mat("rg","#FFC21F",.22,metal=.75,spec=.7,coat=.6); dk=mat("rd","#1B4FA8",.4,coat=.4)
    th=np.linspace(0,math.pi,25); ba=turned("ball",[(R0*math.sin(q),-R0*math.cos(q)) for q in th],[w,rd,ye],lambda i,a:2 if i<2 or i>21 else int(a*6)%2)
    di=turned("disk",[(0,-W0/2),(.13,-W0/2),(R0-.03,-W0/2),(R0,-W0/2+.03),(R0,W0/2-.03),(R0-.03,W0/2),(.13,W0/2),(0,W0/2)],[bl,b2,ye,dk],lambda i,a:2 if i in(0,6) else (0,1)[int(a*6)%2] if i in(1,5) else 3)
    rg=lambda name,R,t: turned(name,[(R-t,-W0/2+.02),(R-t+.02,-W0/2),(R-.02,-W0/2),(R,-W0/2+.02),(R,W0/2-.02),(R-.02,W0/2),(R-t+.02,W0/2),(R-t,W0/2-.02)],[go,w],lambda i,a:int((a*8)%1<.20),closed=True)
    ma=turned("marble",[(RM*math.sin(q),-RM*math.cos(q)) for q in np.linspace(0,math.pi,15)],[mat("mg","#22C38E",.08,spec=.9,coat=1.,emit=.10),mat("mg2","#FFFFFF",.1,coat=1.)],lambda i,a:int((a*3+i*.05)%1<.16)); return dict(ball=ba,disk=di,ring=rg("ring",R0,.085),marble=ma,giant=rg("giant",RG,.13))
def strip(y0,y1,s0,s1,m,dz=0.,th=0.,n=90):
    """a piece of the board between two lanes"""
    L=[path(q) for q in np.linspace(s0,s1,n)]; up=[(x+math.sin(a)*dz,z+math.cos(a)*dz) for x,z,a in L]; V=[(x,y,z) for x,z in up for y in(y0,y1)]+([(x-math.sin(a)*th,y,z-math.cos(a)*th) for (x,z),(_,_,a) in zip(up,L) for y in(y0,y1)] if th else []); F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)]; k=2*n
    if th: F+=[(k+2*i+1,k+2*i+3,k+2*i+2,k+2*i) for i in range(n-1)]+[(2*i,k+2*i,k+2*i+2,2*i+2) for i in range(n-1)]+[(2*i+1,2*i+3,k+2*i+3,k+2*i+1) for i in range(n-1)]+[(0,1,k+1,k),(k-2,2*k-2,2*k-1,k-1)]
    return mesh("strip",V,F,m,smooth=False)
def build():
    global rc,run,rw2,ch,lamps,fr,g1,g2
    room(wall=9.5); box("wall",(0,9.7,17.6),(70,.4,14),mat("wall"),0,uvs=.14); lights(2400,900); board(17.,13.5); wd=mat("wood2",tex="oak",rough=.55); H=1.5*LW+.10
    strip(-H,H,S0,SE+.02,wd,0,.14); [strip(-LW*1.5+i*LW+.05,-LW*.5+i*LW-.05,S0,SE+.02,mat(f"lane{i}",("#CFE4FF","#FFEFC2","#FFD3DF")[i],.6),.004) for i in range(3)]
    for y in(-1.5*LW,-.5*LW,.5*LW,1.5*LW): P_=[path(q) for q in np.linspace(S0,SE,80)]; mesh("rail",*tube([(x+math.sin(a)*.03,y,z+math.cos(a)*.03) for x,z,a in P_],.045,8),mat("rail","#FFFFFF",.5,emit=.08))
    for a,b,r in((-.03,.03,0),): strip(-LW*1.5,LW*1.5,a,b,mat("sl","#FFFFFF",.5,emit=.2),.009,n=3)
    for i in range(4):
        for j in range(18): strip(-LW*1.5+j*LW/6,-LW*1.5+(j+1)*LW/6,SF+.14*i,SF+.14*(i+1),mat("ckb","#10182E",.6) if (i+j)%2 else mat("ckw","#FFFFFF",.6,emit=.15),.009,n=3)
    for s_ in(-.55,1.9):
        x,z,a=path(s_)
        for y in(-H+.15,H-.15): box("leg",(x,y,(z-.12)/2),(.18,.18,z-.12),wd,.03,2)
    x,z,a=path(SE); box("cush",(x+.28,0,z+.17),(.55,2*H,.36),mat("cush","#7C5CFF",.8,sheen=.3),.15,5); rc=racers(); cm=mat("chock","#E5122B",.5); ch=[box("ck",(0,0,0),(.09,.46,.13),cm,.02,2) for _ in range(5)]
    x,z,a=path(-.15); px,py=x,H+.55; box("tp",(px,py,(z+1.1)/2),(.10,.10,z+1.1),mat("tpm","#39404F",.5),.02,2); box("tb",(px,py,z+1.85),(.46,.40,1.42),mat("tbm","#1D2436",.5),.10,4); lamps=[]
    for i,c_ in enumerate(("#FF3B3B","#FFC93C","#2EE57A")):
        q=np.array([px,py,z+2.28-.43*i])+np.array([EY[0],EY[1],0])*.24; lamps.append((ball("lon",tuple(q),.17,mat("lon%d"%i,c_,.3,emit=3.2),24),ball("lof",tuple(q),.17,mat("lof%d"%i,c_,.5),24))); lamps[-1][1].active_material.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=tuple(v*.16 for v in lin(c_)[:3])+(1,)
    fr=[]
    for i,(n,x,h) in enumerate((("mint",-1.35,1.62),("yellow",.45,1.10),("pink",2.25,.62))): box("st",(x,3.45,h/2),(1.55,1.35,h),mat(f"std{i}",("#3D8BFF","#F2404F","#3D8BFF")[i],.6),.08,3); fr.append(Friend(n,x,3.45,h+.60,.62,lean=-.05))
    g1=Q("gate"); a0=start_gravity(Q("last",g1+4)+.22-g1,"ring"); run={k:Run(k,R0,g1,a0) for k in("ball","disk","ring")}; g2=Q("even")+.05; rw2=dict(marble=Run("ball",RM,g2,a0),giant=Run("ring",RG,g2,a0)); print("finish:",{k:round(r.tf,2) for k,r in {**run,**rw2}.items()})
def put_racer(o,r,y,s,g=1.,up=0.):
    x,z,a=path(s); o.location=(x+math.sin(a)*(r*g+up),y,z+math.cos(a)*(r*g+up)); o.rotation_euler=(0,s/r+.5,0); o.scale=(max(.01,g),)*3; show(o,g>.02); return o.location
def pose(t):
    w,x_,end=Q("why"),Q("size_"),Q("total",27.); LN=dict(ball=-LW,disk=0.,ring=LW,marble=-LW*.5-.1,giant=LW*.72); sw=x_-.30; lead=None
    for i,k in enumerate(("ball","disk","ring")):
        t0=Q(("ball_","disk_","ring_")[i])-.15; u=(t-t0+(.25 if i==0 else 0))/.34; g=0 if u<=0 else 1 if u>=1 else 1-(1-u)**3*math.cos(u*7); g*=1-sm(t,sw+.05*i,.22); s=run[k](t); p=put_racer(rc[k],R0,LN[k],s,g,.35*hop(t,t0+.05,.3,1.)); anchor(k,tuple(p)); anchor(k+"t",(p[0],p[1],p[2]+R0+.15))
    for i,(k,r) in enumerate((("marble",RM),("giant",RG))): u=(t-sw-.28-.12*i)/.34; g=0 if u<=0 else 1 if u>=1 else 1-(1-u)**3*math.cos(u*7); s=rw2[k](t); p=put_racer(rc[k],r,LN[k],s,g); anchor(k,tuple(p)); anchor(k+"t",(p[0],p[1],p[2]+r+.12))
    for i,(k,r,gt) in enumerate((("ball",R0,g1),("disk",R0,g1),("ring",R0,g1),("marble",RM,g2),("giant",RG,g2))):
        h=.13 if r>.3 else .07; x,z,a=path(math.sqrt(2*r*h)+.045); d=sm(t,gt-.02,.07); on=(t<gt+.1 and (i<3)) or (i>2 and sw+.3<t<gt+.1); o=ch[i]; o.location=(x+math.sin(a)*(h/2-.2*d),LN[k],z+math.cos(a)*(h/2-.2*d)); o.rotation_euler=(0,a,0); o.scale=(1,1 if r>.3 else .5,h/.13); show(o,on)
    rd,st,gn=Q("ready"),Q("set_"),g1; on=0 if t<st else 1 if t<gn else 2
    if t>=sw: on=0 if t<g2-.5 else 1 if t<g2 else 2
    for i,(a,b) in enumerate(lamps): k=on==i and (t>=rd-.05); show(a,k); show(b,not k)
    R_=run if t<sw else rw2; L=max(R_.values(),key=lambda r:r(t)+(.01 if r.a>0 else 0)); k=[q for q in R_ if R_[q] is L][0]; tg=np.array(rc[k].location); tf=run["ball"].tf; t2=rw2["marble"].tf; bl=(1.4,5.0,8.2,12.3,15.9,19.7,23.1,26.)
    for i,q in enumerate(fr): q.pose(t,None,q.see(tuple(tg)) if False else (lambda d:(float(np.clip(d@np.array([math.cos(YAW),math.sin(YAW),0])*.45,-1,1)),float(np.clip(d[2]*.3-.45,-1,1))))(tg-q.at),1. if t>tf or t<Q("which") or g1<t else .2,hop(t,tf+.05+.1*i,.42,.5)+hop(t,tf+.60+.1*i,.42,.4)+hop(t,t2+.05+.1*i,.42,.5)+hop(t,t2+.62+.1*i,.42,.4),[b+.5*i for b in bl],turn=YAW)
    c0=np.array([.30,.20,1.02]); z=sm(t,w-.2,.9)*(1-sm(t,sw-.3,.7)); e_=path(SE-R0); pan=sm(t,g1+1.3,tf-g1-.9)*(1-sm(t,sw-.3,.7))+sm(t,g2+1.3,t2-g2-.9); c1=c0+np.array([1.95,.05,-.34])*pan; c=c1*(1-z)+np.array([e_[0]-1.0,.45,.75])*z; wd_=(9.3-.35*sm(t,0,4)-.55*pan)*(1-z)+5.5*z; camera(tuple(c+EY*24+np.array([.25*math.sin(t*.2),0,0])),tuple(c),wd_)
if __name__=="__main__": build(); run_=run; import b3; b3.run(pose)
