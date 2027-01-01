"""Maps (color + relief) of real moons and dwarf planets, drawn by rule after their best-known features, not photographs -> en/b3/tex/w_NAME.png, h_NAME.png. `python3 worlds.py [NAME…]`"""
import sys,os,math,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
T=os.path.dirname(os.path.abspath(__file__))+"/tex/"; W,H=1024,512; hx=lambda h: np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32)
def grid():
    lo=(np.arange(W)+.5)/W*2*math.pi-math.pi; la=math.pi/2-(np.arange(H)+.5)/H*math.pi; return np.meshgrid(lo,la)
def xyz(lo,la): return np.stack([np.cos(la)*np.sin(lo),np.sin(la),np.cos(la)*np.cos(lo)],-1)
def noise(f,seed,oct=5,gain=.5,stretch=(1,1,1)):
    """noise on the ball without a seam: sums of value noise in space; 0…1"""
    LO,LA=grid(); Pn=xyz(LO,LA)*np.array(stretch); rg=np.random.default_rng(seed); o=np.zeros((H,W),np.float32); a=1.; tot=0
    for k in range(oct):
        L=rg.random((32,32,32)).astype(np.float32); q=Pn*f*2**k+rg.uniform(0,32,3); i=np.floor(q).astype(int); u=q-i; u=u*u*(3-2*u); i%=32; j=(i+1)%32; g=lambda x,y,z: L[x[...,0],y[...,1],z[...,2]]
        c=0
        for dx in(0,1):
            for dy in(0,1):
                for dz in(0,1): c=c+g(j if dx else i,j if dy else i,j if dz else i)*(u[...,0] if dx else 1-u[...,0])*(u[...,1] if dy else 1-u[...,1])*(u[...,2] if dz else 1-u[...,2])
        o+=a*c; tot+=a; a*=gain
    o/=tot; return np.clip((o-.5)*1.9+.5,0,1)
def ramp(f,cols):
    f=np.clip(f,0,1)*(len(cols)-1); i=np.minimum(f.astype(int),len(cols)-2); u=(f-i)[...,None]; K=np.array([hx(c) for c in cols]); return K[i]*(1-u)+K[i+1]*u
def mixc(a,col,k): k=np.clip(k,0,1)[...,None]; return a*(1-k)+(hx(col) if isinstance(col,str) else col)*k
class World:
    def __init__(s,base,seed=1,f=3.,g=.5,rough=.25,size=(1024,512)):
        global W,H; W,H=size; s.LO,s.LA=grid(); s.P=xyz(s.LO,s.LA); s.n=noise(f,seed,6,g); s.a=ramp(s.n,base); s.h=(s.n-.5)*rough; s.rg=np.random.default_rng(seed)
    def dist(s,lo,la): return np.arccos(np.clip(s.P@np.array([math.cos(la)*math.sin(lo),math.sin(la),math.cos(la)*math.cos(lo)]),-1,1))
    def crater(s,lo,la,r,deep=1.,dark=.10,rim=.10,peak=0.,floor=None,rays=0.):
        """r = radius as an angle"""
        y=int((.5-la/math.pi)*H); dy=int(r*1.9/math.pi*H)+2; y0,y1=max(0,y-dy),min(H,y+dy); v=np.array([math.cos(la)*math.sin(lo),math.sin(la),math.cos(la)*math.cos(lo)]); Q=s.P[y0:y1]; d=np.arccos(np.clip(Q@v,-1,1))/r
        bowl=np.where(d<1,(d*d-1)*.55,0)+.22*np.exp(-((d-1.)/.17)**2)+(peak*.5*np.exp(-(d/.18)**2) if peak else 0); s.h[y0:y1]+=bowl*r*deep*1.5; a=s.a[y0:y1]; k=np.clip(1.05-d,0,1)**.4*(d<1.05); a*=(1-dark*k)[...,None]; a+=(rim*255*np.exp(-((d-1.03)/.10)**2))[...,None]
        if floor: a[:]=mixc(a,floor,np.clip((.72-d)*6,0,1)*.9)
        if rays: q=np.exp(-d/2.2)*(d>1)*rays; s.a[y0:y1]=mixc(a,"#FFFFFF",q)
    def craters(s,n,r0,r1,deep=1.,dark=.10,rim=.07,floor=None):
        for _ in range(n): u=s.rg.random(); r=r0*(r1/r0)**(u**2.2); s.crater(s.rg.uniform(-math.pi,math.pi),math.asin(s.rg.uniform(-1,1)),r,deep*s.rg.uniform(.6,1.1),dark,rim,floor=floor)
        return s
    def line(s,pts,w,col,k=.8,deep=0.,wob=.0,seed=0):
        """a line through points (longitude, latitude in degrees)"""
        V=[]; p=np.radians(np.array(pts,float)); 
        for a,b in zip(p,p[1:]): n=max(2,int(np.hypot(*(b-a))/(w*.45))); V+=[a+(b-a)*i/n for i in range(n)]
        V.append(p[-1]); V=np.array(V); rg=np.random.default_rng(abs(seed)); ph=rg.uniform(0,6.3,6); t=np.linspace(0,1,len(V)); V=V+wob*np.stack([sum(np.sin(t*q*9+ph[q])/q for q in(1,2,3)),sum(np.cos(t*q*8+ph[q+2])/q for q in(1,2,3))],1); d=np.full((H,W),9.,np.float32)
        for lo,la in V:
            y=int((.5-la/math.pi)*H); dy=int(w*3.2/math.pi*H)+2; y0,y1=max(0,y-dy),min(H,y+dy)
            if y1>y0: d[y0:y1]=np.minimum(d[y0:y1],np.arccos(np.clip(s.P[y0:y1]@np.array([math.cos(la)*math.sin(lo),math.sin(la),math.cos(la)*math.cos(lo)]),-1,1)))
        g=np.exp(-(d/w)**2); s.a=mixc(s.a,col,g*k); s.h-=g*deep*w*2; return s
    def save(s,name):
        r=s.h.max()-s.h.min(); h=(s.h-s.h.min())/max(1e-6,r); Image.fromarray(np.clip(s.a,0,255).astype(np.uint8)).save(T+f"w_{name}.png"); Image.fromarray((h*255).astype(np.uint8)).save(T+f"h_{name}.png"); return float(r)
