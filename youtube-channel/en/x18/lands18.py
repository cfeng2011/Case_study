"""x18, the fourteen places where the hungry things live: layers that move at different speeds, each drawn once and then only shifted. draw(c,n,off,t): n = place, off = how far the camera has gone (points)"""
from eaters18 import *
G=812.; WT=2400
SKY=[("#55B7F5","#A9DEFF","#E8F8FF"),("#2B1C73","#8C3FC0","#FF9CC7"),("#1493B8","#0B6E96","#06344F"),("#3E6FD0","#F08F7A","#FFD79A"),("#4FB0F2","#B9E2F7","#FFF0C9"),("#6FB6E6","#B9E2F7","#F1FBFF"),("#0B0930","#3D2380","#C4478A"),("#E8553C","#FF9A55","#FFD998"),("#2B4E8C","#7FB2DC","#DCEFFB"),("#050F2C","#0E2F55","#1F6B7C"),("#0B4A33","#2C8B4E","#A5DB7C"),("#F79A3D","#FFC766","#FFEFB8"),("#8CC6EC","#CDE8F9","#FFFFFF"),("#03040F","#0A0C2A","#1B1A4A")]
FLOOR=[("#6CC85B","#2E8B43"),("#7B4BD8","#45239A"),("#E9D39A","#A98B55"),("#5D667C","#363D50"),("#D2A25C","#93632C"),("#E4F5FF","#8CC2E4"),("#3A3A74","#1B1A42"),("#C2683A","#7C3A1E"),("#FFFFFF","#B6CFE8"),("#CFEAF8","#6FA3C7"),("#2F8B46","#125A31"),("#F4C66E","#C98F36"),("#FFFFFF","#BFDDF2"),("#4A4D86","#22234F")]
def wave(k,x,am,n0=2,n1=9):
    """a periodic mountain line"""
    g=rnd(k,n1-n0,(-1,1),(0,6.283)); return am*sum(a*math.sin(2*PI*(n0+i)*x/WT+p)/(1+.35*i) for i,(a,p) in enumerate(g))
def hills(c,k,y,am,col,a=1.,n0=2,n1=9,rough=0.):
    z=skia.Path().moveTo(-10,G+40); r=rnd(k+1,241,(-1,1)); [z.lineTo(10*i,y+wave(k,10*i,am,n0,n1)+rough*r[i%240][0]) for i in range(-1,242)]; z.lineTo(WT+10,G+40); z.close(); c.drawPath(z,P(col,a) if isinstance(col,str) else col)
def cloud(c,x,y,s_,a=.9,col="#FFFFFF"): [el(c,x+dx*s_,y+dy*s_,rx*s_,ry*s_,col,a) for dx,dy,rx,ry in((-60,8,46,24),(-20,-10,48,36),(34,-2,54,32),(74,12,38,20))]; box(c,x-96*s_,y+8*s_,200*s_,24*s_,col,a,12*s_)
def towers(c,k,y,h0,h1,w0,w1,col,win=None,a=1.):
    x=0; i=0
    for h,w,q in rnd(k,90,(h0,h1),(w0,w1),(0,1)):
        if x>WT-w0*.5: break
        w=min(w,WT-x); box(c,x,y-h,w-3,h+60,mixk(col,"#FFFFFF",.10*q),a); q>.72 and ln(c,x+w/2,y-h,x+w/2,y-h-26,col,3,a)
        if win: [(i*7+j*5+p*3)%5<2 and box(c,x+7+13*p,y-h+10+17*j,7,9,win[(i+j+p)%len(win)],.9*a) for j in range(int(h/17)) for p in range(int((w-12)/13))]
        x+=w; i+=1
