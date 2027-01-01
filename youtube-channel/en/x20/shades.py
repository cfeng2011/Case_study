"""x20: today's shades of color for the old drawings. For every large area of one color in the official drawing: the color that flag-icons (current drawings, MIT) has at the same place. Writes shades.json {country: {old: new}}
python3 shades.py SRC(svg) OFF(png, official shape) ICONS(png 4:3)"""
import sys,re,json,os,numpy as np; from PIL import Image
src,off,ico=sys.argv[1:4]; H=os.path.dirname(os.path.abspath(__file__)); L=open(H+"/codes.txt").read().split(); O={}; SKIP={"ss","kg","by","sy","hn","np"}
def rgb(h): h=h[1:]; h="".join(c*2 for c in h) if len(h)==3 else h; return np.array([int(h[i:i+2],16) for i in(0,2,4)],float)
for k in L:
    if k in SKIP: continue
    s=open(f"{src}/{k}.svg",encoding="utf-8").read(); T=sorted(set(re.findall(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b",s))); im=Image.open(f"{off}/{k}.png").convert("RGBA"); bg=Image.new("RGBA",im.size,(255,255,255,255)); bg.alpha_composite(im); A=np.asarray(bg.convert("RGB"),float)[::3,::3]; B=np.asarray(Image.open(f"{ico}/{k}.png").convert("RGB"),float); m={}
    for h in T:
        c=rgb(h); M=np.abs(A-c).max(-1)<=2; a=M.mean()
        if a<.012: continue
        y,x=np.nonzero(M); j=np.random.default_rng(1).choice(len(y),min(5000,len(y)),replace=False); y=(y[j]+.5)/A.shape[0]; x=(x[j]+.5)/A.shape[1]; q=B[(y*B.shape[0]).astype(int),(x*B.shape[1]).astype(int)]; u,n=np.unique(q.astype(int)//6,axis=0,return_counts=True); z=u[n.argmax()]; w=np.all(q.astype(int)//6==z,1); share=w.mean(); d=np.median(q[w],0); far=np.abs(d-c).max()
        if far<=6 or share<.45: continue
        if min(c)>=250 or max(c)<=6 or min(d)>=250 or max(d)<=6: continue          # white and black stay
        if far>120: print("   ?",k,h,d,round(share,2)); continue
        m[h]="#%02X%02X%02X"%tuple(int(round(v)) for v in d)
    if len(set(m.values()))<len(m): print("   two colors become one:",k,m); m={}
    if m: O[k]=m
json.dump(O,open(H+"/shades.json","w"),indent=0); print(len(O),"flags get new shades"); print({k:v for k,v in list(O.items())[:12]})
