"""x22: does ONE big country fit into the outline? All places, 3 degrees at a time on a coarse grid; then the six best directions again in steps of .5 degrees on a fine grid. Prints how much of it always stays outside and keeps the best place.
python3 giant22.py OUTLINE CODE…  → $WORK/x21/giant_OUTLINE.json"""
import sys,os,math,json,time; FD=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[FD,FD+"/../b3",FD+"/../x09"]
import numpy as np,skia
from scipy import fft as F
import tiles as TL
from fit22 import Box,shape,WH,BL
def pic(w,h,f): q=skia.Surface(w,h); c=q.getCanvas(); f(c); return q.makeImageSnapshot().toarray()[:,:,0]
def level(name,code,dirs,g):
    """the smallest area outside for every direction: [(km² outside, x, y, direction)]; pixels count by how much they are covered"""
    b=Box(name,g); o=skia.Path(); o.addPoly([skia.Point(float(x),float(y)) for x,y in b.r],True); R=TL.load([code])[code]["R"]; m=int(2*R/g)+5; w,h=b.w,b.h
    def f(c): c.clear(skia.ColorWHITE); c.translate(m,m); c.scale(1/g,1/g); c.translate(-float(b.lo[0]),-float(b.lo[1])); c.drawPath(o,BL)
    ny,nx=F.next_fast_len(h+3*m,True),F.next_fast_len(w+3*m,True); A=np.ones((ny,nx),np.float32); A[:h+2*m,:w+2*m]=pic(w+2*m,h+2*m,f)/255.; FA=F.rfft2(A); L=[]
    for d in dirs:
        def f(c): c.clear(skia.ColorBLACK); c.translate(m/2,m/2); c.scale(1/g,1/g); c.rotate(float(d)); c.drawPath(shape(code),WH)
        P=np.zeros((ny,nx),np.float32); P[:m,:m]=pic(m,m,f)/255.; q=F.irfft2(FA*np.conj(F.rfft2(P)),s=(ny,nx))[:h+m,:w+m]; k=int(np.argmin(q)); y,x=divmod(k,q.shape[1]); L.append((float(q.flat[k])*g*g,float(b.lo[0]+(x+m/2-m)*g),float(b.lo[1]+(y+m/2-m)*g),float(d)%360))
    return sorted(L)
if __name__=="__main__":
    n=sys.argv[1]; f=os.environ["WORK"]+f"/x21/giant_{n}.json"; J=json.load(open(f)) if os.path.exists(f) else {}; K=Box(n,10.).L["km2"]
    for c in sys.argv[2:]:
        z=time.time(); L=level(n,c,range(0,360,3),14.); T=[]
        for v in L:
            if all(min(abs(v[3]-t),360-abs(v[3]-t))>5 for t in T): T.append(v[3])
            if len(T)==5: break
        M=level(n,c,[t+x*.5 for t in T for x in range(-6,7)],5.); k=TL.load([c])[c]["km2"]; J[c]=dict(out=M[0][0],x=M[0][1],y=M[0][2],turn=M[0][3],km2=k,share=k/K); print(c,f"area {k/K*100:.0f} % of the box | best place: {M[0][0]/1e3:.1f} thousand km² outside ({M[0][0]/k*100:.1f} % of it), turned by {M[0][3]:.1f}°",round(time.time()-z),"s",flush=True); json.dump(J,open(f,"w"))
