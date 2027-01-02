"""The string around two nails: taut paths, and what happens when a nail is pulled out. python3 rope.py  ->  rope.npz, look picture"""
import sys,os,math,subprocess,numpy as np
D=os.path.dirname(os.path.abspath(__file__)); CP=np.array([[-1.12,5.55],[1.12,5.55]]); R0=.46; LAY=.060; PW,PH=1.90,2.60; HX=.66; HZ=PH/2+.02; N=520; FPS=60; G=15.
def path(h1,h2,seq,ds=.02):
    """taut string from h1 over circles (centre, radius, +1 counter-clockwise / -1 clockwise) to h2: points and the number of the circle they belong to (fractional: layer)"""
    C=[(np.asarray(h1,float),0.,1)]+[(np.asarray(c,float),r,s) for c,r,s in seq]+[(np.asarray(h2,float),0.,1)]; th=[]; pts=[]
    for (c1,r1,s1),(c2,r2,s2) in zip(C[:-1],C[1:]): d=c2-c1; L=np.hypot(*d); th.append(math.atan2(d[1],d[0])-math.asin(max(-1,min(1,(s2*r2-s1*r1)/L))))
    nrm=lambda a: np.array([-math.sin(a),math.cos(a)]); P=[C[0][0]]; lay=[0.]
    for i in range(len(C)-1):
        a=th[i]; c1,r1,s1=C[i]; c2,r2,s2=C[i+1]; p=c1-s1*r1*nrm(a); q=c2-s2*r2*nrm(a); k=max(2,int(np.hypot(*(q-p))/ds)); P+=[p+(q-p)*u for u in np.linspace(0,1,k)[1:]]; lay+=[i+u for u in np.linspace(0,1,k)[1:]]
        if i+1<len(C)-1:
            b=th[i+1]; turn=((b-a)%math.tau) if s2>0 else -((a-b)%math.tau); m=max(2,int(abs(turn)*r2/ds)); P+=[c2-s2*r2*nrm(a+turn*u) for u in np.linspace(0,1,m)[1:]]; lay+=[i+1]*(m-1)
    return np.array(P),np.array(lay)
def even(P,lay,n=N):
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.linspace(0,s[-1],n); return np.stack([np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])],1),np.interp(t,s,lay),s[-1]
length=lambda P: float(np.hypot(*np.diff(P,axis=0).T).sum())
def hooks(x,z,a): c,s=math.cos(a),math.sin(a); return [np.array([x+c*q-s*HZ,z+s*q+c*HZ]) for q in(-HX,HX)]
WRAP=[(0,-1),(1,-1),(0,1),(1,1)]; seqw=lambda: [(CP[i],R0+LAY*k,s) for k,(i,s) in enumerate(WRAP)]; seqn=lambda on=(1,1): [(CP[i],R0,-1) for i in(0,1) if on[i]]
def run(P0,lay,ends,pegs,frames,rad,damp=.5,sub=48,it=10):
    n=len(P0); l0=length(P0)/(n-1); b=np.array([n,frames,sub,it,len(pegs)],np.int32).tobytes()+np.array([1/FPS,G,damp],np.float32).tobytes()+np.c_[P0,rad].astype(np.float32).tobytes()+np.array(pegs,np.float32).tobytes()+np.asarray(ends,np.float32).tobytes()+np.float32(l0).tobytes(); o=subprocess.run([EXE],input=b,capture_output=True,check=True).stdout; return np.frombuffer(o,np.float32).reshape(frames,n,2)
EXE=os.environ.get("WORK","/tmp")+"/rope183"
def hang(seq,x,z,a,tend,L,vx=0.,damp=.7,ks=6.,sub=24):
    """the picture as a rigid body on a string of length L that slides over the nails"""
    q=np.array([x,z,a],float); v=np.array([vx,0,0.]); W=np.array([1.,1.,12/(PW**2+PH**2)]); h=1/FPS/sub; o=[q.copy()]; f=lambda q: length(path(*hooks(*q),seq,.3)[0])-L
    for k in range(int(tend*FPS)):
        for _ in range(sub):
            v*=math.exp(-damp*h); v[1]-=G*h; v[2]-=ks*q[2]*h+1.2*v[2]*h; p=q+v*h; C=f(p)
            if C>0: g=np.array([(f(p+e)-C)/1e-4 for e in np.eye(3)*1e-4]); p=p-W*g*C/(g@(W*g))
            v=(p-q)/h; q=p
        o.append(q.copy())
    return np.array(o)
