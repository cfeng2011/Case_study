"""A square manhole cover drops through its own hole when it stands on edge along the diagonal; a round one and a Reuleaux triangle never do, because they are equally wide in every direction (the cover is 8 percent bigger than the hole and lies on a ledge)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.62
from party import *
from water import drop_m
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["nots","cd","go","a_","fal","sta","trn","drp","cor","rou","how","wid","eas","rol","one","fat","total"]
nots,cd,go,a_,fal,sta,trn,drp,cor,rou,how,wid,eas,rol,one,fat,total=[Q(k,1e6) for k in E_]
TAU=math.tau; A=2.75; BIG=1.085; TH=.22; XS,XR,XT=-2.35,2.35,10.6; PH=2.35; WT=3.15; NP=96; TA=np.arange(NP)/NP*TAU
def rsq(a): return A/2/np.maximum(np.abs(np.cos(a)),np.abs(np.sin(a)))
def rci(a): return A/2+0*a
def rre(a):
    C=np.array([(WT/math.sqrt(3)*math.cos(q),WT/math.sqrt(3)*math.sin(q)) for q in(math.pi/2,math.pi*7/6,math.pi*11/6)]); d=np.stack([np.cos(a),np.sin(a)],1)@C.T; b=d.min(1); return b+np.sqrt(b*b+WT*WT-WT*WT/3)
XY=lambda r: np.stack([r*np.cos(TA),r*np.sin(TA)],1)
def cover(name,rf,m,m2):
    """origin in the middle of the plate"""
    P=XY(rf(TA)*BIG*.992); n=NP; V=[(x,y,z) for z in(-TH/2,TH/2) for x,y in P]; F=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; o=[crisp(mesh(name,V,F,m),30)]
    V=[(x*k,y*k,z) for k,z in((.965,TH/2-.01),(.955,TH/2+.045),(.885,TH/2+.045),(.875,TH/2-.01)) for x,y in P]; o.append(crisp(mesh(name+"r",V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(3) for i in range(n)],m2),30)); V=[]; F=[]; g=.40
    for i in range(-5,6):
        for j in range(-5,6):
            x,y=i*g,j*g; a=math.atan2(y,x)%TAU
            if math.hypot(x,y)>.80*float(rf(np.array([a]))[0])*BIG-.10: continue
            l,w=(.135,.05) if (i+j)%2 else (.05,.135); k=len(V); V+=[(x+sx*l*q,y+sy*w*q,z) for z,q in((TH/2-.005,1.),(TH/2+.05,.72)) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]; F+=[(k+4,k+5,k+6,k+7)]+[(k+u,k+(u+1)%4,k+4+(u+1)%4,k+4+u) for u in range(4)]
    o.append(mesh(name+"b",V,F,m2,smooth=False)); return group(name+"g",o)
def hole(rf,x0,road,led,wall):
    r=rf(TA); R=PH/np.maximum(np.abs(np.cos(TA)),np.abs(np.sin(TA))); n=NP; rings=[(XY(R),0.),(XY(r*BIG),0.),(XY(r*BIG),-TH-.02),(XY(r),-TH-.02),(XY(r),-5.)]; V=[(x+x0,y,z) for P,z in rings for x,y in P]; q=lambda j: [(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for i in range(n)]
    for nm,js,m in(("patch",(0,),road),("ledge",(1,2),led),("wall",(3,),wall)): crisp(mesh(nm,V,[f for j in js for f in q(j)],m),30)
    w=mesh("water",[(x+x0,y,-4.3) for x,y in XY(r)],[tuple(range(n))],mat("water","#2A9DF0",.12,spec=.7,coat=.5,emit=.10),smooth=False)
def build():
    global sq,ro,re_,fr,dr
    reset("#A9DBFF",.80,expo=.10); sun("sun",(.42,.62,-.95),3.9,5,"#FFF1D8"); road=mat("road","#8189A0",.92,spec=.15); led=mat("ledge","#565E74",.5,metal=.4); wall=mat("wallh","#4A4F63",.95); yl=mat("yl","#FFD23F",.8); wh=mat("curb","#D9DEEA",.85); gr=mat("grass2","#6DB556",.95)
    hole(rsq,XS,road,led,wall); hole(rci,XR,road,led,wall); hole(rre,XT,road,led,wall); pl=lambda x0,x1,y0,y1,z,m: mesh("pl",[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m,smooth=False)
    for x0,x1 in((-40,XS-PH),(XR+PH,XT-PH),(XT+PH,50)): pl(x0,x1,-PH,PH,0,road)
    pl(-40,50,-30,-PH,0,road); pl(-40,50,PH,3.55,0,road); box("curb",(5,3.75,.10),(92,.40,.36),wh,.06); box("walk",(5,5.3,.08),(92,2.8,.36),mat("walk","#C3CAD9",.9),0); pl(-40,50,6.6,60,.22,gr); [box("joint",(-30+2.2*i,5.3,.265),(.05,2.7,.01),mat("jo","#A3ABBD",.9),0) for i in range(34)]; [box("dash",(-20+3.3*i,-4.55,.008),(1.9,.24,.01),yl,0) for i in range(20)]
    leaf=[mat("lf%d"%i,c,.85) for i,c in enumerate(("#3F9B4F","#55AE55","#2F8750"))]; rg=np.random.default_rng(3)
    for i in range(11): x=-9+i*2.7+rg.uniform(-.4,.4); [ball("bush",(x+dx,8.2+rg.uniform(-.3,.3),.3+h),r,leaf[(i+k)%3],24) for k,(dx,h,r) in enumerate(((0,.35,1.0),(.8,.15,.75),(-.8,.1,.7)))]
    sq=cover("sqc",rsq,mat("ora","#FF7A2F",.45,metal=.25,coat=.3),mat("ora2","#FF9A5C",.4,metal=.25,coat=.3)); ro=cover("roc",rci,mat("tea","#16A6A0",.45,metal=.25,coat=.3),mat("tea2","#45C9C0",.4,metal=.25,coat=.3)); re_=cover("rec",rre,mat("pur","#8A4FE8",.45,metal=.25,coat=.3),mat("pur2","#AC80F5",.4,metal=.25,coat=.3))
    fr=[Friend("yellow",XS,0,.78,.72,hat=None),Friend("mint",XR,0,.78,.72,hat=None),Friend("pink",XT+2.0,4.9,.98,.72,hat=None)]; dr=[ball("drp",(0,0,0),1.,drop_m(),14) for _ in range(26)]
def M(x,y,z,yaw=0.,tilt=0.,spin=0.,roll=0.): return Matrix.Translation((x,y,z))@Matrix.Rotation(yaw,4,"Z")@Matrix.Rotation(roll,4,"Y")@Matrix.Rotation(tilt,4,"X")@Matrix.Rotation(spin,4,"Z")
def setg(g,m,on=True): g.matrix_basis=m; [show(o,on) for o in g.children]
HF=A*BIG/2; HALF=math.pi/2
K1=[(a_-.10,0),(a_+.40,1),(a_+.66,2),(a_+.72,2),(a_+1.02,3),(a_+1.25,4),(sta-.62,4),(sta-.06,0),(sta+.02,0),(sta+.66,1),(trn+.10,1),(trn+.78,2),(drp+.05,2),(cor-.20,3),(rou-.92,3),(rou-.62,4),(1e9,4)]
def phase(t):
    if t<=K1[0][0]: return 0.
    for (a,p),(b,q) in zip(K1,K1[1:]):
        if t<=b:
            u=(t-a)/(b-a)
            if q==4 and p==3: u=u*u
            elif p==2 and q==3 and b-a<.5: u=u*u
            else: u=u*u*(3-2*u)
            return p+(q-p)*u
SPL=[a_+1.20,rou-.64]
def pose(t):
    bl=[1.2,3.7,6.6,9.9,13.5,17.3,20.0,23.7]; ph=phase(t)
    z=np.interp(ph,[0,1,2,3,4],[-TH/2,HF+.30,HF+.30,.12,-7.]); tilt=HALF*sm(ph,.12,.80); yaw=math.pi/4*sm(ph,1.,1.); setg(sq,M(XS,0,z,yaw,tilt),z>-6.8)
    # the round one: stands up, gets stuck, is turned, rolls away
    rz=-.24+.574; u1=sm(t,rou+.05,.60); d1=max(0.,min(1.,(t-rou-.72)/.26)); d1*=d1; jit=.10*math.exp(-6*(t-rou-.98))*abs(math.sin(16*(t-rou-.98))) if t>rou+.98 else 0.; z=(-TH/2)*(1-u1)+(HF+.55)*u1; z=z+(rz-z)*d1+jit; yw=TAU*sm(t,how-.05,1.35)+.0; o1=sm(t,eas-.15,.70); x=XR; y=-3.35*o1; z=z*(1-o1)+HF*o1+1.5*math.sin(math.pi*o1); g=max(0.,t-rol-.02); s=.5*9.*min(g,.9)**2+8.1*max(0.,g-.9); setg(ro,M(x-s,y,z,yw,HALF*sm(t,rou+.08,.55),0,-s/HF),x-s>-9)
    # the fat triangle
    f0=one+1.15; u2=sm(t,f0,.55); d2=max(0.,min(1.,(t-fat-.30)/.24)); d2*=d2; HT=WT*BIG; cz=HT*(1-1/math.sqrt(3)); stz=-.24+cz-.385*BIG*.97; j2=.10*math.exp(-6*(t-fat-.54))*abs(math.sin(16*(t-fat-.54))) if t>fat+.54 else 0.; z=(-TH/2)*(1-u2)+(cz+.45)*u2; z=z+(stz-z)*d2+j2; setg(re_,M(XT,0,z,.95*math.sin(1.5*max(0,t-fat-.75)),HALF*sm(t,f0+.03,.50)),t>eas)
    # water jumps out of the hole
    rr=np.random.default_rng(8)
    for i,o in enumerate(dr):
        a,v,w,r=rr.uniform(0,TAU),rr.uniform(.3,1.25),rr.uniform(6.,9.6),rr.uniform(.05,.13); T=SPL[0] if t<SPL[1]-.1 else SPL[1]; q=t-T; h=-1.2+w*q-8.5*q*q; on=0<q<1.5 and h>-1.3; show(o,on); o.location=(XS+v*math.cos(a)*(.5+q*1.6),v*math.sin(a)*(.5+q*1.6),max(h,-1.2)); o.scale=(r,)*3
    # the friends stand on the covers, then on the sidewalk
    hp=[sm(t,a_-.52,.40),sm(t,rou-.50,.42)]; HOME=[np.array([-3.3,4.9,.98]),np.array([3.3,4.9,.98])]; joy=lambda T:sum(hop(t,T+x,.34,.42) for x in(0.,.42)); duck=sum(math.exp(-((t-T-.18)/.22)**2) for T in SPL)
    for i,f in enumerate(fr):
        sad=sm(t,1.2,.3)*(1-sm(t,a_+1.3,.3))
        if i<2: u=hp[i]; p=f.p*(1-u)+HOME[i]*u; p[2]+=1.3*math.sin(math.pi*u); on=t<one+1.2
        else: p=f.p; on=t>eas
        L=(.55*(1-2*(i%2)),-.95) if i<2 and hp[i]>.5 else (0.,-.6) if i<2 else (-.5,-.9); up_=.13*abs(math.sin((t-1.3)*6.2)) if 1.25<t<cd and i==0 else 0.; dz=drop(t,-.13-.12*i,4.,.30) if t<1.2 else 0.; dz=4. if dz>50 else dz; f.pose(t,(p[0],p[1],p[2]+dz*(i<2)),L,1.-.9*sad*(i==0)-.9*duck,up_+(joy(wid+.3) if i<2 else joy(fat+.75)),[x+.4*i for x in bl],on=on)
    pn=sm(t,one-.20,.85); cl=sm(t,sta-.25,.7)*(1-sm(t,rou-.45,.6)); cr=sm(t,rou-.35,.6)*(1-sm(t,eas-.35,.6)); el=math.radians(41-9*max(cl,cr,pn)); Z=np.array([0,.25,.55])+cl*np.array([-1.25,-.1,.25])+cr*np.array([1.25,-.1,.25])+pn*np.array([XT,-.1,.25]); wide=9.3-.45*sm(t,0,1.4)-1.9*cl-1.9*cr-2.2*pn; camera(tuple(Z+26*np.array([.03*math.sin(t*.4),-math.cos(el),math.sin(el)])),tuple(Z),wide)
    h=A/2; anchor("d0",(XS-h,-h,0)); anchor("d1",(XS+h,h,0)); anchor("e0",(XS-h,-h*BIG,0)); anchor("e1",(XS+h,-h*BIG,0)); anchor("sqz",(XS,0,1.2)); cs,sn=math.cos(yw),math.sin(yw); anchor("r0",(XR-HF*cs,-HF*sn,rz)); anchor("r1",(XR+HF*cs,HF*sn,rz)); anchor("rtop",(XR,0,rz+HF)); anchor("tri",(XT,0,stz+HT/math.sqrt(3))); a=.95*math.sin(1.5*max(0,t-fat-.75)); zz=stz-cz+HT*.134; anchor("t0",(XT-HT/2*math.cos(a),-HT/2*math.sin(a),zz)); anchor("t1",(XT+HT/2*math.cos(a),HT/2*math.sin(a),zz)); anchor("sqc",(XS,-h*BIG,0)); anchor("roc",(XR,-h*BIG,0))
if __name__=="__main__": build(); run(pose)