R_=math.radians
def deimos(): s=World(["#A98F74","#C9AE90","#DCC6AA","#B89C80"],3,2.,.45,.10); s.craters(26,.05,.16,.5,.07,.03); s.crater(.5,-.1,.5,.25,.02,.0); return s
def phobos():
    s=World(["#7E6C5E","#A38E7B","#B9A48E","#8C7A6B"],5,2.6,.5,.16)
    for i in range(13): a=-62+i*10; s.line([(-80,a-8),(-30,a),(20,a+6),(75,a+15)],.014,"#6A5A4E",.55,1.2)
    s.craters(75,.035,.15,1.,.12,.05); s.crater(-.55,.18,.44,1.1,.16,.09); s.crater(-.45,.10,.09,.9,.15,.08); return s
def amalthea(): s=World(["#8C2F1B","#B84A2A","#D06C42","#A23A22"],7,2.2,.5,.2); s.craters(50,.05,.22,1.,.14,.06); s.crater(-.5,.25,.42,.9,.14,.06); s.crater(.55,-.45,.36,.9,.14,.06); return mix2(s,"#F2C48E",.28,9)
def mix2(s,col,k,seed): s.a=mixc(s.a,col,np.clip(noise(2.2,seed,4)-.62,0,1)*4*k); return s
def janus(): s=World(["#8F959F","#B2B8C2","#CBD0D8","#A2A8B2"],11,2.4,.5,.18); return s.craters(90,.045,.24,1.,.13,.06)
def phoebe(): s=World(["#4E4A48","#6E6966","#857F7B","#5C5755"],13,2.6,.55,.18); s.craters(150,.035,.22,1.1,.16,.05); s.crater(-.4,.3,.45,1.,.15,.06); s.a=mixc(s.a,"#D9DDE4",np.clip(noise(6.,4,3)-.70,0,1)*3.2); return s
def hyperion():
    s=World(["#A08266","#C6A885","#DCC4A2","#B5977A"],17,3.,.5,.12); s.crater(.1,.05,1.05,.22,.05,.02)
    for _ in range(520): r=s.rg.uniform(.04,.13); s.crater(s.rg.uniform(-math.pi,math.pi),math.asin(s.rg.uniform(-1,1)),r,1.35,.30,.05,floor="#4A3426")
    return s
