"""x19, the eleven places where the crowds live: two layers that move at different speeds, each drawn once and then only shifted. draw(c,n,off,t): n = place, off = how far the camera has gone (points)"""
from eaters19 import *
sys.path.append(X18_); import lands18 as L18; sys.path.remove(X18_)
hills,cloud,towers,pol_=L18.hills,L18.cloud,L18.towers,pol
G=812.; WT=2400
SKY=[("#5FB8F2","#BFE6FF","#FFF1D6"),("#3FA9F0","#9ADBFF","#E6F8FF"),("#F6E9CF","#F1DDB8","#E3C796"),("#173A86","#3E73D6","#9CC9FF"),("#120A3A","#5A1F8C","#FF6FA0"),("#2B2F72","#C2628F","#FFC08A"),("#3A1E8C","#7A3FE0","#F08AE8"),("#FF9C5A","#FFC98A","#FFE9C2"),("#49C2F2","#A5E8FF","#FFFBE0"),("#2A0E4E","#7A1F7A","#F2A03C"),("#DDF1F4","#CBE7EC","#B3D8E0")]
FLOOR=[("#E9DCC2","#B59C74"),("#C98F52","#7E5228"),("#C08A52","#7A4E26"),("#4FBF5C","#257C38"),("#E8C98C","#A8814A"),("#6C7690","#363D55"),("#5FD06A","#2B8C48"),("#5A6178","#2F3448"),("#8ADF6B","#3FA04A"),("#6A2C9E","#2E1052"),("#F4F7FA","#A9BCC8")]
def bldg(c,x,y,w,h,col,win,k=0,g=17):
    box(c,x-w/2,y-h,w,h,col); [box(c,x-w/2+7+13*p,y-h+10+g*j,7,9,win[(k+j+p)%len(win)],.9) for j in range(int((h-10)/g)) for p in range(int((w-12)/13)) if (k*7+j*5+p*3)%5<3]
def palm19(c,x,y,h,lean=0.,col="#2FA04A",trunk="#8A5A2C"):
    X,Y=x+lean*h,y-h; qd(c,[(x,y),(x+lean*h*.2,y-h*.6),(X,Y)],trunk,h*.075); [c.drawPath(skia.Path().moveTo(X,Y).quadTo(X+h*.30*math.cos(a_),Y-h*.16+h*.10*math.sin(a_),X+h*.50*math.cos(a_),Y+h*.12+h*.26*math.sin(a_)),P(col if i%2 else mixk(col,"#0B3A20",.25),1,h*.07)) for i,a_ in enumerate((-.25,.45,1.1,2.0,2.7,3.4))]; [c.drawCircle(X+d*h*.05,Y+h*.05,h*.035,P("#7A4A26")) for d in(-1,1)]
def sakura(c,x,y,h,k=0):
    qd(c,[(x,y),(x-h*.05,y-h*.35),(x+h*.03,y-h*.62)],"#5B3A3A",h*.07); qd(c,[(x,y-h*.35),(x+h*.12,y-h*.5),(x+h*.2,y-h*.62)],"#5B3A3A",h*.04); [c.drawCircle(x+X*h,y-Y*h,r*h,P(("#FFB3D1","#FFC7DE","#FF9CC4","#FFD9E8")[(i+k)%4])) for i,(X,Y,r) in enumerate(((-.22,.62,.17),(.20,.66,.18),(0,.60,.18),(-.10,.80,.17),(.12,.84,.16),(.28,.78,.12),(-.28,.76,.12),(.02,.93,.11)))]
def heads(c,k,y,n,cols_,r0=12,r1=19,arms=.4):
    """people in a row, seen from behind"""
    for i,(dx,q,z) in enumerate(rnd(k,n,(-.3,.3),(0,1),(0,1))):
        x=(i+.5+dx)*WT/n; r=r0+(r1-r0)*q; Y=y-r*1.2*z; col=cols_[i%len(cols_)]; box(c,x-r*1.25,Y,r*2.5,90,col,1,r*.9); c.drawCircle(x,Y-r*.45,r,P(mixk(col,"#1A0E20",.35)))
        if z<arms: [ln(c,x+sg*r*1.1,Y+r*.6,x+sg*r*1.35,Y-r*2.2,col,r*.5) for sg in(-1,1)]
