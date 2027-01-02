"""The ground for a zoom over many powers of ten, as one picture in polar-log form: across = the angle around the middle, up = log10 of the distance in metres (-3 … 7).
Zooming by any factor only shifts the picture up or down (Mapping node), and every scale has the same sharpness. From the middle outwards: a table, a terrace, a lawn, a city, coast and fields, the Earth.
python3 b3/logtex.py   makes tex/logland.png and tex/esb.png"""
import os,math,numpy as np
from PIL import Image
D0,D1=-3.,7.; W=3072; H=int(round((D1-D0)*math.log(10)/(math.tau/W))); TEX=os.path.dirname(os.path.abspath(__file__))+"/tex/"
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32)/255
def h2(i,j,s=0): n=(i.astype(np.int64)*374761393+j.astype(np.int64)*668265263+s*982451653)&0x7fffffff; n=((n^(n>>13))*1274126177)&0x7fffffff; return ((n^(n>>16))&0xffff).astype(np.float32)/65535
def vn(x,y,s=0):
    i,j=np.floor(x),np.floor(y); u,v=x-i,y-j; u=u*u*(3-2*u); v=v*v*(3-2*v); i=i.astype(np.int64); j=j.astype(np.int64); return ((h2(i,j,s)*(1-u)+h2(i+1,j,s)*u)*(1-v)+(h2(i,j+1,s)*(1-u)+h2(i+1,j+1,s)*u)*v).astype(np.float32)
