"""x19, the eleven hungry crowds. The mouth, the eyes and the squeezing come from eaters18.thing(); here are their skins, what grows on their heads and what they wear. Coordinates inside a ball: middle 0,0, radius 100, y down; the mouth opens to the right."""
import sys,os; H19=os.path.dirname(os.path.abspath(__file__)); X18_=os.path.join(H19,"..","x18"); sys.path.insert(0,H19); import words; sys.path.append(X18_)
import eaters18 as E18
from eaters18 import *
H_=H19; sys.path[:]=[H19]+[p for p in sys.path if os.path.abspath(p) not in(H19,os.path.abspath(X18_))]      # the folder of x18 is only needed for this import
FULL=skia.Rect.MakeLTRB(-104,-104,104,104)
def wavy(c,y,am,n,col,w,a=1.,ph=0.):
    z=skia.Path(); [(z.lineTo if x>-110 else z.moveTo)(x,y+am*math.sin(x*n+ph)) for x in range(-110,114,6)]; c.drawPath(z,P(col,a,w))
def cubeface(c,x,y,s_,col):
    """a small block with a light and a dark side"""
    box(c,x,y,s_,s_,col,1,s_*.10); pol(c,[(x,y),(x+s_,y),(x+s_*.84,y+s_*.16),(x+s_*.16,y+s_*.16)],"#FFFFFF",.30); pol(c,[(x+s_,y),(x+s_,y+s_),(x+s_*.84,y+s_*.84),(x+s_*.84,y+s_*.16)],"#000000",.16); pol(c,[(x,y+s_),(x+s_,y+s_),(x+s_*.84,y+s_*.84),(x+s_*.16,y+s_*.84)],"#000000",.26)
def germ(c,x,y,r,t,k=0,a=1.,rot=0.):
    """a friendly bacterium"""
    col=("#7CE08A","#FF9AC2","#8BC8FF","#FFD45E","#C69BFF")[k%5]; c.save(); c.translate(x,y); c.rotate(rot+12*math.sin(t*3+k)); [qd(c,[(r*(-.8+.32*i),r*.45),(r*(-.8+.32*i)+r*.10*math.sin(t*9+i),r*.66),(r*(-.8+.32*i)+r*.16*math.sin(t*9+i+1),r*.86)],col,r*.09,a) for i in range(6)]; box(c,-r,-.5*r,2*r,r,mixk(col,"#0B1030",.25),a,r*.5); box(c,-r*.94,-.5*r,1.88*r,.86*r,col,a,r*.43); el(c,-.3*r,-.28*r,.42*r,.10*r,"#FFFFFF",.5*a)
    [(c.drawCircle(X*r,-.06*r,.19*r,P("#FFFFFF",a)),c.drawCircle(X*r+.05*r*math.sin(t*2+k),-.05*r,.10*r,P("#12162E",a))) for X in(.10,.58)]; qd(c,[(.20*r,.20*r),(.34*r,.32*r),(.48*r,.20*r)],"#12162E",.06*r,a); c.restore()
