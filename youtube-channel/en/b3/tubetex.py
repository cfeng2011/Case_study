"""label of the toothpaste tube (own design, no brand): python3 tubetex.py → tex/tubel.png; left to right around the front half, top to bottom from the flat end to the opening"""
import skia,os,math; D=os.path.dirname(os.path.abspath(__file__)); W,H=1400,1700; s=skia.Surface(W,H); c=s.getCanvas(); C=lambda h,a=1.: skia.Color4f.FromColor(skia.Color(int(h[1:3],16),int(h[3:5],16),int(h[5:7],16),int(255*a)))
def P(h,a=1.,w=0): p=skia.Paint(AntiAlias=True,Color4f=C(h,a)); w and (p.setStyle(skia.Paint.kStroke_Style),p.setStrokeWidth(w),p.setStrokeCap(skia.Paint.kRound_Cap)); return p
c.clear(C("#16B5B0").toSkColor() if hasattr(C("#16B5B0"),"toSkColor") else skia.Color(22,181,176)); F=lambda z,n="ExtraBold": skia.Font(skia.Typeface.MakeFromFile(os.path.dirname(os.environ["SC_FONT"])+f"/pop/Poppins-{n}.ttf"),z)
for i,(h,y) in enumerate((("#FFFFFF",440),("#F2303F",520),("#FFFFFF",600),("#F2303F",680),("#FFFFFF",760))):
    q=skia.Path(); q.moveTo(-40,y); q.cubicTo(W*.30,y-230,W*.62,y+230,W+40,y-40); c.drawPath(q,P(h,1.,84))
f=F(300); t="STRIPY"; w=f.measureText(t); k=min(1.,(W*.80)/w); f=F(300*k); w=f.measureText(t); c.drawString(t,(W-w)/2,1275,f,P("#0B4F57",.35)); c.drawString(t,(W-w)/2,1260,f,P("#FFFFFF")); f=F(92,"Bold"); t="toothpaste"; w=f.measureText(t); c.drawString(t,(W-w)/2,1395,f,P("#D9FFFB"))
os.makedirs(D+"/tex",exist_ok=True); s.makeImageSnapshot().save(D+"/tex/tubel.png",skia.kPNG)
