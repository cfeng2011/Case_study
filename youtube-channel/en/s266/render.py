"""Why a steel tape stays straight: the little curve across it, and the same trick with pizza"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"; RD="#FF4D5E"; YL="#FFC93C"; GR="#35E08A"; BL="#5C8BFF"
class S266(Real):
    BEATS=dict(rib=("q","like a ribbon"),pul=("q","pull it out"),stay=("q","it stays"),whi=("q","Why"),oa=("q","A, strong"),ob=("q","B, a little"),a_=("a","B, the"),prs=("w","Press it"),flo=("w","flops right"),crv=("w","But curved"),cant=("w","it can't bend"),unl=("w","unless the"),hat=("w","And steel hates"),piz=("x","It works"),cur2=("x","Curve the slice"),stp=("x","it stops"))
    HOLD={"q":1.62,"a":.9,"w":.75,"x":2.3}; SUBT="a_"; SUBD=-.06; DISP=()
    def draw(s,c,t): pass
    def sounds(s): return []
if __name__=="__main__": S266(D).cli()
