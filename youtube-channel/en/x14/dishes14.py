"""x14: Bob's menu. Fourteen dishes, each drawn into a box from -.5 to .5; dish(c,name,x,y,size)"""
import sys,os; H14=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H14,H14+"/../b3",H14+"/../sim",H14+"/../x04",H14+"/../x06"]
from kit import *
NAMES=dict(meat="ANIMAL CRACKERS",salad="SALAD",knife="KNIFE & FORK",moon="CROISSANTS",sun="FRIED EGGS",star="SPRINKLES",orange="AN ORANGE",milk="MILK",blueberries="BLUEBERRIES",ketchup="KETCHUP",cheese="CHEESE",veggies="BROCCOLI",licorice="LICORICE",cross="HOT CROSS BUNS")
MEANS=dict(meat="ANIMALS",salad="PLANTS",knife="WEAPONS",moon="MOONS",sun="SUNS",star="STARS",orange="ORANGE",milk="WHITE",blueberries="BLUE",ketchup="RED",cheese="YELLOW",veggies="GREEN",licorice="BLACK",cross="CROSSES")
COLR=dict(meat="#E9B45E",salad="#5FCB55",knife="#C9D4EA",moon="#F0B04A",sun="#FFD23C",star="#FF8FC8",orange="#FF9A2E",milk="#FFFFFF",blueberries="#5B8CFF",ketchup="#FF4338",cheese="#FFD83A",veggies="#3FBF5B",licorice="#8C90A8",cross="#D99A55")
ORDER=["meat","salad","knife","moon","sun","star","orange","milk","blueberries","ketchup"]; OUT=["cheese","veggies","licorice","cross"]; EDGE="#2A1206"
def lg(x0,y0,x1,y1,*st): return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(x0,y0),(x1,y1)],[C4(k) for k,_ in st],[p for _,p in st]))
def rg_(x,y,r,*st): return skia.Paint(AntiAlias=True,Shader=rad(x,y,r,[(k,1,p) for k,p in st]))
def body(c,p,fill,w=.030,edge=EDGE): c.drawPath(p,fill); w and c.drawPath(p,P(edge,1,w))
def oval(x,y,a,b,rot=0.):
    p=skia.Path().addOval(skia.Rect.MakeLTRB(-a,-b,a,b)); m=skia.Matrix(); m.postRotate(rot); m.postTranslate(x,y); p.transform(m); return p
def union(*ps):
    o=ps[0]
    for p in ps[1:]: o=skia.Op(o,p,skia.PathOp.kUnion_PathOp)
    return o
def rbox(x0,y0,x1,y1,r): return skia.Path().addRoundRect(skia.Rect.MakeLTRB(x0,y0,x1,y1),r,r)
def stroke(p,w): o=skia.Path(); skia.Paint(Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join).getFillPath(p,o); return o
def leaf(c,x,y,L,rot,k0,k1,w=.34):
    c.save(); c.translate(x,y); c.rotate(rot); p=skia.Path().moveTo(0,0).cubicTo(L*.25,-L*w*1.3,L*.75,-L*w*1.1,L,0).cubicTo(L*.75,L*w*1.1,L*.25,L*w*1.3,0,0).close(); body(c,p,lg(0,-L*w,0,L*w,(k0,0),(k1,1)),.018,"#14401A"); c.drawLine(L*.08,0,L*.82,0,P("#DDF5B5",.65,.012)); [c.drawLine(L*q,0,L*(q+.13),sg*L*w*.55,P("#DDF5B5",.5,.009)) for q in(.25,.45,.62) for sg in(-1,1)]; c.restore()
