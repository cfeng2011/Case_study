"""x11, step 3: for every country the level at which half of its land is under water -> half.json {code:[half level, tenth, nine tenths, highest point of the map, cells]}"""
import os,sys,json,numpy as np
D11=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp"); W11=WD+"/x11/"; FA=json.load(open(D11+"/../x07/facts.json"))
def curves(X,idm,unit=8):
    """area of every country per step of height (1/8 m), the cells weighted with their real size"""
    H,W=X.shape; n=70000; C=np.zeros((202,n//1),np.float32)
    for y in range(0,H,512):
        i=idm[y:y+512]; k=i>0; w=np.broadcast_to(np.cos(np.radians(90-(np.arange(y,min(H,y+512))+.5)/H*180))[:,None],i.shape)[k]; C+=np.bincount(i[k].astype(np.int64)*n+X[y:y+512][k].astype(np.int64),w,202*n).reshape(202,n).astype(np.float32)
    return C
def level(c,q):
    s=np.cumsum(c,dtype=np.float64); return float(np.searchsorted(s,q*s[-1])/8)
if __name__=="__main__":
    idm=np.load(WD+"/x09/id0.npy"); F=np.load(W11+"F.npy"); h=np.load(W11+"h_raw.npy"); A=curves(F,idm); B=curves(np.clip(np.ceil(h*8),0,65534).astype(np.uint16),idm); np.save(W11+"curves.npy",A); out={}
    for i,f in enumerate(FA): a,b=A[i+1],B[i+1]; out[f["c"]]=[level(a,.5),level(b,.5),level(a,.1),level(a,.9),int((idm==i+1).sum()) if f["area"]<3000 else None]
    json.dump(out,open(W11+"half_raw.json","w")); nm={f["c"]:f["n"] for f in FA}; o=sorted(out,key=lambda c:out[c][0])
    for c in o: v=out[c]; print("%-26s half %7.1f  bathtub %7.1f  %s   10%% %7.1f  90%% %7.1f %s"%(nm[c],v[0],v[1],"  <--" if abs(v[0]-v[1])>max(3,.06*v[0]) else "     ",v[2],v[3],"cells %d"%v[4] if v[4] else ""))
