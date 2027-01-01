"""404 to 442 s: one ant again; bacteria that double until the food is gone; the last question. 1 unit = 24.5 cm like at the start, a1 = 5 mm."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ants import *
a1=.005/.245; RD=.082; DX=.150; T0=410.9; DT=.70; NB=7; SL=421.0; CAM=[(404,.100),(407.2,.106),(409.2,.295),(425.6,.31),(427.4,.120),(434,.112),(442,.108)]
def germ(name,col,sleep):
    """a bacterium, 1 long (along x), feet at z=0, face to -y"""
    V=[];F=[];M=[]
    def add(v,f,mi): k=len(V); V.extend([tuple(q) for q in v]); F.extend([tuple(i+k for i in g) for g in f]); M.extend([mi]*len(f))
    n=14; pr=[(-.5+.25*(1-math.cos(a)),.25*math.sin(a)) for a in np.linspace(0.02,math.pi/2,6)]; pr+=[(-x,r) for x,r in pr[::-1]]; add([(x,r*math.cos(b),.25+r*math.sin(b)) for x,r in pr for b in np.arange(n)/n*math.tau],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(pr)-1) for i in range(n)],0)
    sph=lambda c,r,mi: add([(c[0]+r[0]*math.sin(p)*math.cos(q),c[1]+r[1]*math.sin(p)*math.sin(q),c[2]+r[2]*math.cos(p)) for p in np.linspace(.02,math.pi-.02,7) for q in np.arange(10)/10*math.tau],[(j*10+i,(j+1)*10+i,(j+1)*10+(i+1)%10,j*10+(i+1)%10) for j in range(6) for i in range(10)],mi)
    for s in(-1,1):
        if sleep: add(*tube([(s*.14+.06*math.cos(a),-.245-.02*math.sin(a),.33-.03*math.sin(a)) for a in np.linspace(0,math.pi,7)],.012,6),2)
        else: sph((s*.14,-.215,.33),(.085,.05,.085),1); sph((s*.135,-.262,.33),(.045,.03,.045),2)
    add(*tube([(x,-.245,.20+(-.35 if sleep else .45)*x*x*2.5-.0) for x in np.linspace(-.09,.09,7)],.012,6),2); return mesh(name,V,F,[mat("g"+name,col,.35,coat=.5,emit=.08),mat("gw","#FFFFFF",.3,emit=.10),mat("gp","#0B1020",.25)],mi=M)
def build():
    global A,Y,X,s1,s2,ph,C,food,dish
    garden(lambda x,y:-3.06,trees=True); mesh("top",[(-4.6,-3.2,0),(4.6,-3.2,0),(4.6,2.5,0),(-4.6,2.5,0)],[(0,1,2,3)],mat("tab",rough=.42,tex="oak",rep=(1.4,1.4),spec=.35,coat=.15),[(0,0),(3.2,0),(3.2,2),(0,2)]); A=ant("anthony",1,"#2B6FD0"); Y=Friend("yellow",-.05,3.9,.02,1.); C=Cat(); n=2**NB; X=spiral(n,1.)/math.sqrt(n); rg=np.random.default_rng(2); ph=rg.uniform(0,6.3,n); s1=swarm("s1",n,germ("awake","#6CCB5A",False)); s2=swarm("s2",n,germ("asleep","#9FB09A",True))
    gl=mat("dish","#DDF2FF",.05,alpha=.22,spec=.9,coat=1.,emit=.05); dish=group("dish",[lathe("d1",[(0,.0015),(RD,.0015),(RD+.002,.004),(RD+.002,.020),(RD,.020),(RD,.004)],gl,72)]); dish.location=(DX,0,0); food=lathe("jelly",[(0,.0032),(RD*.985,.0032),(RD*.985,.0018)],mat("jelly","#F4C95D",.35,coat=.6,emit=.06),64); food.location=(DX,0,0)
def pose(t):
    fin=sm(t,426.6,1.); no=sm(t,436.35,.1)*(1-sm(t,437.8,.15)); j=hop(t,404.75,.42,a1*.6)+hop(t,430.6,.4,a1*.5)+hop(t,431.05,.4,a1*.35); z=a1*1.15; A.location=(0,0,j); A.scale=(z,z,z*(1+.04*math.sin(t*5))); look=sm(t,408.8,.6)*(1-fin); A.rotation_euler=(.03*math.sin(t*2.3),0,.20*math.sin(t*.9)*(1-look)+.95*look*(.9+.1*math.sin(t*2))+.55*no*math.sin((t-436.35)*17))
    u=sm(t,408.3,.8); out=sm(t,425.5,.8); dx=(1-u)*.5+out*.6; [show(o,0<u and out<1) for o in(food,*dish.children)]; dish.location=(DX+dx,0,0); food.location=(DX+dx,0,0); eat=sm(t,T0+2,SL-T0-2.2); fm=food.active_material.node_tree.nodes["Principled BSDF"]; c=np.array(lin("#F4C95D"))*(1-eat)+np.array(lin("#D9DEE4"))*eat; fm.inputs["Base Color"].default_value=tuple(c)
    k=int(max(0,min(NB,(t-T0)/DT+1))); q=(t-T0-DT*(k-1))/.45 if k>0 else 1; q=max(0,min(1,q)); nn=k-1+back(q) if k>0 else 0.; m=2**k; R=min(RD*.90,.0105*2**(nn/2)); P2=X*math.sqrt(2**NB)/2**(min(nn,NB)/2)*R; L=.0168; S=np.full(len(X),1e-6); S[:m]=L; P=np.stack([P2[:,0]+DX+dx,P2[:,1],np.full(len(X),.0034)],1)
    if k>0 and q<1: h=m//2; i=np.arange(h,m); e_=1-(1-q)**3; P[i]=P[i-h]*(1-e_)+P[i]*e_; S[i]=L*(.4+.6*e_)
    aw=t<SL; live=(t-T0)>-3 and u>0 and out<1; w_=.0006*np.abs(np.sin(t*6+ph))*(1 if aw else 0); P[:,2]+=w_; yw=.45*np.sin(ph*5)+(.25*np.sin(t*2+ph) if aw else .0); F=np.stack([np.sin(yw),-np.cos(yw),0*yw],1); set_(s1,P,F,(0,-.25,1),S if aw and live else S*0+1e-6); set_(s2,P,F,(0,-.25,1),S if (not aw) and live else S*0+1e-6)
    w=wide_(CAM,t); mid=sm(t,407.4,1.7)*(1-sm(t,425.8,1.5)); cx=.103*mid; el=math.radians(lerp(3.2,24,mid)); D=w*lerp(1.15,1.9,mid); tz=lerp(a1*.75,.004,mid); shoot((cx,-D*math.cos(el),tz+D*math.sin(el)),(cx,0,tz+.02*w),w,.01,3000); Y.p[2]=.02+.25*mid; Y.pose(t,(-.05,3.9,Y.p[2]),(0,-.95) if t<434.2 else (0,-.6),1.,blinks=(405.5,407.,427.3,430.,433.,436.,439.4)); C.pose(t,(0,0,-50),.1,on=False)
    for nme,p in dict(ant=(0,0,a1*2.1),dish=(DX+dx,0,.03),dishb=(DX+dx,-RD,0)).items(): anchor(nme,p)
if __name__=="__main__": build(); run(pose)