def d_meat(c):
    F=lg(0,-.4,0,.45,("#FFE0A0",0),("#F0B75C",.55),("#C97F2C",1))
    # an elephant
    c.save(); c.translate(.10,-.10); tr=stroke(skia.Path().moveTo(-.30,-.02).quadTo(-.40,.10,-.37,.24),.085); e_=union(oval(.08,.0,.24,.19),oval(-.20,-.06,.155,.16),tr,rbox(-.11,.05,.01,.28,.03),rbox(.17,.05,.29,.28,.03)); body(c,e_,F,.032); ear=oval(-.12,-.05,.085,.115,8); c.drawPath(ear,P("#E0A048")); c.drawPath(ear,P(EDGE,.8,.018)); c.drawCircle(-.265,-.085,.022,P(EDGE)); c.drawPath(skia.Path().moveTo(.31,-.02).quadTo(.37,.02,.35,.09),P(EDGE,1,.022))
    for x,y in((.10,-.07),(.20,.03),(.04,.07),(.13,.10)): c.drawCircle(x,y,.014,P("#8A4E16",.8))
    c.restore()
    # a bear in front of it
    c.save(); c.translate(-.17,.20); b=union(oval(0,.02,.235,.215),oval(-.17,-.15,.085,.085),oval(.17,-.15,.085,.085)); body(c,b,F,.034); [c.drawCircle(sg*.17,-.15,.038,P("#C97F2C")) for sg in(-1,1)]; [c.drawCircle(sg*.085,-.02,.028,P(EDGE)) for sg in(-1,1)]; n=oval(0,.085,.085,.062); c.drawPath(n,P("#FFE9BC")); c.drawPath(n,P(EDGE,.6,.012)); c.drawOval(skia.Rect.MakeLTRB(-.032,.045,.032,.085),P(EDGE)); c.drawPath(skia.Path().moveTo(-.04,.115).quadTo(0,.145,.04,.115),P(EDGE,1,.014)); [c.drawCircle(x,y,.013,P("#8A4E16",.7)) for x,y in((-.15,.08),(.15,.08),(-.11,-.11),(.11,-.11))]; c.restore()
def d_salad(c):
    for x,y,L,r,a,b in((-.10,-.02,.36,-118,"#8FE06A","#3E9B3A"),(.10,-.02,.36,-62,"#8FE06A","#3E9B3A"),(-.22,.03,.34,-158,"#B8EE7C","#58B044"),(.22,.03,.34,-22,"#B8EE7C","#58B044"),(0,.0,.40,-90,"#A6E873","#4AA53E")): leaf(c,x,y,L,r,a,b)
    for x,y,r in((-.19,-.02,.105),(.15,-.07,.10)): p=oval(x,y,r,r); body(c,p,rg_(x,y,r,("#FF8A70",0),("#F2402E",.72),("#C8211A",1)),.02); [c.drawOval(skia.Rect.MakeXYWH(x+.052*math.cos(q)-.018,y+.052*math.sin(q)-.018,.036,.036),P("#FFD9A0",.95)) for q in(.5,2.07,3.64,5.2)]
    p=oval(.0,.03,.10,.10); body(c,p,rg_(0,.03,.10,("#F4FFD8",0),("#D4F2A0",.78),("#3E8F36",.8),("#2F7A2C",1)),.018,"#14401A"); [c.drawCircle(.05*math.cos(q),.03+.05*math.sin(q),.010,P("#9BC46A")) for q in np.arange(0,6.2,1.05)]
    b=skia.Path().moveTo(-.46,.04).lineTo(.46,.04).cubicTo(.45,.28,.26,.42,.12,.42).lineTo(-.12,.42).cubicTo(-.26,.42,-.45,.28,-.46,.04).close(); body(c,b,lg(-.46,0,.46,.1,("#DDE9FF",0),("#FFFFFF",.35),("#9FB4E0",1)),.034,"#1B2A55"); c.drawPath(skia.Path().moveTo(-.435,.13).quadTo(0,.20,.435,.13),P("#4D94FF",1,.035)); rr(c,-.48,.015,.96,.06,.03,"#FFFFFF"); rr(c,-.48,.015,.96,.06,.03,"#1B2A55",1,.022)
