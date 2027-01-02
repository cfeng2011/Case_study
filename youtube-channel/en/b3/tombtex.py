"""Front of Archimedes' tombstone (s206): grey stone, his name, engraved."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from tex import *
sys.path[:0]=[os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/sim"]
def main():
    W,H=1024,1568; a=noise(W,H,5,3,6)[:,:,None]; b=noise(W,H,40,9,2)[:,:,None]; base=np.array([168,177,192])[None,None]*(0.80+.30*a+.10*b); arr(base,"tomb"); s=skia.Surface(W,H); c=s.getCanvas(); c.drawImage(skia.Image.open(D+"tomb.png"),0,0)
    import glob; F=glob.glob(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/brand/fonts/Poppins-ExtraBold.ttf"); tf=skia.Typeface.MakeFromFile(F[0]) if F else skia.Typeface("DejaVu Serif",skia.FontStyle.Bold())
    def eng(draw):
        for dx,dy,col,al in((0,5,"#FFFFFF",.45),(0,-4,"#1B2130",.55),(0,0,"#4A5468",1.)): c.save(); c.translate(dx,dy); draw(col,al); c.restore()
    def txt(q,y,sz):
        f=skia.Font(tf,sz); w=f.measureText(q); eng(lambda col,al:c.drawString(q,W/2-w/2,y,f,P(col,al)))
    txt("ARCHIMEDES",430,138); txt("287 – 212 BC",560,84)
    save(s,"tomb")
if __name__=="__main__": main()
