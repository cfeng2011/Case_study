"""A bottle with two holes: the water shoots into the faces of two friends. Dropped (slow motion, true curves): not one drop more comes out. Why: the water above presses, but not in free fall. Then space."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from water import *
from bike import Fist
import space
from space import Astro,station,space_,starfield,globe
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
GO=Q("go",7.6); W0=Q("water",11.6)-.28; W1=Q("free",14.5)-.30; NO=Q("nothing",17.); X0=Q("astro",19.5)-.28; X1=Q("station",21.5)-.25; REL=W1+.55
G=14.; RB=.72; HH=.34; ZB=3.95; ZT=.98; HW=1.95; XF=2.36; T0=.14; SKY=200.; SP=400.; GL=600.
V0=math.sqrt(2*G*(HW-HH)); TF=(XF-RB)/V0; TAU1=math.sqrt(2*(ZB-ZT)/G); VI=G*TAU1; TC=.20; DEP=VI*TC/math.pi; VU=.80*VI
LAND=GO+3.35; R0=.05; SL=(TAU1-R0)/(LAND-GO-R0); S2_=.35      # slow motion: the fall takes 3.35 s on film, afterwards a little faster
def tau(t):
    """seconds of the real fall"""
    u=t-GO; return u if u<=0 else SL*u+(1-SL)*R0*(1-math.exp(-u/R0)) if t<LAND else TAU1+S2_*(t-LAND)
def zb(a):
    """bottom of the bottle, a: seconds since it was let go"""
    if a<=0: return ZB
    if a<TAU1: return ZB-G*a*a/2
    if a<TAU1+TC: return ZT-DEP*math.sin(math.pi*(a-TAU1)/TC)
    u=a-TAU1-TC; return ZT+VU*u-G*u*u/2
def vj(a): return V0 if a<=0 else math.sqrt(2*(G+DEP*(math.pi/TC)**2*math.sin(math.pi*min(1,max(0,(a-TAU1)/TC))))*(HW-HH)) if TAU1<a<TAU1+TC else 0.
PROF=[(0,.02),(.58,.02),(.68,.07),(.72,.20),(.72,2.35),(.69,2.56),(.57,2.78),(.41,2.94),(.31,3.06),(.29,3.12),(.29,3.38)]
def bottle(name):
    gm=mat("bot","#DDF3FF",.04,spec=.9,coat=1.,alpha=.16); lip=mat("lip","#EAF7FF",.08,coat=1.,alpha=.7); o=[lathe("bt",PROF,gm,64)]; r=ring("lp",.30,.05,lip,40); r.location.z=3.38; o.append(r); r=ring("ft",.63,.05,lip,48); r.location.z=.08; o.append(r)
    for d in(-1,1): k=ring("col",.17,.05,mat("colr","#F2404F",.35,coat=.5),28,10); k.location=(d*(RB+.01),0,HH); k.rotation_euler=(0,math.pi/2,0); h=lathe("dk",[(0,0),(.14,0)],mat("hole","#0E2A4A",.5,emit=.05),20); h.location=(d*(RB+.012),0,HH); h.rotation_euler=(0,d*math.pi/2,0); o+=[k,h]
    w=mesh(name+"w",*wv(HW,0.,0.),mat("water","#2AA4FF",.06,spec=.6,coat=.5,alpha=.50,emit=.12)); o.append(w); g=group(name,o); return g,w
def wv(h,a,t,n=48):
    """the water: wall up to the height h, with a wavy top (a)"""
    P=[(0,.07),(.56,.07),(.65,.12),(.67,.22)]+[(.67,lerp(.22,h,u)) for u in(.33,.66,1.)]+[(.50,h),(.28,h),(0.001,h)]; q=np.arange(n)/n*math.tau; V=[]
    for i,(r,z) in enumerate(P): f=max(0,(z-.6)/(h-.6)) if h>.6 else 0; V+=[(r*math.cos(b),r*math.sin(b),z+f*a*(.10*math.sin(2*b+7*t)+.07*math.sin(3*b-5*t)+.08*math.cos(5*t)*(1-2*r))) for b in q]
    m=len(P); F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m-1) for j in range(n)]; return np.array(V),F
def build():
    global B,wat,hand,fr,ja,jb,sa,sb,ck,pil,tr,mem,A,B2,w2,f2,sc2,door,cl2,S2,lampA,lampS,j2,A1,A2,B3,w3,inn,lampX,gl,sta,orb,lampG,bg,extra,bub
    room(wall=7.6,bg="#7A93D6",wtex="wall",frames=False); box("wall",(0,7.8,17.6),(48,.4,14),mat("wall"),0,uvs=.14); lights(2500,800,size=5); board(13.,8.)
    B,wat=bottle("bottle"); hand=Fist("#FF8A1F"); fr=[Friend("yellow",-3.14,0,3.0,.80),Friend("pink",3.14,0,3.0,.80,lean=-.30)]
    ja=[Stream("ja%d"%i) for i in range(2)]; jb=[Stream("jb%d"%i,.075) for i in range(2)]; sa=[Swarm("sa%d"%i,26,drop_m()) for i in range(2)]; sb=Swarm("sb",60,drop_m())
    ck=[group("ck",[lathe("c1",[(0,-.08),(.11,-.08),(.14,.13),(.14,.25),(0,.25)],mat("cork","#D8A164",.85),22)]) for _ in range(2)]; pil=[]
    for d,c in((-1,"#37B6FF"),(1,"#FFC928")):
        w=mat("pw","#F4EEE2",.5,coat=.3); q=mat("pc"+c,c,.45,coat=.4); pil+=[lathe("pl",[(0,0),(.86,0),(.86,.20),(.66,.30),(.62,.42),(.62,2.42),(.68,2.54),(.90,2.66),(.90,2.94),(0,2.94)],w,48)]+[lathe("pb",[(.635,z),(.655,z+.03),(.655,z+.27),(.635,z+.30)],q,48) for z in(.72,1.32,1.92)]
        for o in pil[-4:]: o.location.x=d*3.14
    st=mat("chrome","#DDE4EE",.20,metal=.95,spec=.7); r=ring("trr",1.34,.09,mat("trb","#F2404F",.35,coat=.5),72,14); r.location.z=ZT; tr=[r]+[mesh("lg",*tube([(1.30*math.cos(a),1.30*math.sin(a),ZT),(1.46*math.cos(a),1.46*math.sin(a),.05)],.06,12),st) for a in(.5,1.6,2.64,3.64,4.7,5.78)]; mem=mesh("mem",*mv(0.),mat("mem","#1B2A55",.55,sheen=.3))
    A=[o for o in bpy.context.scene.objects if o.parent is None and o.type in("MESH","LIGHT")]
    # the sky: two things that fall together
    B2,w2=bottle("bottle2"); f2=Friend("mint",SKY+1.55,0,0,.95,lean=.2); dk=mat("sdk","#2B3A5E",.4,coat=.4); w=mat("sw_","#F7F9FF",.35,coat=.5); o=[box("s1",(0,0,.17),(2.05,1.7,.34),w,.10),box("s2",(0,-.02,.38),(1.75,1.35,.10),mat("srub","#8FA3C8",.8),.05),box("s3",(0,-1.02,.30),(1.55,.50,.60),w,.10),box("s4",(0,-1.27,.32),(1.24,.06,.42),dk,.03)]; sc2=group("scale",o); wd=mat("oakb",rough=.5,tex="oak",rep=(.3,1.),coat=.2); door=[]
    for d in(-1,1): p=box("door",(-d*2.0,0,-.14),(4.0,3.2,.28),wd,.05,3,.15); h=ball("hng",(0,-1.62,-.14),.20,mat("hr_","#F2404F",.35,coat=.5),20); g=group("dg",[p,h]); g.location=(SKY+d*4.05,0,0); door.append(g)
    cm=mat("cloud","#FFFFFF",1.,emit=.35); cl2=[]; rg=np.random.default_rng(8)
    for i in range(22): x=rg.uniform(-9,9); y=rg.choice([5.,8.,11.]); k=rg.uniform(.55,1.1); cl2.append((group("cl",[ball("c",(dx*k,0,dz*k),r_*k,cm,20,(1.25,.7,.8)) for dx,dz,r_ in((0,0,1.),(1.05,-.1,.75),(-1.05,-.15,.7),(.4,.45,.7))]),SKY+x,y,rg.uniform(0,30)))
    S2=mesh("sky",[(SKY-40,16,-40),(SKY+40,16,-40),(SKY+40,16,40),(SKY-40,16,40)],[(0,1,2,3)],mat("skym","#1767D6",1.,emit=.55)); lampS=[area("ks",(SKY-7,-10,13),(SKY,0,1),6,2100,"#FFF0DA"),area("fs",(SKY+9,-9,8),(SKY,0,1),9,800,"#DCEBFF")]; j2=[Stream("j2%d"%i) for i in range(2)]
    # space
    A1=Astro("yellow",SP-2.30,.2,1.15,.76,"#2E6BF0"); A2=Astro("pink",SP+2.30,.5,.95,.74,"#FF7A1A"); B3,w3=bottle("bottle3"); inn=space_(SP,200,20.,(3,22,-24.)); lampX=[sun("sunx",(.93,.33,-.30),3.6,4,"#FFF4E0"),area("sfill",(SP-7,-9,3),(SP,0,0),8,420,"#BFD6FF")]
    gl=globe(2.05,mat("earthm")); gl.location=(GL,0,0); gl.rotation_mode="ZYX"; at=ball("at2",(GL,0,0),2.155,mat("atmo"),80); gl=[gl,at]+starfield(GL,230,24); sta=station(.40); om=mat("orb","#FFD23F",.5,emit=1.5); orb=[ball("od",(0,0,0),.045,om,10) for _ in range(54)]; lampG=[area("kg",(GL-9,-13,8),(GL,0,0),6,3000,"#FFF4E0"),area("fg",(GL+9,-9,-3),(GL,0,0),8,420,"#8FB8FF")]
    bg=bpy.context.scene.world.node_tree.nodes["Background"]
def mv(d,n=60):
    R=[0.,.35,.70,.86,1.02,1.18,1.33]; q=np.arange(n)/n*math.tau; V=[]
    for r in R: z=ZT-d*(1. if r<=.70 else ((1.33-r)/.63)**1.25); V+=[(max(r,.001)*math.cos(a),max(r,.001)*math.sin(a),z) for a in q]
    return np.array(V),[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(R)-1) for j in range(n)]
def kids(L,on):
    for o in L:
        show(o,on)
        for c in o.children_recursive: show(c,on)
def pose(t):
    p1=t<W0; p2=W0<=t<W1; p3=W1<=t<X0; p4=X0<=t<X1; p5=t>=X1; inA=p1 or p2; kids(A,inA); a=tau(t) if p1 else -1.
    for L,on in(([B2,sc2,S2]+door+[c[0] for c in cl2]+lampS,p3),([B3]+inn+lampX,p4),(gl+[sta]+orb+lampG,p5)): kids(L,on)
    bg.inputs[0].default_value=lin("#7A93D6" if inA else "#6FA8F0" if p3 else "#0B1438"); bg.inputs[1].default_value=.80 if inA else .85 if p3 else .5
    # the bottle in the room
    z=zb(a); leak=(t-T0)*.055 if t<GO else (GO-T0)*.055; h=HW-max(0,leak)*.5; fly=a>0 and not (TAU1<a<TAU1+TC); B.location=(0,0,z); B.rotation_euler=(0,.012*math.sin(26*t) if a<=0 and t>T0 else 0,0); move(wat,wv(h+(.05 if fly else 0.),(.0 if a<=0 else 1. if fly else .6),t)[0]); k=sm(t,GO-.02,.30) if p1 else 0.; hand.pose((-.02-4.2*k**1.5,-.30,ZB+3.20+1.3*k),-.20*k,inA and k<1)
    move(mem,mv(DEP*math.sin(math.pi*(a-TAU1)/TC) if TAU1<a<TAU1+TC else .22*math.exp(-9*(a-TAU1-TC))*-math.cos(38*(a-TAU1-TC)) if a>=TAU1+TC else 0.)[0])
    for i,d in enumerate((-1,1)):
        lo=max(0.,a); hi=min(TF if p1 else .9,(t-T0) if p1 else 9.); P=[(d*(RB+V0*q),0,ZB+HH-G*q*q/2) for q in np.linspace(lo,hi,24)] if hi>lo+.01 else []; ja[i].pose(t,P,.6 if a>0 else 1.,1. if hi==TF or p2 else .6,inA)
        hit=p1 and t>T0+TF and a<TF; zf=ZB+HH-G*TF*TF/2; L,R=splash(t,(d*XF,-.20,zf),26,100*i,(1.1,1.6,2.6),-d*1.2); sa[i].set(L,R,hit)
        e=[q for q in np.linspace(TAU1+.02,min(a,TAU1+TC-.03),26)] if a>TAU1+.024 else []; P=[]
        for q in e:
            s_=a-q; x=RB+13.*s_; zz=zb(q)+HH-G*s_*s_/2
            if x<2.50 and zz>.05: P.append((d*x,0,zz))
        jb[i].pose(t,P,.6 if a<TAU1+TC+.1 else 1.,.6 if a>TAU1+TC-.03 else 1.,p1)
        u=t-T0; ck[i].location=(d*(RB+.02+(5.5*u if u>0 else 0.)),-(1.2*u if u>0 else 0.),ZB+HH+(1.5*u-7*u*u if u>0 else 0)); ck[i].rotation_euler=(0,d*(math.pi/2+(8*u if u>0 else 0)),0); kids([ck[i]],p1 and u<.9)
        f=fr[i]; wet=hit; pk=wet and math.sin(2.3*t+1.7*i)>.80 and t>1.2; x,y=f.p[0],f.p[1]; f.pose(t,(x+(.03*math.sin(43*t) if wet else 0),y,2.94+.80),f.see((0,0,z+1.)) if not wet else (-d*.9,.2),-.55 if wet else .1 if GO<t<GO+.9 else 1.,hop(t,Q("drop_",9.4)+.1*i,.42,.35),[3.3,9.0+.45*i,10.5+.3*i,12.1-.4*i],closed=1. if wet and not pk else 0.,turn=-d*(.75+(.05*math.sin(31*t) if wet else 0)),on=p1)
    kids(pil+tr+[mem],p1)
    # drops on the table after the burst
    L=[];R=[]; u=a-TAU1-.07
    if p1 and u>0:
        for i in range(60):
            d=1 if i%2 else -1; q=u-.16*rnd(i,1)
            if q<0: continue
            x=2.45-d*0-(2.5*rnd(i,2))*q; zz=ZT+HH+(5.*rnd(i,3)-1.0)*q-G*q*q/2; y=-(2.6*rnd(i,4)-.5)*q
            if zz>.04: L.append((d*x,y,zz)); R.append(.030+.045*rnd(i,5))
    sb.set(L,R if L else .05,p1)
    # falling together in the sky
    b=max(0.,t-REL); fall=b>0; w_=min(1,b/.5); s_=.06*w_
    zs=-1.15; B2.location=(SKY-1.75,0,zs+s_*math.sin(2.1*t)*1.2); B2.rotation_euler=(0,.05*w_*math.sin(1.7*t),0); move(w2,wv(HW-.2+(.05 if fall else 0),0. if not fall else w_,t)[0]); sc2.location=(SKY+1.62,0,zs+s_*math.sin(1.8*t+1)); sc2.rotation_euler=(0,.05*w_*math.sin(1.5*t+2),0)
    f2.pose(t,(SKY+1.62,0,zs+.43+.95+.10*w_+s_*math.sin(1.8*t+1.3)),(-.5,-.6) if not fall else (.2+.4*math.sin(2*t),-.5 if t<NO else -1.),.1 if REL-.1<t<REL+.35 else 1.,0,[W1+1.9,W1+3.6],turn=-.12,on=p3)
    for i,g in enumerate(door): d=(-1,1)[i]; r=min(1,b/.26); g.location=(SKY+d*4.05,0,zs+5.5*b*b); g.rotation_euler=(0,-d*(math.pi/2)*r*r,0)
    for i,d in enumerate((-1,1)):
        vt=b*.55; lo=max(0.,vt); hi=.34; P=[(SKY-1.75+d*(RB+V0*.8*q),0,zs+HH-G*(q*q-vt*vt)/2) for q in np.linspace(lo,hi,20)] if hi>lo+.01 else []; j2[i].pose(t,P,.6 if fall else 1.,1.,p3)
    for g,x,y,z0 in cl2: v=(b+.5*min(b,.5)-.12)*13. if b>.5 else 11*b*b; g.location=(x,y,((z0+v*(11/(6+y)))%30)-13)
    # space: an astronaut, the bottle
    c=(SP+.08,0,1.0+.12*math.sin(1.3*t)); q=.35+.10*math.sin(.9*t); B3.scale=(.74,)*3; B3.location=(c[0]-1.25*math.sin(q),0,c[2]-1.25*math.cos(q)); B3.rotation_euler=(0,q,0); move(w3,wv(HW-.2,1.3,t)[0]); lk=lambda q: q.f.see((c[0],0,c[2]+.4),3.)
    A1.pose(t,lk(A1),1.,0,[X0+.9],p4,(.9,0.)); A2.pose(t,lk(A2),1.,0,[X0+1.4],p4,(0.,.9))
    # the station falls around the Earth
    w=1.15*(t-X1)+2.05; R=2.85; tl=.42; at=lambda q: (GL+R*math.cos(q),-R*math.sin(q)*math.cos(tl),R*math.sin(q)*-math.sin(tl)+.25*math.cos(q)); gl[0].rotation_euler=(-.35,0,-1.2+.25*(t-X1)); p=at(w); sta.location=p; sta.rotation_euler=(.25,-.20,.35*math.sin(w))
    for i,o in enumerate(orb): q=i/len(orb)*math.tau; o.location=at(q); dd=(w-q)%math.tau; k=1.5-.9*min(1,dd/3.); o.scale=(k,k,k); show(o,p5 and .32<dd<math.tau-.32)
    if p1: camera((.3*math.sin(.35*t),-17.,5.6),(0,0,3.55),8.0)
    elif p2: u=sm(t,W0,2.4); camera((.25*math.sin(.6*t),-16.,6.6),(0,0,lerp(5.30,5.25,u)),lerp(5.9,5.2,u))
    elif p3: camera((SKY+.3*math.sin(.5*t),-17.,2.6),(SKY,0,.35),7.9)
    elif p4: camera((SP+.5*math.sin(.4*(t-X0)),-17.,.6),(SP,0,-.35),8.2)
    else: camera((GL+.0,-17.,1.2),(GL,0,-.35),8.4)
    anchor("bt",(0,-RB,ZB+HW-.1)); anchor("bb",(0,-RB,ZB+HH+.25)); anchor("br",(RB,0,ZB+HW)); anchor("disp",(sc2.location.x,-1.31,sc2.location.z+.32)); anchor("st",p); anchor("gl",(GL,0,0)); anchor("sb",(SKY-1.75,0,zs+1.4)); anchor("sf",(SKY+1.62,0,zs+1.4))
if __name__=="__main__": build(); run(pose)
