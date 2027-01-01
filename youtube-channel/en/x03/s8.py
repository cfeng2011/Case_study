"""the prize-giving: light, the couch, the Parker Solar Probe; the others cheer"""
from track import *
def build():
    global L_,CO,PP,CR
    sky(); w=mat("pod","#F4F7FB",.5,coat=.3); [box("p%d"%i,(x,0,h/2),(3.0,2.2,h),w,.08) for i,(x,h) in enumerate(((0,1.9),(-3.05,1.25),(3.05,.75)))]; [box("pt%d"%i,(x,0,h),(3.0,2.2,.10),mat("pm"+c,c,.35,metal=.4,coat=.4),.04) for i,(x,h,c) in enumerate(((0,1.9,"#FFC42E"),(-3.05,1.25,"#D5DCE6"),(3.05,.75,"#D98A4E")))]
    L_=Star("light","#FFFFFF","#FFF0A8",power=1.9); CO=Couch(); PP=ALL["parker"](); md=mat("silver","#D5DCE6",.2,metal=.8); CO.md=cyl("md",.13,.04,md); CO.md.rotation_euler=(PI/2,0,0); trees([(-12,11,1.3),(-8.5,13,1.5),(9,12,1.4),(12.5,11,1.2),(-5,15,1.4),(5,15.5,1.5),(16,14,1.5),(-16,13,1.5)])
    CR=[(new(k),x,y,q) for k,x,y,q in(("snail",-5.5,-.9,1.),("tortoise",-6.2,1.5,1.),("sahara",-7.1,-.2,1.),("pink",-5.4,3.2,1.),("sound",-7.7,3.0,1.),("cat",5.7,-.9,1.),("bolt",6.8,-.1,1.),("cheetah",7.6,2.0,1.),("moon",5.9,3.4,1.),("shuttle",8.3,-.8,1.))]
def pose(t):
    a=SH["s8"][0]; L_.pose(t,(0,-.1,2.0+.62+.06*math.sin(t*2)),.60,(0,-.1),1.); L_.set("#FFFFFF","#FFE27A",1.7,t*.4); c2=t>AT["i1"]+.9; yl=(0,0) if c2 else (.3,-.1); CO.pose(t,-3.05,-.1,1.30,look=yl,mood=1.,eat=True,fly=a+.5 if t>a+.5 else None); q=CO.y.at; CO.md.location=(q[0]+.0,q[1]-.43,q[2]-.30); PP.pose(t,3.9,0,.80,0,mood=.3,look=(-.9,.2))
    for i,(r,x,y,k) in enumerate(CR): r.pose(t,x,y,max(0,math.sin(t*7+i*1.3))*.28*(t<a+3.5 or t>AT["i3"]),0,mood=1.,look=(.8 if x<0 else -.8,.2))
    C=[(0,(0,0,1.75),15.6,11,0,.010),(AT["i1"]-.15,(-3.05,0,2.20),6.0,7,4,.008),(AT["i2"]-.15,(0,0,1.75),15.4,11,0,.004),(AT["i3"]-.15,(-1.5,0,2.35),9.6,8,2,.004)]
    for nme,p in dict(p1=(0,-1.1,.95),p2=(-3.05,-1.1,.62),p3=(3.05,-1.1,.37),yel=(-3.2,0,3.55),li=(0,0,3.6)).items(): anchor(nme,p)
    cam(t,C)
if __name__=="__main__": build(); run(pose)
