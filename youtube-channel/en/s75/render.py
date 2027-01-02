"""The most pieces of pizza with four straight cuts."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S75(Real):
    SUBT="elev"
    CUT=(("why","pieces"),)
    BEATS=dict(four=("q","Four straight"),most=("q","What's the most"),opts=("q","Six, eight"),o2=("q","eight, or"),o3=("q","eleven?"),usual=("a","Eight is"),watch=("a","But watch"),c1=("a","One cut"),c2=("a","Two cuts"),n2=("a","two pieces"),n4=("a","four."),c3=("a","The third"),sev=("a","seven!"),c4=("a","And the fourth"),elev=("a","Eleven!"),why=("w","Why?"),x3=("w","crosses three"),run4=("w","runs through"),split=("w","And it splits"),pieces=("x","Eleven pieces"),three=("x","But three"))
    HOLD={"a":.55,"w":.10,"x":1.6}; DISP=[("Four straight cuts","4 straight cuts"),("Six, eight, or eleven?","6, 8, or 11?"),("One cut, two pieces.","1 cut, 2 pieces."),("Two cuts, four.","2 cuts, 4."),("seven!","7!"),("Eleven!","11!"),("crosses three lines","crosses 3 lines"),("through four pieces","through 4 pieces"),("Eleven pieces for eleven friends","11 pieces for 11 friends")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.usual-.05,.2)); s.title(c,["Most pieces with","*4 straight cuts?*"],185,104,a)
        for i,(q,ti) in enumerate((("6",s.opts),("8",s.o2),("11",s.o3))): s.tagp(c,q,540+(i-1)*250,430,96,("#FF9BC0","#FFFFFF","#6FE3D3")[i],pop(t,ti,.3)*(1-sm(t,s.usual-.05,.2)))
        s.timer(c,t,545)
        for ti,en,q in((s.usual+.35,s.watch+.05,"Usual way: *8*"),(s.n2,s.c2,"*2 pieces*"),(s.n4,s.c3+.2,"*4 pieces*"),(s.sev,s.c4+.2,"*7 pieces!*"),(s.elev,s.why-.05,"*11 pieces!*")): g=pop(t,ti,.3)*(1-sm(t,en,.15)); s.title(c,[q],250,(124 if ti!=s.elev else 150),min(1,g),max(.01,g))
        n=sorted(range(11),key=lambda i:(-s._A[f"p{i}"][1]//90,s._A[f"p{i}"][0])) if s.elev<=t<s.why+.4 else range(11)
        if t>=s.elev-.1:
            for k,i in enumerate(n): x,y=A(f"p{i}"); s.tagp(c,str(k+1),x,y,44,YEL,pop(t,s.elev+.03*k,.25)*(1-sm(t,s.why-.10,.15)))
        g=e(t,s.x3-.1,.25)*(1-sm(t,s.pieces-.1,.2)); g and s.title(c,["Cut 4 crosses *3 lines*"]+(["and splits *4 pieces*"] if t>s.run4 else []),200,96,g)
        for k in range(3): x,y=A(f"x{k}"); w=pop(t,s.x3+.12*k,.25)*(1-sm(t,s.run4-.1,.2)); w>0 and (c.drawCircle(x,y,34*w,P("#05080F",.7,16)),c.drawCircle(x,y,34*w,P(RED,1,9)))
        for k in range(4): x,y=A(f"m{k}"); s.tagp(c,str(k+1),x,y,54,YEL,pop(t,s.run4+.15*k,.25)*(1-sm(t,s.pieces-.1,.2)))
        g=e(t,s.pieces+.1,.25)*(1-sm(t,s.three-.05,.2)); s.title(c,["*11 pieces, 11 friends*"],250,96,g); g=pop(t,s.three,.35); s.title(c,["But 3 get","*no crust!*"],200,116,min(1,g),max(.01,g))
    LAND=((.35,105.,.6),(.60,140.,.25))
    def sounds(s):
        o=[(s.opts,"mar",note(6),.4,-.4),(s.o2,"mar",note(8),.4,0),(s.o3,"mar",note(10),.4,.4)]+[(s.usual+.05+.10*i,"soft",note(4+i),.3,0) for i in range(4)]
        for a,d in((s.c1-.10,.62),(s.c2-.10,.62),(s.c3+.35,.75),(s.c4+.30,1.0)): o+=[(a+d*i/8,"clack",1700.+90*i,.34,-.5+.12*i) for i in range(9)]+[(a+d,"wood",210.,.5,.3)]
        o+=[(s.elev+.03*k,"mar",note(4+k),.30,-.5+.1*k) for k in range(11)]+[(s.x3+.12*k,"wood",500.+80*k,.5,0) for k in range(3)]+[(s.run4+.15*k,"mar",note(6+2*k),.42,0) for k in range(4)]
        o+=[(s.pieces+.10+.06*i+.83,"mar",note(3+i),.32,-.5+.1*i) for i in range(11)]+[(s.three+.05+.14*i,"soft",note(3-i),.4,0) for i in range(3)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.watch,"whoosh"),(s.elev,"ding"),(s.pieces-.1,"whoosh"),(s.three+.3,"boom")]
if __name__=="__main__": S75(D).cli()
