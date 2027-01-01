"""x11: the numbers of the film. levels.json: at which level of the sea half of every country is underwater (m); share.npz: how much of every country is underwater at every meter (0 … 9000) and its land sorted by height.
A point counts as underwater when it is lower than the sea; dikes don't count. Heights: ETOPO 2022, 15 arc seconds (460 m); borders: Natural Earth 1:10m. The ring islands that are too flat for this map get 2 m (their ground is 1 to 2 m high)."""
import json,os,sys,numpy as np; D11=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D11)
ATOLL=dict(mv=1.5,tv=1.6,ki=1.7,mh=1.8,bs=1.9)
if __name__=="__main__":
    import fine11 as f
    T,A=f.table(); LV={}; N=9001; SH=np.zeros((len(f.FA),N),np.float32); Q=np.zeros((len(f.FA),512),np.float32)
    for i,q in enumerate(f.FA):
        c=q["c"]; a=A[i+1]; k=int(500*8)
        if c in ATOLL: LV[c]=ATOLL[c]; SH[i]=np.clip(.5*np.arange(N)/ATOLL[c],0,1); Q[i]=np.linspace(0,4,512); continue
        LV[c]=round(T[c]["half"],1); a=a.copy(); land=a[:k].sum() if T[c]["low"]<-60 and c not in("il","jo","ps","us","eg","dj","er","et","az","kz","ru","tm","ir","ar","cn","dz","ly","ma") else 0.
        s=np.cumsum(a)/a.sum(); SH[i]=s[np.minimum(k+np.arange(N)*8,len(s)-1)]; Q[i]=np.searchsorted(s,(np.arange(512)+.5)/512)/8-500
    O=sorted(LV,key=LV.get); json.dump(dict(level=LV,order=O),open(D11+"/levels.json","w")); np.savez_compressed(D11+"/share.npz",share=(SH*65535).astype(np.uint16),sorted=Q.astype(np.float16)); nm={q["c"]:q["n"] for q in f.FA}; print(len(O),[(nm[c],LV[c]) for c in O[:28]]); print([(nm[c],LV[c]) for c in O[-14:]]); I={q["c"]:i for i,q in enumerate(f.FA)}; print({c:[round(float(SH[I[c],l]),3) for l in (0,2,27,203,1400,1517,2743,3329)] for c in ("nl","dk","de","ls","np","kg","bt","tj")})
