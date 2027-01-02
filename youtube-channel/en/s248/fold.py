"""How often the paper is folded at the second t (shared by scene.py and render.py), and how the picture of the tower changes with it."""
def _sm(u): u=max(0.,min(1.,u)); return u*u*(3-2*u)
def _lin(x,X,Y):
    if x<=X[0]: return Y[0]
    for a,b,p,q in zip(X,X[1:],Y,Y[1:]):
        if x<=b: return p+(q-p)*(x-a)/(b-a)
    return Y[-1]
def keys(B): return [(B["sev"]-.50,4.2),(B["sev"]+.12,7),(B["fou"]-.42,7),(B["fou"]+.42,14),(B["twe"]-.42,14),(B["twe"]+.50,24),(B["thi"]-.42,24),(B["thi"]+.42,30),(B["fort"]-.42,30),(B["moo"]+.05,42),(1e9,42)]
def nf(t,B):
    K=keys(B)
    if t<=K[0][0]: return K[0][1]
    for (a,p),(b,q) in zip(K,K[1:]):
        if t<=b: return p+(q-p)*_sm((t-a)/(b-a))
HP=lambda n:_lin(n,[4,7,14,20,42],[.16,1.0,3.85,6.1,6.3])      # height of the tower in the picture
WT=lambda n:_lin(n,[4,7,14,24,30,42],[1.9,1.5,1.0,.66,.50,.24])
XT=lambda n:-2.35*(1-_sm((n-7)/5.))
NI=lambda h:__import__("math").log2(h/1e-4)        # the number of folds for a height in meters
