"""x09: random lines around the globe from Python (lines.cpp as a library)"""
import os,ctypes,json,numpy as np
D9=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); W9=WD+"/x09/"
F=json.load(open(D9+"/../x07/facts.json")); NM=[f["n"] for f in F]; CC=[f["c"] for f in F]; IX={c:i for i,c in enumerate(CC)}; Z=np.load(D9+"/geo.npz"); WHO=Z["who"]; NP=len(WHO)
L=ctypes.CDLL(W9+"lines.so"); L.init((W9+"hull.txt").encode()); _d=np.ctypeslib.ndpointer(np.float64,flags="C"); _b=np.ctypeslib.ndpointer(np.uint8,flags="C")
L.hits.argtypes=[ctypes.c_long,_d,ctypes.c_double,_b]; L.pieces.argtypes=[ctypes.c_long,_d,ctypes.c_double,_b]; L.rnd.argtypes=[ctypes.c_long,ctypes.c_uint64,_d]
def rnd(n,seed): o=np.zeros((n,3)); L.rnd(n,seed,o); return o
def hits(n,w=0.): n=np.ascontiguousarray(np.atleast_2d(n),np.float64); o=np.zeros((len(n),len(CC)),np.uint8); L.hits(len(n),n,w,o); return o.astype(bool)
def pieces(n,w=0.): n=np.ascontiguousarray(np.atleast_2d(n),np.float64); o=np.zeros((len(n),NP),np.uint8); L.pieces(len(n),n,w,o); return o.astype(bool)
