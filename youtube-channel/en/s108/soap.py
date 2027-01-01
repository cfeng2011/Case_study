"""texture of a thin soap film: interference colors of a film that gets thinner towards the top"""
import numpy as np,sys,os; D=os.path.dirname(os.path.abspath(__file__))
import skia
W_,H_=1024,256; x,y=np.meshgrid(np.linspace(0,1,W_),np.linspace(0,1,H_)); r=np.random.RandomState(5); z=np.zeros_like(x)
for k in range(1,7):
    for _ in range(3): a,b,c=r.normal(0,k*1.7),r.normal(0,k*.55),r.rand()*6.28; z+=np.sin(6.28*(a*x+b*y)+c)/k**1.25
d=260+430*y+60*z      # thickness in nanometers
rgb=np.stack([np.sin(2*np.pi*1.33*d/w)**2 for w in(640.,535.,450.)],-1); rgb=.38+.62*rgb; im=np.dstack([(rgb*255).astype(np.uint8),np.full(x.shape,255,np.uint8)]).copy()
skia.Image.fromarray(im,colorType=skia.kRGBA_8888_ColorType).save(D+"/../b3/tex/soap.png",skia.kPNG)
