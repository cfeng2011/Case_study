"""363 to 391 s: a blue giant made of ants, the collapse, a black hole with glowing ants around it. Star radius 1."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ants import *
TC=375.05; RH=.50; ND=1500
def build():
    global St,C,G1,hole,sw,rr_,pp,zz,yw,sz,halo,rock,disk
    space(n=520,y=40,w=26,h=16); area("fill",(3,-8,2),(0,0,0),6,260,"#BFD6FF"); St=Star("ast","#CFE2FF","#3D78F0",feel=True,scale=5.); C=Cat(); G1=shades(1.12); G1.parent=C.hd; G1.location=(0,-.50,.09); rg=np.random.default_rng(4)
    bk=bpy.data.materials.new("bk"); bk.use_nodes=True; b=bk.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(0,0,0,1); b.inputs["Specular IOR Level"].default_value=0; b.inputs["Roughness"].default_value=1; hole=ball("hole",(0,0,0),1.,bk,64)
    sw=swarm("disk",ND,ant("da",0)); rr_=1.45+2.1*rg.uniform(0,1,ND)**1.15; pp=rg.uniform(0,math.tau,ND); zz=rg.normal(0,.028,ND); sz=rg.uniform(.7,1.25,ND); hot={"antb":("#FF4A08",.42),"antd":("#FF3A00",.30),"antw":("#FFFFFF",.9)}
    for k,(c,p) in hot.items(): q=next(x for x in bpy.data.materials[k].node_tree.nodes if x.type=="BSDF_PRINCIPLED"); q.inputs["Emission Color"].default_value=lin(c); q.inputs["Emission Strength"].default_value=p
    def em(n,c,p): m=bpy.data.materials.new(n); m.use_nodes=True; T=m.node_tree; T.nodes.clear(); o=T.nodes.new("ShaderNodeOutputMaterial"); e=T.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value=lin(c); e.inputs[1].default_value=p; T.links.new(e.outputs[0],o.inputs[0]); return m
    # the light bent around the hole: a thin ring that always faces us, and a flat glowing disk
    halo=ring("halo",1.16,.040,em("hl","#FFD9A0",3.2),120,10); halo.rotation_euler=(math.pi/2,0,0); A=np.linspace(0,math.tau,97)[:-1]; V=[(r*math.cos(a),r*math.sin(a),0) for r in(1.32,1.75,2.6,3.6) for a in A]; F=[(j*96+i,j*96+(i+1)%96,(j+1)*96+(i+1)%96,(j+1)*96+i) for j in range(3) for i in range(96)]; disk=mesh("dd",V,F,[em("d0","#FFB04A",1.5),em("d1","#E8600E",.80),em("d2","#7A2A08",.40)],mi=[j for j in range(3) for i in range(96)],smooth=False); rock=ball("rock",(0,0,0),1.,mat("rock","#8C93A3",.9),20,(1.25,1.,.55))
def pose(t):
    k=int(t/STEP+1e-6); pu=.07*math.exp(-(t-STEP*k)*3.)*math.sin(min(1,(t-STEP*k)/.18)*math.pi/2); fall=max(0,min(1,(t-(TC-.55))/.55)); grow=1+.10*sm(t,363,11); tr=.012*math.sin(t*43)*sm(t,369,5)*(t<TC); r=grow*(1+pu)*(1-fall**2.6)+.0; on=t<TC; St.set("#CFE2FF","#3D78F0",1.3+1.6*fall+.2*sm(t,370,4),t*.35); St.pose(t,(tr,0,0),max(r,.004),(.5*math.sin(t*.9),.1) if t<369 else (0,0),lerp(1.,-1.,sm(t,366.0,.6)),on=on)
    g=back((t-TC-.05)/.7,1.) if t>TC+.05 else 0.; R=RH*max(.001,g); hb=t>TC+.03; show(hole,hb); show(halo,hb); show(disk,hb); show(sw.children[0],hb); hole.scale=(R,)*3; halo.scale=(R,R,R*1.); tilt_=math.radians(0); gd=sm(t,TC+.1,1.1); disk.scale=(R*gd+.0001,)*3; disk.location=(0,0,0)
    if hb:
        rad=(rr_*(1+.0*t)+ (1-gd)*3.2)*RH; om=1.9*(rr_/1.45)**-1.5; a=pp+om*(t-TC); P=np.stack([rad*np.cos(a),rad*np.sin(a),zz*rad],1); T=np.stack([-np.sin(a),np.cos(a),0*a],1); set_(sw,P,T,(0,-.35,1.),sz*.085*(.35+.65*gd)*(.75+.18*rr_/1.45))
    w=lerp(lerp(4.75,5.0,sm(t,363,11)),4.6,sm(t,376,8)); el=math.radians(lerp(4,13,sm(t,374.9,2.2))); D=12.; sh=quake(t,(TC,),w)*2.2; cz=.20*(1-sm(t,375,1.5))+.0; shoot((0,-D*math.cos(el),cz+D*math.sin(el)+sh),(0,0,cz+sh),w,.1,300)
    # the cat: on the star, then on a rock around the hole
    a=-2.2+.30*(t-TC); u=sm(t,TC-.55,.9); q0=np.array([0,-.03,r*.985]); q1=np.array([1.95*math.cos(a),1.95*math.sin(a),.16+.03*math.sin(t*1.4)]); p=q0*(1-u)+q1*u; p[2]+=4*u*(1-u)*.9; kc=.030*w*1.15; C.pose(t,tuple(p),kc,0,(0,-.2)); [show(o,True) for o in G1.children]; rock.location=(p[0],p[1],p[2]-.055); rock.scale=(.115,.10,.055); show(rock,t>TC+.3)
    for nme,pp_ in dict(cat=(p[0],p[1],p[2]+kc*2.3),ball=(0,0,0),ballr=(max(r,.01),0,0),ballt=(0,0,r),hole=(0,0,0),holer=(R,0,0),diskr=(R*3.4,0,0)).items(): anchor(nme,pp_)
if __name__=="__main__": build(); run(pose)
