"""A waffle with 4 x 4 pockets: how many squares? 16 blueberries, then frames of two by two, three by three, and the whole. At the end somebody eats a corner."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
go,six,look_,two,nine,three,four,whole,sumn,thirty,eats,left_=[Q(k) for k in("go","six","look_","two","nine","three","four","whole","sumn","thirty","eats","left_")]
P,RW=1.10,.26; L=4*P+RW+.12; ZB,ZT=.26,.74; XC=P+RW/2+.05; Z0=.22      # Z0: the plate
C16=[((j-1.5)*P,(1.5-i)*P) for i in range(4) for j in range(4)]; C9=[((j-1)*P,(1-i)*P) for i in range(3) for j in range(3)]; C4=[((j-.5)*P,(.5-i)*P) for i in range(2) for j in range(2)]
B0=six-.02; BD=.062; T2=two+.05; D2=(nine+.95-T2)/9; T3=three+.05; D3=.42; T1=whole+.02; EAT=eats+.15
def hz(x,y):
    s_=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1)); rg=lambda q:np.max([s_((RW/2+.07-np.abs(q-(i-2)*P))/.14) for i in range(5)],0); r=np.maximum(rg(x),rg(y)); h=L/2-.30; qx,qy=np.abs(x)-h,np.abs(y)-h; sd=np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-.30; f=np.clip(-sd/.16,0,1); return (ZB+(ZT-ZB)*r)*np.sqrt(1-(1-f)**2)
def waffle(name,corner,o=(0.,0.)):
    X=np.concatenate([np.linspace(-L/2,XC,170)[:-1],np.linspace(XC,L/2,44)]); n=len(X); k=169; gx,gy=np.meshgrid(X,X,indexing="ij"); Z=hz(gx,gy); inn=lambda i,j:(i>=k and j>=k)==corner; V=np.stack([gx,gy,Z],-1).reshape(-1,3); F=[];U=[];M=[]; uv=lambda i,j:(X[i]/L+.5,X[j]/L+.5)
    for i in range(n-1):
        for j in range(n-1):
            if inn(i,j) and Z[i:i+2,j:j+2].max()>.004: q=((i,j),(i+1,j),(i+1,j+1),(i,j+1)); F.append([a*n+b for a,b in q]); U+=[uv(a,b) for a,b in q]; M.append(0)
    V=[tuple(v) for v in V]; W=[((k,j),(k,j+1)) for j in range(k,n-1)]+[((i,k),(i+1,k)) for i in range(k,n-1)]      # the walls of the cut
    for a,b in W:
        pa,pb=V[a[0]*n+a[1]],V[b[0]*n+b[1]]; i0=len(V); V+=[pa,pb,(pb[0],pb[1],0.),(pa[0],pa[1],0.)]; F.append([i0,i0+1,i0+2,i0+3]); U+=[(.1,pa[2]),(.13,pb[2]),(.13,0),(.1,0)]; M.append(1)
    V=np.array(V)-np.array([o[0],o[1],0.]); return mesh(name,V,F,[mat("waf",rough=.62,tex="waffle",spec=.25,bump=.10),mat("crumb2","#FFE2A0",.95)],U,M)
def frame(name,col,e=.28): return mesh(name,*tube([(math.cos(a),math.sin(a),0) for a in np.linspace(0,math.tau,44,endpoint=False)],.08,10,True),mat(name,col,.35,emit=e,coat=.5))
def setframe(o,x,y,h,r=.085,z=Z0+ZT+.07,c=.16):
    pts=[]
    for (sx,sy),a0 in zip(((1,1),(-1,1),(-1,-1),(1,-1)),(0,math.pi/2,math.pi,1.5*math.pi)): pts+=[(x+sx*(h-c)+c*math.cos(a),y+sy*(h-c)+c*math.sin(a),z) for a in np.linspace(a0,a0+math.pi/2,11)]
    move(o,tube(pts,r,10,True)[0])
def build():
    global main,corn,ber,f2,f3,f1,fr,crum
    room(wall=10.4); lights(2900,820,size=5); board(10.4,8.2); w=mat("plate","#FFFFFF",.12,spec=.6,coat=.8); o_=[(sx*2.1+.9*math.cos(a),sy*2.1+.9*math.sin(a)) for (sx,sy),a0 in zip(((1,1),(-1,1),(-1,-1),(1,-1)),(0,math.pi/2,math.pi,1.5*math.pi)) for a in np.linspace(a0,a0+math.pi/2,12)]; prism("plate",o_,.01,.16,w); rim=frame("rim","#FFFFFF",0.); setframe(rim,0,0,3.0,.13,.22,.9); rim.data.materials[0]=w; bl_=frame("prim","#2F7BFF",.1); setframe(bl_,0,0,2.72,.045,.185,.7)
    main=waffle("main",False); main.location=(0,0,.16); cx=1.5*P+.05; corn=waffle("corn",True,(cx,cx)); corn.location=(cx,cx,.16)
    bm=mat("berry","#3548C8",.45,spec=.4,sheen=.5,coat=.15); dk=mat("berryd","#1E2A78",.7); ber=[]
    for i in range(16): b=ball("b%d"%i,(0,0,0),.31,bm,32); r=ring("bc",.10,.035,dk,18,8); r.location=(0,0,.295); ber.append(group("bg%d"%i,[b,r]))
    f2,f3,f1=frame("f2","#FF0F62"),frame("f3","#0A7BFF"),frame("f1","#FFC400",.5); fr=[Friend("yellow",-2.35,5.0,.25,1.02,lean=.2),Friend("pink",2.35,5.0,.25,1.02,lean=-.2)]; g=np.random.default_rng(2); crum=[ball("cr",(0,0,-40),.05+.04*g.random(),mat("waf2","#E8AC4E",.8),8) for _ in range(12)]
def pose(t):
    mouth=np.array([2.24,3.86,.62]); u=sm(t,EAT,.62); home=np.array([1.5*P+.05,1.5*P+.05,.16]); up=1.5*math.sin(math.pi*u); p=home+(mouth-home)*u+np.array([0,0,up]); k=1-.62*sm(t,EAT+.25,.37); gone=t>EAT+.62
    corn.location=tuple(p); corn.scale=(k,)*3; corn.rotation_euler=(-.9*u,0,.5*u); show(corn,not gone)
    for i,(b,(x,y)) in enumerate(zip(ber,C16)):
        h=drop(t,B0+BD*i,3.4,.26); on=h<50; c=(i==3)      # the berry of the corner goes along
        b.location=(x,y,Z0+ZB+.24+h) if not (c and t>EAT) else tuple(p+np.array([0,0,(ZB+.28)*k])); b.scale=(k,)*3 if c and t>EAT else (1,1,1); [show(o,on and not (c and gone)) for o in b.children]
    def walk(o,C,h,t0,d,end):
        on=t0-.02<t<end; show(o,on)
        if on: i=max(0,min(len(C)-1,int((t-t0)/d))); v=sm(t,t0+i*d,.11) if i else 1.; a=C[max(i-1,0)]; b=C[i]; g=1+.10*max(0,1-abs(((t-t0)/d-i)/.25-.6)*2); setframe(o,lerp(a[0],b[0],v),lerp(a[1],b[1],v),h*g)
    walk(f2,C9,P,T2,D2,T2+9*D2+.18); walk(f3,C4,1.5*P,T3,D3,T1-.02); walk(f1,[(0,0)],2*P,T1,9.,sumn+.1)
    see=(0,0,.4) if t<EAT-.2 else (1.6,1.6,.5); bl=(1.1,3.6,6.9,9.4,12.3,15.2,17.9,20.7)
    for i,f in enumerate(fr):
        m=1.; 
        if i==1 and EAT+.5<t<EAT+2.2: m=.2+.8*math.sin(16*(t-EAT))
        if i==0 and t>EAT+.5: m=-.5
        f.pose(t,None,f.see(see),m,hop(t,.10+.12*i,.4,.35)+hop(t,thirty+.05+.12*i,.42,.5)+(hop(t,EAT-.35,.45,.45) if i==1 else 0),[b+.4*i for b in bl],turn=(.22,-.22)[i])
    for i,c in enumerate(crum):
        v=t-EAT-.55-.06*(i%5); a=i*2.4; q=(2.24+.9*math.cos(a)*v*1.2,3.70-.6*abs(math.sin(a))*v,.62+1.6*v-5.5*v*v); show(c,0<v and q[2]>.05); c.location=q
    for n_,p_ in (("c",(0,0,.9)),("cor",(1.5*P,1.5*P,.3)),("low",(0,4.0,.6)),("l",(-1,0,.9)),("r",(1,0,.9))): anchor(n_,p_)
    camera((.3*math.sin(t*.3),-11.4,21.0),(0,lerp(1.02,1.10,sm(t,EAT-.4,.8)),0.),7.45-.28*sm(t,0,4)+.22*sm(t,EAT-.4,.8))
if __name__=="__main__": build(); run(pose)
