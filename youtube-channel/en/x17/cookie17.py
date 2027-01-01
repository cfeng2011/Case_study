"""x17: every state as a sugar cookie: brown edge, shiny frosting in one of four colors, its letters in white icing. Height field -> light; 5 points per map unit.
python3 cookie17.py draws all 50 (cookies/XX.png + places.json in WORK); picture(code) gives the image, box(code) its place on the map"""
import os,sys,json,math,numpy as np,skia
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+"/../sim",H]; OUT=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work")+"/x17/cookies"; Q=5.; PAD=5.
NOLET=("VT","NH","MA","RI","CT","NJ","DE","MD","HI"); J=json.load(open(H+"/geo17.json")); COL4=["#FF5F8A","#FFB81F","#1FBF9C","#5B82FF"]
def rings(c,mn=5.): 
    R=[np.array(r) for r in J[c]["rings"]]; A=[.5*abs(float(np.sum(r[:,0]*np.roll(r[:,1],-1)-np.roll(r[:,0],-1)*r[:,1]))) for r in R]; m=max(A); return [r for r,a in zip(R,A) if a>(mn if c!="HI" else 1.) or a==m]
def path(c,mn=5.):
    z=skia.Path()
    for r in rings(c,mn): z.addPoly([skia.Point(float(x),float(y)) for x,y in r],True)
    z.setFillType(skia.PathFillType.kEvenOdd); return z
def box(c): r=np.concatenate(rings(c)); return float(r[:,0].min())-PAD,float(r[:,1].min())-PAD,float(r[:,0].max())+PAD,float(r[:,1].max())+PAD
def _mask(c,x0,y0,w,h,gap=1.2,q=Q):
    s=skia.Surface.MakeRasterN32Premul(w,h); g=s.getCanvas(); g.clear(0); g.scale(q,q); g.translate(-x0,-y0); z=path(c); g.drawPath(z,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF)); p=skia.Paint(AntiAlias=True,Color=0xFFFFFFFF,Style=skia.Paint.kStroke_Style,StrokeWidth=gap,StrokeJoin=skia.Paint.kRound_Join); p.setBlendMode(skia.BlendMode.kClear); g.drawPath(z,p); return s.toarray()[...,3].astype(np.float32)/255
