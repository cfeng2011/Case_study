"""Three quick puzzles from three finished Shorts: the scale, the two balloons, the falling bottle"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from mix import *
class S202(Mix):
    HOLD={"i":.05,"a":.70,"b":.60,"c":.80,"x":1.5}; FY=0
    BEATS=dict(ask=("q","One"),what=("q","What does"),why=("x","And if"))
    PUZ=(("s198","q","a",["10 lb left, 10 lb right:","what does it *show?*"],"*10!*",11.6,"10",(235,505,610)),
         ("s195","r","b",["Open the valve: which","way does the *air* go?"],"*Into the big one!*",11.5,"into the|big one",(40,650,1000)),
         ("s197","u","c",["Drop the bottle:","does it *still* leak?"],"*Not one drop!*",10.6,"not one|drop",(60,780,960)))
    def also(s,c,t,i,q):
        """the dial stays covered until the answer"""
        if i: return
        g0=s.T3[0][2]; x,y=s.an("dial"); u=(t-g0)/.28; g=1. if t<g0 else 1-u
        if g>0: s.tagp(c,"?",x,y+2+40*max(0,u),236,YEL,g*(1+.03*math.sin(5*t)))
        x,y=s.an("below")
        for j,(w,col,d) in enumerate((("0","#8FD0FF",-1),("10","#FFFFFF",0),("20","#FF9AC1",1))): g=min(1.15,pop(t,s.what+.45+.14*j,.28))*(1-sm(t,g0-.1,.15)); g>0 and s.tagp(c,w,x+d*235,y+75,92,col,g)
if __name__=="__main__":
    if sys.argv[1]=="test": q=S202(D); q.pl+="_t"; q.plates(test=True); q.strip(q.out+"/test.png",[float(x) for x in sys.argv[2].split(",")],6,330); print(q.out+"/test.png")
    else: S202(D).cli()
