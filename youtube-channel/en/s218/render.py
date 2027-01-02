"""Two machines made of gears: which one is stuck?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
SG=[(-1)**(i+j) for j in(0,1) for i in range(4)]
class S218(Real):
    LAND=((.10,140.,.45),)
    BEATS=dict(isit=("q","Is it"),eight=("q","with eight"),orb=("q","or B"),hopeless=("a","A looks"),runs=("a","But it runs"),easy=("a","B looks"),nothing=("a","But nothing"),touch=("w","Gears"),opp=("w","opposite"),left_=("w","left"),right_=("w","right"),ina=("x","In A"),inb=("x","But in B"),tworeds=("x","two reds"),odd=("x","A ring"))
    HOLD={"q":3.05,"a":.55,"w":.35,"x":1.75}; SUBT="odd"; SUBD=1.9
    DISP=[("eight gears","8 gears"),("only five","only 5"),("two reds","2 reds")]
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.45); A=s.an; k=(A("r")[0]-A("l")[0])/330
        for i,(n,a) in enumerate((("A","la"),("B","lb"))):
            x,y=A(a); hot=(n=="B" and (s.isit+1.3<t<s.hopeless-.4 or t>s.nothing)) or (n=="A" and s.isit<t<s.orb); g=pop(t,.10+.16*i,.3); zz=g*k*(1.15 if hot else 1.)
            if g>.2: c.save(); c.translate(x,y); c.scale(zz,zz); text(c,n,0,42,122,YEL if hot else "#FFFFFF",1,900,"c",out=14); c.restore()
        a=e(t,-1,.25)*(1-sm(t,s.hopeless-.35,.2)); s.title(c,["Which machine","*is stuck?*"],200,112,a,1+.05*pop(t,s.isit,.3)); s.timer(c,t,372)
        def one(L,b,en,y=250,size=100): g=pop(t,b,.3)*(1-sm(t,en-.14,.14)); s.title(c,L,y,size,min(1,g),max(.01,g))
        one(["A looks *hopeless...*"],s.hopeless,s.runs-.05); one(["But *A runs!*"],s.runs+.05,s.easy-.05,250,116); one(["B looks *easy...*"],s.easy,s.nothing-.05); one(["But *B is stuck!*"],s.nothing+.05,s.touch-.1,250,112); one(["Neighbors turn","*in opposite directions*"],s.touch+.1,s.ina-.05,200,94); one(["A: *works everywhere*"],s.ina+.3,s.inb-.05); one(["B: 2 reds *side by side!*"],s.tworeds,s.odd-.05,250,92); one(["Odd ring: *stuck!*"],s.odd+.25,1e9,250,112)
        # which way: arrows around the faces
        for i in range(13):
            inA=i<8; sg=SG[i] if inA else(1,-1,1,1,-1)[i-8]; t0=(s.left_-.1 if sg>0 else s.right_-.1) if inA else s.inb+.35+(0,.22,.44,.22,.44)[i-8]; g=pop(t,t0,.3)*(1-(sm(t,s.inb-.2,.3) if inA else 0))
            if g<.15: continue
            x,y=A(f"g{i}"); rr=(A(f"o{i}")[0]-x)*.90; 
            for h in(0,180):
                a0=h+20; sw=118; P_=skia.Path(); P_.addArc(skia.Rect.MakeXYWH(x-rr,y-rr,2*rr,2*rr),a0 if sg<0 else a0+sw,sw if sg<0 else -sw); en_=math.radians(a0+sw if sg<0 else a0); d=1 if sg<0 else -1; ex,ey=x+rr*math.cos(en_),y+rr*math.sin(en_); tx,ty=-math.sin(en_)*d,math.cos(en_)*d; nx,ny=math.cos(en_),math.sin(en_); q=13*k*1.5
                T_=skia.Path(); T_.addPoly([skia.Point(ex+tx*q*1.25,ey+ty*q*1.25),skia.Point(ex+nx*q,ey+ny*q),skia.Point(ex-nx*q,ey-ny*q)],True)
                for col,wd in(("#101C4A",22*k),("#FFFFFF",11*k)):
                    c.drawPath(P_,skia.Paint(Color4f=C4(col,min(1,g)),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=wd,StrokeCap=skia.Paint.kRound_Cap)); col[1]=="1" and c.drawPath(T_,skia.Paint(Color4f=C4(col,min(1,g)),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=11*k,StrokeJoin=skia.Paint.kRound_Join)); c.drawPath(T_,skia.Paint(Color4f=C4(col,min(1,g)),AntiAlias=True))
        x,y=A("hit"); g=pop(t,s.tworeds+.35,.3); g>0 and s.markp(c,False,x,y,min(1,g),17,50*k*g*(1+.08*math.sin(9*t)))
    def sounds(s):
        o=[(.10+.16*i,"wood",[300.,400.][i],.5,0) for i in(0,1)]; end=s.odd+3.2
        o+=[(s.runs+.05+.155*i,"tick",[900.,760.][i%2],.20,(-.25,.25)[i%2]) for i in range(int((end-s.runs)/.155))]      # the running machine
        for a,d in((s.easy+.15,.9),(s.nothing-.05,1.5),(s.tworeds+.5,1.2),(s.odd+1.2,1.2)): o+=[(a+.08*i,"wood",[130.,150.,118.][i%3],.42,.1) for i in range(int(d/.08))]
        o+=[(s.runs+.05+.10*i,"mar",note(5+2*i),.34,0) for i in range(4)]+[(s.nothing+.1,"thud",70.,.6,0),(s.left_-.1,"mar",note(7),.4,-.2),(s.right_-.1,"mar",note(5),.4,.2)]+[(s.inb+.35+.22*i,"mar",note(4+2*i),.38,0) for i in range(3)]+[(s.tworeds+.35,"thud",62.,.8,0),(s.odd+.3,"bell",note(8),.4,0)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(.10,"whoosh"),(s.runs,"ding")]
if __name__=="__main__": S218(D).cli()
