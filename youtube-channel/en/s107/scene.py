"""A boat with an iron anchor in a glass tank. The anchor goes overboard, the boat comes up, the level goes down. All heights come from phys.py."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
import phys as P
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
FILM=WIDE>1; WOOD=Q("wood_",1e9) if FILM else 1e9; Z0=.14; X,Y=P.TX/2,P.TY/2; BX=-1.15; XS=1.72; ZD=.80*P.HB; NX,NY=90,16; gx,gy=np.meshgrid(np.linspace(-X+.01,X-.01,NX+1),np.linspace(-Y+.01,Y-.01,NY+1),indexing="ij"); S8=P.VA**(1/3); FLY=.74; SINK=.95
LEAN=next(a for a in np.linspace(0,.9,181) if XS+(P.TOP+.02)*math.sin(a)+.36*P.SC*math.cos(a)+.12>=X-.03)      # the anchor tips until it leans on the glass
def build():
    global wat,line,boat,anc,cap,strip,cubes,rope,drops,flag
    room(wall=8.4); box("wall",(0,8.6,17.6),(48,.4,14),mat("wall"),0,uvs=.14); lights(2300,820); board(13.5,10.5)
    g=mat("tank","#EAF4FF",.03,alpha=.045,spec=.5); ed=mat("tanke","#F4FAFF",.06,alpha=.55,spec=.8,emit=.10); d=.05
    for q,(at,sz) in enumerate((((0,-Y-d/2,P.TZ/2+.04),(2*X+2*d,d,P.TZ)),((0,Y+d/2,P.TZ/2+.04),(2*X+2*d,d,P.TZ)),((-X-d/2,0,P.TZ/2+.04),(d,2*Y,P.TZ)),((X+d/2,0,P.TZ/2+.04),(d,2*Y,P.TZ)))): box(f"gl{q}",at,sz,g,0)
    for z in(.03,P.TZ+.05):
        for y in(-Y-d/2,Y+d/2): box("edg",(0,y,z),(2*X+.16,.10,.07),ed,.02,2)
        for x in(-X-d/2,X+d/2): box("edg",(x,0,z),(.10,2*Y+.06,.07),ed,.02,2)
    for x in(-X-d/2,X+d/2):
        for y in(-Y-d/2,Y+d/2): box("edv",(x,y,P.TZ/2),(.07,.07,P.TZ),ed,.02,2)
    n=46; rs=np.random.RandomState(4); a,b=np.meshgrid(np.linspace(-X+.005,X-.005,n),np.linspace(-Y+.005,Y-.005,20),indexing="ij"); z=Z0-.025+.022*np.sin(a*3.1+b*2.2)+.016*rs.rand(*a.shape); V=np.stack([a,b,z],-1).reshape(-1,3); F=[(i*20+j,(i+1)*20+j,(i+1)*20+j+1,i*20+j+1) for i in range(n-1) for j in range(19)]; V=np.concatenate([V,np.stack([a[:,0],b[:,0],0*a[:,0]+.05],1)]); F+=[(n*20+i,n*20+i+1,(i+1)*20,i*20) for i in range(n-1)]; mesh("sand",V,F,mat("sand","#F2D9A0",.9,emit=.06))
    M=NY+1; F=[(i*M+j,(i+1)*M+j,(i+1)*M+j+1,i*M+j+1) for i in range(NX) for j in range(NY)]; mi=[0]*len(F); N=(NX+1)*M; rim=[(i,0) for i in range(NX+1)]+[(NX,j) for j in range(1,NY+1)]+[(i,NY) for i in range(NX-1,-1,-1)]+[(0,j) for j in range(NY-1,0,-1)]; R_=[i*M+j for i,j in rim]; m=len(R_); K_=[k for k in range(m) if not(rim[k][1]==NY and rim[(k+1)%m][1]==NY)]; F+=[(N+k,N+(k+1)%m,R_[(k+1)%m],R_[k]) for k in K_]; mi+=[1]*len(K_)
    wat=mesh("water",np.zeros((N+m,3)),F,[mat("wtop","#7FD2FF",.05,alpha=.42,spec=.9,coat=.7,emit=.12),mat("wbody","#1E9BFF",.08,alpha=.20,spec=.3,emit=.16)],mi=mi); wat["rim"]=R_
    line=mesh("line",*tube(np.stack([gx[:,0],gy[:,0],0*gx[:,0]],1),.030,8),mat("wline","#D9F3FF",.2,emit=.75)); strip=[box("dash",(-X+.16+.265*i,-Y-.075,Z0+P.H0),(.165,.03,.05),mat("dash",YEL_,.5,emit=.55),.012,2) for i in range(20)]
    boat=hull(); cap=Friend("yellow",0,0,.5,.60); ir=mat("iron","#4A566E",.34,metal=.45,spec=.6,coat=.6); arc=P._a; o=[mesh("arms",*tube(arc,P.K*1.15,20),ir)]+[ball("rb",q,P.K*1.15,ir,24) for q in(arc[0],arc[-1])]
    for a,b,r in P.PARTS[:1]+P.PARTS[11:]: o+=[mesh("rod",*tube([a,b],r,20),ir),ball("rb",a,r,ir,24),ball("rb",b,r,ir,24)]
    global ancw; ancw=None
    if FILM:
        wd=mat("wooden","#C9884A",.6,spec=.25); ow=[mesh("arms",*tube(arc,P.K*1.15,20),wd)]+[ball("rb",q,P.K*1.15,wd,24) for q in(arc[0],arc[-1])]
        for a,b,r in P.PARTS[:1]+P.PARTS[11:]: ow+=[mesh("rod",*tube([a,b],r,20),wd),ball("rb",a,r,wd,24),ball("rb",b,r,wd,24)]
        q=ring("eye",.15,.05,wd,36,12); q.rotation_euler=(math.pi/2,0,0); q.location=(0,0,P.TOP+.06); ancw=group("anchorw",ow+[q])
    q=ring("eye",.15,.05,ir,36,12); q.rotation_euler=(math.pi/2,0,0); q.location=(0,0,P.TOP+.06); anc=group("anchor",o+[q])
    rope=mesh("rope",*tube(np.zeros((25,3))+np.arange(25)[:,None]*.01,.030,8),mat("rope","#F4E3C0",.9)); w=mat("cube","#39A9FF",.08,alpha=.52,spec=.8,coat=.8,emit=.26); cubes=[box(f"c{i}",(0,0,0),(S8*.965,S8*.965,S8*.965*(.87 if i==7 else 1)),w,.045,3) for i in range(8)]; drops=[ball("drp",(0,0,0),.065,mat("drop","#A9E0FF",.1,spec=.8,emit=.25),12) for _ in range(12)]
YEL_="#FFC93C"
def hull():
    """toy boat: red hull with a white band, wooden deck, a flag"""
    x,y=P.outline(40); px=np.concatenate([x,x[::-1][1:-1]]); py=np.concatenate([-y,y[::-1][1:-1]]); n=len(px); T=np.linspace(0,1,15); prof=[(P.size(t),t*P.HB) for t in T]+[(P.size(1.)*.965,P.HB+.035),(P.size(1.)*.93,P.HB),(P.size(.9)*.93,ZD)]; V=[(px[k]*s,py[k]*s,z) for s,z in prof for k in range(n)]; F=[];mi=[]
    for r in range(len(prof)-1):
        for k in range(n): F.append((r*n+k,r*n+(k+1)%n,(r+1)*n+(k+1)%n,(r+1)*n+k)); mi.append(0 if r<9 else 1 if r<14 else 2)
    F.append(tuple(range(n))[::-1]); mi.append(0); R=(len(prof)-1)*n
    for k in range(1,n//2): F.append((R+k-1+0,R+k,R+(n-k)%n,R+(n-k+1)%n)); mi.append(3)
    h=mesh("hull",V,F,[mat("hred","#E8483F",.35,coat=.6),mat("hwht","#F7F9FF",.35,coat=.6),mat("hrim","#3D8BFF",.4,coat=.5),mat("deck","#D9A066",.6)],mi=mi); a=box("mast",(-P.LB*.40,0,ZD+.62),(.06,.06,1.25),mat("mst","#F4E3C0",.6),.02,2); f=mesh("flag",[(-P.LB*.40,0,ZD+1.22),(-P.LB*.40,0,ZD+.82),(-P.LB*.40-.52,-.02,ZD+1.02)],[(0,1,2)],mat("flg",YEL_,.7,emit=.1)); return group("boat",[h,a,f])
def over(t,t0):
    """where the anchor is, t0: it leaves the deck. returns phase 0 on deck, 1 in the air, 2 sinking or on the ground, and the progress"""
    u=t-t0; return (0,0.) if u<0 else (1,u/FLY) if u<FLY else (2,min(1,(u-FLY)/SINK))
def state(t):
    """time since the anchor left the deck; during the explanation it goes back on board and falls again"""
    go,bo,gr,end=Q("go"),Q("board_"),Q("ground"),Q("total",30.)
    if t<go-.05: return "deck",0.
    if t<bo: return "fall",t-(go-.05)
    if t<bo+.75: return "back",(t-bo)/.75
    if t<gr-.10: return "deck",t-(bo+.75)
    return "fall",t-(gr-.10)
def level(t):
    """boat and water: the boat follows its new draft like a float, the level follows from the volumes"""
    k,u=state(t); D0,D1=P.DR["board"],P.DR["free"]
    if k=="deck": q=1.-(1-sm(u,0,.05))*0; d=D0+.05*math.sin(6.*u)*math.exp(-2.2*u)*(t>Q("go")); sub=0.
    elif k=="fall": d=D0+(D1-D0)*step(u,.02,5.2,2.1); sub=P.VA*sm(u,FLY-.05,.22)
    else: d=D1+(D0-D1)*sm(u,.15,.85); sub=P.VA*(1-sm(u,0,.25))
    if t>WOOD: sub=P.VA*(1-.38*sm(t,WOOD+.85,.5))      # wood that floats takes the place of less water
    return d,(P.VW+P.vol(d)+sub)/P.AT
def pose(t):
    k,u=state(t); d,lv=level(t); zL=Z0+lv; rock=.022*math.sin(t*1.5); b0=Q("board_")+.75; fall0=Q("go")-.05 if t<Q("board_") else Q("ground")-.10
    if t<2.6: rock+=.07*math.exp(-1.9*t)*math.sin(6.6*t)+(.20*math.exp(-2.1*(t-.74))*math.sin(6.6*(t-.74)) if t>.74 else 0.)
    if k=="fall": rock+=.085*math.exp(-1.9*u)*math.sin(5.4*u)
    if k=="deck" and t>Q("go"): rock+=.06*math.exp(-2.2*u)*math.sin(6.*u)
    w0=(.05*math.exp(-1.9*t) if t<2.6 else 0.)+(.085*math.exp(-1.9*(t-.74))*min(1,(t-.74)*9) if .74<t<3. else 0.); wv=lambda x,y:.014*np.sin(2.3*x+1.9*t)+.009*np.sin(3.9*x-2.6*t+1.7*y)+w0*np.sin(4.6*x-9.*t)
    def waves(x,y):
        h=wv(x,y); s=t-(fall0+FLY)
        if k=="fall" and s>0: r=np.hypot(x-XS,y); w=s-r/5.; h=h+.17*np.where(w>0,np.exp(-1.7*w)*np.sin(9.5*w)*np.exp(-.22*r)*np.clip(w*6,0,1),0)
        return h
    gz=zL+waves(gx,gy); top=np.stack([gx,gy,gz],-1).reshape(-1,3); R_=list(wat["rim"]); bt=top[R_].copy(); bt[:,2]=Z0-.03; move(wat,np.concatenate([top,bt])); move(line,tube(np.stack([gx[:,0],gy[:,0]-.012,gz[:,0]],1),.030,8)[0])
    G=Matrix.Translation((BX,0,zL-d+.03*math.sin(t*1.9)))@Matrix.Translation((0,0,d))@Matrix.Rotation(rock,4,"Y")@Matrix.Translation((0,0,-d)); boat.matrix_world=G; W=lambda p: np.array(G@Vector(p)); ax=.56; dk=np.array((ax,0.,ZD+P.BOT))
    on=W(tuple(dk)); g_=np.array([XS,0.,Z0+P.BOT]); hit=np.array([XS,0.,Z0+P.LV["air"]+.25])
    def fallpos(u):
        if u<FLY: q=u/FLY; s0=np.array([BX+ax,0.,Z0+P.H0-P.DR["board"]+ZD+P.BOT]); p=s0*(1-q)+hit*q; p[2]+=4*1.15*q*(1-q); return p,-.55*math.sin(math.pi*q)
        q=min(1,(u-FLY)/SINK); q_=1-(1-q)**1.5 if q<1 else 1.; w=u-FLY-SINK; a=LEAN*(1-math.exp(-5*w)*(math.cos(6*w))) if w>0 else 0.; p=hit*(1-q_)+g_*q_; p[0]+=(LEAN and a*P.BOT*.0); return p,min(a,LEAN)
    if k=="deck":
        pa,an_=on,rock-.0
        if t<.74: q=max(0,min(1,(t+.06)/.80)); pa=on+np.array([.10*math.sin(math.pi*q),0,4*1.25*q*(1-q)]); an_=rock+.55*math.sin(2*math.pi*q)
    elif k=="fall": pa,an_=fallpos(u)
    else: q=u*u*(3-2*u); p1=g_; pa=p1*(1-q)+on*q; pa[2]+=4*1.5*q*(1-q); an_=LEAN*(1-q)
    A=Matrix.Translation(tuple(pa))@Matrix.Rotation(an_,4,"Y")
    if t>WOOD-.5:
        w=t-WOOD-.30; v=sm(t,WOOD+.60,.85); v+=.10*math.sin(7*(t-WOOD-1.45))*math.exp(-2.2*(t-WOOD-1.45)) if t>WOOD+1.45 else 0; z_=Z0+P.BOT; A=Matrix.Translation((XS-.10*v,-.15*v,z_+(zL-.06-z_)*v))@Matrix.Rotation(-math.radians(62)*min(1,v)+.05*math.sin(1.9*t)*min(1,v),4,"X")@Matrix.Rotation(an_*(1-min(1,v)),4,"Y")@Matrix.Scale(1+.16*math.sin(math.pi*min(1,max(0,w/.3+.5))),4)
        [show(o,t<WOOD+.30) for o in anc.children]; [show(o,t>=WOOD+.30) for o in ancw.children]; ancw.matrix_world=A
    elif ancw: [show(o,False) for o in ancw.children]
    anc.matrix_world=A; ey=np.array(A@Vector((0,0,P.TOP+.20))); bw=W((P.LB/2*.93,-.05,P.HB+.05)); L=np.linalg.norm(ey-bw); sag=.18+.30*L; s_=np.linspace(0,1,25)[:,None]; c1=bw*(2/3)+ey/3-np.array([0,.10,sag]); c2=bw/3+ey*(2/3)-np.array([0,.10,sag*.8]); rp=bw*(1-s_)**3+3*c1*s_*(1-s_)**2+3*c2*s_**2*(1-s_)+ey*s_**3; rp[:,2]=np.maximum(rp[:,2],Z0+.04); move(rope,tube(rp,.030,8)[0])
    sp=t-(fall0+FLY)
    for i,o in enumerate(drops):
        on_=k=="fall" and 0<sp-.012*i<.62; show(o,on_)
        if on_: w=sp-.012*i; a=i*math.tau/12+.3; r=.30+w*(1.0+.35*(i%3)); o.location=(XS+r*math.cos(a)*.9,max(-Y+.1,min(Y-.1,r*math.sin(a)*.7)),zL+(3.4+.5*(i%4))*w-7.2*w*w)
    wg,bg,en=Q("weigh")-.1,Q("own"),Q("total",30.); cx,cz=.85,4.92
    for i,o in enumerate(cubes):
        h=S8*(.87 if i==7 else 1); tt=wg+.085*i; g=min(1,max(0,(t-tt)/.22)); g=g*(1+.35*math.sin(math.pi*g)*(1-g)); out=sm(t,Q("ground")+.05+.03*i,.3) if i!=3 else 0.; g*=(1-out)*(1-sm(t,WOOD-.25,.2)); show(o,g>.01); o.scale=(max(.01,g),)*3; o.location=(cx+(i%4-1.5)*S8,0,cz+(i//4)*S8+h/2)
        if i==3: q=sm(t,Q("ground")+.25,.5); o.location=(cx+1.5*S8-.35*q,0,cz+h/2+.35*q)
    for i,o in enumerate(strip): g=min(1,max(0,(t-(Q("what")-.1)-.03*i)/.18)); show(o,g>0.02); o.scale=(max(.02,g),1,1)
    bl=(1.4,4.4,7.9,11.6,15.2,18.9,22.6,26.3); jb=hop(t,fall0-.02,.50,.55) if k=="fall" else 0.; cp=W((-.62,0,ZD+.60)); cap.pose(t,tuple(cp),cap.see(tuple(pa) if t<b0+9 else (0,-9,3)),1. if t>Q("goes")+.5 or t<Q("what") else .25,jb+hop(t,en-1.1,.42,.45),bl,turn=.10)
    KEY=[(0,(0,-17.5,7.4),(0,0,2.95),6.75),(Q("go")-.1,(0,-17.5,7.4),(0,0,2.95),6.45),(Q("go")+1.25,(.35,-17.5,7.2),(.25,0,2.85),6.2),(Q("go")+2.0,(.7,-17.,6.2),(1.05,0,2.45),4.6),(Q("board_")-.15,(.7,-17.,6.2),(1.05,0,2.45),4.45),(Q("board_")+.75,(0,-17.5,7.4),(0,0,3.20),7.0),(99,(0,-17.5,7.4),(0,0,3.20),6.9)]
    for (t0,c0,g0,w0),(t1,c1,g1,w1) in zip(KEY,KEY[1:]):
        if t0<=t<t1: u_=sm(t,t0,t1-t0) if t1-t0<2.6 else (t-t0)/(t1-t0); camera(tuple(lerp(np.array(c0),np.array(c1),u_)+np.array([.25*math.sin(t*.25),0,0])),tuple(lerp(np.array(g0),np.array(g1),u_)),lerp(w0,w1,u_)); break
    anchor("strip",(X,-Y-.07,Z0+P.H0)); anchor("lev",(X,-Y,zL)); anchor("sm",(XS-.55,-Y-.07,Z0+P.H0)); anchor("lm",(XS-.55,-Y,zL)); anchor("cub",(cx,-S8,cz+2*S8)); anchor("cub1",(cx+1.5*S8-.35,-S8/2,cz+S8+.35)); anchor("anc",tuple(pa)); anchor("cubb",(cx,-S8/2,cz))
if __name__=="__main__": build(); run(pose)