def d_knife(c): fork(c,-.15,.02,.92,-17); knife(c,.15,.02,.92,17)
def d_moon(c):
    n=9; A=[206-232*i/(n-1) for i in range(n)]; O=sorted(range(n),key=lambda i:-abs(i-(n-1)/2)); R=.285; cy=.14
    for i in O:
        u=1-abs(i-(n-1)/2)/((n-1)/2); a=math.radians(A[i]); r1=.060+.140*u**.75; r2=.072+.055*u**.8; x,y=R*math.cos(a)*1.12,cy-R*math.sin(a)*1.05; p=oval(x,y,r1,r2,-A[i]); body(c,p,lg(x,y-.20,x,y+.16,("#FFE39A",0),("#F2AC40",.45),("#AD5A18",1)),.026); c.save(); c.translate(x,y); c.rotate(-A[i]); [c.drawLine(-r1*.66,q*r2,r1*.60,q*r2,P("#8E4512",.55,.012)) for q in(-.34,.02,.36)]; c.drawOval(skia.Rect.MakeLTRB(r1*.20,-r2*.62,r1*.74,-r2*.10),P("#FFF4C8",.50)); c.restore()
def d_sun(c):
    p=skia.Path(); n=9; rr_=(.44,.40,.45,.38,.43,.41,.46,.39,.42); Q=[(r*math.cos(i*math.tau/n),.03+r*.86*math.sin(i*math.tau/n)) for i,r in enumerate(rr_)]; m=[((Q[i][0]+Q[i-1][0])/2,(Q[i][1]+Q[i-1][1])/2) for i in range(n)]; p.moveTo(*m[0]); [p.quadTo(*Q[i],*m[(i+1)%n]) for i in range(n)]; p.close(); body(c,p,rg_(0,0,.5,("#FFFFFF",0),("#FFFFFF",.72),("#D9E2F2",1)),.030,"#7A4A1E"); y=oval(.02,.0,.205,.20); body(c,y,rg_(-.05,-.07,.30,("#FFF08A",0),("#FFC21E",.55),("#F08A10",1)),.020,"#B85E0C"); c.drawOval(skia.Rect.MakeXYWH(-.11,-.14,.11,.07),P("#FFFFFF",.85))
def star_(c,x,y,r,col,rot=0.,edge=None):
    p=skia.Path()
    for i in range(10): a=-PI/2+rot+i*PI/5; q=r*(1 if i%2==0 else .42); (p.moveTo if i==0 else p.lineTo)(x+q*math.cos(a),y+q*math.sin(a))
    p.close(); edge and c.drawPath(p,P(edge,1,r*.42)); c.drawPath(p,P(col))
def d_star(c):
    o=oval(0,.02,.44,.42); body(c,o,lg(0,-.4,0,.45,("#F7C87A",0),("#C9823A",1)),.032); k=skia.Path(); n=40
    for i in range(n): a=i*math.tau/n; r=.395+.022*math.sin(a*6+.6); (k.moveTo if i==0 else k.lineTo)(r*math.cos(a),-.005+r*.93*math.sin(a))
    k.close(); body(c,k,lg(0,-.4,0,.4,("#FFB3DC",0),("#FF6DB4",.6),("#E2478F",1)),.016,"#B02A6A"); h=oval(0,0,.135,.125); c.drawPath(h,P("#1A1030")); c.drawPath(h,P("#8A4B1E",1,.030)); c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-.34,-.33,.34,.33),205,70),P("#FFFFFF",.55,.035))
    for i,(a,r) in enumerate(((.2,.27),(.85,.26),(1.45,.29),(2.1,.25),(2.75,.28),(3.35,.24),(4.0,.28),(4.75,.24),(5.35,.27),(5.9,.33),(1.15,.35),(3.05,.35))): star_(c,r*math.cos(a),r*.94*math.sin(a),.056,("#FFD93C","#5CE1FF","#FFFFFF","#8CF07A","#B98CFF")[i%5],a,"#7A1E50")