def skin(c,n,t):
    if n==0:       # our own channel: half Gut, half Math
        box(c,-104,-104,104,208,"#FF8A3C"); box(c,0,-104,104,208,"#4D94FF"); [ln(c,x,y,x-9*math.cos(w),y+11*abs(math.sin(w))+4,"#E0661A",4) for x,y,w in rnd(1901,46,(-98,-4),(-98,92),(0,3.1))]
        for j in range(3):
            for i in range(2): box(c,24+34*i,20+26*j,24,18,"#DDEBFF" if (i+j)%2 else "#BFD8FF",1,5)
        c.drawLine(0,-104,0,104,P("#0B1030",.5,4))
    elif n==1:     # the ship
        c.drawRect(FULL,lg(0,-100,0,100,"#FFFFFF","#F1F6FD","#C9D8EC")); box(c,-110,46,220,70,"#163E8C"); box(c,-110,42,220,8,"#FFC83D"); wavy(c,86,5,.09,"#4FC3F7",9,1,t*3); wavy(c,98,5,.09,"#BDEBFF",7,1,t*3+1)
        for j in range(4):
            for i in range(12): box(c,-98+17*i,-62+24*j,11,12,"#6FC4F2" if (i*3+j*5+int(t*1.2))%7 else "#FFE08A",1,2.5)
        [el(c,-78+38*i,38,15,6,"#FF8A3C") for i in range(5)]; [ln(c,-110,-44+24*j,110,-44+24*j,"#B9C8DE",2.2) for j in range(4)]
    elif n==2:     # the school
        c.drawRect(FULL,lg(0,-100,0,100,"#E0694F","#C64A36","#8E2B22"))
        for j in range(14):
            for i in range(9): box(c,-116+27*i+(13 if j%2 else 0),-104+15*j,25,13,("#D65A43","#CC503B","#E0705A")[(i*5+j*3)%3],.9,2)
        for x,y in((-72,-10),(-72,40),(-22,62),(34,62)): box(c,x-16,y-17,32,34,"#FFFFFF",1,3); box(c,x-12,y-13,24,26,"#7FD0F7"); ln(c,x,y-13,x,y+13,"#FFFFFF",3); ln(c,x-12,y,x+12,y,"#FFFFFF",3)
    elif n==3:     # the stadium
        c.drawRect(FULL,lg(0,-100,0,100,"#2F6FD6","#2455AE","#153A7E"))
        for j,(rx,ry,k) in enumerate(((118,96,"#F0554A"),(100,80,"#FFC83D"),(83,65,"#4FB4F0"),(67,51,"#F4F7FF"))): el(c,-8,26,rx,ry,k)
        for x,y,q in rnd(1931,230,(-112,104),(-70,110),(0,1)): (1>((x+8)/118)**2+((y-26)/96)**2>.0 and ((x+8)/67)**2+((y-26)/51)**2>1.02) and c.drawCircle(x,y+2.2*math.sin(t*7+x*.07),3.1,P(("#FFFFFF","#FFE27A","#FF9AC2","#8BE4FF")[int(q*4)],.95))
        el(c,-8,26,58,43,"#49B657"); [box(c,-62+27*i,-16,13,84,"#5FCB6B",.75) for i in range(5)]; el(c,-8,26,58,43,"#FFFFFF",1,2.6); box(c,-13,8,10,36,"#E6CF9A",1,1); [ln(c,-12+3*i,10,-12+3*i,4,"#FFFFFF",1.4) for i in range(3)]
    elif n==4:     # the concert
        c.drawRect(FULL,lg(-50,-100,60,100,"#FF5FB0","#9B3FE0","#3A1B9C")); [pol(c,[(-30+34*i,-110),(-120+70*i+26*math.sin(t*1.7+i),118),(-84+70*i+26*math.sin(t*1.7+i),118)],("#FFE27A","#8BE4FF","#FF9AC2","#B6FF9A")[i%4],.24) for i in range(4)]
        for x,y,r,p in rnd(1941,46,(-98,98),(-96,60),(3,7.5),(0,6.3)): star_(c,x,y,r*(.75+.45*math.sin(t*5+p)),"#FFF3B0",.9)
        for i in range(17): x=-108+13.5*i; h=10+5*abs(math.sin(t*6+i*1.7)); c.drawCircle(x,86-h*.5,8.5,P("#160B40")); ln(c,x-7,92-h*.5,x-9,68-h,"#160B40",5); ln(c,x+7,92-h*.5,x+9,68-h,"#160B40",5); box(c,x-9,88-h*.5,18,40,"#160B40",1,5)
    elif n==5:     # the station
        c.drawRect(FULL,lg(0,-100,0,100,"#DDE7F4","#A9BAD2","#5A6B8C"))
        for j in range(8): [box(c,-112+24*i+(12 if j%2 else 0),-104+14*j,22,12,"#F2F7FF" if (i*3+j)%4 else "#CFE0F2",.9,1.5) for i in range(10)]
        box(c,-110,8,220,9,"#3DBB5E"); box(c,-110,66,220,50,"#39435C"); [box(c,-116+30*i,84,16,6,"#8A95AE") for i in range(8)]; box(c,-110,74,220,4,"#C9D2E4"); box(c,-110,96,220,4,"#C9D2E4"); x=(t*60)%360-230
        for i in range(3): box(c,x+62*i,26,58,46,"#EEF3FA",1,6); box(c,x+62*i,34,58,7,"#3DBB5E"); [box(c,x+62*i+5+18*q,45,13,13,"#2A3350",1,2) for q in range(3)]
    elif n==6:     # the video game
        c.drawRect(FULL,lg(-50,-100,60,100,"#9B6BFF","#6A35DE","#35178C")); [(ln(c,-110,y,110,y,"#C4A6FF",1.5,.25),ln(c,y,-110,y,110,"#C4A6FF",1.5,.25)) for y in range(-100,110,20)]; box(c,-88,20,54,18,"#1B1240",1,5); box(c,-70,2,18,54,"#1B1240",1,5); c.drawCircle(-61,29,6,P("#3A2A78"))
        [(c.drawCircle(x,y+3,11.5,P("#1B1240",.5)),c.drawCircle(x,y,11,P(k)),c.drawCircle(x-3,y-4,3.4,P("#FFFFFF",.6))) for x,y,k in((30,70,"#FF4D6A"),(56,52,"#FFC83D"),(8,52,"#4FE08A"),(33,34,"#4FB4FF"))]; [box(c,-22+14*i,84,10,5,"#1B1240",1,2.5) for i in range(2)]
        for x,y in((-76,-34),(-50,-62)): [box(c,x+4.5*i,y+4.5*j,4.7,4.7,"#FF6F9A") for j,r_ in enumerate(("0110110","1111111","1111111","0111110","0011100","0001000")) for i,q in enumerate(r_) if q=="1"]
    elif n==7:     # Jakarta
        c.drawRect(FULL,lg(0,-100,0,100,"#FFD27A","#F58F5B","#C4486A"))
        for i,(h,k) in enumerate(rnd(1971,12,(60,168),(0,1))):
            x=-106+18*i; box(c,x,104-h,16.5,h,("#3A4A8C","#45589E","#2E3B74")[i%3]); [box(c,x+3+6.5*q,104-h+6+11*j,4.4,5.6,("#FFE08A","#BDEBFF","#FFFFFF")[(i+j+q)%3],.9) for j in range(int(h/11)) for q in range(2) if (i*7+j*5+q*3)%5<3]
        box(c,-110,56,220,60,"#39435C"); [box(c,-116+(36*i+t*-30)%252,84,18,3.5,"#FFE27A") for i in range(7)]
        for i in range(5):       # scooters
            x=(t*52+50*i)%270-135; y=78+20*(i%2); c.drawCircle(x-7,y,4.6,P("#12162E")); c.drawCircle(x+8,y,4.6,P("#12162E")); qd(c,[(x-9,y-4),(x,y-1),(x+7,y-10)],("#FF4D5E","#39D98A","#4FB4F0")[i%3],5); c.drawCircle(x-1,y-16,4.6,P(("#FFC83D","#FF6FB5","#FFFFFF")[i%3])); ln(c,x-2,y-12,x-2,y-5,"#26324E",5.5)
    elif n==8:     # the playground out of blocks
        K=("#FF5A5F","#FFC83D","#4FC36B","#4FA3FF","#B36BFF","#FF8A3C"); [cubeface(c,-108+27*i,-108+27*j,26.4,K[(i*5+j*7+(i*j)%4)%6]) for j in range(8) for i in range(8)]
    elif n==9:     # the biggest channel
        c.drawRect(FULL,rg_(-30,-40,175,"#FFF3B0","#FFC83D","#D98A12")); [pol(c,[(0,0),at(20*i+t*6,160),at(20*i+9+t*6,160)],"#FFFFFF",.16) for i in range(18)]; [star_(c,x,y,r*(.8+.3*math.sin(t*4+x)),"#FFFFFF",.85) for x,y,r in((-72,-30,7),(-40,-74,6),(-84,26,5),(-20,84,6),(70,70,7))]; c.drawRoundRect(skia.Rect.MakeXYWH(-76,18,72,52),13,13,P("#8A5206",.5)); c.drawRoundRect(skia.Rect.MakeXYWH(-76,14,72,52),13,13,lg(-76,14,-4,66,"#FFE88A","#E9A51C")); c.drawRoundRect(skia.Rect.MakeXYWH(-76,14,72,52),13,13,P("#FFF6CC",.9,2.5)); pol(c,[(-51,25),(-51,55),(-24,40)],"#FFFFFF")
    elif n==10:    # the sponge
        c.drawRect(FULL,lg(0,-100,0,100,"#FFE58A","#F4C542","#C98E20"))
        for x,y,r in rnd(2001,42,(-98,98),(-60,98),(4,13)): el(c,x,y,r,r*.82,"#B87E1C"); el(c,x+r*.12,y+r*.16,r*.78,r*.62,"#8E5C12"); el(c,x-r*.2,y+r*.5,r*.5,r*.18,"#FFF0B8",.6)
        c.drawPath(skia.Path().moveTo(-112,-66).quadTo(-50,-52,0,-62).quadTo(56,-72,112,-58).lineTo(112,-120).lineTo(-112,-120).close(),P("#3FA35B")); [ln(c,x,y,x+4*math.cos(w),y+4*math.sin(w),"#2A7A40",1.8) for x,y,w in rnd(2003,90,(-100,100),(-104,-66),(0,6.3))]; [el(c,x,y,rx,ry,"#8A6A2A",.35) for x,y,rx,ry in((-60,50,24,12),(40,74,28,11),(70,10,13,8))]
