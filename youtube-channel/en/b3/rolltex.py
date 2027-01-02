"""Pictures for the paper roll: the end of a roll (thin rings of paper) and bathroom tiles. Writes b3/tex/rollend.png and b3/tex/bath.png"""
import numpy as np,os,math
from PIL import Image,ImageFilter
T=os.path.dirname(os.path.abspath(__file__))+"/tex/"; n=1400; y,x=np.mgrid[0:n,0:n]; x=(x-n/2+.5)/(n/2); y=(y-n/2+.5)/(n/2); r=np.hypot(x,y); a=np.arctan2(y,x); g=np.random.default_rng(4)
K=44; ph=(r*K+.5*a/np.pi+.10*np.sin(3*a+9*r)+.06*np.sin(7*a+21*r)); w=np.abs(ph%1-.5)*2; line=np.clip((w-.72)/.28,0,1)
nz=np.asarray(Image.fromarray((g.random((n//4,n//4))*255).astype("uint8")).resize((n,n)).filter(ImageFilter.GaussianBlur(3)),float)/255-.5; var=np.interp((ph//1),np.arange(-2,K*2),g.random(K*2+2)*.05)
v=.965-.24*line-var+.06*nz; img=np.stack([v,v*.985,v*.955],-1); Image.fromarray((np.clip(img,0,1)*255).astype("uint8")).save(T+"rollend.png")
m=1024; q=4; c=m//q; o=np.zeros((m,m,3)); base=np.array([.16,.62,.70])
for i in range(q):
    for j in range(q): o[i*c:(i+1)*c,j*c:(j+1)*c]=base*(1+.10*(g.random()-.5))
yy,xx=np.mgrid[0:m,0:m]; d=np.minimum.reduce([xx%c,c-1-xx%c,yy%c,c-1-yy%c]).astype(float); edge=np.clip((d-5)/3,0,1)[...,None]; hi=(np.clip(1-np.abs(d-13)/5,0,1)*.10)[...,None]; o=(o+hi)*edge+np.array([.86,.95,.95])*(1-edge); Image.fromarray((np.clip(o,0,1)*255).astype("uint8")).save(T+"bath.png"); h=512; p=np.ones((h,h,3))*np.array([.975,.965,.945]); yy,xx=np.mgrid[0:h,0:h]; p-=(.05*((np.sin(xx/h*math.tau*9)*np.sin(yy/h*math.tau*9))>.86))[...,None]; p[:9][:, (xx[0]//16)%2==0]=(.62,.66,.72); Image.fromarray((np.clip(p,0,1)*255).astype("uint8")).save(T+"sheet.png"); print("ok")
