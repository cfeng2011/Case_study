"""x12: How Many Countries Does It Take to Beat INDIA? Every country is a ball, its area is the number of people; the balls fall into the glass jars of a big scale with real physics (scale.cpp).
Order: split.py (the two teams), flat12.py ATLAS, words.py script + recordings, words.py times, check12.py → film.py times | look T1,T2,… [COLS] [TILE] | video | audio | speed"""
import sys,os; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
from scenes12c import *; Scenes=SceneC
from sound12 import Sound
class Scale(Sound,Scenes,Flat):
    FP=60; AT=AT; END=END; SHOTS=[tuple(x) for x in T_["SHOTS"]]; DUR=DUR
    def __init__(s,d): super().__init__(d); s.setup()
    def draw(s,c,t):
        M_=c.getTotalMatrix(); s.m0=math.hypot(M_.getScaleX(),M_.getSkewY()); c.clear(skia.ColorBLACK); k=max(0,next((i for i in range(len(STG)) if STG[i][2]<=t<STG[i][3]),len(STG)-1)); N,sc,a,b=STG[k]; getattr(s,"do_"+N)(c,t,a,b,1.); ("B" and N not in("bob","copyice","quiz","quizc","quizk","ways","teams","last","map","copymore")) and s.bobb(c,t,look=(.6,.5))
        for n_,q in TS.items():
            u=t-q
            if q and -.10<u<.26: c.drawRect(skia.Rect.MakeWH(1920,1080),P("#FFFFFF",((1+u/.10)*.45 if u<0 else (1-u/.26)**2*.45)))
if __name__=="__main__": Scale(H_).cli()