def behind(c,n,t,say=0.):
    if n==0:
        for w,l in((-64,26),(-50,32),(-36,34),(-22,32),(-8,26)): x,y=at(w,94); pol(c,[(x-9,y+8),(x+9,y+8),(x+x*.16,y-l)],"#FF8A3C")
        x,y=at(26,98); ln(c,x,y+4,x+3*math.sin(t*3),y-30,"#3F6FC9",5); c.drawCircle(x+3*math.sin(t*3),y-34,8,P("#FFD23D"))
    elif n==1:
        x,y=at(-30,92); pol(c,[(x-24,y+14),(x+18,y+14),(x+12,y-52),(x-16,y-52)],"#E8323C"); box(c,x-19,y-62,34,12,"#1B2A5A"); [el(c,x-2-14*q-8*math.sin(t*1.4+q),y-76-20*q,12+6*q,9+5*q,"#FFFFFF",.75-.18*q) for q in range(4)]
        x,y=at(4,94); box(c,x-30,y-34,60,44,"#F4F7FF",1,5); [box(c,x-24+16*i,y-26,11,10,"#4FB4F0",1,2) for i in range(3)]; ln(c,x,y-34,x,y-62,"#9AA4BC",3); pol(c,[(x,y-62),(x+22,y-55+2*math.sin(t*6)),(x,y-47)],"#FFC83D")
        q=skia.Path().moveTo(-118,-10).cubicTo(-148,-50,-96,-64,-112,-92).cubicTo(-122,-118,-84,-128,-74,-96); c.drawPath(q,P("#4FD1FF",1,11)); c.drawPath(q,P("#B9F0FF",1,4)); q=skia.Path().moveTo(-122,10).cubicTo(-160,-30,-128,-70,-136,-100); c.drawPath(q,P("#FF8A3C",1,9))
    elif n==2:
        x,y=at(-20,90); pol(c,[(x-74,y+22),(x+70,y+22),(x+50,y-16),(x-54,y-16)],"#5B3A3A"); box(c,x-22,y-74,44,76,"#F3E4CF"); pol(c,[(x-30,y-72),(x+30,y-72),(x,y-112)],"#3A6FB8"); c.drawCircle(x,y-46,14,P("#FFFFFF")); c.drawCircle(x,y-46,14,P("#26324E",1,3)); ln(c,x,y-46,x+9*math.sin(t),y-46-9*math.cos(t),"#26324E",2.6); ln(c,x,y-46,x,y-38,"#26324E",3); ln(c,x,y-112,x,y-136,"#9AA4BC",3); pol(c,[(x,y-136),(x+24,y-129+3*math.sin(t*5)),(x,y-121)],"#FFC83D")
    elif n==3:
        for w in(-66,-34,26): x,y=at(w,92); ln(c,x,y+8,x+x*.10,y-58,"#9AA4BC",6); X,Y=x+x*.10,y-64; box(c,X-22,Y-13,44,26,"#39435C",1,4); [c.drawCircle(X-14+9.4*i,Y-6+12*j,4.1,P("#FFF6C8")) for i in range(4) for j in range(2)]; c.drawCircle(X,Y,36,P("#FFF6C8",.20))
        [pol(c,[(at(w,98)[0],at(w,98)[1]-30),(at(w,98)[0]+24,at(w,98)[1]-24+4*math.sin(t*6+w)),(at(w,98)[0],at(w,98)[1]-16)],k) or ln(c,at(w,98)[0],at(w,98)[1],at(w,98)[0],at(w,98)[1]-31,"#DDE5F2",3) for w,k in((-50,"#FF8A3C"),(-12,"#39D98A"),(6,"#FF4D5E"))]
    elif n==4:
        for w,sg in((-74,-1),(-50,-1)): x,y=at(w,88); box(c,x-26,y-52,48,74,"#1A1438",1,6); [(c.drawCircle(x-2,Y,r*(1+.07*math.sin(t*12)),P("#4A3F86")),c.drawCircle(x-2,Y,r*.45,P("#12101F"))) for Y,r in((y-32,11),(y-2,17))]
        for w,k in((-26,"#FF5FB0"),(-6,"#FFE27A"),(14,"#4FE6FF")): x,y=at(w,90); u=.5+.5*math.sin(t*4+w); pol(c,[(x-5,y),(x+5,y),(x+34*math.sin(t*1.5+w)+18,y-118),(x+34*math.sin(t*1.5+w)-18,y-118)],k,.30); qd(c,[(x-16,y+6),(x-8+5*math.sin(t*3),y-44-16*u),(x+5,y-60-20*u)],k,11)
    elif n==5:
        x,y=at(-36,92); box(c,x-56,y-62,112,46,"#FFFFFF",1,6); box(c,x-56,y-27,112,9,"#3DBB5E"); cjk(c,"新宿駅",x,y-32,30,"#14233F",1.); ln(c,x-36,y-16,x-36,y+14,"#5A6B8C",6); ln(c,x+36,y-16,x+36,y+10,"#5A6B8C",6)
        x,y=at(10,94); ln(c,x,y+6,x,y-30,"#39435C",6); c.drawCircle(x,y-48,21,P("#FFFFFF")); c.drawCircle(x,y-48,21,P("#14233F",1,4.5)); ln(c,x,y-48,x+12*math.sin(t*2),y-48-12*math.cos(t*2),"#14233F",3.4); ln(c,x,y-48,x-8*math.cos(t*.3),y-48+8*math.sin(t*.3),"#E8323C",3)
    elif n==6:
        x,y=at(-40,92); ln(c,x,y+6,x,y-34,"#1B1240",8); c.drawCircle(x,y-42,16,P("#FF4D6A")); c.drawCircle(x-5,y-47,5,P("#FFFFFF",.6)); [box(c,X,Y+4*math.sin(t*3+X),9,9,k) for X,Y,k in((-104,-86,"#FFC83D"),(-92,-106,"#4FE08A"),(20,-128,"#4FB4FF"),(38,-116,"#FF6F9A"))]
    elif n==7:
        for i,(w,h,bw) in enumerate(((-66,52,20),(-50,84,22),(-34,68,18),(14,74,20),(30,56,18))): x,y=at(w,90); box(c,x-bw/2,y-h,bw,h+16,("#3A4A8C","#45589E","#2E3B74")[i%3]); [box(c,x-bw/2+3+q*(bw-7)/2,y-h+5+10*j,(bw-7)/2-1.6,5,("#FFE08A","#BDEBFF")[(i+j+q)%2],.95) for j in range(int(h/10)) for q in range(2)]
        x,y=at(-12,92); pol(c,[(x-20,y+6),(x+20,y+6),(x+9,y-6),(x-9,y-6)],"#F4F7FF"); pol(c,[(x-8,y-4),(x+8,y-4),(x+3.5,y-96),(x-3.5,y-96)],"#FFFFFF"); pol(c,[(x-15,y-94),(x+15,y-94),(x+9,y-103),(x-9,y-103)],"#E9EEF8"); c.drawPath(skia.Path().moveTo(x-8,y-103).quadTo(x-13,y-118,x+2*math.sin(t*7),y-136).quadTo(x+14,y-116,x+8,y-103).close(),P("#FFC83D")); c.drawPath(skia.Path().moveTo(x-4,y-103).quadTo(x-6,y-113,x+math.sin(t*7),y-123).quadTo(x+7,y-112,x+4,y-103).close(),P("#FF8A3C"))
    elif n==8:
        K=("#FF5A5F","#FFC83D","#4FC36B","#4FA3FF"); [cubeface(c,x-14,y-22-26*j,28,K[(i+j)%4]) for i,w in enumerate((-58,-38)) for x,y in(at(w,90),) for j in range(2+i)]; x,y=at(-12,92); cubeface(c,x-17,y-32,34,"#B36BFF"); cubeface(c,x-13,y-62+4*math.sin(t*4),26,"#FFC83D")
    elif n==9:
        for w,k in((-70,"#FF5FB0"),(-52,"#4FD1FF"),(28,"#4FD1FF"),(44,"#FF5FB0")): x,y=at(w,92); [box(c,x-17,y-9-9*j,34,10,k if j%2 else mixk(k,"#FFFFFF",.35),1,2) for j in range(4)]; box(c,x-5,y-36,10,37,"#FFFFFF",.9)
    elif n==10:
        for i,(w,d,r,ph) in enumerate(rnd(2011,13,(-80,60),(96,150),(7,18),(0,6.3))): x,y=at(w,d); y+=5*math.sin(t*1.4+ph); c.drawCircle(x,y,r,P("#CDEEFF",.35)); c.drawCircle(x,y,r,P("#FFFFFF",.9,2)); c.drawCircle(x-r*.35,y-r*.35,r*.2,P("#FFFFFF",.95))