def deep(c,n):      # what stands far away
    if n==0:        # a square with columns and a dome
        for x0 in(600,1800):
            box(c,x0-330,560,660,262,"#EFE3CC"); box(c,x0-350,545,700,24,"#FFF6E4"); box(c,x0-120,470,240,86,"#F4EAD6"); [box(c,x0-112+28*i,480,12,70,"#D9C8A6") for i in range(8)]; c.drawArc(skia.Rect.MakeLTRB(x0-118,330,x0+118,610),180,180,True,lg(x0-118,0,x0+118,0,"#9CC3D6","#6F9DB8")); [qd(c,[(x0+d,468),(x0+d*.8,390),(x0+d*.12,334)],"#D9EAF2",3) for d in(-90,-45,0,45,90)]; box(c,x0-15,300,30,40,"#F4EAD6"); ln(c,x0,300,x0,262,"#D9B64A",5); ln(c,x0-13,275,x0+13,275,"#D9B64A",5); pol(c,[(x0-170,545),(x0+170,545),(x0,490)],"#F7EEDC"); [box(c,x0-300+60*i,590,22,232,"#FFFaf0" if i%1 else "#FFF8EA") for i in range(11)]
        for x in range(0,WT,48): 400<x%1200<800 or (box(c,x+8,640,20,182,"#E4D6B8"),box(c,x,628,48,16,"#F1E6CE"))
    elif n==1: [c.drawPath(skia.Path().moveTo(x-w,762).quadTo(x-w*.4,762-h,x,762-h).quadTo(x+w*.5,762-h*.9,x+w,762).close(),P(k)) for x,w,h,k in((400,300,170,"#6CC58A"),(1040,210,110,"#7FD09A"),(1750,360,210,"#5DB97E"),(2200,160,80,"#7FD09A"))]; box(c,0,752,WT,90,"#1E7FC2"); [el(c,x,y,w,3,"#BDEBFF",.6) for x,y,w in rnd(1101,60,(0,WT),(760,808),(10,44))]; [(pol(c,[(x-46,748),(x+46,748),(x+30,768),(x-30,768)],"#FFFFFF"),pol(c,[(x-4,742),(x-4,650),(x+44,742)],"#FF7C5C"),pol(c,[(x-10,742),(x-10,668),(x-44,742)],"#FFFFFF")) for x in(760,1420,2020)]
    elif n==2:      # a classroom
        box(c,0,690,WT,140,"#C99A5E"); box(c,0,684,WT,12,"#A87840")
        for x0 in(0,1200):
            box(c,x0+80,200,660,390,"#9A6A3A",1,10); box(c,x0+98,218,624,354,"#1F6B4F",1,4); box(c,x0+120,574,300,12,"#7A4E26",1,4)
            for (s_,x,y,z) in((("1 + 1 = 3 ?",240,300,46),("A B C D E F G",420,390,52),("7 x 8 = 56",560,310,44),("SILENCE!",300,500,60)) if x0==0 else (("E = mc²",260,310,52),("3.14159...",540,310,44),("WHO IS",290,420,50),("MISSING?",330,500,62))): text(c,s_,x0+x,y,z,"#F2FFF6",.85,700)
            text(c,"?" if x0 else "!",x0+640,520,110,"#FFE27A",.9,900)
            X=x0+960; box(c,X-130,210,260,330,"#FFFFFF",1,8); c.drawRect(skia.Rect.MakeLTRB(X-116,224,X+116,526),lg(0,224,0,526,"#8FD8FF","#E3F6FF")); el(c,X-40,300,50,18,"#FFFFFF"); el(c,X+50,350,44,15,"#FFFFFF"); [tree(c,X+d,526,130) for d in(-60,40)]; ln(c,X,224,X,526,"#FFFFFF",10); ln(c,X-116,375,X+116,375,"#FFFFFF",10)
    elif n==3:      # the stands, full of people
        for j in range(4): yb=430+96*j; box(c,0,yb,WT,100,("#C9413E","#E0A11E","#2F7FC4","#DDE5F2")[j]); box(c,0,yb,WT,8,"#FFFFFF",.35)
        for x,y,q in rnd(1301,1500,(0,WT),(436,800),(0,1)): c.drawCircle(x,y,7.5,P(("#FFFFFF","#FFE27A","#FF9AC2","#8BE4FF","#2B2B55","#FFB27A","#7CE08A")[int(q*7)])); box(c,x-7,y+6,14,12,("#FFFFFF","#FFE27A","#FF9AC2","#8BE4FF","#2B2B55","#FFB27A","#7CE08A")[int(q*49)%7],1,4)
        c.drawRect(skia.Rect.MakeLTRB(0,380,WT,432),P("#0F2250")); [ln(c,x,432,x,250,"#8A95B5",12) for x in(240,1040,1840)]; [(box(c,x-90,190,180,84,"#26345E",1,10),[c.drawCircle(x-66+33*i,212+40*j,13,P("#FFF9DA")) for i in range(5) for j in range(2)],c.drawCircle(x,232,170,P("#FFF9DA",.13))) for x in(240,1040,1840)]
    elif n==4:      # the beach of Rio at night
        c.drawCircle(1900,190,70,P("#FFF1C8")); c.drawCircle(1900,190,120,P("#FFF1C8",.14)); c.drawPath(skia.Path().moveTo(160,770).quadTo(230,470,330,440).quadTo(420,450,470,620).quadTo(540,660,640,770).close(),P("#2A1456")); c.drawPath(skia.Path().moveTo(1180,770).quadTo(1400,600,1640,690).quadTo(1760,560,1900,640).quadTo(2100,690,2340,770).close(),P("#2A1456")); box(c,0,756,WT,80,"#1E1A5E"); [el(c,x,y,w,2.5,"#FF9AC2",.5) for x,y,w in rnd(1401,50,(0,WT),(762,800),(8,40))]
        for x0 in(900,2100): box(c,x0-250,330,500,20,"#3A3F66"); [ln(c,x0+sg*240,330,x0+sg*240,790,"#3A3F66",16) for sg in(-1,1)]; [ln(c,x0+sg*240-8,y,x0+sg*240+8,y+28,"#5A608E",3) for sg in(-1,1) for y in range(340,780,28)]; box(c,x0-200,400,400,230,"#5A1FD0",1,8); c.drawRect(skia.Rect.MakeLTRB(x0-190,410,x0+190,620),lg(x0-190,410,x0+190,620,"#FF5FB0","#FFC83D","#4FE6FF")); [star_(c,x0-120+80*i,520+24*(i%2),34,"#FFFFFF",.9) for i in range(4)]; box(c,x0-270,700,540,60,"#1B1240"); [c.drawCircle(x0-220+63*i,352,13,P("#FFF6C8")) for i in range(8)]
    elif n==5:      # Tokyo in the evening
        pol(c,[(420,770),(880,330),(960,330),(1420,770)],"#6A5C9C"); pol(c,[(760,445),(880,330),(960,330),(1085,449),(1030,430),(985,470),(925,425),(870,475),(820,432)],"#FFF3F6"); towers(c,1501,770,70,230,54,104,"#4A3F78",("#FFD08A","#FFE6B8"),1)
        x=1830; pol(c,[(x-70,770),(x-10,420),(x+10,420),(x+70,770),(x+44,770),(x,520),(x-44,770)],"#F2603C"); box(c,x-26,560,52,18,"#FFFFFF"); box(c,x-44,660,88,16,"#FFFFFF"); ln(c,x,420,x,330,"#FFFFFF",6)
        for j in range(4): w=150-22*j; y=770-88*j; box(c,2150-w*.5+14,y-74,w-28,74,"#B5433A"); pol(c,[(2150-w*.78,y-66),(2150-w*.5,y-96),(2150+w*.5,y-96),(2150+w*.78,y-66)],"#2F2A4E")
        ln(c,2150,420,2150,360,"#2F2A4E",7)
    elif n==6:      # a world of small squares
        q=30
        for i in range(WT//q): h=int(5+3.2*math.sin(i*2*PI/20)+2.2*math.sin(i*2*PI/80*3+1)); [box(c,i*q,G-(j+1)*q,q,q,"#5B33C0" if j<h-1 else "#8C5BF0") for j in range(max(1,h))]
        for x0,y0 in((210,250),(900,190),(1500,300),(2050,210)): [box(c,x0+18*i,y0+18*j,18,18,"#FFFFFF",.85) for j,r_ in enumerate(("0011100000","0111111100","1111111111","1111111111")) for i,z in enumerate(r_) if z=="1"]
        for x0,y0,k in((620,300,"#FFC83D"),(1230,250,"#FF6F9A"),(1830,330,"#4FE08A")): [box(c,x0+15*i,y0+15*j,15,15,k) for j,r_ in enumerate(("0110110","1111111","1111111","0111110","0011100","0001000")) for i,z in enumerate(r_) if z=="1"]
    elif n==7:      # Jakarta
        towers(c,1701,770,120,400,60,120,"#C2697A",("#FFE9C2","#FFD08A"),1); [bldg(c,x,770,w,h,k,("#FFE9C2","#BDEBFF"),i) for i,(x,w,h,k) in enumerate(((300,110,470,"#8C4A78"),(560,90,380,"#7A4470"),(1500,120,520,"#8C4A78"),(1760,96,410,"#7A4470"),(2120,110,460,"#8C4A78")))]; x=1020; pol(c,[(x-120,770),(x+120,770),(x+60,700),(x-60,700)],"#FFF3E2"); pol(c,[(x-24,702),(x+24,702),(x+11,380),(x-11,380)],"#FFFFFF"); pol(c,[(x-46,384),(x+46,384),(x+28,356),(x-28,356)],"#F7E6D0"); c.drawPath(skia.Path().moveTo(x-25,356).quadTo(x-40,310,x+4,250).quadTo(x+42,314,x+25,356).close(),P("#FFC83D"))
    elif n==8:      # the playground
        for j,k in enumerate(("#FF5A5F","#FF8A3C","#FFC83D","#4FC36B","#4FA3FF","#B36BFF")): [c.drawArc(skia.Rect.MakeLTRB(x0-520+26*j,300+26*j,x0+520-26*j,1340-26*j),180,180,False,P(k,.55,27)) for x0 in(700,)]
        hills(c,1801,740,34,"#7CD66E",1,2,8); K=("#FF5A5F","#FFC83D","#4FC36B","#4FA3FF","#B36BFF","#FF8A3C")
        for x0,cols_,hs in((1420,5,(3,5,7,6,4)),(2060,4,(2,4,3,5)),(140,3,(4,2,3))): [cubeface(c,x0+52*i,760-52*(j+1),52,K[(i*2+j)%6]) for i in range(cols_) for j in range(hs[i])]
    elif n==9:      # the studio
        for i in range(8): x=150+300*i; pol(c,[(x-10,-10),(x+10,-10),(x+190,830),(x-190,830)],("#FF7CC8","#FFD45E","#7CE8FF")[i%3],.10)
        for i in range(12):
            x=100+200*i; y=300+150*(i%2); box(c,x-84,y-52,168,104,"#120726",1,10); c.drawRect(skia.Rect.MakeLTRB(x-76,y-44,x+76,y+44),lg(x-76,y-44,x+76,y+44,*(("#FF5FB0","#FFC83D"),("#4FD1FF","#7A3FE0"),("#4FE08A","#1E7FC2"),("#FF8A3C","#C2261E"))[i%4])); pol(c,[(x-16,y-20),(x-16,y+20),(x+22,y)],"#FFFFFF",.92); box(c,x-60,y+34,120,5,"#FFFFFF",.5,2); box(c,x-60,y+34,50+6*(i%8),5,"#FF3B4E",1,2)
        box(c,0,700,WT,130,"#3C1166"); [c.drawCircle(20+40*i,712,8,P(("#FFF3B0","#FF9AC2")[i%2])) for i in range(60)]
    elif n==10:     # the kitchen
        for j in range(14):
            for i in range(41): box(c,-10+60*i+(0 if j%2 else 30)-(30 if j%2 else 0),40+56*j,57,53,("#F4FBFC","#E9F5F7","#DFF0F3","#F4FBFC")[(i%40*3+j*5)%4],1,4)
        for x0 in(260,1460): box(c,x0,90,420,330,"#FFFFFF",1,10); c.drawRect(skia.Rect.MakeLTRB(x0+16,106,x0+404,404),lg(0,106,0,404,"#7CCBF5","#D9F3FF")); el(c,x0+110,190,64,20,"#FFFFFF"); el(c,x0+300,250,56,18,"#FFFFFF"); c.drawPath(skia.Path().moveTo(x0+16,404).quadTo(x0+140,330,x0+240,380).quadTo(x0+330,410,x0+404,350).lineTo(x0+404,404).close(),P("#6CC58A")); ln(c,x0+210,106,x0+210,404,"#FFFFFF",12); [c.drawPath(skia.Path().moveTo(x0+sg,80).lineTo(x0+sg+(110 if sg<200 else -110),80).quadTo(x0+sg+(80 if sg<200 else -80),240,x0+sg,420).close(),P("#FF8A7A")) for sg in(-14,434)]
        for x0 in(820,2020): box(c,x0,150,520 if x0==820 else 360,170,"#E9B872",1,8); box(c,x0,150,520 if x0==820 else 360,14,"#C98F4E"); [c.drawCircle(x0+70+95*i,262,38,P(k)) or c.drawCircle(x0+70+95*i,262,25,P("#FFFFFF",.55)) for i,k in enumerate(("#4FA3FF","#FFC83D","#FF7C8E","#4FC36B","#B36BFF")[:5 if x0==820 else 3])]
def close_(c,n):    # what stands nearer
    if n==0: [(ln(c,x,812,x,742,"#5B5346",8),c.drawCircle(x,732,14,P("#FFF1B8")),c.drawCircle(x,732,30,P("#FFF1B8",.25))) for x in range(150,WT,400)]; [(el(c,x,794,13,9,"#B9C2D2"),c.drawCircle(x+11,783,6,P("#9AA6BC")),pol(c,[(x+16,782),(x+24,784),(x+16,786)],"#F2A03C"),ln(c,x-2,802,x-2,811,"#E0664A",2.5)) for x,_ in rnd(1003,16,(0,WT),(0,1))]; [(box(c,x-34,770,68,42,"#C98F6A",1,6),tree(c,x,778,120,0,"#4FA35C")) for x in range(350,WT,600)]
    elif n==1: [palm19(c,x,812,h,l,"#2FA05A") for x,h,l in((180,270,.16),(330,210,-.12),(1290,290,-.14),(1950,250,.14),(2120,200,.1))]; [(box(c,x-9,756,18,60,"#6B4424",1,4),el(c,x,756,13,5,"#8A5E36")) for x in range(60,WT,240)]; [qd(c,[(x,764),(x+120,800),(x+240,764)],"#E9DDBE",5) for x in range(60,WT,240)]; [(c.drawCircle(x,742,26,P("#FF5A4A",1,15)),[c.drawArc(skia.Rect.MakeLTRB(x-26,716,x+26,768),45+90*i-14,28,False,P("#FFFFFF",1,15)) for i in range(4)]) for x in(760,1660)]
    elif n==2:
        for i in range(10): x=120+240*i; box(c,x-84,736,168,15,"#E8B36A",1,5); [ln(c,x+sg*72,750,x+sg*78,812,"#7C86A0",8) for sg in(-1,1)]; (i%3==0 and [box(c,x-50,724-12*j,70,12,("#FF6F5E","#4FA3FF","#FFC83D")[j],1,3) for j in range(3)]); i%3==1 and (c.drawCircle(x,708,26,P("#4FB4F0")),el(c,x-6,700,12,9,"#6CC55A"),el(c,x+9,716,9,7,"#6CC55A"),qd(c,[(x-10,736),(x,728),(x+10,736)],"#8A5A2C",6)); i%3==2 and (c.drawCircle(x-20,722,14,P("#E8323C")),qd(c,[(x-20,710),(x-18,702),(x-12,700)],"#5B3A1E",3),box(c,x+6,716,50,7,"#FFC83D",1,3),pol(c,[(x+56,716),(x+66,719.5),(x+56,723)],"#F4D9B8"))
    elif n==3: box(c,0,770,WT,44,"#0F2A66"); [text(c,("GO! GO! GO!","EAT! EAT!","GUT VS MATH","HUNGRY?")[i%4],150+300*i,803,30,("#FFE27A","#FFFFFF","#8BE4FF","#FF9AC2")[i%4],1,900) for i in range(8)]
    elif n==4: heads(c,1421,764,46,("#0E0830","#150C3C","#1B1048"),15,23,.55); [palm19(c,x,812,h,l,"#0E0830","#0E0830") for x,h,l in((60,430,.12),(1210,400,-.10),(2330,380,-.1))]
    elif n==5: [sakura(c,x,812,h,i) for i,(x,h) in enumerate(((120,250),(520,210),(1010,260),(1480,220),(1900,250),(2280,210)))]; [(box(c,x-4,690,8,122,"#3A4258"),box(c,x-70,668,140,46,"#FFFFFF",1,6),box(c,x-70,702,140,9,"#3DBB5E"),cjk(c,"新宿",x,698,30,"#14233F",1.)) for x in(320,1250,2090)]
    elif n==6:
        q=24
        for x0 in range(60,WT,300): [box(c,x0+q*i,G-q*(7-j),q,q,("#3FBF6A","#2F9A52","#8A5A2C")[int(z)-1]) for j,r_ in enumerate(("0011100","0111110","1121121","0111110","0003000","0003000","0003000")) for i,z in enumerate(r_) if z!="0"]; [box(c,x0+210+20*(i%2),G-20*(j+1),20,20,("#FFC83D","#FFE27A")[(i+j)%2]) for i in range(2) for j in range(2)]
    elif n==7:
        box(c,0,690,WT,26,"#7C6A86"); box(c,0,682,WT,9,"#9A88A4"); [box(c,x,716,26,100,"#6A5A76") for x in range(80,WT,240)]
        for i,(dx,q) in enumerate(rnd(1723,20,(-.15,.15),(0,1))): x=(i+.5+dx)*WT/20; k=("#FF5A5F","#FFC83D","#4FA3FF","#FFFFFF","#4FC36B")[i%5]; box(c,x-32,658,64,20,k,1,7); box(c,x-18,644,36,18,mixk(k,"#FFFFFF",.25),1,7); box(c,x-13,648,26,10,"#26324E",1,3); [c.drawCircle(x+d,680,7,P("#1B1F33")) for d in(-19,19)]
        [palm19(c,x,812,h,l,"#2F8F4A") for x,h,l in((200,190,.1),(680,170,-.1),(1180,200,.08),(1660,180,-.1),(2190,190,.1))]
    elif n==8:
        for x0 in(260,1460): [ln(c,x0+sg*110,812,x0+sg*80,600,"#E8414F",11) for sg in(-1,1)]; ln(c,x0-90,602,x0+90,602,"#E8414F",11); [(ln(c,x0+d,606,x0+d+10,742,"#5A6178",4),) for d in(-50,-10,20,60)]; box(c,x0-44,740,58,9,"#FFC83D",1,4); box(c,x0+26,740,58,9,"#4FA3FF",1,4)
        for x0 in(760,1960): [ln(c,x0+d,812,x0+d,640,"#4FA3FF",10) for d in(-30,30)]; [ln(c,x0-30,y,x0+30,y,"#4FA3FF",8) for y in range(660,812,34)]; box(c,x0-44,628,96,14,"#FFC83D",1,5); c.drawPath(skia.Path().moveTo(x0+46,640).quadTo(x0+130,660,x0+170,760).quadTo(x0+190,806,x0+250,800),P("#FF5A5F",1,26)); c.drawPath(skia.Path().moveTo(x0+46,640).quadTo(x0+130,660,x0+170,760).quadTo(x0+190,806,x0+250,800),P("#FF9A8E",1,10))
    elif n==9: [(ln(c,x,812,x,690,"#1B0A30",9),[ln(c,x,770,x+d,812,"#1B0A30",7) for d in(-40,40)],box(c,x-46,640,80,56,"#1B0A30",1,8),c.drawCircle(x+42,668,20,P("#1B0A30")),c.drawCircle(x+42,668,11,P("#4FD1FF")),c.drawCircle(x-34,652,5,P("#FF3B4E"))) for x in(220,1020,1820)]; [(ln(c,x,812,x,600,"#1B0A30",7),c.drawCircle(x,560,46,P("#1B0A30",1,18)),c.drawCircle(x,560,46,P("#FFFDF0",1,9)),c.drawCircle(x,560,84,P("#FFF6D0",.14))) for x in(620,1420,2220)]
    elif n==10:
        for x0 in(420,1620): box(c,x0-170,770,340,46,"#C9D4DC",1,8); qd(c,[(x0+40,772),(x0+40,620),(x0-20,610),(x0-60,612),(x0-64,660)],"#9FB0BC",20); qd(c,[(x0+36,772),(x0+36,626),(x0-20,616)],"#EAF2F6",5); box(c,x0+70,744,26,28,"#9FB0BC",1,5); [el(c,x0-120+34*i,770-5*(i%3),22,15,"#FFFFFF",.95) for i in range(7)]
        for x0 in(1000,2200): [el(c,x0,806-13*j,78,10,("#FFFFFF","#DCEBF4")[j%2]) for j in range(6)]; box(c,x0+110,732,62,80,"#FF8A7A",1,10); c.drawArc(skia.Rect.MakeLTRB(x0+154,748,x0+200,796),-90,180,False,P("#FF8A7A",1,10)); box(c,x0-210,700,44,112,"#4FC36B",1,12); box(c,x0-199,676,22,28,"#FFFFFF",1,5); box(c,x0-206,736,36,34,"#FFFFFF",.9,4)
_LY19={}
def lay(n,k):
    """layer k of place n at the size of the film"""
    if (n,k) in _LY19: _LY19[n,k]=_LY19.pop((n,k)); return _LY19[n,k]
    s_=surf(WT,int(G)+40); g=s_.getCanvas(); g.clear(skia.ColorTRANSPARENT); (deep if k==0 else close_)(g,n); _LY19[n,k]=s_.makeImageSnapshot()
    while len(_LY19)>5: _LY19.pop(next(iter(_LY19)))
    return _LY19[n,k]
def draw(c,n,off,t,a=1.):
    """sky, things in the sky, two layers, the ground"""
    c.drawRect(skia.Rect.MakeLTRB(0,0,1920,G),lg(0,0,0,G,*SKY[n]))
    if n in(0,1,7,8): [cloud(c,(x-off*.05-t*9)%2400-240,y,s_,.9 if n!=7 else .55,"#FFFFFF") for x,y,s_ in rnd(1501+n,6,(0,2400),(60,300),(.7,1.4))]
    if n==1: [qd(c,[(X-20,Y-7-6*f),(X-9,Y-9),(X,Y),(X+9,Y-9),(X+20,Y-7-6*f)],"#FFFFFF",4.5) for X,Y,f in [((x+t*46*v)%2100-90,y+14*math.sin(t*1.3+x),math.sin(t*9+x)) for x,y,v in rnd(1511,7,(0,2100),(90,420),(.7,1.3))]]
    if n in(4,5): [c.drawCircle(x,y,r*(1+.4*math.sin(t*3+x)),P("#FFFFFF",.75)) for x,y,r in rnd(1513,80,(0,1920),(0,360),(.8,2.4))]
    if n==4: [pol(c,[(x,G),(x+10,G),(x+10+620*math.sin(w+.05),G-1000),(x+620*math.sin(w-.05),G-1000)],("#FF7CC8","#7CE8FF","#FFD45E")[i%3],.16) for i,(x,w) in enumerate([(260+350*i,.55*math.sin(t*.8+i*1.3)) for i in range(5)])]
    if n==8: [(c.drawCircle(X,Y,26,P(k)),c.drawCircle(X-8,Y-9,7,P("#FFFFFF",.6)),ln(c,X,Y+27,X+5*math.sin(t*2+X),Y+92,"#FFFFFF",2.5)) for X,Y,k in [((x-off*.07)%2000-40,(y-t*26)%760-60,("#FF5A5F","#FFC83D","#4FA3FF","#B36BFF")[i%4]) for i,(x,y) in enumerate(rnd(1517,9,(0,2000),(0,760)))]]
    for k,f in((0,.12),(1,.34)): im=lay(n,k); x=-((off*f)%WT); c.drawImage(im,x,0,SP); x+WT<1920 and c.drawImage(im,x+WT,0,SP)
    if n==5:
        for x,y,v in rnd(1523,34,(0,2000),(0,G),(.6,1.3)): c.save(); c.translate((x-t*60*v-off*.3)%2000-40,(y+t*46*v)%(G+20)-10); c.rotate(t*80*v+x); el(c,0,0,7,4,"#FFC7DE",.95); c.restore()
    if n==9:
        for x,y,v in rnd(1529,60,(0,1960),(0,G),(.5,1.2)): c.save(); c.translate((x+30*math.sin(t+y)-off*.2)%1960-20,(y+t*110*v)%(G+30)-15); c.rotate(t*200*v+x); box(c,-6,-3.5,12,7,("#FFC83D","#FF5FB0","#4FD1FF","#FFFFFF")[int(x)%4],.9,1.5); c.restore()
    if n==10: [(c.drawCircle(X,Y,r,P("#FFFFFF",.35)),c.drawCircle(X,Y,r,P("#FFFFFF",.9,2)),c.drawCircle(X-r*.35,Y-r*.35,r*.2,P("#FFFFFF",.95))) for X,Y,r in [((x+16*math.sin(t*.9+y)-off*.3)%1960-20,(y-t*34*v)%(G+60)-30,r) for x,y,v,r in rnd(1531,22,(0,1960),(0,G),(.5,1.3),(6,19))]]
    u,d=FLOOR[n]; c.drawRect(skia.Rect.MakeLTRB(0,G,1920,1080),lg(0,G,0,G+120,u,d)); c.drawRect(skia.Rect.MakeLTRB(0,G,1920,G+4),P("#FFFFFF",.45)); [box(c,(x-off)%2000-40,G+9+y,w,5,d,.5,2.5) for x,y,w in rnd(521,30,(0,2000),(0,14),(18,60))]
if __name__=="__main__":
    q=surf(1920,1300); c=q.getCanvas(); c.clear(0)
    for n in range(11): c.save(); c.translate(6+478*(n%4),6+430*(n//4)); c.scale(.245,.245*1.55); c.clipRect(skia.Rect.MakeLTRB(0,0,1920,1080)); draw(c,n,300.,1.); c.restore()
    q.makeImageSnapshot().save(os.environ["WORK"]+"/x19/lands.png",skia.kPNG); print("ok")
