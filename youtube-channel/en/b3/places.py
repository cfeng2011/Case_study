"""More places for the 3D puzzles: a desert with cacti, a harbor."""
from bike import *
def desert(sky="#8ED2FF",seed=4):
    reset(sky,.80,expo=.10); sun("sun",(.45,.80,-.95),4.0,5,"#FFF1D8"); rg=np.random.default_rng(seed); sd=mat("sand","#F0C88C",.95,spec=.1); n=70; a=np.linspace(-26,26,n); b=np.linspace(-9,34,n); X,Y=np.meshgrid(a,b,indexing="ij"); Z=.10*np.sin(X*.8+Y*.35)+.07*np.sin(X*1.9-Y*.8)+np.maximum(0,(Y-9)*.035)*(1+np.sin(X*.31+1.2)); Z-=Z[np.hypot(X,Y)<4].max() if (np.hypot(X,Y)<4).any() else 0; k=np.clip((np.hypot(X,Y)-3)/5,0,1); Z=Z*k-.02; mesh("sandm",np.stack([X,Y,Z],-1).reshape(-1,3),[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(n-1) for j in range(n-1)],sd); mesh("far",[(-90,20,-.6),(90,20,-.6),(90,95,-.6),(-90,95,-.6)],[(0,1,2,3)],mat("sand2","#EDBE7E",.95))
    c=[mat("me%d"%i,q,.9) for i,q in enumerate(("#D9743F","#E88F52","#C8612F","#F0A566"))]
    for x,y,r,h in((-21,44,6.5,11.),(-7,58,5.,8.),(13,50,8.,9.5),(27,42,5.,12.5),(3,66,7.,6.5)):
        z=0; i=0
        while z<h: d=min(h-z,rg.uniform(1.2,2.2)); q=r*(1.25-.45*z/h); o=lathe("mesa",[(0,z-.6),(q*1.05,z-.6),(q*.97,z+d-.6),(0,z+d-.6)],c[i%4],26); o.location=(x,y,0); o.scale=(1,.8,1); z+=d; i+=1
    g=mat("cact","#4E9F57",.8); g2=mat("cact2","#3C8748",.85)
    for x,y,s in((-7.6,8.5,1.5),(-3.9,15.,1.5),(6.9,9.5,1.35),(3.6,17.,1.6),(11.5,16,1.9),(-12.5,15.,1.9)):
        o=[mesh("cb",*tube([(0,0,z) for z in(-.2,.6,1.5,2.3,2.62,2.74)],[.34,.36,.36,.34,.22,.04],14),g)]
        for d,z0,h in((-1,1.0,1.05),(1,1.35,.85)): P=[(0,0,z0),(d*.45,0,z0),(d*.72,0,z0+.12),(d*.80,0,z0+.40),(d*.80,0,z0+h),(d*.80,0,z0+h+.16)]; o.append(mesh("ca",*tube(P,[.19,.21,.22,.22,.19,.03],12),g2))
        q=group("cactus",o); q.location=(x,y,0); q.scale=(s,s,s); q.rotation_euler=(0,0,rg.uniform(-.5,.5))
    st=mat("stone","#C98E5A",.9)
    for i in range(26):
        x,y=rg.uniform(-13,13),rg.uniform(-6,14)
        if abs(x)<4.3 and abs(y)<3: continue
        r=rg.uniform(.10,.30); ball("st",(x,y,.02),r,st,10,(1.2,1,.7))
    for i in range(8):
        x,y,z=-34+i*9.5+rg.uniform(-2,2),80,rg.uniform(22,36); [ball("cl",(x+dx,y,z+dz),r,mat("cloud","#FFFFFF",1.,emit=.45),24,(1.25,.6,.8)) for dx,dz,r in((0,0,2.),(2.1,-.2,1.5),(-2.1,-.3,1.4),(.8,.9,1.4))]
def rslab(name,prof,th,m,bev=.08,seg=3):
    """like slab, with round edges"""
    o=slab(name,prof,th,m); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bev,segments=seg,profile=.5,affect="EDGES",clamp_overlap=True); bm.to_mesh(o.data); bm.free(); return crisp(o,40)
