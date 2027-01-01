"""x04: What If Every Country Was Its Own Planet? All 195 countries rolled up into balls with the same area, called up from the smallest to the biggest, with real moons of the same size in between.
Drawn by shaders (en/b3/orbs.py, parade.py), no Blender except for five pictures of landmarks. Commands: times | look T1,T2,… [COLS] [TILE] | video | audio | speed"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+"/../b3"]
from base import *
from acts import Acts
from sound import Sound
class Planets(Sound,Acts,Flat):
    FP=60; AT=AT; END=T_["END"]; SHOTS=[tuple(x) for x in T_["SHOTS"]]; DUR=T_["DUR"]
    def __init__(s,d): super().__init__(d); s.p=build(); s.sky=Sky(); s.N={q.k:q for q in s.p.I}; s.cnt=sorted(q.wake for q in s.p.I if q.k in NC); s.p_all=[q["c"] for q in LA]; s.ART=json.load(open(A_+"art.json")); s.num={}; s.hide={}; s.moods()
    def draw(s,c,t):
        c.clear(skia.ColorBLACK)
        if t<TS["sA"]-.25: s.intro(c,t)
        elif t<TS["sZ"]: s.row(c,t)
        else: s.finale(c,t)
        u=t-TS["sA"]+.25
        if 0<=u<.5: c.drawRect(skia.Rect.MakeWH(1920,1080),P("#FFFFFF",(1-u/.5)**2*.9))
if __name__=="__main__": Planets(D).cli()
