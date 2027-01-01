"""Faces of the boxes: 10 x 10 friends, 10 x 10 boxes of those, and once more. Written to b3/tex."""
import skia,os,numpy as np
D=os.path.dirname(os.path.abspath(__file__))+"/../b3/tex/"; COL="#F2C230 #F079AE #59C24A #F08A30 #9A7BEF #E8515A #3FC4A4 #4E9BEA".split()
c4=lambda h,a=1.: skia.Color4f(*[int(h[i:i+2],16)/255 for i in(1,3,5)],a)
def P(h,a=1.): return skia.Paint(Color4f=c4(h,a),AntiAlias=True)
def faces(seed,main=0,n=10,px=96):
    """main: the color that 7 of 10 wear, so that a box keeps a color of its own from far away"""
    rg=np.random.default_rng(seed); s=skia.Surface(n*px,n*px); c=s.getCanvas(); c.clear(c4("#1B2746"))
    for i in range(n):
        for j in range(n):
            x,y=(i+.5)*px,(j+.5)*px; r=px*.49; k=COL[main if rg.random()<.70 else rg.integers(0,8)]; c.drawCircle(x,y,r,P(k)); p=skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeRadial((x-r*.35,y-r*.45),r*1.5,[skia.Color4f(1,1,1,.35),skia.Color4f(0,0,0,.42)])); c.drawCircle(x,y,r,p)
            for d in(-1,1): c.drawCircle(x+d*r*.36,y-r*.12,r*.25,P("#FFFFFF")); c.drawCircle(x+d*r*.36+r*.03,y-r*.10,r*.14,P("#0B1020"))
            p=skia.Paint(Color4f=c4("#5A1626"),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=r*.10,StrokeCap=skia.Paint.kRound_Cap); c.drawArc(skia.Rect.MakeLTRB(x-r*.30,y+r*.0,x+r*.30,y+r*.48),25,130,False,p)
    return s.makeImageSnapshot()
def area(im,n):
    """honest average, no holes"""
    a=im.toarray(colorType=skia.kRGBA_8888_ColorType).astype(float); k=a.shape[0]//n; a=a[:k*n,:k*n].reshape(n,k,n,k,4).mean((1,3)); return skia.Image.fromarray(a.round().astype(np.uint8).copy(order="C"),colorType=skia.kRGBA_8888_ColorType)
def vivid(im,k):
    """averages are dull: colors pulled apart again by the factor k"""
    a=im.toarray(colorType=skia.kRGBA_8888_ColorType).astype(float); g=a[...,:3].mean(-1,keepdims=True); a[...,:3]=np.clip(128+(g-118)*.9+(a[...,:3]-g)*k,0,255); return skia.Image.fromarray(a.round().astype(np.uint8).copy(order="C"),colorType=skia.kRGBA_8888_ColorType)
def blocks(ims,n,px,seed,main=None,gap=.045,line="#1B2746"):
    """n x n boxes with a light edge"""
    rg=np.random.default_rng(seed); s=skia.Surface(n*px,n*px); c=s.getCanvas(); c.clear(c4(line))
    for i in range(n):
        for j in range(n): g=px*gap; c.drawImageRect(ims[main if main is not None and rg.random()<.72 else rg.integers(0,len(ims))],skia.Rect.MakeXYWH(i*px+g,j*px+g,px-2*g,px-2*g),skia.SamplingOptions(skia.FilterMode.kLinear)); f=rg.uniform(-.10,.10); c.drawRect(skia.Rect.MakeXYWH(i*px+g,j*px+g,px-2*g,px-2*g),P("#FFFFFF" if f>0 else "#000000",abs(f)))
    return s.makeImageSnapshot()
if __name__=="__main__":
    F=[faces(i,i) for i in range(8)]; [vivid(area(f,240),1.35).save(D+f"crowd1{i}.png",skia.kPNG) for i,f in enumerate(F)]
    B=[blocks([vivid(area(f,20),1.9) for f in F],10,24,20+i,i) for i in range(8)]; [b.save(D+f"crowd2{i}.png",skia.kPNG) for i,b in enumerate(B)]
    E=[blocks([vivid(area(b,24),2.3) for b in B],10,48,40+i,i) for i in range(8)]; [e.save(D+f"crowd3{i}.png",skia.kPNG) for i,e in enumerate(E)]; print("textures ok")
