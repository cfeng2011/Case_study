"""pool balls 1 to 9 and the white one: python3 pooltex.py → tex/poolN.png (longitude left to right, the number at a quarter and three quarters)"""
import skia,os; D=os.path.dirname(os.path.abspath(__file__)); W,H=1024,512; C=lambda h: skia.Color(int(h[1:3],16),int(h[3:5],16),int(h[5:7],16)); COL=dict(zip(range(1,10),("#FFC61A","#1F5FE0","#E8262F","#6B35B8","#FF7A1A","#149A4A","#8E1F2B","#17191F","#FFC61A")))
f=skia.Font(skia.Typeface.MakeFromFile(os.path.dirname(os.environ["SC_FONT"])+"/pop/Poppins-ExtraBold.ttf"),132); P=lambda h: skia.Paint(AntiAlias=True,Color=C(h))
for n in range(0,10):
    s=skia.Surface(W,H); c=s.getCanvas(); c.clear(C("#FBF8EE"))
    if n: c.drawRect(skia.Rect.MakeXYWH(0,0 if n<9 else 130,W,H if n<9 else 252),P(COL[n]))
    for x in((W/4,3*W/4) if n else ()): c.drawCircle(x,H/2,92,P("#FBF8EE")); t=str(n); w=f.measureText(t); c.drawString(t,x-w/2,H/2+47,f,P("#14161C"))
    if n==0: [c.drawCircle(x,y,15,P("#E8262F")) for x,y in((W/4,H/2),(3*W/4,H/2),(W/2,H/2),(4,H/2),(W/2,70),(W/2,H-70))]
    os.makedirs(D+"/tex",exist_ok=True); s.makeImageSnapshot().save(D+f"/tex/pool{n}.png",skia.kPNG)
