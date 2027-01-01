"""race 7: light, seven and a half times around the Earth; once at full speed, once ten times slower. The ring itself is drawn by film.py (points g0 … g71)."""
from track import *
RG=1.20; TI=(.42,.10)      # the ring: radius (Earth = 1), how it leans
def ring_(a): x,y,z=math.sin(a),-math.cos(a),0.; y,z=y*math.cos(TI[0])-z*math.sin(TI[0]),y*math.sin(TI[0])+z*math.cos(TI[0]); x,z=x*math.cos(TI[1])-z*math.sin(TI[1]),x*math.sin(TI[1])+z*math.cos(TI[1]); return (RG*x,RG*y,RG*z)
LAP=299792.458/40075.
def build():
    global E_,Mn,C; space(n=260,y=40,w=24,h=14); area("fill",(4,-7,2),(0,0,0),5,110,"#CFE0FF"); E_=Planet("earth"); [setattr(o,"scale",(1.5,1.5,1.5)) for o in bpy.data.objects if o.name.startswith("star")]; Mn=Planet("moonx",rough=.8,coat=0.); C=Cat()
def pose(t):
    a=0.
    if t>GO["light"]: a=min(1,t-GO["light"])*LAP*math.tau
    if t>GO["slow"]-.3: a=max(0,min(1,(t-GO["slow"])/5.))*LAP*math.tau
    p=ring_(a); b=p[1]>0; sl=GO["slow"]<t<GO["slow"]+5; lk=(0,-.1) if t<GO["light"] else (.6*math.sin(t*9),.3) if t<GO["light"]+1.6 else (0,0) if t<GO["slow"] else ((.95*p[0],.6*p[2]-.1) if sl else (0,.1)); diz=GO["light"]+.2<t<GO["light"]+2.4; E_.pose(t,(0,0,0),1.,-.5+.05*(t-GO["light"]),.18,lk,.9 if t<GO["light"] else -.2 if t<GO["slow"] else 1.,rot=.05*math.sin(t*9) if diz else 0.,big=1.10 if sl else 1.)
    w=6.3*math.exp(-.006*(t-SH["s7"][0])); cz=.20; e=math.radians(8); d=10.; cx=0.; shoot((cx,-d*math.cos(e),cz+d*math.sin(e)),(cx,0,cz),w,.1,200); C.pose(t,(0,-.02,.99),.13,0,(.5*p[0],0),on=True); Mn.pose(t,(2.25,1.5,.30),.20,t*.05-1.2,.1,(-1,-.2),.6)
    [anchor("g%d"%i,ring_(i/72*math.tau)) for i in range(72)]; anchor("c",(0,0,0)); anchor("cr",(1,0,0)); anchor("top",(0,0,1.3))
if __name__=="__main__": build(); run(pose)