def pines(c,k,y,h,col,step=46,snow=False):
    for i,(dx,q) in enumerate(rnd(k,int(WT/step),(-.3,.3),(.65,1.25))):
        x=(i+.5+dx)*step; H=h*q; Y=y+wave(k+5,x,12); [pol(c,[(x-H*.24*(1-.22*j),Y-H*.24*j),(x+H*.24*(1-.22*j),Y-H*.24*j),(x,Y-H*(.50+.25*j))],col) for j in range(3)]
        if snow: pol(c,[(x-H*.07,Y-H*.83),(x+H*.07,Y-H*.83),(x,Y-H)],"#FFFFFF"); pol(c,[(x-H*.15,Y-H*.52),(x+H*.05,Y-H*.52),(x-H*.01,Y-H*.70)],"#FFFFFF",.8)
def mesas(c,k,y,h,col,n=6):
    for i,(dx,w,q) in enumerate(rnd(k,n,(-.25,.25),(150,330),(.55,1.))): x=(i+.5+dx)*WT/n; H=h*q; pol(c,[(x-w*.72,y+40),(x-w*.44,y-H*.55),(x-w*.38,y-H),(x+w*.34,y-H),(x+w*.42,y-H*.5),(x+w*.75,y+40)],col); [ln(c,x-w*.4,y-H*(.9-.22*j),x+w*.37,y-H*(.9-.22*j),mixk(col,"#000000",.14),6) for j in range(3)]
def cactus(c,x,y,h,col="#3F8F4B"):
    w=h*.17; c.drawLine(x,y,x,y-h,P(col,1,w)); qd(c,[(x,y-h*.42),(x-h*.30,y-h*.42),(x-h*.30,y-h*.74)],col,w*.8); qd(c,[(x,y-h*.30),(x+h*.27,y-h*.30),(x+h*.27,y-h*.58)],col,w*.8)
def deep(c,n):      # what stands far away
    if n==0: towers(c,301,690,110,400,54,110,"#9CC9EA"); hills(c,303,690,26,"#6FB98A",1,3,12)
    elif n==1:
        for x in(430,1560):
            c.drawCircle(x,470,190,P("#5A2FB0",1,9)); c.drawCircle(x,470,160,P("#5A2FB0",1,4)); [ln(c,x,470,x+190*math.cos(i*PI/8),470+190*math.sin(i*PI/8),"#5A2FB0",4) for i in range(16)]; [c.drawCircle(x+190*math.cos(i*PI/8),470+190*math.sin(i*PI/8)+12,17,P(("#FF6FB5","#FFC83D","#6FE0FF","#8DF0B5")[i%4])) for i in range(16)]; pol(c,[(x-14,470),(x+14,470),(x+96,840),(x+66,840),(x,520),(x-66,840),(x-96,840)],"#4A2598")
        q=skia.Path().moveTo(700,830); [q.cubicTo(700+i*210+50,380-60*(i%2),700+i*210+150,380-60*(i%2),700+i*210+210,800) for i in range(3)]; c.drawPath(q,P("#7A3FD0",1,14)); [ln(c,x,830,x,560+120*abs(math.sin((x-700)*PI/210)),"#6433B4",4) for x in range(720,1330,30)]; hills(c,311,760,22,"#4A2598",1,3,10)
    elif n==2: hills(c,321,640,70,"#0A5C7E",1,2,9); [qd(c,[(x,G+20),(x+20*b,600),(x+46*b,470+140*q)],"#0B6B7E",26) for x,b,q in rnd(323,26,(0,WT),(-1,1),(0,1))]
    elif n==3: hills(c,331,660,40,"#D98F6E",1,2,6); box(c,1180,610,620,90,"#8C5C78",1,26); [box(c,1210+46*i,636,32,26,"#FFD79A",.9,5) for i in range(12)]; box(c,980,470,26,240,"#8C5C78"); pol(c,[(958,430),(1028,430),(1014,478),(972,478)],"#7A4E6C"); box(c,962,420,62,14,"#8C5C78")
    elif n==4: mesas(c,341,690,190,"#D9A679"); hills(c,343,706,20,"#C9A25C",1,3,10)
    elif n==5: [pol(c,[(x,760),(x+w*.10,760-h*.7),(x+w*.3,760-h),(x+w*.55,760-h*.82),(x+w*.82,760-h*.95),(x+w,760)],"#C9E8F8") for x,w,h in rnd(351,9,(0,WT-420),(200,420),(70,250))]; box(c,0,752,WT,90,"#3F86B8")
    elif n==6: towers(c,361,720,160,520,56,112,"#2C1F66",("#FFD08A","#8BE4FF","#FF8AC8"),1)
    elif n==7: mesas(c,371,720,300,"#B4472F",7); hills(c,373,716,18,"#9A3B26",1,3,10)
    elif n==8: 
        for i,(dx,w,h) in enumerate(rnd(381,9,(-.2,.2),(190,300),(260,480))): x=(i+.5+dx)*WT/9; pol(c,[(x-w,780),(x,780-h),(x+w,780)],"#5A83B3"); pol(c,[(x-w*.36,780-h*.64),(x-w*.16,780-h*.70),(x-w*.03,780-h*.60),(x+w*.14,780-h*.70),(x+w*.36,780-h*.64),(x,780-h)],"#FFFFFF")
    elif n==9: hills(c,391,690,70,"#14385A",1,3,14,10)
    elif n==10: [box(c,x-w/2,-10,w,G+30,"#14633C",1,w*.2) for x,w in rnd(401,24,(0,WT),(18,60))]; [el(c,x,y,r,r*.6,"#1B7A46",.9) for x,y,r in rnd(403,44,(0,WT),(-20,150),(70,160))]
    elif n==11: hills(c,411,640,60,"#F0AE50",1,2,5); hills(c,413,690,44,"#E59C3C",1,2,6)
    elif n==12: [pol(c,[(x-w,790),(x-w*.3,790-h*.7),(x,790-h),(x+w*.4,790-h*.62),(x+w,790)],"#B7D9F1") for x,w,h in rnd(421,10,(0,WT),(170,320),(120,330))]
    elif n==13: [c.drawCircle(x,y,r,P("#FFFFFF",a_)) for x,y,r,a_ in rnd(431,420,(0,WT),(0,G),(.7,2.6),(.3,1.))]
