"""Textures for the paper that is folded 42 times: tex/plines.png (the edge of a pile of sheets), tex/galaxy.png (a spiral galaxy seen from above)."""
import numpy as np,os
from PIL import Image,ImageFilter
T=os.path.dirname(os.path.abspath(__file__))+"/tex/"; rg=np.random.default_rng(3)
def plines(n=512,k=34):
    a=np.ones((n,64))*1.; y=0
    for i in range(k): y=(i+.5+rg.uniform(-.22,.22))*n/k; d=np.abs(np.arange(n)-y); a[:]=a-(rg.uniform(.16,.42)*np.exp(-(d/2.0)**2))[:,None]
    g=np.clip(a,0,1); im=np.stack([g*.5+.5*g**1.2,g*.5+.5*g**1.1,g],-1); Image.fromarray((im*255).astype(np.uint8)).save(T+"plines.png")
def galaxy(n=1600):
    y,x=np.mgrid[0:n,0:n]/(n-1)*2-1.; r=np.hypot(x,y)+1e-6; th=np.arctan2(y,x)
    def noise(c,s): q=Image.fromarray((rg.random((c,c))*255).astype(np.uint8)).resize((n,n),Image.BICUBIC); return np.asarray(q.filter(ImageFilter.GaussianBlur(s)),float)/255
    N=.5*noise(18,8)+.3*noise(46,4)+.2*noise(120,1.5); w=(N-.5)*1.5; ph=th*2-np.log(r)*5.6+w*1.4; arm=(.5+.5*np.cos(ph))**2.6+.42*(.5+.5*np.cos(ph+math_pi))**4; disc=np.exp(-r*2.5)*np.clip((.985-r)/.16,0,1); lane=1-.55*(.5+.5*np.cos(ph+1.15))**6*np.clip(r*4-.4,0,1)
    b=disc*(.20+2.35*arm)*(.55+.9*N)*lane; core=np.exp(-(r/.115)**2)*1.7+np.exp(-(r/.26)**2)*.55; c=np.zeros((n,n,3)); blue=np.array([.50,.66,1.]); warm=np.array([1.,.80,.52]); mixw=np.clip(1.15-r*2.4,0,1)[...,None]; c+=b[...,None]*(blue*(1-mixw)+warm*mixw)*1.25+core[...,None]*np.array([1.,.86,.62])
    for i in range(5200):       # single stars along the arms
        q=rg.exponential(.33); a=rg.uniform(0,2*np.pi)
        if q>.95: continue
        px,py=int((q*np.cos(a)+1)/2*(n-1)),int((q*np.sin(a)+1)/2*(n-1)); v=.25+.75*rg.random()**4
        if rg.random()<.25+.9*arm[py,px]: c[py:py+2,px:px+2]+=v*np.array([(.8,.88,1.),(1.,.95,.85),(1.,.72,.82)][int(rg.integers(3))])
    bg=np.array([7,10,27])/255.; c=1-np.exp(-c*1.35); c=bg+(1-bg)*c; Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save(T+"galaxy.png")
math_pi=np.pi
if __name__=="__main__": plines(); galaxy(); print("ok")
