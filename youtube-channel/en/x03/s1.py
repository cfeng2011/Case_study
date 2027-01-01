"""race 1: one meter. A garden path: the snail, the tortoise, the ant from the Sahara"""
from track import *
DD=1.
def build():
    global R_,CO,C
    sky("#A6DBFF","#7CC05A",hills=True); road("#D8B98A","#FFF6E4",3,"#B08A58",lane=False); rg=np.random.default_rng(8); gm=[mat("bl%d"%i,c,.8) for i,c in enumerate(("#4FA552","#69BE58","#3C8F4A"))]
    for i in range(150):
        x=rg.uniform(-9,18); y=rg.uniform(4.6,12); h=rg.uniform(1.6,3.9); b=rg.uniform(-.9,.9); u=np.linspace(0,1,7); mesh("blade",*tube(np.stack([x+b*u**2,y-.5*u**2,h*u-.3*abs(b)*u**2],1),np.linspace(.11,.01,7),6),gm[i%3])
    pw,py=mat("pe","#FFFFFF",.7,emit=.05),mat("pc","#FFC42E",.7)
    for x,y,h in((-3.4,5.2,3.3),(1.1,5.6,2.9),(5.2,5.0,3.5),(8.9,5.8,3.0),(12.1,5.0,3.4)): mesh("stem",*tube([(x,y,0),(x+.1,y,h*.5),(x,y-.15,h)],.06,8),gm[1]); [ball("petal",(x+.34*math.cos(a),y-.30,h+.34*math.sin(a)),.21,pw,14,(1,.25,1)) for a in np.arange(9)/9*math.tau]; ball("mid",(x,y-.33,h),.20,py,18,(1,.5,1))
    for i in range(40): x,y=rg.uniform(-6,15),rg.choice([rg.uniform(-3.2,-1.4),rg.uniform(4.1,4.8)]); ball("peb",(x,y,.0),rg.uniform(.05,.13),mat("pb%d"%(i%3),("#C9CFD8","#E9DFCC","#A9B2C2")[i%3],.8),12,(1.3,1,.6))
    # a ruler along the path: one meter
    box("ruler",(5.0,-1.32,.05),(10.3,.62,.10),mat("rul","#FFD873",.5,coat=.3),.03); V=[];F=[]
    for i in range(101): h=.30 if i%10==0 else .20 if i%5==0 else .11; x=i*.1; k=len(V); V+=[(x-.009,-1.01-h,.106),(x+.009,-1.01-h,.106),(x+.009,-1.01,.106),(x-.009,-1.01,.106)]; F.append((k,k+1,k+2,k+3))
    mesh("ticks",V,F,mat("tk","#3A2A12",.8),smooth=False)
    R_=[Run("snail",2,DD,AT["b1"]-.25),Run("tortoise",1,DD,AT["b3"]-.1),Run("sahara",0,DD,AT["b5"]-.1)]; CO=Couch(); W=((3.60,1.2,1.15),15.6,20,5,.004)
    C=[(0,*W)]+solo(R_[0],"b1","b2",W,far=3.9,near=4.6,up=.58)+solo(R_[1],"b3","b4",W)+solo(R_[2],"b5","b6",W,back_=AT["b6"]+5.0)
def pose(t):
    [r.pose(t) for r in R_]; wide=any(c[0]<=t and c[2]>10 and (i+1==len(C) or t<C[i+1][0]) for i,c in enumerate(C)); CO.pose(t,-2.25,-1.25,0,look=(.9,.1),on=wide,mood=.8); anchor("couch",(-2.25,-1.25,2.0)); marks(DD); cam(t,C)
if __name__=="__main__": build(); run(pose)
