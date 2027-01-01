"""The garden of the ant film: lawn, house, trees, neighbours. 1 unit = 24.5 cm; the garden is 30 m (122.4 units) square with its middle at 0."""
from ants import *
G2=61.2; BRIM=41.6
def house(at,wall="#FFF3DC",roof="#D9534A",turn=0.,k=1.,fine=True):
    w,d,h,r=20.,15.,20.,13.; W=mat("hw"+wall,wall,.85,emit=.03); R=mat("hr"+roof,roof,.7); O=[box("hb",(0,0,h/2),(2*w,2*d,h),W,.3,2)]; V=[(x,y,z) for x in(-w,w) for y,z in((-d,h),(d,h),(0,h+r))]; O.append(mesh("hg",V,[(0,1,2),(5,4,3),(0,3,4,1)],W,smooth=False))
    for sg in(-1,1): o=box("hr",(0,sg*d*.5,h+r*.5),(2*w+4,math.hypot(d,r)+3.,1.2),R,.3,2); o.rotation_euler=(-sg*math.atan2(r,d),0,0); O.append(o)
    O.append(box("ch",(w*.5,d*.45,h+r*.9),(4,4,12),mat("brick","#B5623F",.9),.2,2))
    if fine:
        gl=mat("win","#8FD0F5",.15,spec=.8,emit=.10); fr=mat("wfr","#FFFFFF",.6); O+=[box("wf",(x,-d-.1,z),(6.6,.7,6.6),fr,.15,2) for x,z in((-12,12.5),(12,12.5))]+[box("wg",(x,-d-.45,z),(5.4,.4,5.4),gl) for x,z in((-12,12.5),(12,12.5))]+[box("wc",(x,-d-.7,z),s_,fr) for x,z in((-12,12.5),(12,12.5)) for s_ in((.5,.3,5.6),(5.6,.3,.5))]+[box("dr",(0,-d-.2,5.),(6.2,.8,10.),mat("door","#2B6FD0",.5,coat=.4),.2,2),ball("kn",(2.1,-d-.8,5.),.4,mat("brass","#D9A441",.3,metal=.9),14)]
    g=group("house",O); g.location=at; g.rotation_euler=(0,0,turn); g.scale=(k,k,k); return g
def yard():
    reset("#9CD2FF",.80,expo=.10); sun("sun",(.45,.80,-.95),4.0,5,"#FFF1D8"); mesh("land",[(-1500,-700,-.1),(1500,-700,-.1),(1500,1800,-.1),(-1500,1800,-.1)],[(0,1,2,3)],mat("land","#79BE5A",.95,spec=.1)); n=15; a=2*G2/n; V=[];F=[];M=[]
    for i in range(n): x=-G2+a*i; k=len(V); V+=[(x,-G2,0),(x+a,-G2,0),(x+a,G2,0),(x,G2,0)]; F.append((k,k+1,k+2,k+3)); M.append(i%2)
    mesh("lawn",V,F,[mat("lw0","#8ED066",.95,spec=.1),mat("lw1","#7CC257",.95,spec=.1)],mi=M,smooth=False); rg=np.random.default_rng(5); leaf=[mat("lf%d"%i,c,.85) for i,c in enumerate(("#3F9B4F","#55AE55","#2F8750"))]; trunk=mat("trunk","#7A5236",.85)
    def tree(x,y,s): t=group("tree",[lathe("tr",[(0,0),(.20,0),(.15,1.5),(0,1.5)],trunk,10)]+[ball("lv",(dx,dy,dz),r,leaf[int(rg.integers(3))],20) for dx,dy,dz,r in((0,0,2.2,1.05),(.6,.1,1.8,.75),(-.6,-.1,1.85,.78))]); t.location=(x,y,0); t.scale=(s,s,s)
    [tree(*q) for q in((34,44,8.),(50,30,6.5),(14,54,6.),(-8,57,7.))]; w=mat("fence","#FFFFFF",.7); V=[];F=[]
    def bar(x,y,z,sx,sy,sz): k=len(V); V.extend([(x+i*sx/2,y+j*sy/2,z+q*sz/2) for i in(-1,1) for j in(-1,1) for q in(-1,1)]); F.extend([tuple(k+u for u in f) for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))])
    for u in np.arange(-G2,G2+.1,2.04): bar(u,G2,2.1,1.1,.35,4.2); bar(-G2,u,2.1,.35,1.1,4.2); bar(G2,u,2.1,.35,1.1,4.2)
    for z in(1.3,3.1): bar(0,G2+.3,z,2*G2,.3,.5); bar(-G2-.3,0,z,.3,2*G2,.5); bar(G2+.3,0,z,.3,2*G2,.5)
    fe=mesh("fence",V,F,w,smooth=False); house((-31,33,0)); i=0
    for y in(150,330,520):
        for x in range(-560,561,112):
            if abs(x)<60 and y<160: x+=0
            c=(("#FFE3C2","#4D7FB8"),("#E4F0F7","#C9762F"),("#FFF3DC","#5B9A57"),("#F7DCE3","#8C5BA8"))[i%4]; i+=1; house((x+rg.uniform(-9,9),y+rg.uniform(-10,10),0),*c,turn=rg.uniform(-.1,.1),fine=False); tree(x+44,y+rg.uniform(-20,10),rg.uniform(7,11)); tree(x+58,y+30+rg.uniform(-20,10),rg.uniform(6,10))
    for sg in(-1,1):
        for j,y in enumerate((-10,120)): house((sg*(150+112*j),y,0),"#FFF3DC","#5B9A57" if sg<0 else "#4D7FB8",fine=False); tree(sg*105,y+40,9); tree(sg*210,y-20,10)
    for i in range(15): r=rg.uniform(190,300); ball("hill",(-1100+i*157+rg.uniform(-20,20),rg.uniform(1050,1350),-r*.45),r,mat("hill"+str(i%3),("#7CC25E","#69B352","#8CCB6B")[i%3],.95),36,(1.5,1,.9))
    cl=mat("cloud","#FFFFFF",1.,emit=.45)
    for i in range(15): x,y,z=-1150+i*165+rg.uniform(-40,40),1500,rg.uniform(330,620); [ball("cl",(x+dx*22,y,z+dz*22),r*22,cl,20,(1.25,.6,.8)) for dx,dz,r in((0,0,2.),(2.1,-.2,1.5),(-2.1,-.3,1.4),(.8,.9,1.4))]
    return fe
