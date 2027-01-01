"""391 to 404 s: the clock runs ahead: the black hole against the Milky Way, then against all galaxies we can see. Radius of the galaxy 1."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ants import *
NS=4200; NG=620
def em(n,c,p): m=bpy.data.materials.new(n); m.use_nodes=True; T=m.node_tree; T.nodes.clear(); o=T.nodes.new("ShaderNodeOutputMaterial"); e=T.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value=lin(c); e.inputs[1].default_value=p; T.links.new(e.outputs[0],o.inputs[0]); return m
def build():
    global St_,a_,r_,z_,s_,hole,halo,core,Gx,C,G1,rock
    space("#0B1240",.5,.15,160,y=60,w=36,h=20); area("fill",(3,-8,3),(0,0,0),6,500,"#DCE6FF"); rg=np.random.default_rng(15); St_=[]; a_=[];r_=[];z_=[];s_=[]
    for j,(c,p,n) in enumerate((("#FFCF6E",1.25,1500),("#4F8DFF",1.35,1900),("#FF5E9A",1.15,800))):
        r=rg.uniform(.05,1,n)**(.9 if j else 1.5); arm=rg.integers(0,2,n)*math.pi; a=arm+4.3*np.log(r+.12)+rg.normal(0,.20+.25*(1-r)+(0 if j else .5),n); ch=ball("s",(0,0,0),1.,em("sg%d"%j,c,p),8); o=mesh("sp%d"%j,np.zeros((n,3)),[],mat("x")); o.instance_type="VERTS"; o.show_instancer_for_render=False; ch.parent=o; ch.scale=(.0065,)*3 if j else (.0055,)*3; St_.append(o); a_.append(a); r_.append(r); z_.append(rg.normal(0,1,n)*.030*np.exp(-r*1.2))
    core=ball("core",(0,0,0),.13,em("core","#FFB94A",1.0),36,(1,1,.55)); bk=em("bk","#000000",0.); hole=ball("hole",(0,0,0),1.,bk,48); halo=ring("halo",1.14,.055,em("hl","#FFD9A0",3.),96,10); halo.rotation_euler=(math.pi/2,0,0)
    # many galaxies: small tilted disks in a ball with radius 1, seen from outside
    V=[];F=[];M=[]; n=14
    for i in range(NG):
        v=rg.normal(size=3); v=v/np.linalg.norm(v)*rg.uniform(.05,1)**(1/2.2); q=Euler(tuple(rg.uniform(0,6.3,3))).to_matrix(); rr=rg.uniform(.010,.026); k=len(V); V.append(tuple(v)); V+=[tuple(np.array(v)+np.array(q@Vector((rr*math.cos(b),rr*.95*math.sin(b),0)))) for b in np.arange(n)/n*math.tau]; V+=[tuple(np.array(v)+np.array(q@Vector((rr*.42*math.cos(b),rr*.42*math.sin(b),rr*.08)))) for b in np.arange(n)/n*math.tau]; c=int(rg.integers(3)); F+=[(k+1+b,k+1+(b+1)%n,k+1+n+(b+1)%n,k+1+n+b) for b in range(n)]; M+=[c]*n; F.append(tuple(k+1+n+b for b in range(n))); M.append(3)
    Gx=mesh("gal",V,F,[em("g0","#3F78FF",.8),em("g1","#FF8A3C",.8),em("g2","#9A55FF",.8),em("g3","#FFE9C0",1.4)],mi=M,smooth=False); C=Cat(); G1=shades(1.12); G1.parent=C.hd; G1.location=(0,-.50,.09); rock=ball("rock",(0,0,0),1.,mat("rock","#8C93A3",.9),20,(1.25,1.,.55))
def pose(t):
    z=sm(t,394.6,2.0); w=lerp(2.5,2.75,sm(t,391,3.6)); k=math.exp(-z*5.2); rot=.10*(t-391)
    for o,a,r,zz in zip(St_,a_,r_,z_):
        b=a+rot*(1.2-.5*r); show(o.children[0],k>.012); move(o,np.stack([r*np.cos(b),r*np.sin(b),zz],1)*k); o.children[0].scale=((.0065*max(k,.15)),)*3
    show(core,k>.012); core.scale=(k,k,.55*k); h=.075*k+.20*sm(t,395.2,1.4)+.10*sm(t,397,6); hole.scale=(h,)*3; halo.scale=(h,)*3; Gx.scale=(lerp(5.0,1.,z),)*3; show(Gx,z>.02); Gx.rotation_euler=(.2,0,.06*(t-394)); el=math.radians(lerp(33,14,z)); D=12.; cz=.0; shoot((0,-D*math.cos(el),cz+D*math.sin(el)),(0,0,cz),w,.1,300)
    a=-2.0+.16*(t-391); p=(1.02*math.cos(a)*1.0,1.02*math.sin(a),.02+.02*math.sin(t*1.5)); kc=.030*w*1.1; C.pose(t,p,kc,0,(0,-.2)); rock.location=(p[0],p[1],p[2]-.03); rock.scale=(.065,.055,.03); [show(o,True) for o in G1.children]
    for nme,pp_ in dict(cat=(p[0],p[1],p[2]+kc*2.3),hole=(0,0,0),holer=(h,0,0)).items(): anchor(nme,pp_)
if __name__=="__main__": build(); run(pose)
