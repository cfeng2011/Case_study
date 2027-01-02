"""Gut vs Math: the channel banner, second step: the words on the 3D picture (banner3d.py). python3 banner.py PICTURE.jpg OUT.png [guides]"""
import sys,os,skia
from PIL import Image,ImageEnhance
B=os.path.dirname(os.path.abspath(__file__)); im=ImageEnhance.Contrast(ImageEnhance.Color(Image.open(sys.argv[1]).convert("RGB")).enhance(1.25)).enhance(1.05); im.size==(2560,1440) or sys.exit("not 2560x1440: "+str(im.size)); im.save(sys.argv[2]+".jpg",quality=96)
s=skia.Surface(2560,1440); c=s.getCanvas(); c.drawImage(skia.Image.open(sys.argv[2]+".jpg"),0,0); os.remove(sys.argv[2]+".jpg"); H=lambda h,a=255: skia.Color(int(h[1:3],16),int(h[3:5],16),int(h[5:7],16),a)
F=os.environ["S"]+"/fonts/pop/"; f=[x for x in os.listdir(F) if "ExtraBold" in x and "Italic" not in x] or [x for x in os.listdir(F) if "Bold" in x and "Italic" not in x]; tf=skia.Typeface.MakeFromFile(F+f[0])
NAVY="#101C4A"; L=[("A new puzzle",548,628,134,"#FFFFFF",30),("every day!",548,758,142,"#FFC93C",32),("Guess first. Then check.",552,842,48,"#FFFFFF",17)]; E=skia.Paint.kStroke_Style,skia.Paint.kRound_Join
for k in range(3):      # all shadows, then all outlines, then all letters
    for t,x,y,sz,col,st in L:
        b=skia.TextBlob.MakeFromString(t,skia.Font(tf,sz)); k==0 and c.drawTextBlob(b,x,y+9,skia.Paint(AntiAlias=True,Color=H("#050B24",120),Style=E[0],StrokeWidth=st+6,StrokeJoin=E[1],MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10)))
        k==1 and c.drawTextBlob(b,x,y,skia.Paint(AntiAlias=True,Color=H(NAVY),Style=E[0],StrokeWidth=st,StrokeJoin=E[1])); k==2 and c.drawTextBlob(b,x,y,skia.Paint(AntiAlias=True,Color=H(col)))
print("widths",[round(skia.Font(tf,sz).measureText(t)) for t,_,_,sz,_,_ in L])
if len(sys.argv)>3: g=skia.Paint(Color=skia.ColorRED,Style=skia.Paint.kStroke_Style,StrokeWidth=3); c.drawRect(skia.Rect.MakeXYWH(507,508.5,1546,423),g); c.drawRect(skia.Rect.MakeXYWH(0,508.5,2560,423),g)
s.makeImageSnapshot().save(sys.argv[2],skia.kPNG)
