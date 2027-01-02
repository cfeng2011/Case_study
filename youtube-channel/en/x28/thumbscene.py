"""Thumbnail picture: a giant pencil, cut open in the middle, so that the lead inside is visible"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/../b3")
import party; party.RX=-.80
from pencil import *
def build():
    global f
    reset("#1747B8",.75,expo=.35); lights(3000,900,size=6); box("tab",(0,0,-.25),(60,40,.5),mat("tab","#1F66E5",.6,spec=.3),0); w=wood("cedar",a="#F4C48C",b="#D99A5C",sc=(3.,.35,3.)); ye=mat("pye","#FFB800",.34,spec=.4,coat=.3); gr=graphite(); st=mat("ferr","#C9D2E0",.25,metal=.85)
    a,r,L,c0,c1=.98,.42,15.,5.35,8.9; o=half("lo",a,r,L,ye,w,False)+half("uf",a,r,c0,ye,w,True); ub=half("ub",a,r,L-c1,ye,w,True,tip=False); [setattr(q,"location",(0,c1,0)) for q in ub]; g=group("pen",o+ub+[lead("ld",r*.985,L+.01,gr)]); g.matrix_basis=Matrix.Translation((-5.75,-3.35,a+.03))@Matrix.Rotation(math.radians(-62),4,"Z")@Matrix.Rotation(math.radians(-16),4,"Y")
    f=Friend("pink",4.35,-2.35,1.35,1.42,hat=None)
def pose(t):
    f.pose(t,f.p,(-.95,.45),-.45,0,[])
    el=math.radians(56); A=np.array([0,-.15,.5]); camera(tuple(A+30.*np.array([0,-math.cos(el),math.sin(el)])),tuple(A),12.6)
if __name__=="__main__": build(); run(pose)