def d_orange(c):
    o=oval(-.05,.06,.37,.36); body(c,o,rg_(-.17,-.08,.58,("#FFD08A",0),("#FF9A24",.45),("#E8650C",1)),.032); rg=np.random.default_rng(2); [c.drawCircle(-.05+r*.33*math.cos(a),.06+r*.33*math.sin(a),.008,P("#B84A06",.45)) for r,a in zip(np.sqrt(rg.uniform(.05,.9,26)),rg.uniform(0,6.28,26))]; c.drawOval(skia.Rect.MakeXYWH(-.28,-.16,.15,.09),P("#FFFFFF",.55)); c.drawLine(-.05,-.28,-.03,-.38,P("#5A3A12",1,.035)); leaf(c,-.035,-.33,.30,-18,"#8FE06A","#2F8F34",.30)
    x,y,r=.24,.24,.215; s_=oval(x,y,r,r); body(c,s_,P("#FF8A12"),.026); c.drawCircle(x,y,r*.84,P("#FFF0CF"))
    for i in range(8): a=i*PI/4+.2; p=skia.Path().moveTo(x+.028*math.cos(a+PI/8),y+.028*math.sin(a+PI/8)).lineTo(x+r*.76*math.cos(a+.07),y+r*.76*math.sin(a+.07)).quadTo(x+r*.86*math.cos(a+PI/8),y+r*.86*math.sin(a+PI/8),x+r*.76*math.cos(a+PI/4-.07),y+r*.76*math.sin(a+PI/4-.07)).close(); c.drawPath(p,P("#FFA530"))
def d_milk(c):
    g=skia.Path().moveTo(-.25,-.42).lineTo(.25,-.42).lineTo(.20,.42).quadTo(.19,.46,.14,.46).lineTo(-.14,.46).quadTo(-.19,.46,-.20,.42).close(); c.drawPath(g,P("#BFE0FF",.35)); m=skia.Path().moveTo(-.236,-.24).quadTo(-.12,-.20,0,-.245).quadTo(.12,-.29,.236,-.24).lineTo(.185,.38).quadTo(.18,.42,.14,.42).lineTo(-.14,.42).quadTo(-.18,.42,-.185,.38).close(); c.drawPath(m,lg(-.24,0,.24,0,("#DCE6F8",0),("#FFFFFF",.35),("#FFFFFF",.65),("#C9D6EE",1))); c.drawPath(g,P("#1B2A55",1,.034)); c.drawLine(-.165,-.15,-.13,.28,P("#FFFFFF",1,.035)); [c.drawCircle(x,y,r,P("#FFFFFF",.9)) for x,y,r in((.33,-.30,.035),(.38,-.20,.022),(-.35,-.28,.028))]
def d_blueberries(c):
    leaf(c,-.06,-.16,.34,-150,"#8FE06A","#2F8F34",.30); leaf(c,.06,-.16,.34,-34,"#8FE06A","#2F8F34",.30)
    for x,y,r in((-.20,.10,.225),(.21,.08,.225),(.0,.22,.235)):
        o=oval(x,y,r,r); body(c,o,rg_(x-r*.35,y-r*.4,r*1.6,("#A9C4FF",0),("#4C6FE0",.42),("#22307E",1)),.028,"#101845"); star_(c,x+.02,y-r*.18,r*.46,"#1B2A6B",.2); star_(c,x+.02,y-r*.18,r*.24,"#0C1338",.2); c.drawOval(skia.Rect.MakeXYWH(x-r*.68,y-r*.45,r*.34,r*.42),P("#FFFFFF",.45))
