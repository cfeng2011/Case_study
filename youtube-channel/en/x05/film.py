"""x05: What If Everyone on Earth Got the Same Land? All 195 countries drop in with the size they have on the map and change to the size their people need.
Drawn by shaders (../b3/orbs.py, parade.py), balls and faces from x04. Commands: times | look T1,T2,… [COLS] [TILE] | video | audio | speed"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+"/../b3"]
from base import *
from acts import Acts
from sound import Sound
class Fair(Sound,Acts,Flat):
    FP=60; AT=AT; END=T_["END"]; SHOTS=[tuple(x) for x in T_["SHOTS"]]; DUR=T_["DUR"]
    def __init__(s,d): super().__init__(d); s.p=build(); s.sky=Sky(); s.N={q.k:q for q in s.p.I}; s.cnt=sorted(q.wake for q in s.p.I if q.k in NC); s.ART={}; s.num={}; s.hide={}; s.moods()
    def draw(s,c,t):
        c.clear(skia.ColorBLACK)
        if t<TS["sA"]: s.intro(c,t)
        elif t<TS["sP"]: s.share_(c,t)
        elif t<TS["sZ"]: s.row(c,t)
        else: s.finale(c,t)
        for k in("sA","sP","sZ"):
            u=t-TS[k]
            if -.16<u<.34: c.drawRect(skia.Rect.MakeWH(1920,1080),P("#FFFFFF",(1+u/.16)*.85 if u<0 else (1-u/.34)**2*.85))
if __name__=="__main__": Fair(D).cli()