def mimas(): s=World(["#9AA0AA","#BBC1CB","#D2D7DF","#ACB2BC"],19,3.,.5,.12); s.craters(210,.03,.14,1.,.12,.05); s.crater(.72,.38,.62,.05,.0,.0); s.crater(.62,.36,.345,1.5,.20,.13,peak=1.5); return s
def proteus(): s=World(["#4C4F57","#666A73","#7C8089","#585B64"],23,2.2,.5,.2); s.craters(70,.045,.20,1.,.15,.05); s.crater(-.3,.35,.55,.8,.12,.05); return s
def miranda():
    s=World(["#A7ADB6","#C2C7CF","#D5D9DF","#B4BAC3"],29,3.,.5,.10); s.craters(90,.03,.12,.8,.10,.04)
    for lo,la,r0,n in((-.55,-.25,.55,9),(.75,.35,.42,8),(.25,-.85,.38,8)):
        d=s.dist(lo,la); w=(d<r0).astype(np.float32); g=.5+.5*np.sin(d/r0*n*math.pi*2+2.2*np.cos(3*s.LO)); s.a=mixc(s.a,ramp(g,["#70767F","#B9BEC6","#E8EBEF"]),w*.85); s.h+=w*(g-.5)*.055
    return s.line([(-15,-50),(10,-20),(25,10)],.02,"#5C626C",.7,2.5,.04)
def enceladus():
    s=World(["#E4EEF6","#F3F8FC","#FFFFFF","#EAF2F8"],31,3.,.5,.08); s.craters(60,.02,.07,.7,.05,.02)
    for i,(a,b) in enumerate((((-60,-62),(50,-50)),((-65,-50),(45,-36)),((-60,-74),(60,-63)),((-50,-38),(40,-24)))): s.line([a,((a[0]+b[0])/2,(a[1]+b[1])/2-4),b],.022,"#4FA6DC",.9,2.2,.05,i)
    for i in range(7): s.line([(-85+i*24,55-i*9),(-50+i*24,20-i*6),(-30+i*25,-5+i*3)],.008,"#9CC9E6",.6,1.2,.06,10+i)
    return s
def vesta(): s=World(["#8F857C","#B3A89C","#C8BEB2","#A09589"],37,3.,.55,.16); s.craters(150,.03,.16,1.,.14,.05); s.crater(.1,-1.0,.62,.7,.06,.04,peak=1.); [s.line([(-90,-4+6*i),(0,-9+6*i),(90,-4+6*i)],.018,"#7A7068",.6,1.6,.01,i) for i in range(4)]; return s
def ceres(): s=World(["#4E535B","#686E77","#7D838C","#5A6068"],41,3.,.55,.10); s.craters(190,.03,.15,.9,.13,.05); s.crater(-.05,.30,.17,1.,.12,.05); [s.crater(lo,la,r,.1,0,0,floor="#FFFFFF") for lo,la,r in((-.05,.30,.055),(.04,.27,.032),(.08,.31,.02))]; return s
def tethys(): s=World(["#D5D8DC","#E6E8EB","#F3F4F6","#DDE0E4"],43,3.,.5,.10); s.craters(170,.025,.12,.9,.09,.04); s.crater(-.75,.45,.38,.7,.07,.05,peak=.8); return s.line([(40,70),(25,25),(35,-20),(20,-60)],.035,"#A9AEB6",.55,1.8,.05)
def dione():
    s=World(["#B4B8BF","#CCD0D6","#DFE2E6","#BFC3CA"],47,3.,.5,.10); s.craters(160,.025,.12,.9,.10,.05); [s.line([(x0,50),(x0+22,15),(x0+10,-25),(x0+36,-55)],.016,"#FFFFFF",.95,.8,.10,i) for i,x0 in enumerate((-70,-48,-22,5,24,42))]; return s
