"""x08: If Your Country Has This Letter, It's GONE! No Blender: names, planets, Bob and the lottery machine are drawn by shaders and paths; the machine is a simulation (lotto.cpp).
Order: abc8.py exact → words.py script + recordings → words.py times → film.py times | look T1,T2,… [COLS] [TILE] | video | audio | speed"""
import sys,os; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
from scenes8c import *
try: from sound8 import Sound
except ImportError: Sound=type("Sound",(),{})
class Letters(Sound,Scenes,Flat):
    FP=60; AT=AT; END=END; SHOTS=[tuple(x) for x in T_["SHOTS"]]; DUR=DUR
    def __init__(s,d): super().__init__(d); s.setup()
if __name__=="__main__": Letters(H_).cli()