def front(c,n,t):
    if n==1:       # the captain's cap
        c.save(); c.translate(18,-86); c.rotate(-8); el(c,0,0,46,13,"#0E1B3E"); c.drawPath(skia.Path().moveTo(-50,-16).quadTo(-54,-44,0,-46).quadTo(56,-44,50,-16).quadTo(0,2,-50,-16).close(),P("#FFFFFF")); box(c,-42,-16,84,14,"#163E8C",1,4); star_(c,0,-24,11,"#FFC83D"); c.restore()
    elif n==2:     # the square hat
        c.save(); c.translate(24,-92); c.rotate(-6); pol(c,[(-34,6),(34,6),(30,-12),(-30,-12)],"#1B2342"); pol(c,[(-58,-16),(0,-38),(58,-16),(0,4)],"#28335E"); ln(c,0,-17,46,-10,"#FFC83D",3); ln(c,46,-10,46+4*math.sin(t*3),14,"#FFC83D",4); c.restore()
    elif n==4:     # the microphone
        c.save(); c.translate(-4,70); c.rotate(-32); box(c,-6,0,12,46,"#26263A",1,5); c.drawCircle(0,-4,14,P("#C9D2E4")); [ln(c,-12,-10+6*i,12,-10+6*i,"#7C86AE",1.6) for i in range(3)]; c.restore()
    elif n==6:     # headphones
        c.drawPath(skia.Path().moveTo(-96,-36).cubicTo(-88,-150,96,-150,98,-36),P("#1B1240",1,15)); c.drawPath(skia.Path().moveTo(-96,-36).cubicTo(-88,-150,96,-150,98,-36),P("#4FE08A",1,5)); box(c,-118,-46,28,54,"#1B1240",1,12); box(c,-113,-40,12,42,"#4FE08A",1,6)
    elif n==9: E18_crown(c,t)
