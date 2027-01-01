"""x11: rivers cut through mountains in gorges that are narrower than a point of our height map. Without them the Hungarian plain or the Amazon valleys would look like closed bowls.
carve(h) lowers the map along the big rivers (Natural Earth, public domain), so that they can only go downhill. Only for the question how the water gets in, not for the heights themselves."""
import json,os,numpy as np
S_=os.environ.get("S","/tmp/claude-0/s/791909806012/scratchpad"); RV=S_+"/dl/nerivers/ne_10m_rivers_lake_centerlines.geojson"
def lines():
    for f in json.load(open(RV))["features"]:
        g=f["geometry"]
        if not g: continue
        for c in (g["coordinates"] if g["type"]=="MultiLineString" else [g["coordinates"]]): yield f["properties"].get("name") or "",f["properties"].get("rivernum") or 0,np.array(c,float)[:,:2]
def cells(a,H,W):
    """all points of the map along a line, neighbors touch each other"""
    x=(a[:,0]+180)/360*W-.5; y=(90-a[:,1])/180*H-.5; o=[]
    for i in range(len(a)-1): n=int(max(abs(x[i+1]-x[i]),abs(y[i+1]-y[i]))*1.5)+2; t=np.linspace(0,1,n); o.append(np.stack([x[i]+(x[i+1]-x[i])*t,y[i]+(y[i+1]-y[i])*t],1))
    q=np.round(np.concatenate(o)).astype(int); k=np.concatenate([[True],(np.diff(q,axis=0)!=0).any(1)]); q=q[k]; return q[:,0]%W,np.clip(q[:,1],0,H-1)
def carve(h):
    H,W=h.shape; r=h.copy(); L=[]
    for n,k,a in lines():
        x,y=cells(a,H,W)
        if len(x)<3: continue
        p=h[y,x]; m=max(2,len(p)//6); L.append((n,x,y,p,float(np.median(p[:m])),float(np.median(p[-m:]))))
    for turn in range(3):      # a side river may end in a part of the main river that is lowered only now
        for n,x,y,p,a,b in L:
            q=r[y,x]; z=q if a>=b else q[::-1]; c=np.minimum.accumulate(z); c=c if a>=b else c[::-1]; r[y,x]=np.minimum(r[y,x],c)
    return r
