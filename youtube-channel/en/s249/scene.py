"""How the balls get into a ball bearing (Conrad assembly): the inner ring is pushed to one side, seven balls go through the wide gap, they are spread out, the ring centers itself, a cage holds them apart. Sizes of the common skateboard bearing 608 (8 x 22 x 7 mm, balls 3.97 mm on a circle of 15 mm)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.90
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["bigg","gapq","howd","cd","go","a_","sid","now","ing","unt","spr","jmp","cag","why","sev","total"]
bigg,gapq,howd,cd,go,a_,sid,now,ing,unt,spr,jmp,cag,why,sev,total=[Q(k,1e6) for k in E_]
TAU=math.tau; K=.327; RP,RB,RGR=7.5*K,1.984*K,2.06*K; RO,LO,LI,RI=11*K,9.0*K,6.0*K,4*K; H=3.5*K; ZB=H+.02; ZT=2*H+.02; E0=LO-LI; PACK=2*math.asin(RB/RP)*1.004; EVEN=TAU/7
TIN=[ing+.02+.27*i for i in range(7)]; SLOT=[-3,3,-2,2,-1,1,0]; SP0,SP1=jmp-.12,jmp+.85; T8=max(TIN[-1]+.42,unt+.10)
def cage(m,w=.40,th=.055,n=7*48):
    V=[]; q=RB+.045
    for i in range(n):
        a=TAU*i/n; d=(a+EVEN/2)%EVEN-EVEN/2; x=RP*d; z=math.sqrt(max(0.,q*q-x*x)); z=.06+.5*((z-.06)+math.sqrt((z-.06)**2+.004)); V+=[((RP+s*w/2)*math.cos(a),(RP+s*w/2)*math.sin(a),z+h) for s,h in((-1,0),(1,0),(1,th),(-1,th))]
    F=[(i*4+j,((i+1)%n)*4+j,((i+1)%n)*4+(j+1)%4,i*4+(j+1)%4) for i in range(n) for j in range(4)]; o=[mesh("cage",V,F,m)]; crisp(o[0],40)
    for i in range(7): a=EVEN*(i+.5); r=lathe("riv",[(0,0),(.11,0),(.10,.05),(0,.075)],m,18); r.location=(RP*math.cos(a),RP*math.sin(a),.06+th); o.append(r)
    return group("cageg",o)
def build():
    global outer,inner,balls,test,b8,cg,glove,fr
    reset("#E9EEFF",.62,expo=.10); area("key",(-8,-7,17),(0,0,0),5,2500,"#FFF3E2"); area("fill",(11,-7,13),(0,0,0),8,900,"#D9E4FF"); area("back",(0,13,9),(0,0,1),7,900,"#FFFFFF"); box("table",(0,0,-.25),(60,60,.5),mat("tab","#2451D8",.55,spec=.3),0)
    st=mat("ringst","#C9D2E2",.24,metal=.92,spec=.6); s2=mat("ringin","#DDE4F0",.20,metal=.92,spec=.6); bm=mat("ballst","#F4F7FF",.07,metal=1.,spec=.8); c=.10; arc=lambda a0,a1,n=18: [(RP+RGR*math.cos(a),RGR*math.sin(a)) for a in np.linspace(a0,a1,n)]; ao=math.acos((LO-RP)/RGR); ai=math.acos((RP-LI)/RGR)
    po=[(RO-c,-H),(RO,-H+c),(RO,H-c),(RO-c,H),(LO+c*.7,H),(LO,H-c*.7)]+arc(ao,-ao)+[(LO,-H+c*.7),(LO+c*.7,-H),(RO-c,-H)]; pi_=[(RI+c,-H),(LI-c*.7,-H),(LI,-H+c*.7)]+[(RP-RGR*math.cos(a),RGR*math.sin(a)) for a in np.linspace(-ai,ai,18)]+[(LI,H-c*.7),(LI-c*.7,H),(RI+c,H),(RI,H-c),(RI,-H+c),(RI+c,-H)]
    outer=crisp(lathe("outer",po,st,160),32); inner=crisp(lathe("inner",pi_,s2,128),32); outer.location=(0,0,ZB)
    balls=[ball("b%d"%i,(0,0,0),RB,bm,56) for i in range(7)]; gold=mat("ballgo","#FFC42E",.12,metal=.85,spec=.8); test=ball("test",(0,0,0),RB,gold,56); b8=ball("b8",(0,0,0),RB,gold,56)
    cg=cage(mat("brass","#F0A830",.25,metal=.85,spec=.6)); glove=Glove("#FF7A1F"); fr=[Friend("yellow",-3.45,3.75,.66,.66,hat=None),Friend("mint",3.45,3.75,.66,.66,hat=None)]
SPW=.5*3.2*.8**2+3.2*.8*(why-cag-.75-.8)
def polar(a,r=RP,z=ZB): return np.array([r*math.cos(a),r*math.sin(a),z])
def pose(t):
    bl=[1.9,4.6,7.9,10.4,13.8,16.9,19.6,23.2]; A0=-math.pi/2
    # the inner ring
    push=sm(t,sid-.30,.55); u=max(0.,min(1.,(t-SP0)/(SP1-SP0))); uu=u*u*(3-2*u); w=PACK+(EVEN-PACK)*uu; al=3*w; back=sm(u,0,.28); wob=.05*math.exp(-9*(t-SP0-.27))*math.sin(46*(t-SP0-.27)) if t>SP0+.27 else 0.; e=E0*.995*push*(1-back)+wob; spin=.5*3.2*max(0.,min(t-(cag+.75),.8))**2+(3.2*.8)*max(0.,t-(cag+.75)-.8); spin=SPW+2.56*(1-math.exp(-3*(t-why)))/3 if t>why else spin; inner.location=(0,e,ZB); inner.rotation_euler=(0,0,spin); orb=.367*spin
    if t>why: jj=round(.367*SPW/EVEN); orb=(.367*SPW-jj*EVEN)*(1-sm(t,why,.8)); w=EVEN-(EVEN-PACK*1.01)*sm(t,why+.10,.75)
    sl=lambda k: (k+round(.367*SPW/EVEN)+3)%7-3 if t>why else k
    # the balls
    out=sm(t,a_-.02,.45)
    for i,o in enumerate(balls):
        if t<go: p=polar(EVEN*(i+.5)); on=True
        elif t<a_+.6: p=polar(EVEN*(i+.5)); p[2]+=9.*out*out*(1+.1*i); p[:2]*=1+.35*out; on=out<1
        else:
            k=sl(SLOT[i]); on=t>=TIN[i]-.02; f=max(0.,min(1.,(t-TIN[i])/.20)); mv=sm(t,TIN[i]+.19,.22); p=polar(A0+k*w*(mv if t<SP0 else 1)+orb); p[2]=ZB+6.5*(1-f*f)
        o.location=tuple(p); show(o,on); anchor("b%d"%(sl(SLOT[i])+3),tuple(p+np.array([0,0,RB])))
    # a ball that does not fit: it lies on the gap
    hz=ZT+math.sqrt(RB*RB-((LO-LI)/2)**2); d=drop(t,-.16,5.,.30); d=d if d<50 else 5.; gl=sm(t,1.15,.25)*(1-sm(t,howd-.1,.3)); pr=max(0.,math.sin((t-1.45)*9))*gl if t>1.45 else 0.; p=np.array([(LO+LI)/2,0,hz+d+.00]); o2=sm(t,a_-.05,.5); p+=np.array([3.5,-.5,1.0*math.sin(math.pi*min(1,o2*1.2))])*o2; p[0]+=.03*pr*math.sin(t*50); test.location=tuple(p); show(test,o2<.98)
    # the finger pushes on it, later it pushes the ring from the inside
    if t<howd+.5: glove.pose((p[0],p[1],p[2]+RB+.02+(1-gl)*4.5+.16*(1-pr)*gl),(0,0,0),gl>.01); glove.g.scale=(1.,)*3
    else:
        v=sm(t,a_+.05,.42)*(1-sm(t,now-.75,.45)); pz=RI*.985-.24; fy=(-.35+(.35+pz)*sm(t,sid-.62,.30))+E0*.995*push; glove.g.scale=(1.3,)*3; glove.pose((0,fy,ZB-.15+(1-v)*6.),(0,0,0),v>.01)
    # the eighth ball finds no place
    q=t-T8; fz=7.*(1-(q/.22)**2)+hz+.25 if q<.22 else None; on=0<=q<1.6
    if on:
        if q<.22: b=polar(A0,RP,fz)
        else: z=q-.22; b=polar(A0,RP,hz+.25)+np.array([.9*z,-4.3*z,2.6*z-7.5*z*z]); b[2]=max(b[2],RB) if b[1]>-9 else b[2]
        b8.location=tuple(b)
    show(b8,on)
    # the cage
    cz=drop(t,cag+.02,6.,.30); up=sm(t,why-.30,.55); on=t>=cag+.02 and up<1; cz=0 if cz>50 else cz; cg.location=(0,0,ZB+cz+7.*up*up); cg.rotation_euler=(0,0,A0+.367*spin); [show(o,on) for o in cg.children]
    for s_ in(-1,1): a=-.26; y=-.80; x0,x1=math.sqrt(LI*LI-y*y),math.sqrt(LO*LO-y*y)
    anchor("g0",(x0,y,ZT)); anchor("g1",(x1,y,ZT)); anchor("t0",((LO+LI)/2-RB,0,hz)); anchor("t1",((LO+LI)/2+RB,0,hz)); anchor("tc",((LO+LI)/2,0,hz)); anchor("w0",(0,-(LI)+E0,ZT)); anchor("w1",(0,-LO,ZT)); anchor("front",(0,-RP,ZT)); anchor("c",(0,0,ZT)); anchor("emp",(0,RP,ZB)); anchor("ly",(-1.9,-RP-.3,ZT)); anchor("ry",(1.9,-RP-.3,ZT))
    joy=lambda T:sum(hop(t,T+x,.34,.45) for x in(0.,.42)); see=(.2,-1.) if t<go else (0,-1.)
    for i,f in enumerate(fr): s_=1-2*i; sad=sm(t,1.3,.3)*(1-sm(t,a_,.2)); oops=sm(t,T8+.2,.2)*(1-sm(t,T8+1.1,.3)); f.pose(t,f.p,(.75*s_,-.95),1.-1.2*sad-1.4*oops,joy(jmp+.35+.1*i)+joy(sev+.55+.1*i),[x+.4*i for x in bl])
    zi=sm(t,1.0,.45)*(1-sm(t,howd-.25,.55)); zf=sm(t,now-.1,.5)*(1-sm(t,ing-.35,.45)); el=math.radians(56-10*zi); Z=np.array([0,-.35,1.1])*(1-zi-zf)+np.array([2.05,.25,2.35])*zi+np.array([0,-1.4,1.2])*zf; wide=8.9-.25*sm(t,0,1.)-3.9*zi-1.6*zf; camera(tuple(Z+26*np.array([.03*math.sin(t*.4),-math.cos(el),math.sin(el)])),tuple(Z),wide)
if __name__=="__main__": build(); run(pose)
