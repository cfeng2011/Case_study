"""x09: If the LASER Touches Your Country, It's DELETED! The globe is painted by our own C++ program (globe.cpp) from real borders, the lines and the chances come from lines.cpp; Bob, Gut, Math and all writing are drawn with skia.
Order: geo9.py, bake9.py, story.py → words.py script + recordings → words.py times → film.py times | look T1,T2,… [COLS] [TILE] | video | audio | speed"""
import sys,os; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
try: from scenes9c import *
except ModuleNotFoundError:
    try: from scenes9b import *; Scenes=SceneB
    except ModuleNotFoundError: from scenes9a import *; Scenes=SceneA
try: from sound9 import Sound
except ModuleNotFoundError: Sound=type("Sound",(),{})
class Laser(Sound,Scenes,Flat):
    FP=60; AT=AT; END=END; SHOTS=[tuple(x) for x in T_["SHOTS"]]; DUR=DUR
    def __init__(s,d): super().__init__(d); s.setup()
    def draw(s,c,t):
        M_=c.getTotalMatrix(); s.m0=math.hypot(M_.getScaleX(),M_.getSkewY()); c.clear(skia.ColorBLACK); k=max(0,next((i for i in range(len(STG)) if STG[i][2]<=t<STG[i][3]),len(STG)-1)); N,sc,a,b=STG[k]; al_=fade(t,a-.001 if k==0 else a,b+.05 if k+1<len(STG) else b+9,.16,.14); s.sky(c,t); getattr(s,"do_"+N)(c,t,a,b,al_)
        for q in TS.values():
            u=t-q
            if q and -.10<u<.26: c.drawRect(skia.Rect.MakeWH(1920,1080),P("#FFFFFF",((1+u/.10)*.45 if u<0 else (1-u/.26)**2*.45)))
if __name__=="__main__": Laser(H_).cli()