def ariel(): s=World(["#A9A6A4","#C7C4C1","#DAD7D4","#B5B2AF"],53,3.,.5,.10); s.craters(150,.025,.11,.8,.10,.05); [s.line(p,.028,"#8D8A88",.65,2.,.05,i) for i,p in enumerate(([(-70,30),(-20,12),(50,26)],[(-60,-20),(0,-8),(60,-30)],[(-30,60),(-10,10),(-25,-50)]))]; return s
def umbriel(): s=World(["#4A4B50","#606167","#717279","#54555A"],59,3.,.5,.08); s.craters(200,.03,.16,.9,.12,.05); s.crater(.15,.95,.20,.8,0,.0,floor="#E3E5EA"); return s
def charon():
    s=World(["#8E8C8C","#A9A7A6","#BCBAB8","#9A9897"],61,3.,.5,.08); s.craters(110,.025,.11,.8,.10,.05); d=s.dist(.2,1.15); s.a=mixc(s.a,"#8C4B36",np.clip(1.15-d/.62+(noise(5,8,4)-.5)*.5,0,1)*.85); return s.line([(-90,2),(-40,10),(10,4),(60,12),(100,5)],.045,"#6C6A6B",.65,2.2,.05)
def iapetus(): s=World(["#DDE0E4","#F0F1F3","#FFFFFF","#E4E6EA"],67,3.,.5,.10); s.craters(170,.03,.18,1.,.10,.05); d=s.dist(-1.25,0.); s.a=mixc(s.a,"#3A2A20",np.clip(1.55-d/.95+(noise(5,9,5)-.5)*.9,0,1)); return s
def oberon(): s=World(["#8B7B74","#A7958C","#B9A89F","#97867E"],71,3.,.5,.08); s.craters(190,.03,.15,.9,.11,.05); [s.crater(lo,la,r,.8,.05,.05,floor="#3E302B",rays=.35) for lo,la,r in((-.35,.3,.13),(.5,-.2,.10),(.1,-.7,.09))]; return s
def rhea(): s=World(["#A6AAB0","#C0C4CA","#D2D6DB","#B0B4BB"],73,3.,.5,.10); s.craters(260,.025,.16,1.,.11,.05); s.crater(.55,.25,.10,.8,.0,.06,floor="#FFFFFF",rays=.7); return s
def titania(): s=World(["#9C8F8B","#B9ABA6","#CBBEB9","#A79A96"],79,3.,.5,.09); s.craters(190,.03,.14,.9,.10,.05); s.crater(-.55,.45,.26,.9,.08,.05); return s.line([(15,65),(30,20),(22,-25),(42,-60)],.032,"#7A6D69",.7,2.4,.07)
def eris(): s=World(["#DCD9D4","#ECEAE6","#F8F7F4","#E3E0DB"],83,3.,.5,.06); s.craters(60,.03,.12,.6,.06,.03); return mix2(s,"#C9B9A6",.35,6)
def triton():
    s=World(["#B9A79B","#D8CABF","#EADFD6","#C6B5A9"],89,7.,.5,.035); d=s.dist(0,-1.15); k=np.clip(1.25-d/.85+(noise(4,3,5)-.5)*.8,0,1); s.a=mixc(s.a,"#F3D3CF",k*.9); [s.line([(x,-40-abs(x)*.1),(x+14,-46)],.022,"#5B4A48",.55,0,.01,x) for x in(-45,-28,-10,8,24,40)]; return s
def europa(): s=World(["#DCCDB2","#EFE4CF","#FBF5E8","#E5D8BF"],97,2.4,.5,.03); rg=np.random.default_rng(5); [s.line([(a,b),(a+c*.5,b+d*.5+rg.uniform(-9,9)),(a+c,b+d)],rg.uniform(.006,.016),"#A2532E",rg.uniform(.35,.75),.5,.03,i) for i,(a,b,c,d) in enumerate([(rg.uniform(-150,90),rg.uniform(-60,60),rg.uniform(40,100),rg.uniform(-60,60)) for _ in range(34)])]; return mix2(s,"#B97A4E",.35,8)
def moon():
    s=World(["#B9BBC0","#CDCFD3","#DCDDE0","#C2C4C9"],101,3.,.5,.08,(2048,1024)); q=noise(3.,4,5)
    for lo,la,r in((-22,33,.33),(18,28,.22),(30,8,.27),(58,17,.13),(-50,10,.45),(-38,-23,.16),(-15,-21,.22),(52,-6,.24),(34,-15,.13),(-20,55,.14),(20,56,.13)): d=s.dist(R_(lo),R_(la)); k=np.clip((1.05-d/r+(q-.5)*.9)*2.6,0,1); s.a=mixc(s.a,"#666B79",k*.88); s.h-=k*.012
    s.craters(420,.012,.075,.9,.10,.05); [s.crater(R_(lo),R_(la),r,.9,.04,.07,peak=.8,rays=.75) for lo,la,r in((-11,-43,.055),(-20,10,.040),(-38,8,.022),(47,-9,.03))]; return s
