"""Skin of an orange (s210): bright orange with small pores."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from tex import *
def main():
    W,H=1024,1024; n1,n2=noise(W,H,4,13,4),noise(W,H,26,4,3); a=np.array([255,132,22.])[None,None]*(.90+.16*n1[:,:,None])+np.array([0,26,8.])[None,None]*n2[:,:,None]; r=np.random.default_rng(2); D_=np.zeros((H,W)); yy,xx=np.mgrid[-4:5,-4:5]; k=np.exp(-(xx**2+yy**2)/5.)
    for _ in range(5200): y,x=r.integers(0,H),r.integers(0,W); D_[(yy+y)%H,(xx+x)%W]=np.maximum(D_[(yy+y)%H,(xx+x)%W],k)
    a=a*(1-.20*D_[:,:,None]); arr(a,"orpeel")
if __name__=="__main__": main()
