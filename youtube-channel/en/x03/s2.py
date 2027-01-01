"""race 2: forty meters. A street: Pink on foot, the fastest human, the cat, the cheetah, a car"""
from track import *
from yard import house
DD=40.
def build():
    global R_,CO,C
    sky(); road("#566077","#FFFFFF",5); box("walk",(5,7.9,.05),(40,1.5,.14),mat("walk","#DCE3EE",.8),.03); k=.088; COL=(("#FFF3DC","#D9534A"),("#E4F0F7","#4D7FB8"),("#FFE3C2","#5B9A57"),("#F7DCE3","#8C5BA8"),("#FFF3DC","#C9762F"))
    for i,x in enumerate((-8.2,-3.1,2.0,7.1,12.2,17.3)): house((x,11.2+.25*(i%2),0),*COL[i%5],k=k,fine=True)
    trees([(-5.6,10.4,.95),(-.6,10.6,1.05),(4.5,10.3,.9),(9.7,10.7,1.05),(14.8,10.4,.95),(-11,13,1.3),(0,16.5,1.5),(6,17,1.4),(12,16.6,1.5),(20,13,1.3),(-6,17,1.5)])
    lp=mat("lp","#39445C",.5); [(mesh("lp1",*tube([(x,7.45,0),(x,7.45,2.3),(x,7.1,2.5),(x,6.8,2.45)],.045,8),lp),ball("lp2",(x,6.8,2.38),.13,mat("lpl","#FFF6C8",.4,emit=.8),14)) for x in(-1.6,3.4,8.4,13.4)]
    R_=[Run("pink",4,DD,AT["c1"]-.2),Run("bolt",3,DD,AT["c3"]-.1),Run("cat",2,DD,AT["c5"]-.1,cheer=0.),Run("cheetah",1,DD,AT["c7"]-.1),Run("car",0,DD,AT["c9"]-.1,cheer=.12)]; CO=Couch(); W=((3.60,2.2,1.20),15.9,22,5,.004)
    C=[(0,*W)]+solo(R_[0],"c1","c2",W)+solo(R_[1],"c3","c4",W)+solo(R_[2],"c5","c6",W,near=4.3,far=5.3)+solo(R_[3],"c7","c8",W)+solo(R_[4],"c9","c10",W,back_=AT["c10"]+2.4)+[(AT["c11"]-.25,(-2.4,-1.7,.85),5.4,7,8,.02)]
def pose(t):
    [r.pose(t,**(dict(look=(0,-.1)) if r.key=="cat" and t>END("c5")-.3 and t<r.go else {})) for r in R_]; i=max(j for j,c in enumerate(C) if c[0]<=t+1e-6); CO.pose(t,-2.3,-1.75,0,look=(.9,.1) if t<AT["c11"]+.5 else (0,0),on=C[i][2]>10 or t>AT["c11"]-.26,mood=.8 if t<AT["c11"]+.7 else -.1); anchor("couch",(-2.3,-1.75,2.1)); marks(DD); cam(t,C)
if __name__=="__main__": build(); run(pose)
