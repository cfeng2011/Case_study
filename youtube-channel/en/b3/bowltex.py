"""Wood for a bowling lane (boards along the lane, with the arrows) and the skin of a watermelon. python3 bowltex.py"""
import numpy as np,os
from PIL import Image,ImageDraw,ImageFilter
D=os.path.dirname(os.path.abspath(__file__))+"/tex/"; R=np.random.default_rng(5)
# lane: 39 boards across, 2048 px long = 24 units
W,H=1024,2048; a=np.zeros((H,W,3),np.float32); n=39; e=np.linspace(0,W,n+1).astype(int)
for i in range(n):
    y=0; w=e[i+1]-e[i]
    while y<H:
        h=int(R.integers(500,1100)); k=R.uniform(-1,1); c=np.array([236,190,128])+np.array([15,16,15])*k; g=np.cumsum(R.normal(0,1,(w,)))*.9; l=np.sin(np.linspace(0,R.uniform(3,9),min(h,H-y)))[:,None]*3; a[y:y+h,e[i]:e[i+1]]=c+(g[None,:]+l+R.normal(0,1.6,(min(h,H-y),w)))[:,:,None]; a[y:y+2,e[i]:e[i+1]]-=38; y+=h
    a[:,e[i]:e[i]+1]-=34
im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
im.filter(ImageFilter.GaussianBlur(.6)).save(D+"lane.png")
# melon: dark wavy stripes on light green, longitude across
W,H=1024,512; u=np.arange(W)/W*2*np.pi; v=np.arange(H)/H; U,V=np.meshgrid(u,v); N=sum(np.sin(f*U+p+q*V*6.28)*am for f,p,q,am in((9,.4,3.1,.26),(17,1.2,5.3,.20),(31,2.2,9.1,.14),(5,.3,-4.2,.22),(47,.9,13.,.10))); s=np.sin(10*U+1.15*N); t=1/(1+np.exp(-(s-.12)*9))[...,None]
g=np.sum([np.sin(f*U+p)*np.sin(q*V*6.28+p) for f,p,q in((23,.3,11),(41,1.,17),(61,2.,29))],0)[...,None]*3; C=np.array([172,214,98])*(1-t)+np.array([28,92,44])*t+g; C=C*(.88+.12*np.sin(np.pi*V))[...,None]
Image.fromarray(np.clip(C,0,255).astype(np.uint8)).save(D+"melon.png"); 
# marbled bowling ball: blue with light and violet veins
W,H=1024,512; u=np.arange(W)/W*2*np.pi; v=np.arange(H)/H*np.pi; U,V=np.meshgrid(u,v); x,y,z=np.sin(V)*np.cos(U),np.sin(V)*np.sin(U),np.cos(V)
def nz(x,y,z,k): return sum(np.sin(a*x+b*y+c*z+d)*e for a,b,c,d,e in k)
K=[[(*R.uniform(-1,1,3)*f,R.uniform(0,6.28),g) for f,g in((3,.5),(5,.35),(9,.22),(14,.12))] for _ in range(4)]; p,q=nz(x,y,z,K[0]),nz(x,y,z,K[1]); m=np.sin(3.2*(x+.9*p)+2.6*(z+.9*q)); n=np.sin(4.1*(y+.8*nz(x,y,z,K[2]))+2*(x+.7*p))
C=np.array([38,92,232])*1.; C=C+(np.array([130,196,255])-C)*(np.clip(m-.55,0,1)*1.9)[...,None].clip(0,1); C=C+(np.array([112,58,214])-C)*(np.clip(n-.35,0,1)*1.5)[...,None].clip(0,1)
Image.fromarray(np.clip(C,0,255).astype(np.uint8)).save(D+"swirl.png"); C=np.array([236,44,84])*1.; C=C+(np.array([255,188,92])-C)*(np.clip(m-.45,0,1)*1.8)[...,None].clip(0,1); C=C+(np.array([150,30,140])-C)*(np.clip(n-.40,0,1)*1.5)[...,None].clip(0,1)
Image.fromarray(np.clip(C,0,255).astype(np.uint8)).save(D+"swirlr.png"); print("ok")
