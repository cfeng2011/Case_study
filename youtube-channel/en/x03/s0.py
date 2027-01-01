"""the start: the camera runs along all the racers, four of them close up, the couch, and everybody together for the question"""
from track import *
LINE=[("snail",-10.2,0),("tortoise",-8.2,0),("sahara",-6.1,0),("pink",-4.3,0),("bolt",-2.7,0),("cat",-1.3,0),("cheetah",1.3,0),("car",4.1,0),("f1",7.2,0),("falcon",-9.3,2.4),("shuttle",-7.2,2.4),("sound",-5.1,2.4),("bullet",-3.1,2.4),("jet",-.3,2.4),("moon",2.0,2.4),("sr71",4.6,2.4),("iss",7.4,2.4),("apollo",10.0,2.4),("voyager",12.3,2.4),("parker",14.6,2.4)]
UP=dict(falcon=1.0,shuttle=1.15,sound=1.1,bullet=1.05,jet=1.0,moon=1.15,sr71=1.05,iss=.85,apollo=.95,voyager=.95,parker=1.0)
PHOTO=dict(snail=(-5.3,-.4,0),tortoise=(-3.6,-.5,0),sahara=(-2.1,-.3,0),cat=(2.1,-.6,0),bolt=(3.4,-.4,0),pink=(4.7,-.4,0),car=(-4.4,1.7,0),f1=(4.6,1.7,0),cheetah=(-1.5,1.6,.0),bullet=(-5.7,2.2,1.55),shuttle=(-3.6,2.2,1.65),falcon=(2.3,2.2,1.6),sound=(1.3,1.5,.35),sr71=(5.4,2.2,1.55),jet=(-1.1,2.6,2.0),moon=(-5.6,2.6,2.85),iss=(-3.2,2.6,2.75),voyager=(1.6,2.6,2.95),apollo=(3.6,2.6,2.75),parker=(5.9,2.6,2.75))
def build():
    global A,CO,XY
    sky(); road("#566077","#FFFFFF",1,lane=False,x0=-40,x1=40,front=-3.2); A=[(k,new(k),x,y) for k,x,y in LINE]; CO=Couch(); XY={k:(x,y) for k,x,y in LINE}; rg=np.random.default_rng(5); trees([(x+rg.uniform(-.8,.8),rg.uniform(13,17),rg.uniform(1.3,1.7)) for x in np.arange(-24,28,3.6)])
def pose(t):
    ph=t>=AT["a3"]-.2
    for i,(k,r,x,y) in enumerate(A):
        x,y,z=PHOTO[k] if ph else (x,y,UP.get(k,0)*.72); r.pose(t+i*.37,x+r.nose*getattr(r,"k",1.)*.5,y,z+max(0,math.sin(t*5.2+i*1.7))*.13*(t<AT["a1"] or ph),0,look=(.1*((i*7)%5-2),-.1) if t<AT["a1"] or ph else None); anchor(k,(x,y,z+1.3))
    CO.pose(t,0 if ph else 17.6,-2.1 if ph else .6,0,1.25 if ph else 1.,look=(0,0),mood=.9); b=lambda k,d: Q(k,AT["a1"]+d)
    at=lambda k,w,up_=.6,dx=-.1: ((XY[k][0]+dx,XY[k][1],up_+UP.get(k,0)*.72),w,7,8,.03); path=lambda u: (lerp(-6.3,12.4,sm(u,.15,AT["a1"]-.35)),1.0,1.15)
    C=[(0,path,9.2,9,0,.0),(AT["a1"]-.15,*at("snail",4.2)),(b("cheetah",1.2)-.1,*at("cheetah",4.4,.7,-.4)),(b("bullet",2.2)-.1,*at("bullet",4.2,.75)),(b("craft",3.4)-.1,*at("parker",4.4,.95,-.1)),(AT["a2"]-.2,(17.6,.6,.95),5.0,6,-4,.02),(AT["a3"]-.2,(0,0,1.85),14.6,8,0,.006)]
    anchor("couch",(0 if ph else 17.6,-2.1 if ph else .6,2.2)); cam(t,C)
if __name__=="__main__": build(); run(pose)