def car(col="#F2404F"):
    """a toy car, 3 long, nose to +x, wheels on z=0; ring on the roof at (-.10,0,1.80)"""
    f=mat("car"+col,col,.25,coat=.9); w=mat("carw","#BFE9FF",.08,spec=.9,coat=.8,emit=.10); m=mat("bkm","#DCE2EC",.22,metal=.85); dk=mat("bkd","#2A2F3D",.6); o=[rslab("bd",[(-1.48,.34),(1.46,.34),(1.52,.60),(1.44,.86),(.95,.98),(-1.30,.98),(-1.50,.84)],1.30,f,.12),rslab("cb",[(-1.02,.90),(-.74,1.52),(.34,1.52),(.86,.90)],1.10,f,.10)]
    for y in(-.56,.56): o+=[slab("wn",q,.03,w,.005) for q in([(-.84,1.0),(-.64,1.42),(-.20,1.42),(-.20,1.0)],[(-.08,1.0),(-.08,1.42),(.28,1.42),(.63,1.0)])]; [setattr(q.location,"y",q.location.y+y) for q in o[-2:]]
    for x in(-.88,.90):
        for y in(-.62,.62): t=hoop("t",.26,.11,dk,40); t.location=(x,y,.36); h=lathe("h",[(0,-.07),(.19,-.07),(.19,.07),(0,.07)],m,26); h.rotation_euler=(math.pi/2,0,0); h.location=(x,y,.36); o+=[t,h]
    for y in(-.40,.40): o+=[ball("hl",(1.47,y,.66),.13,mat("hlm","#FFF3B8",.2,emit=1.2),18,(.5,1,1)),ball("tl",(-1.49,y,.70),.10,mat("tlm","#FF3B30",.3,emit=.8),16,(.5,1,1))]
    o+=[box("bp",(1.50,0,.42),(.12,1.24,.16),m,.05),box("bp",(-1.48,0,.42),(.12,1.24,.16),m,.05),box("hd",(-.26,-.665,.80),(.18,.05,.05),m,.02)]; r=hoop("ring",.15,.045,m,28,10); r.location=(-.10,0,1.70); o.append(r); return group("car",o)
def ship(L=10.,hull="#2B4C8C"):
    """a freighter, bow to -x at x=0, water line at z=0"""
    h=mat("hull"+hull,hull,.45,coat=.3); r=mat("hred","#D8342B",.5); w=mat("hw","#F7F4EC",.45,coat=.2); o=[rslab("hl",[(.9,-.9),(L,-.9),(L,2.5),(.15,2.9),(0,2.9),(.55,.25)],3.2,h,.14),rslab("rd",[(.62,-.95),(L+.02,-.95),(L+.02,.22),(.50,.22)],3.26,r,.06),box("rl",(L/2+.1,0,2.72),(L-.3,3.3,.12),w,.03)]
    o+=[box("sp",(L*.62,0,3.6),(2.9,2.5,1.7),w,.10),box("sp2",(L*.64,0,4.9),(2.0,2.1,1.0),w,.10),lathe("fn",[(0,5.3),(.42,5.3),(.38,6.9),(0,6.9)],mat("fnm","#F2404F",.4,coat=.4),36),lathe("fb",[(.415,6.1),(.41,6.5),(0,6.5)],w,36)]; o[-2].location.x=o[-1].location.x=L*.66; wn=mat("port","#9FDCFF",.1,emit=.35,coat=.6)
    o+=[box("wd",(L*.62-1.05+.52*i,-1.27,3.75),(.30,.06,.42),wn,.05) for i in range(5)]+[box("wd",(L*.64-.62+.62*i,-1.07,5.0),(.40,.06,.42),wn,.05) for i in range(3)]; c=("#FFC21F","#22B8A0","#F2404F","#FF8A1F","#6C7BD9"); k=0
    for z in(3.20,4.02):
        for x in(1.9,3.25) if z<4 else (2.55,): o.append(box("cont",(x,-.4,z),(1.25,1.7,.78),mat("ct"+c[k%5],c[k%5],.6),.03)); k+=1
    a=lathe("hw",[(0,0),(.17,0)],mat("hole","#0E1A30",.6),24); a.location=(.62,-1.62,2.05); a.rotation_euler=(math.pi/2,0,0); o.append(a); e=hoop("hwr",.18,.05,w,28,8); e.location=(.62,-1.63,2.05); o.append(e); return group("ship",o)
