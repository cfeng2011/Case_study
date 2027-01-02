"""Why movie screens are full of holes: the speakers stand behind them"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"; RD="#FF4D5E"; YL="#FFC93C"; GR="#35E08A"; BL="#5C8BFF"; SK="#BFEBFF"
class S265(Real):
    BEATS=dict(ful=("q","full of holes"),mil=("q","Millions of"),wha=("q","What are they"),oa=("q","A, light"),ob=("q","B, sound"),oc=("q","C, air"),a_=("a","B, sound"),hid=("w","The speakers"),voi=("w","So every voice"),lets=("w","The holes let"),sma=("w","and they're too"),nxt=("x","Next time"),big=("x","A big one"))
    HOLD={"q":1.62,"a":.35,"w":.6,"x":2.3}; SUBT="a_"; SUBD=-.06; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); T=s.total; M1,M2,H2,M3=s.ful+.26,s.wha-.14,s.lets-.14,s.sma-.14
        s.title(c,["*Millions* of holes!"],236,104,e(t,max(s.mil,1.36),.2)*off(M2-.02)); s.title(c,["What are they","*for?*"],190,120,e(t,s.wha,.2)*off(s.go-.02)); s.timer(c,t,372)
        for q,w,T0,x in(("A","light",s.oa,205),("B","sound",s.ob,540),("C","air",s.oc,862)):
            ok=q=="B" and t>=s.a_; g=pop(t,T0,.25)*(off(s.hid-.15,.12) if q=="B" else off(s.a_-.05,.12))
            if g>0: y=1045; s.tagp(c,q,*s.upr(x,y-58),92*(1+.16*pop(t,s.a_,.25)*ok),GR if ok else YL,g,DARK); s.tagp(c,w,*s.upr(x,y+62),62,GR if ok else "#FFFFFF",g,DARK)
        g=pop(t,s.a_,.25)*off(s.hid-.16,.12); s.title(c,["*B:* sound!"],240,140,min(1,g),.8+.2*g)
        s.title(c,["Speakers *behind*","the screen!"],176,108,e(t,s.hid,.2)*off(s.voi-.14)); s.title(c,["The voice comes","*from the mouth*"],190,112,e(t,s.voi,.2)*off(H2-.04)); s.title(c,["The holes","let the *sound* out"],190,108,e(t,s.lets,.2)*off(s.sma-.14)); s.title(c,["Too small","*to see!*"],190,126,e(t,s.sma,.2)*off(s.nxt-.14)); s.title(c,["Go up and *look!*"],236,118,e(t,s.nxt+.1,.2)*off(s.big-.14)); g=pop(t,s.big,.25); s.title(c,["About","*4 million* holes"],190,118,min(1,g),.8+.2*g)
        g=pop(t,s.a_+2.9,.25)*off(s.voi-.2)
        if g>0: x,y=A("spk"); s.tagp(c,"speakers",min(x+40,s.W-210),y-40,62,YL,g,DARK)
        g=pop(t,s.sma+.35,.25)*off(s.nxt-.1)
        if g>0: s.tagp(c,"each hole: less than 1 mm",*s.upr(540,1040),60,YL,g,DARK)
    def sounds(s):
        a=s.a_; o=[(.05,"mar",note(7),.3,-.2),(.19,"mar",note(9),.3,0),(.33,"mar",note(12),.3,.2),(s.ful+.30,"wood",150.,.5,0),(s.mil,"mar",note(10),.3,0),(s.oa,"mar",note(6),.38,-.3),(s.ob,"mar",note(8),.38,0),(s.oc,"mar",note(10),.38,.3),(s.cd+.45,"wood",150.,.35,0),(s.cd+1.3,"wood",140.,.35,0),(a,"bell",note(9),.36,0),(a+.14,"bell",note(13),.28,-.2)]
        x=a+.06; i=0
        while x<s.lets-.3: o.append((x,"thud",(70.,92.)[i%2],.75 if i<4 else .42,0)); x+=.48; i+=1
        x=s.lets-.05; i=0
        while x<s.sma-.25: o.append((x,"mar",note((5,8,10,12,10,8)[i%6]),.24,(-.3,0,.3)[i%3])); x+=.17; i+=1
        return o+[(s.sma,"soft",note(8),.3,0),(s.nxt+.40,"thud",115.,.5,-.3),(s.nxt+.80,"thud",115.,.5,-.2),(s.nxt+1.18,"wood",150.,.5,0),(s.big,"bell",note(11),.34,0),(s.big+.14,"bell",note(14),.28,.2)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.ful-.06,"whoosh"),(s.wha-.14,"whoosh"),(s.hid-.1,"whoosh"),(s.lets-.14,"whoosh"),(s.sma-.14,"whoosh"),(s.nxt+.3,"whoosh")]
if __name__=="__main__": S265(D).cli()
