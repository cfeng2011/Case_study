"""Boat, anchor and water level in a tank: everything from Archimedes. Lengths in scene units, masses as volumes of water."""
import numpy as np
TX,TY,TZ=5.3,2.3,3.12; LB,BB,HB=2.75,1.9,1.55; IRON=7.87; H0=2.55      # tank; boat length, width, height; density of iron; level at the start
def outline(n=60):
    """half of the boat seen from above, round at both ends"""
    x=-np.cos(np.linspace(0,np.pi,n)); return x*LB/2,BB/2*(1-abs(x)**3.)**.62
def size(t): return .70+.30*np.clip(t,0,1)**.6      # how big the outline is at the height t (0 keel, 1 rim)
_x,_y=outline(800); AREA=2*float(np.sum((_y[1:]+_y[:-1])/2*np.diff(_x)))      # area at the rim
_z=np.linspace(0,1,401); _v=np.concatenate([[0],np.cumsum((size(_z[1:])**2+size(_z[:-1])**2)/2)*(_z[1]-_z[0])])*AREA*HB
def draft(v): return float(np.interp(v,_v,_z))*HB      # how deep the boat sits when it pushes away the volume v
def vol(d): return float(np.interp(d/HB,_z,_v))      # ... and the other way round
def volume(parts,below=None):
    """volume of a union of round rods [(a,b,r)], counted on a grid"""
    P=np.array([p for a,b,r in parts for p in(a,b)],float); R=max(r for *_,r in parts); lo,hi=P.min(0)-R,P.max(0)+R; n=84; G=np.stack(np.meshgrid(*[np.linspace(l,h,n) for l,h in zip(lo,hi)],indexing="ij"),-1).reshape(-1,3); IN=np.zeros(len(G),bool)
    for a,b,r in parts: a,b=np.array(a,float),np.array(b,float); d=b-a; u=np.clip((G-a)@d/(d@d+1e-12),0,1); IN|=np.linalg.norm(G-a-u[:,None]*d,axis=1)<=r
    return float(IN.sum())*float(np.prod((hi-lo)/(n-1)))
SC=1.15; K=.135*SC; _a=[(.60*SC*np.cos(a),0,.60*SC*np.sin(a)) for a in np.linspace(np.pi*1.10,np.pi*1.90,11)]      # the anchor: shank, arms, stock, flukes, ring; origin in the middle of the arms' circle
PARTS=[((0,0,-.60*SC),(0,0,.80*SC),K)]+[(p,q,K*1.15) for p,q in zip(_a,_a[1:])]+[((-.36*SC,0,.56*SC),(.36*SC,0,.56*SC),K*.85)]+[(_a[i],(_a[i][0]*.97,0,_a[i][2]+.16*SC),K*1.5) for i in(0,-1)]
BOT=.60*SC+K*1.15; TOP=.80*SC+.13      # from the origin down to the lowest point; up to the ring
VA=volume(PARTS); WA=IRON*VA; WB=.95      # anchor: volume, weight (as water); boat with its captain
AT=TX*TY; VW=AT*H0-(WA+WB)      # the water itself, so that the level is H0 with the anchor on board
LV=dict(board=(VW+WB+WA)/AT,air=(VW+WB)/AT,ground=(VW+WB+VA)/AT); DR=dict(board=draft(WA+WB),free=draft(WB))
if __name__=="__main__":
    print(f"anchor: volume {VA:.3f}, weighs like {WA:.2f} of water; boat can carry {_v[-1]:.2f}, loaded {WA+WB:.2f}"); print("level: on board %.3f, anchor in the air %.3f, on the ground %.3f: change %.3f"%(LV["board"],LV["air"],LV["ground"],LV["ground"]-LV["board"])); print("boat sits %.2f deep, later %.2f of %.2f"%(DR["board"],DR["free"],HB),"| keel above the floor",round(LV["board"]-DR["board"],2)); assert LV["ground"]<LV["board"]<TZ and WA+WB<_v[-1]
