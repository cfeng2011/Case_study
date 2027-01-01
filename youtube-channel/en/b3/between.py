"""In-between pictures for calm moments: between two rendered pictures the motion is measured (optical flow) and both are moved to the time in between.
If the two versions agree everywhere, their mix is taken; if not (something fast, a blink, an edge that uncovers something) the picture stays missing and Blender draws it.
between.py DIR two   frames 2,6,10… from their neighbours 4 apart;   between.py DIR odd   the odd frames, from 4 apart if that worked, else from 2 apart. Needs opencv (environment CV: python that has it)"""
import sys,os,json; import numpy as np
from multiprocessing import Pool
LIMIT=22.; RULE=[float(x) for x in os.environ.get("CALM","").split(",") if x]      # CALM=quantile,limit for the pictures 2 apart: a few wrong spots in a crowd do not matter
def good(e,strict):
    if not RULE: return e.max()<LIMIT
    q=np.quantile(e[::3,::3],[RULE[0],.9995]); return q[0]<(RULE[1]*.6 if strict else RULE[1]) and q[1]<RULE[1]*(1.2 if strict else 2.2)
def load(D,i): import cv2; return cv2.imread(f"{D}/p{i:05}.jpg")
def warp(im,fl,mode):
    import cv2; h,w=fl.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); return cv2.remap(im,X+fl[...,0],Y+fl[...,1],mode,borderMode=cv2.BORDER_REPLICATE)
def pair(D,i,j,U,strict=True):
    """pictures at the fractions U between i and j; None where the two sides do not agree"""
    import cv2; cv2.setNumThreads(1); a,c=load(D,i),load(D,j)
    if a is None or c is None: return [None]*len(U)
    ga,gc=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in(a,c)]; q=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); f=q.calc(ga,gc,None); b=q.calc(gc,ga,None); R=[]
    for u in U:
        fm=np.dstack([warp(f[...,k],-u*f,cv2.INTER_LINEAR) for k in(0,1)]); bm=np.dstack([warp(b[...,k],-(1-u)*b,cv2.INTER_LINEAR) for k in(0,1)]); A=warp(a,-u*fm,cv2.INTER_LANCZOS4); C=warp(c,-(1-u)*bm,cv2.INTER_LANCZOS4)
        R.append(cv2.addWeighted(A,1-u,C,u,0) if good(cv2.blur(cv2.absdiff(A,C).astype(np.float32).max(2),(9,9)),strict) else None)
    return R
def save(D,i,im): import cv2; cv2.imwrite(f"{D}/t{i:05}.jpg",im,[cv2.IMWRITE_JPEG_QUALITY,95]); os.replace(f"{D}/t{i:05}.jpg",f"{D}/p{i:05}.jpg")
def two(q):
    D,i=q; r=pair(D,i-2,i+2,[.5])[0]; r is not None and save(D,i,r); return [i] if r is not None else []
def odd(q):
    D,k,calm=q; o=[]      # block k … k+4
    if calm:
        for i,r in zip((k+1,k+3),pair(D,k,k+4,[.25,.75])): r is not None and (save(D,i,r),o.append(i))
    for i in (k+1,k+3):
        if i not in o and not os.path.exists(f"{D}/p{i:05}.jpg"): r=pair(D,i-1,i+1,[.5],False)[0]; r is not None and (save(D,i,r),o.append(i))
    return o
if __name__=="__main__":
    D,m=sys.argv[1:3]; have=lambda i:os.path.exists(f"{D}/p{i:05}.jpg"); n=max(int(x[1:6]) for x in os.listdir(D) if x[0]=="p" and x.endswith(".jpg"))+1; L=f"{D}/calc.json"; done=set(json.load(open(L))) if os.path.exists(L) else set()
    with Pool(4) as p: R=p.map(two,[(D,i) for i in range(2,n-2,4) if not have(i)],chunksize=4) if m=="two" else p.map(odd,[(D,k,k+2 in done) for k in range(0,n-4,4) if not(have(k+1) and have(k+3))],chunksize=4)
    new=[i for r in R for i in r]; json.dump(sorted(done|set(new)),open(L,"w")); print(m,len(new),"computed of",len(R)*(1 if m=="two" else 2))