def close_(c,n):    # what stands nearer
    if n==0: [tree(c,(i+.5+dx)*120,790+10*dx,150*q,0,"#3E9E57") for i,(dx,q) in enumerate(rnd(305,20,(-.4,.4),(.7,1.15)))]; hills(c,307,792,8,"#4FB05A",1,3,12)
    elif n==1:
        for i,(dx,q) in enumerate(rnd(313,8,(-.25,.25),(.8,1.15))):
            x=(i+.5+dx)*300; w=130*q; pol(c,[(x-w,800),(x-w*.9,690),(x,590),(x+w*.9,690),(x+w,800)],"#FF6FA8"); [pol(c,[(x,590),(x-w*.9+w*.45*j,690),(x-w*.9+w*.45*j+w*.22,690)],"#FFFFFF",.85) for j in range(4)]; [box(c,x-w+w*.5*j,690,w*.25,112,"#FFFFFF",.85) for j in range(4)]; ln(c,x,590,x,552,"#FFFFFF",4); pol(c,[(x,552),(x+34,562),(x,574)],"#FFC83D")
    elif n==2: [c.drawPath(skia.Path().moveTo(x-w,G+10).quadTo(x-w*.8,G-h,x,G-h).quadTo(x+w*.7,G-h,x+w,G+10).close(),P("#0B4A66")) for x,w,h in rnd(325,12,(0,WT),(60,150),(40,120))]; [[qd(c,[(x+12*j,G+10),(x+12*j+14*b,G-90),(x+12*j+30*b,G-150-60*((j*7)%3))],"#16907F",9) for j in range(4)] for x,b in rnd(327,13,(0,WT),(-1,1))]
    elif n==3: [plane(c,x,752,190,0,1 if i%2 else -1,.3) for i,x in enumerate((260,900,1660,2200))]; [ln(c,x,G,x,G-18,"#FFD23D",5) for x in range(40,WT,120)]
    elif n==4:
        x=620; pol(c,[(x-16,800),(x+16,800),(x+5,560),(x-5,560)],"#8A5A34"); [c.drawPath(skia.Path().moveTo(x,560).lineTo(x+84*math.cos(i*PI/4),560+84*math.sin(i*PI/4)).lineTo(x+84*math.cos(i*PI/4+.3),560+84*math.sin(i*PI/4+.3)).close(),P("#F4E7CF")) for i in range(8)]
        x=1620; pol(c,[(x-120,800),(x-120,690),(x-70,640),(x,610),(x+70,640),(x+120,690),(x+120,800)],"#C8402F"); pol(c,[(x-134,696),(x-76,632),(x,596),(x+76,632),(x+134,696),(x+120,700),(x+68,650),(x,618),(x-68,650),(x-120,700)],"#FFFFFF"); box(c,x-36,716,72,90,"#FFFFFF"); box(c,x-29,723,58,80,"#9A2B1E"); ln(c,x-29,723,x+29,803,"#FFFFFF",5); ln(c,x+29,723,x-29,803,"#FFFFFF",5)
        [box(c,40*i,758,7,54,"#9A7040") for i in range(60)]; [ln(c,0,y,WT,y,"#9A7040",5) for y in(770,790)]
    elif n==5: [pol(c,[(x,G),(x+w*.2,G-h),(x+w*.6,G-h*.7),(x+w*.8,G-h*.85),(x+w,G)],"#F1FBFF") for x,w,h in rnd(355,10,(0,WT-200),(90,220),(24,70))]
    elif n==6: hills(c,363,756,30,"#1C1448",1,3,9); [(ln(c,x,812,x,742,"#0F0B30",7),c.drawCircle(x,736,11,P("#FFE08A")),c.drawCircle(x,736,26,P("#FFE08A",.22))) for x in range(90,WT,240)]
    elif n==7: [cactus(c,x,800,h,"#7A3324") for x,h in rnd(375,13,(40,WT-40),(70,170))]
    elif n==8: pines(c,383,806,170,"#28507A",62,True)
    elif n==9: [pol(c,[(x,G+5),(x+w*.15,G-h*.8),(x+w*.35,G-h),(x+w*.5,G-h*.7),(x+w*.75,G-h*.9),(x+w,G+5)],"#3E7BA3") for x,w,h in rnd(393,14,(0,WT-200),(110,260),(40,130))]
    elif n==10: [[c.drawPath(skia.Path().moveTo(x,G+20).quadTo(x+90*math.cos(w),G-150+20*math.sin(w*3),x+190*math.cos(w),G-60-50*abs(math.sin(w))).quadTo(x+80*math.cos(w),G-90,x,G+20).close(),P("#1F9450" if j%2 else "#2FB062")) for j,w in enumerate((.3,.9,1.5,2.2,2.8))] for x,_ in rnd(405,13,(0,WT),(0,1))]
    elif n==11: hills(c,415,752,34,"#D98D2F",1,3,7)
    elif n==12: hills(c,423,770,22,"#DDEFFB",1,3,11)