def E18_crown(c,t): c.save(); c.translate(20,-92); c.rotate(-7); pol(c,[(-44,6),(-52,-44),(-24,-20),(0,-58),(24,-20),(52,-44),(44,6)],"#FFFFFF"); pol(c,[(-38,2),(-44,-32),(-22,-12),(0,-46),(22,-12),(44,-32),(38,2)],"#4FD1FF"); [c.drawCircle(x,y,6,P("#FF5FB0")) for x,y in((-52,-46),(0,-60),(52,-46))]; box(c,-46,-2,92,12,"#FFFFFF",1,4); c.restore()
LOOKS={0:dict(big=1.35,cute=1),1:dict(),2:dict(lash=1),3:dict(brow=.35),4:dict(shade=1),5:dict(lid=.30),6:dict(big=1.15),7:dict(brow=.55),8:dict(big=1.1),9:dict(lid=.22,brow=.25),10:dict(big=1.3,cute=1)}
E18.skin,E18.behind,E18.front,E18.LOOKS=skin,behind,front,LOOKS      # thing() of x18 draws the new crowds
if __name__=="__main__":
    q=surf(1920,1300); c=q.getCanvas(); c.clear(C4("#3E6FB8")); t=float(sys.argv[1]) if len(sys.argv)>1 else 1.3
    for n in range(11): x=165+318*(n%6); y=330+640*(n//6); thing(c,n,x,y-130,100,t,0.); thing(c,n,x,y+160,100,t,1.)
    q.makeImageSnapshot().save(os.environ["WORK"]+"/x19/eaters.png",skia.kPNG); print("ok")
