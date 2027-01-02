"""the blade of the tape measure: 8 units long, a line over the whole width at every unit, its number to the left of it. python3 tapetex.py → tex/tape.png"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); sys.path.insert(0,D+"/../..")
import skia
from lib import font
K=lambda h,a=1.: skia.Color4f(*[int(h[i:i+2],16)/255 for i in(1,3,5)],a); F=lambda h: skia.Paint(Color4f=K(h),AntiAlias=True)
U,N,H=512,8,1024; s=skia.Surface(U*N,H); c=s.getCanvas(); c.clear(K("#FFD21F")); L=lambda x,y0,y1,w,h="#14161C": c.drawRect(skia.Rect.MakeLTRB(x-w/2,y0,x+w/2,y1),F(h))
for k in range(N*10+1):
    x=k*U/10; big=k%10==0; mid=k%5==0
    if big: L(x,0,H,13)
    else: q=.27 if mid else .17; L(x,0,H*q,9); L(x,H*(1-q),H,9)
for n in range(1,N+1): f=font(430,800); t=str(n); w=f.measureText(t); c.drawString(t,n*U-34-w,H*.5+155,f,F("#E0261B" if n==8 else "#14161C"))
c.drawRect(skia.Rect.MakeWH(U*N,16),F("#14161C")); c.drawRect(skia.Rect.MakeLTRB(0,H-16,U*N,H),F("#14161C")); s.makeImageSnapshot().save(D+"/tex/tape.png",skia.kPNG); print("tape.png")