def d_ketchup(c):
    b=skia.Path().moveTo(-.10,-.22).lineTo(.10,-.22).cubicTo(.12,-.13,.22,-.12,.22,.02).lineTo(.22,.40).quadTo(.22,.47,.15,.47).lineTo(-.15,.47).quadTo(-.22,.47,-.22,.40).lineTo(-.22,.02).cubicTo(-.22,-.12,-.12,-.13,-.10,-.22).close(); body(c,b,lg(-.22,0,.22,0,("#FF7A66",0),("#EE2B1E",.35),("#B5120C",1)),.034); k=skia.Path().moveTo(-.11,-.22).lineTo(.11,-.22).lineTo(.085,-.33).lineTo(.035,-.35).lineTo(.022,-.48).lineTo(-.022,-.48).lineTo(-.035,-.35).lineTo(-.085,-.33).close(); body(c,k,lg(-.11,0,.11,0,("#FFFFFF",0),("#FFFFFF",.5),("#C4CCE0",1)),.028); rr(c,-.17,.06,.34,.27,.05,"#FFF3DA"); o=oval(0,.21,.088,.078); body(c,o,rg_(-.03,.18,.12,("#FF9A84",0),("#EE2B1E",.6),("#C41A12",1)),.014); star_(c,0,.145,.045,"#3E9B3A"); c.drawLine(-.155,-.0,-.155,.36,P("#FFFFFF",.55,.030))
def d_cheese(c):
    t=skia.Path().moveTo(-.44,.06).lineTo(.30,-.34).quadTo(.45,-.24,.45,.04).close(); body(c,t,lg(-.4,-.3,.4,.05,("#FFF0A0",0),("#FFDC4A",1)),.032,"#8A5A08"); f=skia.Path().moveTo(-.44,.06).lineTo(.45,.04).lineTo(.45,.34).lineTo(-.44,.36).close(); body(c,f,lg(0,0,0,.4,("#FFD02E",0),("#F2A514",1)),.032,"#8A5A08")
    for x,y,a,b in((-.22,.20,.075,.065),(.06,.14,.05,.045),(.25,.22,.085,.075),(-.02,.29,.04,.035)): c.drawOval(skia.Rect.MakeLTRB(x-a,y-b,x+a,y+b),P("#C9780C")); c.drawOval(skia.Rect.MakeLTRB(x-a*.8,y-b*.55,x+a*.95,y+b),P("#E8961A"))
    for x,y,a,b in((.12,-.10,.06,.030),(.30,-.16,.045,.026)): c.drawOval(skia.Rect.MakeLTRB(x-a,y-b,x+a,y+b),P("#E8B41E"))
def d_veggies(c):
    s_=skia.Path().moveTo(-.10,.0).lineTo(-.085,.38).quadTo(0,.47,.085,.38).lineTo(.10,.0).close(); br=union(s_,stroke(skia.Path().moveTo(0,.18).lineTo(-.24,-.02),.10),stroke(skia.Path().moveTo(0,.18).lineTo(.24,-.02),.10)); body(c,br,lg(-.1,0,.1,0,("#CFF08E",0),("#8CC454",1)),.030,"#1E4A16")
    for x,y,r in((-.28,-.02,.155),(.28,-.02,.155),(-.15,-.19,.165),(.15,-.19,.165),(0,-.28,.155),(0,-.06,.17)):
        q=skia.Path(); n=9
        for i in range(n): a=i*math.tau/n; q=q if False else skia.Op(q,oval(x+r*.62*math.cos(a),y+r*.62*math.sin(a),r*.42,r*.42),skia.PathOp.kUnion_PathOp)
        q=skia.Op(q,oval(x,y,r*.7,r*.7),skia.PathOp.kUnion_PathOp); body(c,q,rg_(x-r*.3,y-r*.5,r*1.7,("#8BE86C",0),("#3CA83E",.5),("#1C6E2A",1)),.022,"#0F3A14"); [c.drawCircle(x+r*.5*math.cos(a),y+r*.45*math.sin(a)-r*.1,r*.08,P("#B4F592",.7)) for a in(3.5,4.3,5.1)]
