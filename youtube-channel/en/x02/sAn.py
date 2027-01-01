"""182.4 to 186.4 s: somewhere in the heap is Anthony, and he waves. 1 unit = 1 cm or so."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ants import *
def build():
    global A,sw,arm,P0,ph,yw,sz
    reset("#B9A79E",1.15,expo=.42); sun("sun",(.30,.85,-.6),3.0,8,"#FFF1DC"); area("front",(0,-9,5),(0,0,0),7,900,"#FFF6E8"); rg=np.random.default_rng(3); mesh("bg",[(-9,1.2,-6),(9,1.2,-6),(9,4.,8),(-9,4.,8)],[(0,1,2,3)],antmat("bgm",1.2)); a=ant("an",1)
    L=[]      # a wall of ants around him, leaning back
    for j in range(-6,9):
        for i in range(-9,10): x,z=i*.62+(j%2)*.31+rg.uniform(-.09,.09),j*.52+rg.uniform(-.07,.07); L.append((x,z))
    L=np.array(L); d=np.hypot(L[:,0],(L[:,1]-.25)*1.1); L=L[d>.92]; n=len(L); P0=np.stack([L[:,0],.25*L[:,1]+rg.uniform(-.14,.14,n),L[:,1]],1); ph=rg.uniform(0,6.3,n); yw=rg.normal(0,.5,n); sz=rg.uniform(.9,1.15,n); sw=swarm("w",n,a); A=ant("anthony",1,"#2B6FD0"); arm=mesh("arm",*tube(hand(0),.040,10),mat("antd")); global gl; gl=ball("gl",(0,0,0),.105,mat("glo","#FFFFFF",.5,emit=.15),24)
def hand(t): w=math.sin(t*11)*.30; return [(.10,-.42,.34),(.42,-.50,.44),(.60+.25*w,-.56,.80),(.60+.75*w,-.60,1.12)]
def pose(t):
    u=t-182.4; y=yw+.35*np.sin(t*2.1+ph); P=P0.copy(); P[:,2]+=.05*np.abs(np.sin(t*6+ph)); P[:,0]+=.04*np.sin(t*1.7+ph*2); set_(sw,P,np.stack([np.sin(y),-np.cos(y),.0*y-.15],1),(0,-.35,1),sz); j=hop(t,183.5,.4,.28)+hop(t,184.1,.4,.20); k=back(u/.5)*.0+1.12; A.location=(0,-.55,-.28+j); A.scale=(k,k,k); A.rotation_euler=(-.10,.05*math.sin(t*5),.10*math.sin(t*2.4)); arm.location=A.location; arm.scale=A.scale; arm.rotation_euler=A.rotation_euler; move(arm,tube(hand(t),.040,10)[0]); gl.location=arm.matrix_basis@Vector(hand(t)[3])
    w=lerp(7.2,3.3,sm(t,182.4,1.6)); shoot((0,-9.,1.7),(0,0,.16),w,.1,100); anchor("ant",(0,-.55,.9))
if __name__=="__main__": build(); run(pose)
