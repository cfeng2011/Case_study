"""306 to 363 s: heavier than Jupiter, squeezed by its own weight, hot, a star, heavier than the Sun. Earth radius .75."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ants import *
RE=.75; RJ=RE*10.97; RS=RE*109.2; r0=lambda n: RE*(vol(n)*3/4/math.pi)**(1/3)/6.371e6; BIG=8.9
SR=[(112,BIG),(114.7,BIG),(115.5,BIG*1.10),(116,17.),(117,34.),(118,70.),(119,113.),(120,160.),(121,215.),(122,280.)]
CAM=[(306,15),(311,23),(317,38),(322,52),(327,54),(336,50),(344,48),(346.5,56),(349,135),(351.3,340),(354,430),(357.5,560),(360,680),(363,840)]; TJ=323.6; IGN=345.03; TS=351.3
COL=[(345,"#FFB45A","#E2501E"),(351,"#FFD48A","#F08A2C"),(357,"#FFF4D6","#FFC45A"),(360,"#F4F8FF","#9CC0FF"),(363,"#CFE2FF","#3D78F0")]
def rad(t):
    n=NN(t,.8)
    if n<112: return (r0(n)**-4+BIG**-4)**-.25
    return math.exp(np.interp(n,[a for a,_ in SR],[math.log(b) for _,b in SR]))
def mixc(t,i): T=[c[0] for c in COL]; k=max(0,min(len(T)-2,sum(t>=x for x in T)-1)); u=max(0,min(1,(t-T[k])/(T[k+1]-T[k]))); h=lambda s: np.array([int(s[j:j+2],16) for j in(1,3,5)],float); c=h(COL[k][i])*(1-u)+h(COL[k+1][i])*u; return "#%02X%02X%02X"%tuple(int(round(v)) for v in c)
def build():
    global AB,St,E_,J_,Su,C,G1,G2_,hot
    space(n=420,y=2200,w=1250,h=760); [setattr(o,"scale",(56,56,56)) for o in bpy.data.objects if o.name.startswith("star")]; sun("sun2",(.15,.95,-.05),.9,20,"#DCE6FF"); AB=AntBall(2600); St=Star("ast","#FFB45A","#E2501E",feel=True); E_=Planet("earth"); J_=Planet("jup",rough=.6,coat=.1); Su=Star("sunm","#FFE27A","#FFAE1F"); C=Cat(); G1=shades(1.12); G1.parent=C.hd; G1.location=(0,-.50,.09)
    hot=[AB.m]+[bpy.data.materials[k] for k in("antb","antd")]
def pose(t):
    r=rad(t); w=wide_(CAM,t); sq_=sm(t,331.,3.)*(1-sm(t,344.6,.4)); r*=1-.035*sq_*(1+.5*math.sin(t*9)); qx=.012*r*sq_*math.sin(t*47); lit=t>=IGN; h=sm(t,337.5,7.3)
    for m in hot: b=next(q for q in m.node_tree.nodes if q.type=="BSDF_PRINCIPLED"); b.inputs["Emission Color"].default_value=lin("#FF3A0C" if h<.5 else "#FF6A1E"); b.inputs["Emission Strength"].default_value=.05+1.25*h**1.6
    AB.pose(t,(qx,0,0),r,.085,on=not lit); St.set(mixc(t,1),mixc(t,2),lerp(1.5,1.3,sm(t,357,6))+2.2*math.exp(-max(0,t-IGN)*3)*lit,t*.25); St.pose(t,(0,0,0),r,(0,0) if t<351 else (1,0),1.,on=lit)
    # the Earth gets out of the way, Jupiter comes in from the right
    xe=-(r+1.15+.010*w); E_.pose(t,(xe,-.2*r,-.25*r),RE,-.5+.1*t,.18,(1,.2),-.7,on=t<352,big=1.1); uj=back((t-TJ+.7)/.7,1.); xj=r+RJ+1.2+.9*(1-sm(t,345,3)); J_.pose(t+.9,(xj+(1-uj)*40,0,-.02*r),RJ,t*.25,.05,(-1,.05),lerp(1.,-1.,sm(t,327.05,.3)),on=t>TJ-.7 and t<356)
    us=back((t-TS+.8)/.8,1.); xs=r+RS+12.; Su.pose(t+.4,(xs+(1-us)*420,0,0),RS,(-1,.05),lerp(1.,-1.,sm(t,357.1,.3)),on=t>TS-.8); Su.set("#FFE27A","#FFAE1F",1.45,t*.2)
    cx=(.17*sm(t,322.4,1.6)+.05*sm(t,349.5,2))*w; cz=.045*w+.02*r; D=w*2.3; e=math.radians(6); shoot((cx,-D*math.cos(e),cz+D*math.sin(e)),(cx,0,cz),w,w*.05,w*30+9000)
    kc=.030*w*(1+.5*sm(t,345.5,.5)*(1-sm(t,349.5,1))); C.pose(t,(qx,-.03*r,r*.985),kc,0,(.7*sm(t,323.,.3)*(1-sm(t,328,1)),-.1),closed=313<t<317); gl=sm(t,345.9,.45); [show(o,t>345.5) for o in G1.children]; G1.location=(0,-.50,.09+(1-gl)*2.2)
    for nme,p in dict(cat=(0,0,r+kc*2.3),ball=(0,0,0),ballr=(r,0,0),ballt=(0,0,r),earth=(xe,-.2*r,-.25*r+RE),jup=(xj,0,RJ),jupb=(xj,0,-RJ),sun=(xs,0,0),sunr=(xs+RS,0,0),sunt=(xs,0,RS)).items(): anchor(nme,p)
if __name__=="__main__": build(); run(pose)
