"""x07: 9 Rules, 195 Countries, Only 1 Survives the Black Hole. No Blender: planets, Bob and the map are drawn by shaders and paths.
Order: facts.py → rules.py → words.py script + recordings → words.py times → world7.py build → film.py times | look T1,T2,… [COLS] [TILE] | video | audio | speed"""
import sys,os; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
from scenes7 import *
from sound7 import Sound
class Rules9(Sound,Scenes,Show,Flat):
    FP=60; AT=AT; END=END; SHOTS=[tuple(x) for x in T_["SHOTS"]]; DUR=DUR
    def __init__(s,d): super().__init__(d); s.setup(); s.ready()
    FULL={"hungry","bites","tour","rule","envelope","shuffle","power","half","gut","cta","size"}
    def draw(s,c,t):
        c.clear(skia.ColorBLACK); k=max(0,next((i for i in range(len(STG)) if STG[i][2]<=t<STG[i][3]),len(STG)-1)); n=rnd(t); s.back(c,t,0); N,sc,a,b=STG[k]; al_=fade(t,a-.001 if k==0 else a,b+.05 if k+1<len(STG) else b+9,.16,.14)
        if N not in s.FULL: s.topline(c,t); s.stage_(c,t,N,n,a,b,al_); s.column(c,t); s.says(c,t)
        else: getattr(s,"do_"+N)(c,t,a,b,al_)
        for q in TS.values():
            u=t-q
            if q and -.10<u<.26: c.drawRect(skia.Rect.MakeWH(1920,1080),P("#FFFFFF",((1+u/.10)*.55 if u<0 else (1-u/.26)**2*.55)))
if __name__=="__main__": Rules9(H_).cli()