if __name__=="__main__":
    subprocess.run(["g++","-O3","-o",EXE,D+"/rope.cpp"],check=True); Z={}
    # 1 normal: over both nails, the red one (left) is pulled out
    zn=CP[0][1]-1.58-HZ; P,l=path(*hooks(0,zn,0),seqn()); P0,l0,L=even(P,l); M=hang(seqn((0,1)),0,zn,0,5.0,L); fr=len(M)-1; E=np.array([np.concatenate(hooks(*q)) for q in M]); Z["n0"]=P0; Z["nl"]=l0; Z["nM"]=M; Z["nX"]=run(P0,l0,E,[(CP[1][0],CP[1][1],1e9)],fr,np.full(N,R0),damp=1.5); print("normal",round(L,2),M[-1].round(3),"height in the end",round(float(M[-1][1]-zn),2))
    # 2 wound: clockwise red, clockwise blue, back around red, back around blue
    xw=-.33; zw=zn+.02; f=lambda x: path(*hooks(x,zw,0),seqw())[0]
    for _ in range(40):      # where the picture hangs at rest: both ends pull sideways equally
        P,l=path(*hooks(xw,zw,0),seqw()); d1=P[1]-P[0]; d2=P[-2]-P[-1]; xw+=.5*(d1[0]/np.hypot(*d1)+d2[0]/np.hypot(*d2))
    P0,l0,L=even(P,l); rad=R0+LAY*np.clip(l0-1,0,3); Z.update(w0=P0,wl=l0,wq=np.array([xw,zw,0.])); fr=int(1.9*FPS); t=np.arange(fr+1)/FPS
    for key,keep,w in(("r",1,.35),("b",0,-.30)): M=np.stack([xw+.25*w*t,zw-.5*G*t*t,w*t],1); E=np.array([np.concatenate(hooks(*q)) for q in M]); Z["M"+key]=M; Z["X"+key]=run(P0,l0,E,[(CP[keep][0],CP[keep][1],1e9)],fr,rad,damp=.3)
    print("wound",round(L,2),"picture at",round(xw,3),round(zw,3)); np.savez_compressed(D+"/rope.npz",**{k:v.astype(np.float32) for k,v in Z.items()})
    from PIL import Image,ImageDraw; o=Image.new("RGB",(12*200,3*330),(20,24,40)); d=ImageDraw.Draw(o)
    for r,(K,M,T,keep) in enumerate((("nX","nM",[0,.05,.1,.2,.3,.45,.6,.9,1.3,2,3,4.9],(0,1)),("Xr","Mr",[0,.05,.1,.2,.3,.4,.5,.6,.75,.9,1.1,1.5],(0,1)),("Xb","Mb",[0,.05,.1,.2,.3,.4,.5,.6,.75,.9,1.1,1.5],(1,0)))):
        for c,tt in enumerate(T):
            k=min(len(Z[K])-1,int(tt*FPS)); X=Z[K][k]; q=Z[M][k+1]; s=40; to=lambda p:(c*200+100+p[0]*s,r*330+40+(6.5-p[1])*s); d.line([to(p) for p in X],fill=(255,210,70),width=2)
            for i in(0,1):
                if keep[i]: a,b=to(CP[i]); d.ellipse((a-15,b-15,a+15,b+15),outline=((255,70,80),(70,140,255))[i],width=2)
            ca,sa=math.cos(q[2]),math.sin(q[2]); Q=[(q[0]+ca*u-sa*w,q[1]+sa*u+ca*w) for u,w in((-PW/2,-PH/2),(PW/2,-PH/2),(PW/2,PH/2),(-PW/2,PH/2))]; d.polygon([to(p) for p in Q],outline=(230,230,230)); d.text((c*200+6,r*330+4),"%.2f"%tt,fill=(255,120,255))
    o.save(os.environ.get("S","/tmp")+"/look/rope183.png")