def mars():
    s=World(["#9C3E1F","#C8582F","#E08350","#B34A26"],103,2.6,.55,.10,(2048,1024)); q=noise(3.2,14,6); s.a=mixc(s.a,"#6B2F22",np.clip((q-.58)*5,0,1)*np.clip(1-abs(s.LA+.15)/.75,0,1)*.85); s.craters(200,.012,.07,.8,.08,.03); [s.crater(R_(lo),R_(la),r,-.9,.0,.0,floor="#F0A36C") for lo,la,r in((-60,18,.10),(-42,-8,.055),(-34,1,.055),(-26,11,.055))]; s.line([(-15,-6),(10,-10),(38,-13),(55,-5)],.022,"#5E2416",.85,3.2,.03)
    for k_,la in((1,1),(-1,-1)): d=s.dist(0,la*math.pi/2); s.a=mixc(s.a,"#FBF6F2",np.clip((.36-d+(noise(5,7,4)-.5)*.22)*9,0,1))
    return s
def pluto():
    s=World(["#7A4E35","#B98560","#DDB892","#9C6B4A"],107,2.8,.55,.09,(2048,1024)); s.craters(150,.014,.07,.8,.09,.04); x=(s.LO-.05)/.60; y=(s.LA+.10)/.60; g=1-(x*x+(1.15*y-.85*np.abs(x)**.667)**2); k=np.clip(g*4.5+.35+(noise(7,5,4)-.5)*.9,0,1); s.a=mixc(s.a,"#FBF1DF",k); s.h=s.h*(1-k)-.03*k; s.a=mixc(s.a,"#4A2418",np.clip((noise(2.4,21,5)-.56)*5,0,1)*(s.LA<.25)*(1-k)*.85); return s
def giant(cols,seed,n,turb,base=None):
    """a planet of gas: bands of color with swirls"""
    s=World(["#808080","#808080"],seed,3.,.5,0.,(2048,1024)); q=noise(3.,seed,5,.5,(1,2.6,1)); q2=noise(9.,seed+1,4,.5,(1,3.,1)); y=np.sin(s.LA)*n+(q-.5)*turb+(q2-.5)*turb*.35; r=np.random.default_rng(seed).random(64); i=np.floor(y).astype(int); u=y-i; u=np.clip((u-.3)/.4,0,1); u=u*u*(3-2*u); f=r[i%64]*(1-u)+r[(i+1)%64]*u; s.a=ramp(f,cols); s.h=(q2-.5)*.02; return s
def jupiter(): s=giant(["#9E5E3C","#D9A777","#F1DDC0","#B9764C","#F7EBD8"],131,9,1.25); d=np.hypot((s.LO-.5)/.24,(s.LA+.38)/.13); s.a=mixc(s.a,"#C4472B",np.clip((1.15-d)*3,0,1)); s.a=mixc(s.a,"#F3DDC2",np.exp(-((d-1.25)/.13)**2)*.8); return s
def saturn(): return giant(["#C9A66B","#E3C88F","#F3E2B8","#D8B87C"],137,7,.45)
def uranus(): return giant(["#8FD9DE","#A9E6E8","#C3F0EF","#9CDFE3"],139,3,.3)
def neptune(): s=giant(["#2B4FC4","#3F6BE0","#6C97F2","#3458CF"],149,5,.9); d=np.hypot((s.LO+.3)/.20,(s.LA+.34)/.10); s.a=mixc(s.a,"#1C2F86",np.clip((1.1-d)*3,0,1)*.8); return s
ALL="deimos phobos amalthea janus phoebe hyperion mimas proteus miranda enceladus vesta ceres tethys dione ariel umbriel charon iapetus oberon rhea titania eris triton europa moon mars pluto jupiter saturn uranus neptune".split()
def one(k): return k,round(globals()[k]().save(k),3)
if __name__=="__main__":
    from multiprocessing import Pool
    import json
    with Pool(2) as p: r=dict(p.map(one,sys.argv[1:] or ALL,chunksize=1))
    f=T+'heights.json'; q=json.load(open(f)) if os.path.exists(f) else {}; q.update(r); json.dump(q,open(f,'w'),indent=0); print(len(r),'maps')