_LY={}
def lay(n,k):
    """layer k of place n at the size of the film"""
    if (n,k) in _LY: _LY[n,k]=_LY.pop((n,k)); return _LY[n,k]
    s_=surf(WT,int(G)+40); g=s_.getCanvas(); g.clear(skia.ColorTRANSPARENT); (deep if k==0 else close_)(g,n); _LY[n,k]=s_.makeImageSnapshot()
    while len(_LY)>5: _LY.pop(next(iter(_LY)))
    return _LY[n,k]
def draw(c,n,off,t,a=1.):
    """sky, things in the sky, two layers, the ground"""
    c.drawRect(skia.Rect.MakeLTRB(0,0,1920,G),lg(0,0,0,G,*SKY[n]))
    if n in(0,3,4,7): [cloud(c,(x-off*.05-t*9)%2400-240,y,s_,.85 if n==0 else .5,"#FFFFFF" if n in(0,4) else "#FFE3CC") for x,y,s_ in rnd(501+n,6,(0,2400),(60,330),(.7,1.4))]
    if n==1: [(c.drawCircle(x,y,r*(1+.4*math.sin(t*3+x)),P("#FFF3B0",.8))) for x,y,r in rnd(511,60,(0,1920),(0,420),(1,3))]
    if n==2: [pol(c,[(x,-20),(x+70,-20),(x+70-260+40*math.sin(t*.5+x),G),(x-340+40*math.sin(t*.5+x),G)],"#BFF6FF",.07) for x in(260,620,1010,1400,1830)]; [c.drawCircle((x+12*math.sin(t+y))%1920,(y-t*70)%900-60,r,P("#DDF9FF",.5,2)) for x,y,r in rnd(513,26,(0,1920),(0,900),(3,11))]
    if n in(3,7,11): X,Y,R=((1500,430,96),(1380,330,120),(1540,210,92))[(3,7,11).index(n)]; c.drawCircle(X,Y,R*1.9,P("#FFF1C0",.16)); c.drawCircle(X,Y,R*1.4,P("#FFF1C0",.25)); c.drawCircle(X,Y,R,P("#FFF6DA"))
    if n==6: [c.drawCircle(x,y,r,P("#FFFFFF",.7)) for x,y,r in rnd(515,90,(0,1920),(0,380),(.7,2.2))]
    if n==9:
        [c.drawCircle(x,y,r,P("#FFFFFF",.8)) for x,y,r in rnd(517,160,(0,1920),(0,560),(.7,2.4))]
        for j,(y,col) in enumerate(((250,"#4DFFB0"),(330,"#59E6FF"),(190,"#9B7BFF"))):
            z=skia.Path(); up=[(x,y+50*math.sin(x*.0043+t*.35+j)+26*math.sin(x*.011-t*.5+j*2)) for x in range(-20,1960,40)]; z.moveTo(*up[0]); [z.lineTo(*q) for q in up]; [z.lineTo(x,Y-170) for x,Y in reversed(up)]; z.close(); c.drawPath(z,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,y-170),(0,y+60)],[C4(col,0.),C4(col,.42)]),MaskFilter=blur(14)))
    if n in(8,12): [c.drawCircle((x+20*math.sin(t+y)-off*.3)%1940-10,(y+t*60*v)%(G+20)-10,1.6+2.4*v,P("#FFFFFF",.85)) for x,y,v in rnd(519,80,(0,1940),(0,G),(.4,1.3))]
    for k,f in((0,.12),(1,.34)):
        if k==1 and n==13: continue
        im=lay(n,k); x=-((off*f)%WT); c.drawImage(im,x,0,SP); x+WT<1920 and c.drawImage(im,x+WT,0,SP)
    u,d=FLOOR[n]; c.drawRect(skia.Rect.MakeLTRB(0,G,1920,1080),lg(0,G,0,G+120,u,d)); c.drawRect(skia.Rect.MakeLTRB(0,G,1920,G+4),P("#FFFFFF",.45)); [box(c,(x-off)%2000-40,G+9+y,w,5,d,.5,2.5) for x,y,w in rnd(521,30,(0,2000),(0,14),(18,60))]
if __name__=="__main__":
    q=surf(1920,1900); c=q.getCanvas(); c.clear(0)
    for n in range(14): c.save(); c.translate(6+478*(n%4),6+474*(n//4)); c.scale(.245,.43*.98); c.scale(1,.57); c.clipRect(skia.Rect.MakeLTRB(0,0,1920,1080)); draw(c,n,300.,1.); c.restore()
    q.makeImageSnapshot().save(os.environ["WORK"]+"/x18/lands.png",skia.kPNG); print("ok")
