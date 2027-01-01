"""race 3: five hundred meters. An airfield: racing car, falcon and shuttle together, the jet, sound, and then the ground takes the couch along"""
from track import *
DD=500.
def disc(name="disc",r=1.28): return group(name,[lathe("d1",[(0,-.34),(r*.55,-.33),(r*.86,-.20),(r*.97,-.05),(r*.97,0),(0,0)],mat("soil","#8A5A34",.95),40),lathe("d2",[(r*.97,-.05),(r,-.03),(r,.04),(r*.97,.07),(0,.07)],mat("turf","#79C255",.95,sheen=.2),40)]+[mesh("d3",*tube([(r*.9*math.cos(a),r*.9*math.sin(a),.05),(r*.93*math.cos(a),r*.93*math.sin(a),.20)],[.022,.004],5),mat("turf")) for a in np.linspace(.2,6.1,26)])
class CouchRun:
    """the couch in its own lane in front; sits behind the line, at tin it hops to the start line, at GO the ground takes it along"""
    def __init__(s,key,D,tin,home=-2.3,y=-1.95): s.c=Couch(); s.d=disc(); s.bar=stripe("couch",y,.012,.22); s.go=GO[key]; s.x1=DIST[key]/D*10; s.tin=tin; s.h=home; s.y=y; s.x=home
    def pose(s,t,on=True,look=None,mood=None):
        a=sm(t,s.tin,.5); u=max(0.,min(1.,t-s.go)); x0=lerp(s.h,-.95,a); s.x=x0+u*s.x1; grow(s.bar,s.x+.95 if on and u>0 else 0.); g=sm(t,s.go-1.3,.5)*(1-sm(t,s.go+3.,.6)); z=.42*g+.03*math.sin(t*6)*g; v=t-s.go-1; [show(o,on and g>.02) for o in s.d.children]; s.d.location=(s.x,s.y,z-.02); q=.3+.7*min(1,g*1.4); s.d.scale=(q,q,q)
        s.c.pose(t,s.x,s.y,z+hop(t,s.tin,.5,.45)+.05*g,look=look or ((.9,.1) if u<=0 else (.6,.3)),mood=mood if mood is not None else (.7 if u<=0 else 1.),on=on,fly=s.go+.12 if t>s.go else None,eat=u<=0); anchor("couch",(s.x,s.y,z+2.15)); anchor("m_couch",(s.x+.95,s.y,0)); anchor("n_couch",(s.x-1.15,s.y,z+1.3)); return s.x
def build():
    global R_,CO,C
    sky("#8FC9FF","#86C766"); road("#515A68","#FFFFFF",5,lane=True,x0=-9,x1=20); w=mat("tw","#F4F7FB",.5,coat=.2); g=mat("twg","#7CC4F0",.15,coat=.6,emit=.1); r=mat("twr","#F2404F",.5)
    t_=group("tower",[lathe("t1",[(0,0),(.55,0),(.42,.6),(.36,2.6),(.72,2.9),(.72,3.0),(0,3.0)],w,28),lathe("t2",[(.62,3.0),(.78,3.5),(0,3.5)],g,10),lathe("t3",[(.84,3.5),(.84,3.6),(.3,3.75),(0,3.78)],r,28),mesh("t4",*tube([(0,0,3.7),(0,0,4.4)],.03,6),w)]); t_.location=(1.6,12.,0)
    for i,(x,c) in enumerate(((6.2,"#4D7FB8"),(10.4,"#D9534A"),(14.6,"#1E8E7E"))):
        a=np.linspace(0,PI,20); P=[(1.75*math.cos(q),1.5*math.sin(q)) for q in a]; h=side("han",P,2.6,mat("han"+c,c,.5,coat=.2),.02,(x,13.,0)); box("hd",(x,11.66,.55),(2.3,.06,1.1),mat("hdoor","#DCE3EE",.6),.02)
    trees([(-4,12,1.1),(-6.5,13,1.3),(-1.6,13.4,1.0),(18,12.6,1.2),(21,13,1.4),(-10,14,1.5)]); p=mesh("ws",*tube([(3.9,8.3,0),(3.9,8.3,2.1)],.035,8),w); cone=mesh("ws2",*tube([(3.9,8.3,2.05),(4.4,8.3,2.0),(4.95,8.3,1.9)],[.17,.13,.08],14),mat("wsk","#FF8A2B",.7))
    R_=[Run("jet",4,DD,AT["d3"]-.2,k=1.05,cheer=.15),Run("falcon",3,DD,AT["d1"]+2.2),Run("f1",2,DD,AT["d1"]+1.1,cheer=.12),Run("shuttle",1,DD,AT["d1"]+3.4),Run("sound",0,DD,AT["d5"]-.2)]; CO=CouchRun("couch1",DD,AT["d8"]+2.3); W=((3.60,2.0,1.25),15.9,22,5,.004); by={q.key:q for q in R_}
    C=[(0,*W),(AT["d1"]+1.05,(-.55,2.75,.80),7.4,25,14,.010),(AT["d2"]-GAP*0-2.9,*W),(by["shuttle"].go+1.25,(by["shuttle"].x1-.5,1.9,.55),6.2,15,-8,.012),(AT["d2"]+4.6,*W)]+solo(by["jet"],"d3","d4",W,near=6.0,far=6.4,up=1.05)+solo(by["sound"],"d5","d6",W,up=.75)+[(AT["d7"]-.3,(-2.15,-1.9,.95),5.6,7,8,.02),(AT["d8"]+2.2,*W),(CO.go+1.5,(CO.x1-.95,-1.9,.95),6.4,8,-8,.014)]
def pose(t):
    [r.pose(t) for r in R_]; i=max(j for j,c in enumerate(C) if c[0]<=t+1e-6); CO.pose(t,on=C[i][2]>10 or t>AT["d7"]-.31,look=None if t<AT["d7"]-.3 or t>AT["d8"]+2.2 else (0,0) if t<AT["d8"]+.4 else (-.6,-.6)); marks(DD); anchor("tower",(1.6,12,4.3)); cam(t,C)
if __name__=="__main__": build(); run(pose)
