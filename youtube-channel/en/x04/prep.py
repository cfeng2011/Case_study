"""Pictures for x04 that are made from other data (all git-ignored in art/):
1. flags: `node flags.js SVGDIR art/flags CODES…` draws the SVG files of flag-icons (MIT) -> here four flags lose their religious words (they would sit on a ball with a face), and Texas is drawn.
2. quilt.png: a ball covered with the 195 flags, every patch with exactly the share of the surface its country has (a weighted Voronoi map on the ball).
3. shapes.json: outlines of a few countries (package world-countries, ODbL)."""
import json,os,sys,math,numpy as np; D=os.path.dirname(os.path.abspath(__file__)); A=D+"/art/"
from PIL import Image,ImageDraw
def flags():
    F=A+"flags/flag_"; n=1024
    im=Image.open(F+"sa.png").convert("RGB"); d=ImageDraw.Draw(im); g=im.getpixel((20,20)); d.rectangle((0,0,n,int(n*.64)),fill=g); im=im.transform(im.size,Image.AFFINE,(1,0,0,0,1,int(n*.02))); im.save(F+"sa.png")
    im=Image.open(F+"iq.png").convert("RGB"); d=ImageDraw.Draw(im); d.rectangle((0,n//3+1,n,2*n//3-1),fill=(255,255,255)); im.save(F+"iq.png")
    im=Image.new("RGB",(n,n),(255,255,255)); d=ImageDraw.Draw(im); d.rectangle((0,0,n,n//3),fill=(35,159,64)); d.rectangle((0,2*n//3,n,n),fill=(218,0,0)); im.save(F+"ir.png")
    im=Image.open(F+"af.png").convert("RGB"); d=ImageDraw.Draw(im); r=im.getpixel((n//3+12,20)); d.rectangle((n//3+1,0,2*n//3-1,n),fill=r); im.save(F+"af.png")
    im=Image.new("RGB",(n,n),(255,255,255)); d=ImageDraw.Draw(im); w=int(n*.36); d.rectangle((w,n//2,n,n),fill=(191,10,48)); d.rectangle((0,0,w,n),fill=(0,40,104)); cx,cy,R=w/2,n/2,w*.42; d.polygon([(cx+(R if i%2==0 else R*.382)*math.sin(i*math.pi/5),cy-(R if i%2==0 else R*.382)*math.cos(i*math.pi/5)) for i in range(10)],fill=(255,255,255)); im.save(F+"tx.png")
def greenland():
    n=2048; im=Image.new("RGB",(n,n),(255,255,255)); d=ImageDraw.Draw(im); red=(208,12,51); d.rectangle((0,n//2,n,n),fill=red); x,y,r=.46*n,n/2,.31*n; d.pieslice((x-r,y-r,x+r,y+r),180,360,fill=red); d.pieslice((x-r,y-r,x+r,y+r),0,180,fill=(255,255,255)); im.resize((1024,1024),Image.LANCZOS).save(A+"flags/flag_gl.png")      # gl.png
def quilt(W=1536,H=768):
    L=json.load(open(D+"/lands.json")); n=len(L); ar=np.array([q["a"] for q in L]); sh=ar/ar.sum(); rg=np.random.default_rng(8)
    def grid(w,h): lo=(np.arange(w)+.5)/w*2*math.pi-math.pi; la=math.pi/2-(np.arange(h)+.5)/h*math.pi; LO,LA=np.meshgrid(lo,la); return np.stack([np.cos(LA)*np.sin(LO),np.sin(LA),np.cos(LA)*np.cos(LO)],-1).reshape(-1,3),np.cos(LA).ravel()
    Q,w=grid(420,210); w=w/w.sum(); r=np.arccos(1-2*sh); S_=np.zeros((n,3)); o=np.argsort(-sh); k0=[]      # first guess: big ones far apart
    for i in o:
        C=rg.normal(size=(500,3)); C/=np.linalg.norm(C,axis=1)[:,None]
        if k0: d=np.arccos(np.clip(C@S_[k0].T,-1,1))-r[k0][None]-r[i]; C=C[np.argmax(d.min(1))][None]
        S_[i]=C[0]; k0.append(i)
    lam=np.cos(r).copy()*0; W_=(r**2)
    for it in range(260):
        d2=np.arccos(np.clip(Q@S_.T,-1,1))**2-W_[None]; a=np.argmin(d2,1); m=np.bincount(a,w,n); W_+=.9*(sh-m)*4*(1 if it>60 else .6)+0
        if it<170 and it%3==0:      # move the centers to the middle of their patches
            c=np.stack([np.bincount(a,w*Q[:,j],n) for j in range(3)],1); k=np.linalg.norm(c,axis=1)>1e-9; c=c[k]/np.linalg.norm(c[k],axis=1)[:,None]; S_[k]=.6*S_[k]+.4*c; S_/=np.linalg.norm(S_,axis=1)[:,None]
    print("share of the surface: biggest error",round(float(np.abs(m-sh).max())*100,3),"%")
    Q,_=grid(W,H); out=np.zeros((W*H,3),np.float32); best=np.full(W*H,-1,int); D2=np.empty(W*H); E2=np.empty(W*H)
    for s0 in range(0,W*H,200000): d2=np.arccos(np.clip(Q[s0:s0+200000]@S_.T,-1,1))**2-W_[None]; p=np.partition(d2,1,1); best[s0:s0+200000]=np.argmin(d2,1); D2[s0:s0+200000]=p[:,0]; E2[s0:s0+200000]=p[:,1]
    for i,q in enumerate(L):
        k=np.where(best==i)[0]
        if not len(k): continue
        s=S_[i]; e_=np.cross([0,1,0],s); e_/=np.linalg.norm(e_); nn=np.cross(s,e_); x=Q[k]@e_; y=Q[k]@nn; R=1.12*max(r[i],float(np.quantile(np.hypot(x,y),.985))*.92); f=np.asarray(Image.open(f"{A}flags/flag_{q['c']}.png").convert("RGB").resize((256,256),Image.LANCZOS),np.float32); u=np.clip((x/R*.5+.5)*255,0,255).astype(int); v=np.clip((.5-y/R*.5)*255,0,255).astype(int); out[k]=f[v,u]
    gap=(E2-D2)/(2*np.maximum(.02,np.sqrt(np.maximum(1e-9,E2+W_[best])))); out*=(.35+.65*np.clip(gap/.012,0,1))[:,None]; Image.fromarray(out.reshape(H,W,3).astype(np.uint8)).save(A+"quilt.png"); h=np.clip(gap/.020,0,1).reshape(H,W); Image.fromarray((h*255).astype(np.uint8)).save(A+"quilt_h.png")
def shapes(src):
    O=json.load(open(A+"shapes.json")) if os.path.exists(A+"shapes.json") else {}
    for k in sys.argv[3:]:
        g=json.load(open(f"{src}/{k}.geo.json"))["features"][0]["geometry"]; P=g["coordinates"] if g["type"]=="MultiPolygon" else [g["coordinates"]]; O[k]=[[[round(x,3),round(y,3)] for x,y in p[0]] for p in P]; H=[[[round(x,3),round(y,3)] for x,y in h] for p in P for h in p[1:]]
        if H: O[k+"_holes"]=H
    json.dump(O,open(A+"shapes.json.new","w")); os.replace(A+"shapes.json.new",A+"shapes.json"); print({k:len(v) for k,v in O.items()})
if __name__=="__main__":
    if sys.argv[1]=="flags": flags(); greenland()
    elif sys.argv[1]=="greenland": greenland()
    elif sys.argv[1]=="quilt": quilt()
    elif sys.argv[1]=="shapes": shapes(sys.argv[2])