def d_licorice(c):
    p=skia.Path(); N_=260
    for i in range(N_): a=i/N_*math.tau*3.35; r=.045+.0178*a; x,y=r*math.cos(a),r*math.sin(a); (p.moveTo if i==0 else p.lineTo)(x,y)
    c.drawCircle(0,0,.44,P("#0B0B12")); c.drawCircle(0,0,.455,P("#9EA4BE",1,.018)); c.drawPath(p,P("#6C7088",1,.100)); c.drawPath(p,P("#23232E",1,.084)); c.drawPath(p,P("#5A5E76",.9,.016)); c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-.36,-.36,.36,.36),200,62),P("#FFFFFF",.45,.022)); q=stroke(skia.Path().moveTo(.40,.10).quadTo(.46,.26,.36,.44),.086); body(c,q,P("#23232E"),.016,"#9EA4BE")
def d_cross(c):
    b=skia.Path().moveTo(-.44,.18).cubicTo(-.46,-.20,-.22,-.36,0,-.36).cubicTo(.22,-.36,.46,-.20,.44,.18).cubicTo(.42,.36,.20,.39,0,.39).cubicTo(-.20,.39,-.42,.36,-.44,.18).close(); body(c,b,rg_(-.10,-.16,.66,("#F8C47A",0),("#D88B3C",.5),("#8E4A18",1)),.034); c.save(); c.clipPath(b,skia.ClipOp.kIntersect,True)
    for p in(skia.Path().moveTo(-.03,-.40).quadTo(.02,-.05,-.01,.42),skia.Path().moveTo(-.48,.02).quadTo(0,-.10,.48,.02)): c.drawPath(p,P("#7A4414",.55,.125)); c.drawPath(p,P("#FFF9EA",1,.092))
    c.restore(); [c.drawCircle(x,y,.021,P("#4A2008",.85)) for x,y in((-.25,-.12),(.24,-.13),(-.30,.17),(.20,.20),(.33,.13),(-.17,.24),(.16,-.25))]; c.drawPath(skia.Path().moveTo(-.31,-.10).quadTo(-.24,-.24,-.12,-.285),P("#FFFFFF",.55,.030))
def dish(c,k,x,y,sz,rot=0.,a=1.):
    """dish k, sz high, middle at x,y"""
    if sz<=1 or a<=0: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(sz,sz); a<1 and c.saveLayerAlpha(skia.Rect.MakeLTRB(-.7,-.7,.7,.7),int(255*a)); globals()["d_"+k](c); a<1 and c.restore(); c.restore()
_IC={}
def icon(c,k,x,y,sz,a=1.,rot=0.):
    """the same as a picture that is drawn only once: for many small ones"""
    if sz<=1 or a<=0: return
    if k not in _IC: n=384; q=surf(n,n); g=q.getCanvas(); g.clear(skia.ColorTRANSPARENT); dish(g,k,n/2,n/2,n*.90); _IC[k]=q.makeImageSnapshot().withDefaultMipmaps()
    h=sz/.90/2; c.save(); c.translate(x,y); rot and c.rotate(rot); c.drawImageRect(_IC[k],skia.Rect.MakeLTRB(-h,-h,h,h),SP,skia.Paint(Alphaf=min(1.,a))); c.restore()
if __name__=="__main__":
    K=ORDER+OUT; T=300; q=surf(7*T,4*T); c=q.getCanvas(); c.clear(0xFF101A48); c.drawRect(skia.Rect.MakeXYWH(0,2*T,7*T,2*T),P("#FFF3DC"))
    for h in(0,1): [(dish(c,k,i%7*T+T/2,(i//7+2*h)*T+T/2-12,230),text(c,NAMES[k],i%7*T+T/2,(i//7+2*h)*T+T-8,24,"#FFFFFF" if not h else "#1A1030",1,800)) for i,k in enumerate(K)]
    q.makeImageSnapshot().save(os.environ["WORK"]+"/x14/dishes.png",skia.kPNG)
