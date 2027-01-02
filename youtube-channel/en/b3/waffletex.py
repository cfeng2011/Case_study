"""The colours of a 4 x 4 waffle, b3/tex/waffle.png (the same ridges as in s213/scene.py)"""
import numpy as np,os
from PIL import Image,ImageFilter
T=os.path.dirname(os.path.abspath(__file__))+"/tex/"; n=1024; P,RW=1.10,.26; L=4*P+RW+.12; g=np.random.default_rng(6)
y,x=np.mgrid[0:n,0:n]; x=(x+.5)/n*L-L/2; y=L/2-(y+.5)/n*L; sm=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1)); rg=lambda q:np.max([sm((RW/2+.07-np.abs(q-(i-2)*P))/.14) for i in range(5)],0); r=np.maximum(rg(x),rg(y))
def nz(s): a=np.asarray(Image.fromarray((g.random((n,n))*255).astype("uint8")).filter(ImageFilter.GaussianBlur(s)),float); return (a-a.mean())/a.std()
m=.5*nz(28)+.35*nz(9)+.25*nz(2.5); lo=np.array([.985,.800,.430]); hi=np.array([.800,.455,.130]); k=np.clip(r*.80+.10*m+.06,0,1)[...,None]; c=lo*(1-k)+hi*k; c*=(1-.22*np.clip(nz(40)*.5+r*.3,0,1)[...,None]); Image.fromarray((np.clip(c,0,1)*255).astype("uint8")).save(T+"waffle.png"); print("ok")
