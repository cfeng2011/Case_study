"""A patchwork blanket, 6 x 12 with a hole of 2 x 4 in the middle. Two snips turn it into 8 x 8 (found with en/b3/cut.cpp)."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from b3 import *
B=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B.get(k,d)
A_=[(i,j) for j in range(12) for i in range(6) if (j<4 or (i>=4 and j<8))]; B_=[(i,j) for j in range(12) for i in range(6) if (j>=8 or (i<2 and 4<=j<8))]      # column i from the left, row j from the pillow down
N=12
def patches(name,cells):
    u=np.linspace(0,1,N+1); U,W=np.meshgrid(u,u); h=.045+.17*(np.clip(1-(2*U-1)**4,0,1)*np.clip(1-(2*W-1)**4,0,1))**.55; X=[];F=[];UV=[]; q=lambda a,b:a*(N+1)+b
    for n,(i,j) in enumerate(cells):
        X.append(np.stack([(i+U).ravel(),(j+W).ravel(),h.ravel()],1)); o=n*(N+1)**2; k=(i+j)%6
        for a in range(N):
            for b in range(N): F.append((o+q(a,b),o+q(a+1,b),o+q(a+1,b+1),o+q(a,b+1))); UV+=[((k+.004+.992*u[y])/6,1-u[x]*.992-.004) for x,y in((a,b),(a+1,b),(a+1,b+1),(a,b+1))]
    o=mesh(name,np.concatenate(X),F,mat("quilt",rough=.95,tex="quilt",sheen=.25,spec=.15),UV); o["n"]=len(cells); return o,np.concatenate(X)
def lay(o,P,x,y,z,bend=0.,wave=0.,t=0.,tilt=0.,end=-4.25):
    """flat cloth (column, row, height) -> bed coordinates: over the foot end it hangs down"""
    X=P[:,0]-3+x; Y=4-P[:,1]+y; H=P[:,2]; d=np.maximum(0,end-Y); r=.42; L=r*math.pi/2; th=np.minimum(d,L)/r*bend; k=bend/r if bend>1e-4 else 1e-9; arc=np.minimum(d,L); ya=np.where(bend>1e-4,np.sin(k*arc)/k,arc); za=np.where(bend>1e-4,(1-np.cos(k*arc))/k,0); rest=np.maximum(0,d-L); ya=ya+rest*np.cos(th); za=za+rest*np.sin(th); y2=np.where(d>0,end-ya,Y)-H*np.sin(th); z2=-za+H*np.cos(th)
    w=wave*(np.sin(1.1*X+.7*Y+3.1*t)*.6+np.sin(.6*X-1.2*Y+2.3*t)*.4); z2=z2+z+w; ry=y2*math.cos(tilt)-(z2-z)*math.sin(tilt); rz=y2*math.sin(tilt)+(z2-z)*math.cos(tilt)+z; move(o,np.stack([X,ry,rz],1))
def build():
    global S,BA,PA,BB,PB,head,eyes,lids,key,lamp,shade,sc1,h1,h2,line1,line2,fill
    S=reset("#2A3F78",.72,expo=.22); W=mat("floor",rough=.45,tex="floor",rep=(.22,.55),spec=.35)
    for i in range(15): box(f"fl{i}",(0,-17+1.9*i,-4.5),(44,1.86,.4),mat(f"floor{i%3}",("#FFFFFF","#E9DCD0","#DCCBBB")[i%3],rough=.5,tex="floor",rep=(.30+.02*(i%4),.6),spec=.35),.03,2,.16)
    box("wall",(0,10.2,6),(44,.4,24),mat("wall",rough=.9,tex="wall",rep=(1.1,1.1),spec=.1),0,uvs=.16); box("skirt",(0,9.9,-3.7),(44,.3,1.3),mat("white","#EFE9DD",.5),.05)
    oak=mat("oak",rough=.45,tex="oak",rep=(.5,1.1),spec=.4,coat=.15); box("frame",(0,1.2,-2.35),(9.3,11.9,.9),oak,.12); [box(f"leg{x}{y}",(x*4.1,y,-3.5),(.62,.62,1.6),oak,.1) for x in(-1,1) for y in(-4.2,6.6)]
    box("headb",(0,7.15,.35),(9.5,.5,5.4),oak,.24,6); box("mat",(0,1.15,-1.0),(8.5,11.1,2.0),mat("sheet","#F3F0E8",.95,spec=.1,sheen=.2),.42,8)
    p=box("pillow",(0,5.45,.32),(5.4,2.3,.95),mat("pillow","#FFFFFF",.95,spec=.1,sheen=.3),.46,10); head=ball("head",(0,5.35,1.45),1.18,mat("skin","#FFD338",.42,spec=.35,coat=.2,emit=.10)); eyes=[]; lids=[]
    for x in(-.42,.42): e_=ball("eye",(0,0,0),.29,mat("eyew","#FFFFFF",.25,coat=.5)); pu=ball("pup",(0,0,0),.165,mat("pupil","#0B1020",.2,coat=.6)); eyes.append((e_,pu,x)); V,F=tube([(x+.27*math.cos(a),0,-.17*math.sin(a)) for a in np.linspace(0,math.pi,12)],.045,8); lids.append(mesh("lid",V,F,mat("pupil")))
    # night cap
    cap=mat("cap","#2B6FD0",.9,sheen=.3); PR=[(1.12,.42),(1.05,.66),(.86,1.0),(.62,1.35),(.38,1.72),(.16,2.1),(.02,2.28)]; c1=lathe("cone",PR,cap); c2=ring("brim",1.1,.17,mat("wool","#FFFFFF",1.,sheen=.4)); c2.location.z=.46; c3=ball("pom",(0,0,2.36),.27,mat("wool")); g=group("capg",[c1,c2,c3]); g.parent=head; g.rotation_euler=(-.62,.30,0); g.location=(0,.0,.0)
    # table and lamp
    box("night",(6.6,6.6,-2.6),(3.0,2.8,3.4),mat("wal",rough=.5,tex="walnut",rep=(.5,1.),coat=.1),.1); lathe("foot",[(0,-.9),(.7,-.9),(.72,-.75),(.16,-.6),(.13,.5),(0,.5)],mat("brass","#D9A441",.3,metal=.9)).location=(6.5,6.6,0); shade=lathe("shade",[(1.15,.35),(.72,1.75)],mat("shade","#FFE2A8",.8,emit=1.6)); shade.location=(6.5,6.6,0); box("cap",(6.5,6.6,1.72),(1.3,1.3,.04),mat("shade"),.01)
    lamp=area("lamp",(5.6,5.2,3.4),(0,0,0),1.2,130,"#FFC66E"); key=area("key",(-7,-9,16),(0,0,-.5),7,1500,"#FFF1DC"); fill=area("fill",(9,-10,12),(0,1,0),9,420,"#BFD2FF")
    BA,PA=patches("A",A_); BB,PB=patches("B",B_)
    # scissors: two halves around a pivot, tip toward +x
    steel=mat("steel","#DCE4EE",.42,metal=.55,spec=.6); red=mat("handle","#E8483F",.35,coat=.4); H=[]
    for s in(1,-1):
        V=[(0,-.13*s,-.03),(2.2,.0,-.03),(0,.13*s,-.03),(0,-.13*s,.03),(2.2,.0,.03),(0,.13*s,.03)]; F=[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)]; b=mesh("blade",V,F,steel,smooth=False); b.location.z=.035*s; V,F=tube([(0,0,0),(-.55,-.10*s,0),(-.95,-.30*s,0)],[.12,.11,.10],10); st=mesh("stem",V,F,red); rg=ring("grip",.36,.105,red); rg.location=(-1.28,-.42*s,0); rg.scale=(1.18,.86,1); H.append(group("half",[b,st,rg]))
    pv=ball("pivot",(0,0,.06),.11,mat("brass")); sc1=group("scis",H+[pv]); h1,h2=H
    glow=mat("glow","#FFE14A",emit=9.); line1=mesh("l1",*tube([(0,0,0),(1,0,0)],.075,8),glow); line2=mesh("l2",*tube([(0,0,0),(1,0,0)],.075,8),glow)
def seg(o,a,b,u):
    show(o,u>.01)
    if u>.01: a,b=np.array(a),np.array(b); move(o,tube([a,a+(b-a)*max(u,.02)],.075,8)[0])
def pose(t):
    yes,s1,s2,sl,up4,ov2,nohole,fits,how,night,snips=[Q(k) for k in("yes","s1","s2","slide","up","over","nohole","fits","how","night","snips")]; end=Q("total",40.)
    lift=sm(t,yes-.05,.75)*(1-sm(t,fits-.45,.75)); flat=sm(t,yes-.05,.6); z=.02+1.25*lift; tilt=.09*lift; sy=-.75*lift; wv=.05*lift*(1-.0); bend=1-flat
    ub=sm(t,sl-.05,.4)*(1-sm(t,nohole-.42,.36)); uy=sm(t,up4-.15,.62); ux=sm(t,ov2-.12,.50); mid=sm(t,nohole+.05,.4); gap=.17*sm(t,s2+.55,.25)*(1-sm(t,nohole-.5,.3))
    lay(BA,PA,mid,gap*.5+sy,z,bend,wv,t,tilt); lay(BB,PB,-2*ux+mid,4*uy-gap*.5+sy,z+1.0*ub,bend*(t<sl),wv,t,tilt)
    q=lambda x,y,h=.30:(x,(y+sy)*math.cos(tilt)-h*math.sin(tilt),(y+sy)*math.sin(tilt)+h*math.cos(tilt)+z)      # blanket plane -> room
    a1,b1=(-3.15,0),(-1,0); a2,b2=(1,-4),(3.15,-4); g1,g2=sm(t,s1-.05,.42),sm(t,s2-.05,.42); off=t<sl
    seg(line1,q(*a1),q(*b1),g1*(off and t<s1+1.9)); seg(line2,q(*a2),q(*b2),g2*(off and t<s2+1.9))
    # scissors: in at "two snips", two test snips in the air, then along both lines
    c1,c2=sm(t,s1+.30,.75),sm(t,s2+.30,.75); hov=Vector((3.1,-3.4,3.0)); inn=sm(t,snips-.45,.5); away=sm(t,sl-.12,.45)
    p1=Vector(q(lerp(a1[0]-1.5,b1[0]-1.7,c1),0,.32)); p2=Vector(q(lerp(a2[0]-1.6,b2[0]-1.75,c2),-4,.32)); w1,w2=sm(t,yes+.15,max(.35,s1-yes)),sm(t,s2-.32,.42); p=Vector((9,-4.5,4)).lerp(hov,inn); p=p.lerp(p1,w1).lerp(p2,w2); p=p.lerp(Vector((11,-9,5)),away); p.z+=.9*math.sin(math.pi*w2)*(w2<1)
    rz=lerp(lerp(2.5,0,w1),0,w2); sc1.location=p; sc1.rotation_euler=(tilt*w1,0,rz); show_=0<inn and away<1; [show(o,show_) for g in(h1,h2) for o in g.children]; [show(o,show_) for o in sc1.children if o.type=="MESH"]
    o_=.10
    for a,d in((snips-.02,.36),(snips+.36,.36)):
        if a<=t<a+d: o_=.10+.42*math.sin(math.pi*(t-a)/d)
    if snips+.72<=t<yes: o_=.10+.10*(1+math.sin(3*(t-snips)))
    for c in(c1,c2):
        if 0<c<1: o_=.09+.34*abs(math.sin(math.pi*2.5*c))
    h1.rotation_euler=(0,0,-o_); h2.rotation_euler=(0,0,o_)
    # the sleeper: looks at what is being talked about, blinks, falls asleep
    look=(0,-1.); 
    for a,v in((0,(0,-.9)),(Q("long")-.1,(0,-1.)),(Q("narrow")-.1,(-.9,-.5)),(Q("narrow")+.55,(.9,-.5)),(Q("hole")-.1,(0,-1.)),(snips-.4,(.8,-.6)),(Q("cd",99),(-.6,-.4)),(Q("cd",99)+.7,(.6,-.4)),(Q("cd",99)+1.4,(0,-.6)),(yes,(0,-.2)),(s1,(-.7,-.7)),(s2,(.6,-.9)),(sl,(0,-.9)),(up4+.3,(0,-.6)),(fits,(0,-.7)),(how,(0,-.35))):
        if t>=a: look=v
    joy=math.exp(-max(0,t-fits)*2.2)*abs(math.sin((t-fits)*9))*.45 if t>=fits else 0; hop=.35*math.exp(-max(0,t-yes)*3)*abs(math.sin((t-yes)*8)) if yes<=t<fits else 0; slp=sm(t,night-.05,.35); blink=any(abs(t-b)<.07 for b in(1.9,4.7,8.9,13.2,17.6,22.3,26.9,30.4)); cl=max(slp,blink); head.location=(0,5.35-.12*slp,1.45+joy+hop+.03*math.sin(t*1.8)); head.rotation_euler=(-.10,0,.10*slp)
    H=Vector(head.location); R=Matrix.Rotation(-.42,3,"X")      # face turned up toward the camera
    for (ew,pu,x),ld in zip(eyes,lids):
        d=Vector((x,-1.02,.18)).normalized(); d=R@d; f=H+d*1.10; ew.location=f; pu.location=f+d*.17+Vector((look[0]*.09,0,look[1]*.05+.02)); ew.scale=(1,1,max(.02,1-cl)); pu.scale=(1,1,max(.02,1-cl)); show(ew,cl<.6); show(pu,cl<.6); show(ld,cl>=.6); ld.location=H+R@Vector((0,-1.10,.24)); ld.rotation_euler=(-.42,0,0)
    dark=sm(t,night+.12,.5); key.data.energy=1500*(1-.985*dark); fill.data.energy=420*(1-.45*dark); lamp.data.energy=130*(1-dark); ambient(.72-.60*dark); head.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=.10*(1-.75*dark); sh=shade.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; sh.default_value=1.6*(1-.98*dark)
    u=t/max(1.,end); push=sm(t,yes-.1,1.1)*(1-sm(t,fits-.4,.9)); camera((.35*math.sin(t*.25),-12.0-1.2*push,19.2+1.0*push),(0,.32-.45*push,-.35),10.75-.45*u+.75*push)
    anchor("long",(0,-4.7,-3.2)); anchor("left",(-3.5,0,.1)); anchor("right",(3.5,0,.1)); anchor("hole",(0,-2 if t>yes+.4 else -2,.1)); anchor("cen",(0,0,.2)); anchor("head",tuple(H)); anchor("B",(-2*ux+mid-0.,4*uy-6,z+1.)); anchor("top",(0,4,.2)); anchor("c1",q(-2,0)); anchor("c2",q(2,-4)); [anchor(f"k{i}",(sx*4,sy*4,.2)) for i,(sx,sy) in enumerate(((-1,1),(1,1),(1,-1),(-1,-1)))]
if __name__=="__main__": build(); run(pose)