def fbm(x,y,s=0,o=4): return sum(vn(x*2**k,y*2**k,s+k)*.5**k for k in range(o))/sum(.5**k for k in range(o))
def mixc(a,b,u): return a+(b-a)*u[...,None]
def ss(a,b,x): u=np.clip((x-a)/(b-a),0,1); return u*u*(3-2*u)
def rows(j0,j1):
    lg=D1-(D1-D0)*(np.arange(j0,j1)+.5)/H; a=(np.arange(W)+.5)/W*math.tau; L,A=np.meshgrid(lg,a,indexing="ij"); r=10.**L; X=r*np.cos(A); Y=r*np.sin(A); o=np.zeros((*r.shape,3),np.float32); px=r*math.tau/W      # one pixel in metres
    u=np.arange(W)[None]*np.ones((j1-j0,1)); v=np.arange(j0,j1)[:,None]*np.ones((1,W)); q=lambda p,s:vn(u/p,v/p,s)*(1-ss(W-3*p,W-1,u))+vn((u-W)/p,v/p,s)*ss(W-3*p,W-1,u)      # grain that looks the same at every scale
    fine=.5*q(3,1)+.5*q(8,2)
    def grain(x,y,sx,sy,s):      # streaks: two neighbouring scales mixed
        z=np.log2(r*.5); k=np.floor(z); w=(z-k).astype(np.float32); f=lambda e:fbm(x/(sx*2.**e),y/(sy*2.**e),s,3); return f(k)*(1-w)+f(k+1)*w
    R1,R2,R3,R4,R5=.60,4.55,42.,1050.,3.0e4
    m=r<R1*1.08      # table: planks along X
    if m.any():
        g=grain(X,Y,.55,.045,11); p=np.floor(Y/.105); b=h2(p,p*0+3,5); c=mixc(hx("#C98A4B"),hx("#EDBB7C"),np.clip(.15+.75*g+.28*(b-.5),0,1)); e=np.abs(Y/.105-np.round(Y/.105))*.105; c*=(1-.45*(1-ss(.0012,.0030+px,e)))[...,None]; c*=(.96+.08*fine)[...,None]; o[m]=c[m]
        k=ss(R1*.955,R1*.955+px*2+.004,r); rim=mixc(hx("#8A5527"),hx("#B9783C"),np.clip((r/R1-.955)/.045,0,1)); o[m]=mixc(o,rim,k)[m]
    m=(r>=R1)&(r<R2*1.05)      # terrace: squares of .42 m
    if m.any():
        i,j=np.floor(X/.42),np.floor(Y/.42); c=np.where(((i+j)%2==0)[...,None],hx("#FFE9C6"),hx("#F4A27C")); c=c*(.90+.12*h2(i,j,7)+.07*(fine-.5))[...,None]; e=np.minimum(np.abs(X/.42-np.round(X/.42)),np.abs(Y/.42-np.round(Y/.42)))*.42; c=mixc(c,hx("#CDB798"),1-ss(.006,.011+px,e)); sh=1-.35*(1-ss(R1,R1*1.10,r)); c=c*sh[...,None]; k=ss(R2*.95,R2*.95+px*2,r); c=mixc(c,hx("#E9E2D3")*(.94+.1*fine)[...,None],k); o[m]=c[m]
    m=(r>=R2)&(r<R3)      # lawn: stripes of 1.5 m, little flowers
    if m.any():
        s=((np.floor(X/1.5)%2)==0).astype(np.float32); c=mixc(hx("#6FC04E"),hx("#86D05E"),s)*(.84+.30*fine)[...,None]; i,j=np.floor(X/.9),np.floor(Y/.9); h=h2(i,j,21); dx=X/.9-i-.2-.6*h2(i,j,22); dy=Y/.9-j-.2-.6*h2(i,j,23); d=np.hypot(dx,dy); k=(h>.86)*(1-ss(.075,.10+px/.9,d)); c=mixc(c,np.where((h2(i,j,24)>.5)[...,None],hx("#FFFFFF"),hx("#FFE066")),k); c*=(1-.25*(1-ss(R2,R2*1.05,r)))[...,None]; o[m]=c[m]
    m=(r>=R3*.97)&(r<R4)      # city: blocks of 84 m, streets 17 m wide
    if m.any():
        P,S=84.,17.; x,y=X/P+.5,Y/P+.5; i,j=np.floor(x),np.floor(y); fx,fy=np.abs(x-i-.5)*P,np.abs(y-j-.5)*P; b=np.maximum(fx,fy); hb=P/2-S/2; h=h2(i,j,31); blk=np.where((h>.80)[...,None],hx("#7CC45C"),mixc(hx("#E4D9C6"),hx("#F1E8D8"),h2(i,j,32))); c=np.where((b<hb)[...,None],blk,hx("#5C667E")); c=mixc(c,hx("#F7F2E8"),(ss(hb-3.2,hb-3.2+px,b)*(1-ss(hb,hb+px,b))))
        gx,gy=np.abs(x-np.round(x))*P,np.abs(y-np.round(y))*P; dash=lambda q,w:(q<.55+px*.5)&((w/7.)%1<.55); c=np.where((dash(gx,Y)&(gy>S/2+2)|dash(gy,X)&(gx>S/2+2))[...,None],hx("#FFFFFF"),c); zb=lambda q,w:(q>S/2-.5)&(q<S/2+4.5)&((w/2.6)%1<.5); c=np.where((zb(gy,X)&(gx<S/2-1)|zb(gx,Y)&(gy<S/2-1))[...,None],hx("#F4F4F4"),c); c=c*(.93+.13*fine)[...,None]; k=1-ss(R3,R3*1.0+px*2,r); c=mixc(c,hx("#EFE7D6"),k); o[m]=c[m]
    m=(r>=R4)&(r<R5*1.3)      # coast: water, sand, fields
    if m.any():
        n=fbm(X/5200.+3.3,Y/5200.+8.1,41,5)+.16*(1-ss(R4,R4*1.6,r)); i,j=np.floor((X+.35*Y)/760.),np.floor((Y-.2*X)/620.); h=h2(i,j,43); pal=np.stack([hx(c_) for c_ in("#8FCF5B","#B5D95F","#6DB24B","#E3CF6B","#7FBF58","#A7C957")]); land=pal[(h*5.99).astype(int)]*(.90+.18*fine)[...,None]; wat=mixc(hx("#2E86DE"),hx("#4FB3F2"),np.clip(.2+.9*(fine-.2),0,1)); c=mixc(wat,hx("#FFE7A8"),ss(.485,.492,n)); c=mixc(c,land,ss(.505,.512,n)); c=mixc(c,hx("#EFE7D6"),1-ss(R4,R4*1.02,r)); o[m]=c[m]
    m=r>=R5      # the Earth from above
    if m.any():
        n=fbm(X/1.9e6+1.7,Y/1.9e6+5.2,51,6); d=fbm(X/6e5,Y/6e5,53,4); land=mixc(hx("#5FA850"),hx("#D9BE78"),ss(.45,.62,d)); sea=mixc(hx("#1C5FC4"),hx("#2F86E0"),d); c=mixc(sea,hx("#F0DFA6"),ss(.500,.508,n)); c=mixc(c,land,ss(.512,.520,n)); k=ss(R5,R5*1.3,r); o[m]=np.where((r>=R5*1.3)[...,None],c,mixc(o,c,k))[m]
    w=fbm(X/9e4+.35*fbm(X/2e5,Y/2e5,61,3)*6,Y/5.2e4,62,6); k=ss(.56,.70,w)*ss(3.2e4,1.2e5,r)*.92; o=mixc(o,np.ones(3,np.float32),k.astype(np.float32))      # clouds
    return (np.clip(o,0,1)*255+.5).astype(np.uint8)
def one(j): return rows(j,min(H,j+256))
def esb(n=512):
    """the front of the Empire State Building: two columns of windows, four storeys, repeats in both directions -> tex/esb.png"""
    import skia; c=(q:=skia.Surface(n,n)).getCanvas(); c.clear(skia.Color(0xF3,0xE6,0xCB)); w=n/2; R=lambda x,y,b,h,col:c.drawRect(skia.Rect.MakeXYWH(x,y,b,h),skia.Paint(Color=skia.Color(*[int(col[i:i+2],16) for i in(1,3,5)]),AntiAlias=True))
    for i in range(2):
        R(i*w+.24*w,0,.52*w,n,"#B9C2D0")
        for j in range(4): R(i*w+.28*w,j*n/4+.03*n,.44*w,.155*n,"#46648F"); R(i*w+.28*w,j*n/4+.03*n,.44*w,.05*n,"#6C8FBF")
    q.makeImageSnapshot().save(TEX+"esb.png",skia.kPNG); print("esb.png")
if __name__=="__main__":
    esb()
    from multiprocessing import Pool
    with Pool(2) as p: I=np.concatenate(p.map(one,range(0,H,256),chunksize=2))
    Image.fromarray(I).save(TEX+"logland.png",compress_level=3); print("logland.png",I.shape,os.path.getsize(TEX+"logland.png")//2**20,"MB")
