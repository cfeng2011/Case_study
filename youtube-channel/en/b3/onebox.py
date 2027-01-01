"""Parts of the "ONE box" series: meadow with a grid that shrinks, frames around boxes, small boxes that stack up to a big one."""
from party import *
def meadow(sky="#9ED4FF",ground="#8CCB6B"):
    reset(sky,.85,expo=.12); sun("sun",(.35,.75,-.95),3.6,5,"#FFF1D8"); mesh("ground",[(-190,-40,0),(190,-40,0),(190,300,0),(-190,300,0)],[(0,1,2,3)],mat("ground",ground,.95,spec=.1)); rg=np.random.default_rng(3); cl=mat("cloud","#FFFFFF",1.,emit=.45)
    for i in range(13):
        x,y,z=-62+i*13.+rg.uniform(-3,3),118,rg.uniform(8,17); [ball("cl",(x+dx,y,z+dz),r_,cl,24,(1.25,.6,.8)) for dx,dz,r_ in((0,0,3.2),(3.3,-.3,2.4),(-3.3,-.5,2.2),(1.3,1.4,2.2))]
def grids(n,line="#E4F6D6"):
    """n sets of lines, unit spacing; lay() gives each set its size"""
    lm=mat("gl",line,.9); G=[]
    for j in range(n):
        V=[]; F=[]; w=.0045
        for i in range(-22,23):
            for a in(0,1): q=[(i-w,-22,0),(i+w,-22,0),(i+w,22,0),(i-w,22,0)]; q=[(y,x,z+.0006) for x,y,z in q] if a else q; k=len(V); V+=q; F.append((k,k+1,k+2,k+3))
        G.append(mesh("grid",V,F,lm,smooth=False))
    return G
def lay(G,sizes,PV,lo=.36,hi=24.):
    for j,(o,s) in enumerate(zip(G,sizes)): show(o,lo<s<hi); o.location=(PV[0],PV[1],.004+.0015*j); o.scale=(s,s,1)
def frame_v(s,r):
    """twelve bars of a box with side s, corner at 0"""
    V=[]; F=[]
    for a,b in(((0,0,0),(1,0,0)),((1,0,0),(1,1,0)),((1,1,0),(0,1,0)),((0,1,0),(0,0,0)),((0,0,1),(1,0,1)),((1,0,1),(1,1,1)),((1,1,1),(0,1,1)),((0,1,1),(0,0,1)),((0,0,0),(0,0,1)),((1,0,0),(1,0,1)),((1,1,0),(1,1,1)),((0,1,0),(0,1,1))):
        v,f=tube([tuple(np.array(a)*s),tuple(np.array(b)*s)],r,8); k=len(V); V+=[tuple(q) for q in v]; F+=[tuple(i+k for i in g) for g in f]
    return V,F
def tiles(name,m,n=10,gap=.035):
    """a cube (side 1, middle at 0) whose faces are n x n tiles with sloping edges"""
    V=[]; F=[]; h=.5/n
    for ax in range(3):
        for sg in(-1,1):
            for i in range(n):
                for j in range(n):
                    a,b=(i+.5)/n-.5,(j+.5)/n-.5; k=len(V)
                    for e,d in((h,.5-gap/n*1.6),(h-gap*2.2/n,.5)):
                        for x,y in((-1,-1),(1,-1),(1,1),(-1,1)): p=[0,0,0]; p[ax]=sg*d; p[(ax+1)%3]=a+x*e; p[(ax+2)%3]=b+y*e; V.append(tuple(p))
                    q=[(k+4,k+5,k+6,k+7)]+[(k+u,k+(u+1)%4,k+4+(u+1)%4,k+4+u) for u in range(4)]; F+=[f if sg>0 else f[::-1] for f in q]
    return mesh(name,V,F,m,smooth=False)
def stack(name,n,child):
    """n x n x n places for copies of child, returns (instancer, places)"""
    o=mesh(name,[(0,0,0)]*n**3,[],mat("x")); o.instance_type="VERTS"; o.show_instancer_for_render=False; child.parent=o; return o,np.array([(x,y,z) for z in range(n) for y in range(n) for x in range(n)],float)
def drop(st,c,PV,u,corner=True,high=.9):
    """cells of size c; u: how far each layer has come down (0 hidden, 1 in place); corner: is the first cell drawn here too"""
    o,G=st; uu=np.array(u)[G[:,2].astype(int)]; V=(G+.5)*c+np.asarray(PV); V[:,2]+=(1-uu)**2*high; hid=uu<=0
    if not corner: hid[0]=True
    V[hid]=(0,0,-90); move(o,V)
def layers(t,t0,n,gap,d=.14): return [max(0.,min(1.,(t-t0-gap*j)/d)) for j in range(n)]
def around(PV,f): return Matrix.Translation(PV)@Matrix.Scale(f,4)@Matrix.Translation(-Vector(PV))
def card(pts,col,power):
    """a shining board that only mirrors see: makes metal look like metal"""
    o=mesh("card",pts,[(0,1,2,3)],mat("card%s%.1f"%(col,power),col,1.,emit=power),smooth=False); o.visible_camera=o.visible_diffuse=o.visible_shadow=False; return o
