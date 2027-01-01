"""x09: who wins from the last five on, with the thin and with the thick laser"""
import sys; from lib9 import *
FIVE=["va","mc","nr","sm","sg"]; I5=[IX[c] for c in FIVE]; rg=np.random.default_rng(3)
for w in(0.,100.):
    n=rnd(8000000 if w==0 else 2000000,77+int(w)); h=hits(n,w)[:,I5]; p=h.mean(0); k=np.flatnonzero(h.any(1)); E=h[k]      # only the lines that touch one of the five matter
    win=np.zeros(6); G=200000
    for g in range(G):
        al=np.ones(5,bool)
        while al.sum()>1:
            r=rg.integers(0,len(E),12)
            for x in r:
                al&=~E[x]
                if al.sum()<=1: break
        win[np.flatnonzero(al)[0] if al.any() else 5]+=1
    print("laser",w,"km: chance per line",dict(zip(FIVE,[f"1 in {1/x:.0f}" for x in p])),"wins",dict(zip(FIVE+["nobody"],(100*win/G).round(1))),"lines until the first hit",round(1/h.any(1).mean()))
