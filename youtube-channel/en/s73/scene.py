"""Four equal triangles from six matches: impossible flat (that takes nine), easy as a pyramid."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
L=3.0; Z=.10; dg=lambda w,r:np.array([r*math.cos(math.radians(w)),r*math.sin(math.radians(w))]); RC=L/math.sqrt(3); COR=[np.array([*dg(w,RC),Z]) for w in(262,22,142)]; APEX=np.array([0,0,Z+L*math.sqrt(2/3)]); COL=("#FFC93C","#FF6FA3","#35C6B4","#5B9DFF")
BIG=[np.array([*dg(w,2*RC),Z]) for w in(90,210,330)]; MD=[(BIG[i]+BIG[(i+1)%3])/2 for i in range(3)]; SHIFT=np.array([0,-.75,0])
FLAT=[(BIG[0],MD[0]),(MD[0],BIG[1]),(BIG[1],MD[1]),(MD[1],BIG[2]),(BIG[2],MD[2]),(MD[2],BIG[0]),(MD[0],MD[1]),(MD[1],MD[2]),(MD[2],MD[0])]; FLAT=[(a+SHIFT,b+SHIFT) for a,b in FLAT]
def build():
    global M,G,fr,putty,pane,key,fill,hl
    room(wall=9.4); key,fill=lights(2500,650,size=5); board(9.6,9.6); box("mat",(0,-.2,.012),(7.4,7.6,.03),mat("mat","#2C4A78",.95,sheen=.15),.012); M=[Match(L) for _ in range(6)]; G=[Match(L,stick="#8FB9FF",head="#5B9DFF",name="gh") for _ in range(3)]; fr=[Friend("yellow",-3.0,6.0,.35,1.2),Friend("pink",3.0,6.0,.35,1.2,lean=-.28)]; putty=[ball("putty",(0,0,0),.21,mat("putty","#7ED957",.6),24) for _ in range(4)]
    P=[COR[0],COR[1],COR[2],APEX]; pane=[glass(f"f{i}",[P[j]*.94+np.mean([P[k] for k in f],0)*.06 for j in f],COL[i]) for i,f in enumerate(((0,1,2),(2,0,3),(0,1,3),(1,2,3)))]; hl=mesh("hl",*tube([COR[0],APEX],.13,10),mat("glow","#FFE14A",emit=7.))
def pose(t):
    six,four,can,flat,nine,nobody,bottom,up,n1,n2,n3,n4,twice,side,sixm,twelve,enough,stuck,go=[Q(k) for k in("six","four","can","flat","nine","nobody","bottom","up","n1","n2","n3","n4","twice","side","sixm","twelve","enough","stuck","godim")]; end=Q("total",36.)
    ROW=[(np.array([-1.5+.0*i,-2.3+.62*i,Z]),np.array([1.5,-2.3+.62*i+.10*(-1)**i,Z])) for i in range(6)]
    BASE=[(COR[0],COR[1]),(COR[1],COR[2]),(COR[2],COR[0])]; OUT=[(COR[i],COR[i]+np.array([*(dg((262,22,142)[i],L)),0])) for i in range(3)]
    for i,m in enumerate(M):
        d=1-sm(t,.02+.07*i,.35); a=tuple(np.array(p)+[0,0,4.5*d*d]+[0,0,.0] for p in ROW[i]); u=sm(t,flat+.05*i,.7); b=FLAT[i]; p0,p1=mix3(a[0],b[0],u),mix3(a[1],b[1],u); lift=1.0*math.sin(math.pi*u)
        if i<3: v=sm(t,bottom-.15+.10*i,.65); c=BASE[i]; p0,p1=mix3(p0,c[0],v),mix3(p1,c[1],v); lift+=.7*math.sin(math.pi*v)
        else:
            v=sm(t,bottom+.15+.06*i,.6); c=OUT[i-3]; w=sm(t,up-.05+.13*(i-3),.75); p0,p1=mix3(p0,c[0],v),mix3(p1,c[1],v); lift+=.7*math.sin(math.pi*v)
            if w>0:      # swing up about the corner until the head reaches the top
                d0=(c[1]-c[0])/L; d1=(APEX-c[0])/L; an=math.acos(float(d0@d1)); ax=(d0*math.sin((1-w)*an)+d1*math.sin(w*an))/math.sin(an); p0,p1=tuple(c[0]),tuple(c[0]+ax*L)
        q=np.array([0,0,lift]); m.pose(np.array(p0)+q,np.array(p1)+q)
    for i,m in enumerate(G):
        g=sm(t,nine-.10+.09*i,.25)*(1-sm(t,nobody-.05+.05*i,.25)); a,b=FLAT[6+i]; c=(a+b)/2; m.pose(c+(a-c)*max(g,.02),c+(b-c)*max(g,.02),g>.03); m.g.scale=(max(g,.02),)*3
    pk=sm(t,up+.75,.3)
    for i,p in enumerate(putty): g=sm(t,bottom+.75+.05*i,.2) if i<3 else pk; p.location=tuple(COR[i] if i<3 else APEX); p.scale=(g+1e-3,)*3; show(p,g>.02)
    for i,o in enumerate(pane):
        g=sm(t,(n1,n2,n3,n4)[i]-.05,.22); show(o,g>.02); pl=.25*max(0,math.sin((t-twice)*6)) if i in(1,2) and twice<t<sixm-.1 else 0; b=o.data.materials[0].node_tree.nodes["Principled BSDF"]; b.inputs["Alpha"].default_value=.62*g+pl; b.inputs["Emission Strength"].default_value=.35+1.2*pl+.8*max(0,1-abs(t-(n1,n2,n3,n4)[i]-.15)*4)
    show(hl,twice-.05<t<sixm-.1)
    zu=sm(t,bottom-.2,1.4); orb=.9*sm(t,n1-.3,3.2)*1.0-.0; az=-math.pi/2+(-.30*sm(t,n1-.4,1.8)+.62*sm(t,twice-.4,5.5)-.32*sm(t,stuck-.2,2.0)); el=math.radians(lerp(57,31,zu)); R=21.; tg=np.array([0,lerp(.1,.25,zu),lerp(.0,1.05,zu)]); cam=tg+R*np.array([math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el)]); camera(tuple(cam),tuple(tg),lerp(9.4,6.7,zu)-.25*sm(t,0,4))
    bl=(1.3,3.7,6.2,9.0,12.7,16.6,20.4,24.1,28.3,31.5); tgt=(0,-1,0.2)
    if t>nine-.1 and t<nobody: tgt=(0,-1.2,0)
    if t>up: tgt=(0,0,1.8)
    if Q("cd",99)<t<flat: tgt=(0,-9,7) if t%1.4<.7 else (0,-1,.2)
    hap=1-1.5*(sm(t,nine,.3)*(1-sm(t,nobody+.6,.3)))-.6*(sm(t,Q("cd",99),.3)*(1-sm(t,flat,.2))); jy=lambda i:hop(t,n4+.15+.1*i,.42,.6)+hop(t,n4+.65+.1*i,.4,.45)+hop(t,go+.35+.12*i,.42,.6)
    for i,f in enumerate(fr): f.at=np.array([*f.p]); f.pose(t,None,f.see(tgt),hap,jy(i),[b+.4*i for b in bl],turn=(.25,-.25)[i]+(az+math.pi/2)*.6)
    P=[COR[0],COR[1],COR[2],APEX]
    for i,f in enumerate(((0,1,2),(2,0,3),(0,1,3),(1,2,3))): anchor(f"f{i}",tuple(np.mean([P[k] for k in f],0)))
    anchor("apex",tuple(APEX)); anchor("cen",(0,0,.1)); anchor("flat",(0,-.75,.1)); anchor("edge",tuple((COR[0]+APEX)/2))
if __name__=="__main__": build(); run(pose)