ss=lambda a,b,x: (lambda u: u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def letterplace(m,asp=2.05,q=Q):
    """the biggest box of this shape that fits: middle and height, in points"""
    from scipy.ndimage import distance_transform_cdt as cdt
    k=4; a=m[::k,::max(1,int(round(k*asp)))]>.5; a=np.pad(a,1); d=cdt(a,"chessboard")[1:-1,1:-1]; mx=d.max(); Y,X=np.where(d>=mx-.5); cy,cx=np.array(np.where(m>.5)).mean(1); kx=max(1,int(round(k*asp))); i=np.argmin(((X+.5)*kx-cx)**2+((Y+.5)*k-cy)**2); return (X[i]+.5)*kx,(Y[i]+.5)*k,2*(mx-.5)*k
def draw(c,col=None,letters=True,sprinkles=True,q=Q,seed=0):
    from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf; from look import font
    x0,y0,x1,y1=box(c); w,h=int(math.ceil((x1-x0)*q)),int(math.ceil((y1-y0)*q)); m=gf(_mask(c,x0,y0,w,h,.45 if c in('MD','WV','DE','NJ','RI','CT','MA','VT','NH') else 1.2,q),.42*q); a=ss(.40,.60,m); ins=m>.5; d=gf(edt(ins),2.0)/q; d=np.where(ins,d,0); rg=np.random.default_rng(sum(map(ord,c))+seed)
    nz=lambda s_: (lambda n: (n-n.mean())/n.std())(gf(rg.standard_normal((h,w)).astype(np.float32),s_*q)); rc=lambda u: np.sqrt(np.clip(1-(1-np.clip(u,0,1))**2,0,1)); big_=min(1.,d.max()/9.); rim=1.75*(.42+.58*big_)
    ic=ss(rim-.12,rim+.12,d); H_=1.7*rc(d/2.2)*1.1+.10*nz(.45)*(1-ic); I=.5+1.9*rc((d-rim)/(3.2*(.4+.6*big_))); H_=H_*(1-ic)+(2.2+I)*ic
    lx,ly,lh=letterplace(ins&(d>rim+.5)); sz=lh/.80; lab=None; L=np.zeros((h,w),np.float32); ok=letters and c not in NOLET
    if ok:
        sz=min(sz,44*q); s=skia.Surface.MakeRasterN32Premul(w,h); g=s.getCanvas(); g.clear(0); f=font(100); f=skia.Font(f.getTypeface(),sz); tw_=f.measureText(c); g.drawString(c,lx-tw_/2,ly+.36*sz,f,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF)); L=s.toarray()[...,3].astype(np.float32)/255; dl=edt(L>.5)/q; H_=H_+L*1.0*rc(dl/.9); lab=[lx/q+x0,ly/q+y0,sz/q]
    gy,gx=np.gradient(H_); n=np.stack([-gx*q*.55/q*q/5,-gy*q*.55/q*q/5,np.ones_like(H_)],-1)
    n[...,0]=-gx*q*.42; n[...,1]=-gy*q*.42; n/=np.linalg.norm(n,axis=-1,keepdims=True); l=np.array([-.46,-.62,.64]); l/=np.linalg.norm(l); hv=l+np.array([0,0,1.]); hv/=np.linalg.norm(hv); df=np.clip(n@l,0,1)/l[2]; sp=np.clip(n@hv,0,1)
    hx=lambda k: np.array([int(k[i:i+2],16) for i in(1,3,5)],np.float32)/255; k4=hx(col or COL4[J[c]["col"]]); bake=ss(0,2.6,d)[...,None]; co=hx("#A9662C")*(1-bake)+hx("#EDBB74")*bake; co=co*(1+.050*nz(.5)+.035*nz(.16))[...,None]; co=co*(.50+.50*np.clip(df,0,1.5))[...,None]
    sat=(1+.020*nz(7.))[...,None]; fr=k4*sat; fr=fr*(.42+.58*np.clip(df,0,1.28))[...,None]+(.50*sp**34+.10*sp**7*(df>1.02))[...,None]*(1-L[...,None])
    if ok: sh=gf(np.roll(np.roll(L,int(.55*q),0),int(.35*q),1),.45*q)[...,None]; fr=fr*(1-.38*sh*(1-L[...,None])); wh=hx("#FFFDF6")*(.60+.40*np.clip(df,0,1.15))[...,None]; fr=fr*(1-L[...,None])+wh*L[...,None]
    ed=ss(rim+.05,rim-.75,d)*ss(rim-1.3,rim-.5,d)*.22; co=co*(1-ed[...,None]); o=np.clip(co*(1-ic[...,None])+fr*ic[...,None],0,1); im=np.dstack([o*a[...,None],a]); im=(np.clip(im,0,1)*255+.5).astype(np.uint8); s=skia.Surface.MakeRasterN32Premul(w,h); g=s.getCanvas(); g.drawImage(skia.Image.fromarray(im.copy(),colorType=skia.kRGBA_8888_ColorType),0,0)
    if sprinkles:
        ar=ins.sum()/q/q; P_=[]; tr=0; ps=["#FFFFFF","#FFF1B8","#FFFFFF","#BFF3FF","#FFD3E2"]
        while len(P_)<min(56,ar/120) and tr<4000:
            tr+=1; x,y=rg.uniform(0,w),rg.uniform(0,h)
            if d[int(y),int(x)]<rim+2.6 or (lab and abs(x-lx)<.86*sz and abs(y-ly)<.52*sz) or any((x-u)**2+(y-v)**2<(4.2*q)**2 for u,v in P_): continue
            P_.append((x,y)); th=rg.uniform(0,math.pi); e=1.25*q; dx,dy=e*math.cos(th),e*math.sin(th); pk=lambda col_,wd,al: skia.Paint(AntiAlias=True,Color=skia.ColorSetA(int("FF"+col_[1:],16),al),Style=skia.Paint.kStroke_Style,StrokeWidth=wd*q,StrokeCap=skia.Paint.kRound_Cap); g.drawLine(x-dx+.25*q,y-dy+.35*q,x+dx+.25*q,y+dy+.35*q,pk("#3A1408",1.05,70)); g.drawLine(x-dx,y-dy,x+dx,y+dy,pk(ps[len(P_)%5],1.05,245))
    return s.makeImageSnapshot(),[round(v,2) for v in(x0,y0,x0+w/q,y0+h/q)],lab
def _one(c): im,b,lab=draw(c); im.save(f"{OUT}/{c}.png",skia.kPNG); return c,b,lab
if __name__=="__main__":
    from multiprocessing import Pool; os.makedirs(OUT,exist_ok=True); K=sys.argv[1:] or sorted(J)
    with Pool(int(os.environ.get("POOL","3"))) as p: R=p.map(_one,K,chunksize=1)
    f=OUT+"/places.json"; o=json.load(open(f)) if os.path.exists(f) else {}; o.update({c:dict(box=b,lab=l) for c,b,l in R}); json.dump(o,open(f,"w")); print("without letters:",[c for c in o if not o[c]["lab"]]); print({c:round(o[c]["lab"][2],1) for c in o if o[c]["lab"]})
