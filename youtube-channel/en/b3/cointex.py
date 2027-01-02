"""grey coin face, 25¢ in the lower half so that a face fits above it (tinted by the material): tex/coinq.png"""
import os,math,skia,numpy as np
D=os.path.dirname(os.path.abspath(__file__)); F=os.path.dirname(os.environ.get("SC_FONT","/tmp/claude-0/s/791909806012/scratchpad/fonts/sc.ttf"))+"/pop/Poppins-ExtraBold.ttf"
def coinq(n=900):
    s=skia.Surface(n,n); c=s.getCanvas(); c.clear(0xFFD9DEE6); P=lambda col,w=0:skia.Paint(AntiAlias=True,Color=col,Style=skia.Paint.kStroke_Style if w else skia.Paint.kFill_Style,StrokeWidth=w or 1)
    p=P(0xFFFFFFFF); p.setShader(skia.GradientShader.MakeRadial((n*.42,n*.36),n*.62,[0xFFFFFFFF,0xFFDCE2EA,0xFFC3CBD8])); c.drawCircle(n/2,n/2,n*.5,p); c.drawCircle(n/2,n/2,n*.462,P(0xFF8994A8,10))
    for i in range(44):
        a=i/44*math.tau; c.drawCircle(n/2+n*.425*math.cos(a),n/2+n*.425*math.sin(a),8,P(0xFF8994A8))
    f=skia.Font(skia.Typeface.MakeFromFile(F) if F else skia.Typeface("DejaVu Sans",skia.FontStyle.Bold()),225); t="25¢"; w=f.measureText(t); x,y=(n-w)/2,n*.825; c.drawString(t,x+5,y+6,f,P(0xFFFFFFFF)); c.drawString(t,x,y,f,P(0xFF4A566E)); s.makeImageSnapshot().save(D+"/tex/coinq.png",skia.kPNG)
if __name__=="__main__": coinq()
