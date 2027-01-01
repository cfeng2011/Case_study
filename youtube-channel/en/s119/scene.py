"""1, 64 and 4,096 gold balls in equal boxes, and what is left when they melt. Volumes: balls shrink by s, the liquid takes over 1 - s*s*s of the gold."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
import party; party.RX=-.22
from b3 import crisp
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
A_=2.0; N_=(1,4,16); BX=(-2.32,0.,2.32); ZB=.62; FILL=math.pi/6; PIT=math.radians(19); EY=np.array([0.,-math.cos(PIT),math.sin(PIT)])
def build():
    global inst,seed,liq,lm,heat,hm,fr,cell,gm
    room(wall=7.6); box("wall",(0,7.8,17.6),(48,.4,14),mat("wall"),0,uvs=.14); lights(2200,900); area("low",(0,-11,4.5),(0,0,1.6),6,420,"#FFF3E2"); board(13.5,11.); gm=mat("gold","#FFB52E",.24,metal=1.,coat=.3); lm=mat("liq","#FFAE22",.13,metal=1.,coat=.3); T_=lm.node_tree; nz=T_.nodes.new("ShaderNodeTexNoise"); nz.name="wave"; nz.noise_dimensions="4D"; nz.inputs["Scale"].default_value=1.15; nz.inputs["Detail"].default_value=1.; tc=T_.nodes.new("ShaderNodeTexCoord"); bp=T_.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=.55; bp.inputs["Distance"].default_value=.35; T_.links.new(tc.outputs["Object"],nz.inputs["Vector"]); T_.links.new(nz.outputs["Fac" if "Fac" in nz.outputs else 0],bp.inputs["Height"]); T_.links.new(bp.outputs["Normal"],next(q for q in T_.nodes if q.type=="BSDF_PRINCIPLED").inputs["Normal"]); hm=mat("hot","#FF5A1E",.5,emit=0.); edge=mat("edge","#DCE8FF",.2,spec=.6,coat=.6); gl=mat("gl","#CFE2FF",.05,alpha=.07,spec=.5); inst=[]; seed=[]; liq=[]; cell=[]
    for n,x in zip(N_,BX):
        h=A_/2; r=A_/(2*n); g=(np.arange(n)+.5)*2*r-h; P=np.array([(x+a,b,c+h) for c in g for b in g for a in g]); o=mesh("pts",P,[],gm); o.instance_type="VERTS"; o.show_instancer_for_render=False; b=ball("seed",(0,0,0),r*.998,gm,{1:128,4:56,16:20}[n]); b.parent=o; o.location=(0,0,ZB); inst.append((o,P,r)); seed.append(b)
        liq.append(mesh("lq",[(x+a*(h-.012),b_*(h-.012),ZB+z) for z in(0,1) for a,b_ in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],lm,smooth=False))
        for a,b_ in((-1,-1),(1,-1),(1,1),(-1,1)): mesh("ed",*tube([(x+a*h,b_*h,ZB),(x+a*h,b_*h,ZB+A_)],.030,10),edge)
        for z in(ZB,ZB+A_): mesh("ed",*tube([(x+a*h,b_*h,z) for a,b_ in((-1,-1),(1,-1),(1,1),(-1,1))],.030,10,True),edge)
        for q in(((-1,-1),(1,-1)),((1,-1),(1,1)),((-1,1),(-1,-1))): mesh("pane",[(x+q[0][0]*h,q[0][1]*h,ZB),(x+q[1][0]*h,q[1][1]*h,ZB),(x+q[1][0]*h,q[1][1]*h,ZB+A_),(x+q[0][0]*h,q[0][1]*h,ZB+A_)],[(0,1,2,3)],gl)
        box("heat",(x,0,ZB-.11),(A_+.14,A_+.14,.14),hm,.04,3); box("base",(x,0,(ZB-.18)/2),(A_+.10,A_+.10,ZB-.18),mat("base","#2B3348",.5,coat=.3),.06,4); w=mat("cw","#FFFFFF",.5,emit=.9)
        if n<16:      # the little cubes around the balls
            k=A_/n; c=[]; L=[-h+i*k for i in range(n+1)]
            for a in L:
                for b_ in L: c+=[mesh("cl",*tube([(x+a,b_,ZB),(x+a,b_,ZB+A_)],.016,6),w),mesh("cl",*tube([(x+a,-h,ZB+b_+h),(x+a,h,ZB+b_+h)],.016,6),w),mesh("cl",*tube([(x-h,a,ZB+b_+h),(x+h,a,ZB+b_+h)],.016,6),w)]
            cell+=c
    box("bench",(0,2.35,1.05),(7.6,1.5,2.1),mat("bench","#7A5A3A",.7),.1,4); fr=[Friend(k,x,2.25,2.1+.66,.66,lean=l) for k,x,l in(("mint",BX[0],.25),("yellow",BX[1],.25),("pink",BX[2],-.25))]
def melt(t):
    """size of the balls, 1 = solid, 0 = all liquid"""
    a=Q("melt_")+.45; b=Q("tie")-.10; u=sm(t,a,b-a); k=Q("every")-.55; return 1-u if t<k else sm(t,k,.5)
def pose(t):
    s=melt(t); lv=FILL*(1-s**3)*A_; hot=sm(t,Q("melt_")+.05,.6)*(1-sm(t,Q("tie")+.1,1.2)) if t<Q("every")-.55 else 0.; end=Q("total",27.)
    for (o,P,r),b,l,x in zip(inst,seed,liq,BX):
        V=P.copy(); V[:,2]=P[:,2]*max(s,.001); move(o,V); b.scale=(max(s,.001),)*3; show(b,s>.03); h=A_/2-.012; show(l,lv>.004); move(l,[(x+a*h,b_*h,ZB+z) for z in(0.,lv) for a,b_ in((-1,-1),(1,-1),(1,1),(-1,1))])
    for m,k in((hm,3.*hot),(gm,.16*hot),(lm,.10*hot)):
        n=next(q for q in m.node_tree.nodes if q.type=="BSDF_PRINCIPLED"); n.inputs["Emission Strength"].default_value=k; n.inputs["Emission Color"].default_value=(1.,.18,.02,1.) if m is hm else (1.,.16,.0,1.)
    lm.node_tree.nodes["wave"].inputs["W"].default_value=t*.55; ce=sm(t,Q("every")+.3,.4); [show(o,ce>.5) for o in cell]; tie=Q("tie")
    for i,f in enumerate(fr): f.pose(t,None,(0.,-.95) if t>.4 else (0,-.2),1. if t<Q("melt_") or t>tie+.2 else .2,hop(t,(.35,.75,1.15)[i],.36,.35)+hop(t,tie+.25+.1*i,.4,.45)+hop(t,tie+.75+.1*i,.4,.35)+hop(t,end-1.2+.1*i,.4,.4),[b+.5*i for b in(1.9,5.2,8.8,12.3,16.1,19.9,23.5)],turn=(.10,0,-.10)[i]); anchor(f"f{i}",(BX[i],2.25,2.1+.66*2+1.0))
    for i,x in enumerate(BX): anchor(f"b{i}",(x,-A_/2,ZB-.28)); anchor(f"l{i}",(x,-A_/2,ZB+FILL*A_)); anchor(f"c{i}",(x,-A_/2,ZB+A_/2))
    anchor("e0",(BX[0]-A_/2-.12,-A_/2,ZB+FILL*A_)); anchor("e1",(BX[2]+A_/2+.12,-A_/2,ZB+FILL*A_)); c=np.array([0.,0.,2.02]); camera(tuple(c+EY*25+np.array([.5*math.sin(t*.25),0,0])),tuple(c),7.75-.25*sm(t,0,4))
if __name__=="__main__": build(); run(pose)
