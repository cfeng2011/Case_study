"""textures of the cut-along-the-line paper strips: colour, fine fibres, white dashes at the cut edge. python3 ptex.py"""
import os,numpy as np
from PIL import Image,ImageFilter
T=os.path.dirname(os.path.abspath(__file__))+"/tex/"; r=np.random.default_rng(4); w,h=256,256
for n,c in(("pst_red",(238,62,78)),("pst_blue",(44,118,246)),("pst_gold",(255,186,36)),("pst_mint",(40,196,150)),("pst_pink",(255,128,172))):
    f=np.asarray(Image.fromarray((r.random((h,w))*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1)),float); f=(f-f.mean())/f.std(); im=np.array(c,float)[None,None]*(1+.018*f[...,None])
    y,x=np.mgrid[0:h,0:w]; v=1-(y+.5)/h; u=(x+.5)/w; d=np.clip((.075-v)/.006,0,1)*np.clip((.30-abs(u-.5))/.01,0,1); im=im*(1-d[...,None])+np.array((255,255,255.))*d[...,None]
    Image.fromarray(np.clip(im,0,255).astype(np.uint8)).save(T+n+".png")
