"""The picture of the thumbnail: a whole bagel with the knife in it, and beside it the star that one cut makes. thumb3d.py OUT 0 1 1 W SPP H"""
from stage import *
def build():
    global A,B,F
    kitchen(1); A=Act(2.5,name="v",big=3.35); B=Act(0.,2,ph=-A0-math.pi+.50,name="c"); F=Friend("mint",0,0,0,1.05,hat=None)
def pose(t):
    G=K_["G"]; G.location=tuple(np.array(scr(-4.28,-1.50,2.4))); G.scale=(.60,)*3; G.rotation_euler=(.78,0,0); [show(o,True) for o in K_["whole"]]; ak=.30*math.pi
    for i,o in enumerate(K_["ln"]):
        show(o,i<2)
        if i<2: q=np.linspace(ak-TAU*.72,ak,260); move(o,tube(pt(q,0*q+.50+i*math.pi,r+.014),.07,8)[0])
    B.C.pose(False); B.knives(ak,1.,0.); B.tools[0].g.scale=(1.35,1.,1.35); A.knives(0,0,0); A.place(t,1.,np.array(scr(2.35,.02,2.)),1.,tilt=.20,wob=(0,0,.10),lw=.075)
    K_["fr"][0].pose(0,(0,30,-9),on=False); H=Vector(F.pose(0,tuple(np.array(scr(-2.02,1.05,-2.2))),(1.,-.35),1.,0.,turn=.16)); show(F.m,False); v=Matrix.Rotation(.16,3,"Z")@Matrix.Rotation(RX,3,"X")@Vector((0,-.90,-.44)); o=ball("omo",tuple(H+v*1.03),.25,mat("mouth","#5A1626",.4),32); o.scale=(1.,.35,1.3); o.rotation_euler=(RX+.45,0,.16)
    for ew,pu,ld,d in F.eyes: w=(Vector(ew.location)-H).normalized(); ew.scale=(1.25,)*3; pu.scale=(1.15,)*3; pu.location=Vector(pu.location)+w*.085*F.k
    view(0.)
if __name__=="__main__":
    from party import RX
    build(); run(pose)
