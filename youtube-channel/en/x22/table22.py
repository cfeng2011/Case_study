"""x22, the big table: which country fits into which outline in one piece (turning allowed, no mirror, no cutting)? Coarse search, all directions in steps of 5 degrees.
python3 table22.py run | show        → $WORK/x22/table.json: {"container|country": [share of area, share that always stays outside, turned by]}"""
import sys,os,json,math,time; TD_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[TD_,TD_+"/../b3",TD_+"/../x09"]
import multiprocessing as mp
import tiles as TL,lands as LA
from giant22 import level
BOX="ru us cn br au ca in ar kz dz mx sa ir mn eg mg fr es se no de pl tr ua cd ng za so cl pe co bo et td ly pk af mm th vn it gb jp fi nz cu kr ro gr texas alaska california florida greenland africa southamerica antarctica mediterranean".split()
WHO="cl no vn it jp gb nz cu pt se fi so hr il gm la mz mw pa np gr th mm ir sa cd pl my dk fr de es tr ua in us cn br au ca mx eg mg ar kz dz mn cf td ng za pe co bo et af pk kr kp ro bg ie is ly sd tz ke zm cm ph id ec py uy na bw".split()
F_=os.environ["WORK"]+"/x22/table.json"
def one(a):
    n,c=a; K=LA.land(n)["km2"]; k=TL.load([c])[c]["km2"]; L=level(n,c,range(0,360,5),math.sqrt(K)/110)[0]; return f"{n}|{c}",[k/K,L[0]/k,L[3]]
if __name__=="__main__":
    os.makedirs(os.path.dirname(F_),exist_ok=True); J=json.load(open(F_)) if os.path.exists(F_) else {}
    if sys.argv[1]=="run":
        LA.land("fr"); D=TL.load(WHO); Q=[(n,c) for n in BOX for c in WHO if c!=n and .07<D[c]["km2"]/LA.land(n)["km2"]<1.02 and f"{n}|{c}" not in J]; print(len(Q),"pairs",flush=True); z=time.time()
        with mp.get_context("fork").Pool(3) as p:
            for i,(k,v) in enumerate(p.imap_unordered(one,Q,2)):
                J[k]=v
                if i%40==39: json.dump(J,open(F_,"w")); print(i+1,round(time.time()-z),"s",flush=True)
        json.dump(J,open(F_,"w")); print("done",round(time.time()-z),"s")
    else:
        f=lambda L,n: [print("  ",k,f"area {v[0]*100:.0f} %, outside {v[1]*100:.2f} %, turned {v[2]:.0f}") for k,v in L[:n]]
        print("small but does not fit"); f(sorted([x for x in J.items() if x[1][1]>.012],key=lambda x:x[1][0]),60); print("large and fits"); f(sorted([x for x in J.items() if x[1][1]<.006],key=lambda x:-x[1][0]),60); print("close"); f(sorted([x for x in J.items() if .004<x[1][1]<.02],key=lambda x:x[1][1]),40)
