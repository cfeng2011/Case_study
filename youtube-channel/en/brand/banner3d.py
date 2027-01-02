"""Gut vs Math: the channel banner (2560x1440), first step: the 3D picture. Phones show the middle 1546x423, computers the middle 2560x423.
   BL/bin/python en/brand/banner3d.py OUTDIR 0 1 1 2560 64 1440 ; then python3 en/brand/banner.py OUTDIR/p00000.jpg banner.png"""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import importlib.util as iu
def mod(n): q=iu.spec_from_file_location(n+"scene",f"{D_}/../{n}/scene.py"); m=iu.module_from_spec(q); q.loader.exec_module(m); return m
K=mod("s203"); C=mod("s209")
from party import *
CAPS["yellow"]="#F2404F"      # no blue cap in front of a blue wall
def build():
    global fr
    reset("#9CB8FF",.70,expo=.40); mesh("wall",[(-30,3.2,-20),(30,3.2,-20),(30,3.2,20),(-30,3.2,20)],[(0,1,2,3)],mat("wl","#0B3FE6",.9,spec=.08),smooth=False)
    for i in range(-16,17): box("ln",(i*1.9+.95,3.17,0),(.06,.05,40),mat("wl2","#0936CC",.9),0)
    box("shelf",(0,.55,-.19),(44,5.2,.38),mat("oak",rough=.42,tex="oak",rep=(.35,1.),spec=.4,coat=.2),.06,uvs=.22)
    area("key",(-9,-17,13),(0,0,1),7.5,4700,"#FFF1DC"); area("fill",(12,-18,7),(0,0,1),11,2100,"#D6E6FF")
    # two linked rings out of one bagel
    cr=mat("bagel",rough=.38,tex="bagel",spec=.45,coat=.12); cb=mat("crumb","#FFF0C8",rough=.9,tex="bread",rep=(1.,1.),spec=.15,emit=.10); sd=mat("seed","#F6E6BE",.6); rg=np.random.default_rng(4); Sd=[(x,y,z) for x,y,z in zip(rg.random(190)*math.tau,math.pi/2+(rg.random(190)-.5)*2.3,rg.random(190)*3.2)]
    a=np.linspace(0,math.tau,145); HA,_,_=K.strand("A",a,a,[cr,cb]); HB,_,_=K.strand("B",a,a+math.pi,[cr,cb]); frm=lambda x,y:(y-x)%math.tau; far=lambda q:min(q%math.pi,math.pi-q%math.pi)>.09
    sA=K.seeds("sa",[s for s in Sd if frm(*s[:2])<math.pi and far(frm(*s[:2]))],sd); sB=K.seeds("sb",[s for s in Sd if frm(*s[:2])>math.pi and far(frm(*s[:2]))],sd)
    GA=group("GA",[HA,sA]); GL=group("GL",[GA,HB,sB]); GA.location=(0,-1.60,0); GA.rotation_euler=(0,-math.pi/2,0); GL.rotation_mode="ZYX"; GL.scale=(.455,)*3; GL.location=(4.16,-.5,1.56); GL.rotation_euler=(1.02,.10,.62)
    # a donut, standing
    o,sp=donut(); cols=[mat("spk"+c,c,.4,emit=.12) for c in("#FF4B5C","#FFD23F","#4FC3F7","#7ED957","#FFFFFF")]; V=[];F=[];MI=[]
    for v,f,i,_ in sp: b=len(V); V+=[tuple(q) for q in v]; F+=[tuple(b+j for j in g) for g in f]; MI+=[i]*len(f)
    DN=group("DN",[o,mesh("spks",V,F,cols,None,MI)]); DN.scale=(.475,)*3; DN.location=(-8.50,-.2,1.53); DN.rotation_euler=(1.30,.10,.0)
    # a cake with one piece gone
    q=np.linspace(math.radians(-58),math.radians(238),170); P=lambda r:[(0.,0.)]+[(r*math.cos(x),r*math.sin(x)) for x in q]; ch=[(1.42*math.cos(x),1.42*math.sin(x)) for x in np.radians([-20,20,60,100,140,180,220])]; rg=np.random.default_rng(2); dots=[]
    while len(dots)<70:
        r,x=rg.uniform(.15,1.85),rg.uniform(math.radians(-48),math.radians(228))
        if all(math.hypot(r*math.cos(x)-u,r*math.sin(x)-v)>.36 for u,v in ch): dots.append((r*math.cos(x),r*math.sin(x),rg.uniform(0,3.1),int(rg.integers(5))))
    def full(name,O,I):
        fo=mat("frost","#FFAFC2",.42,spec=.4,coat=.25); sg=mat("sponge",rough=.9,tex="sponge",rep=(1.,1.),spec=.15); ja=mat("jam","#E8324A",.30,spec=.5,coat=.5); Z=C.ZB; L=[prism(name,I,a_,b_,m,None,.5,0) for a_,b_,m in((Z,.96,sg),(.96,1.07,ja),(1.07,1.60,sg))]+[prism(name,O,1.60,C.TOP,fo,None,.5,.045)]; A_,B_=O[1:],I[1:]
        L.append(prism(name,A_+B_[::-1],Z,1.62,fo,None,.5,0)); return L+[mesh("cord",*tube([(x*1.008,y*1.008,z) for x,y in A_],.058,8),mat("cordm","#FFFFFF",.5,coat=.2)) for z in(Z+.06,1.60)]
    st=lathe("stand",[(0,0),(.95,0),(1.,.05),(.55,.14),(.30,.22),(.30,.30),(2.3,.36),(2.42,.42),(2.38,.47),(0,.455)],mat("stand","#FFFFFF",.25,spec=.6,coat=.7),90); CK=group("CK",full("ck",P(C.R),P(C.RI))+C.deco(dots,ch)+[st]); CK.scale=(.62,)*3; CK.location=(8.35,-.3,0); CK.rotation_euler=(0,0,.12)
    fr=[Friend("yellow",2.13,.75,.98,.98,lean=.22),Friend("pink",9.02,2.0,1.12,1.0,lean=-.25),Friend("green",-7.28,1.5,.80,.80,lean=-.2)]
def pose(t):
    fr[0].pose(t,None,(.95,.15),1.,0.); fr[1].pose(t,None,(-.9,-.2),1.); fr[2].pose(t,None,(.9,.25),1.); W_=20.; camera((0,-40,6.6),(0,0,1.46),W_)
if __name__=="__main__": build(); run(pose)
