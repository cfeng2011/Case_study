"""x17: things that lie on the map: the Great Lakes and the Mississippi (Natural Earth), Route 66 (its towns), all in the map's units. CV's python: over17.py DLDIR OUT"""
import json,sys,os,numpy as np,cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from geo17 import albers,area
D,OUT=sys.argv[1:3]; O={}
LK=json.load(open(D+"/nelakes/ne_10m_lakes.geojson")); mi=(3958.8/1300)**2
for name,key,sea in(("Lake Superior","superior",1),("Lake Michigan","michigan",1),("Lake Huron","huron",1),("Lake Erie","erie",1),("Lake Ontario","ontario",1)):
    f=[f for f in LK["features"] if f["properties"]["name"]==name]; assert f,name; g=f[0]["geometry"]; P=g["coordinates"] if g["type"]=="MultiPolygon" else [g["coordinates"]]; R=[]
    for poly in P:
        for r in poly: p=np.array(r)[:,:2]; u,v=albers(p[:,0],p[:,1]); e=cv2.approxPolyDP(np.stack([u,v],1).astype(np.float32)[:,None],.10,True)[:,0]; R.append(e)
    R.sort(key=lambda p:-abs(area(p))); print(name,"rings",len(R),"lake without its islands, square miles",round(mi*(abs(area(R[0]))-sum(abs(area(p)) for p in R[1:]))),"points",sum(len(p) for p in R)); O[key]=[[[round(float(x),2),round(float(y),2)] for x,y in p] for p in R if len(p)>2]
J=json.load(open(D+"/nerivers/ne_10m_rivers_lake_centerlines.geojson")); L=[]
for f in J["features"]:
    if f["properties"].get("name")=="Mississippi": g=f["geometry"]; L+=g["coordinates"] if g["type"]=="MultiLineString" else [g["coordinates"]]
print("pieces of the Mississippi",len(L),[(len(l),[round(v,1) for v in l[0]],[round(v,1) for v in l[-1]]) for l in L])
L=[np.array(l)[:,:2] for l in L]; L.sort(key=lambda l:-max(l[0,1],l[-1,1])); L=[l for l in L if len(l)>20]; cur=next(l for l in L if len(l)==30); L=[l for l in L if l is not cur]; cur=cur if np.hypot(*(cur[0]-(-95.2,47.2)))<np.hypot(*(cur[-1]-(-95.2,47.2))) else cur[::-1]
while L:
    i=min(range(len(L)),key=lambda i:min(np.hypot(*(L[i][0]-cur[-1])),np.hypot(*(L[i][-1]-cur[-1])))); l=L.pop(i); a,b=np.hypot(*(l[0]-cur[-1])),np.hypot(*(l[-1]-cur[-1]))
    if min(a,b)>1.2: print("gap",round(min(a,b),2),"skipped",len(l)); continue
    cur=np.concatenate([cur,l if a<=b else l[::-1]])
print("Mississippi from",cur[0],"to",cur[-1],len(cur)); u,v=albers(cur[:,0],cur[:,1]); e=cv2.approxPolyDP(np.stack([u,v],1).astype(np.float32)[:,None],.15,False)[:,0]; O["river"]=[[round(float(x),2),round(float(y),2)] for x,y in e]; print("points",len(e))
T66=[("Chicago",-87.62,41.88),("Joliet",-88.08,41.52),("Bloomington",-88.99,40.48),("Springfield IL",-89.65,39.80),("St. Louis",-90.20,38.63),("Rolla",-91.77,37.95),("Springfield MO",-93.29,37.21),("Joplin",-94.51,37.08),("Galena KS",-94.64,37.08),("Baxter Springs KS",-94.74,37.02),("Vinita",-95.15,36.64),("Tulsa",-95.99,36.15),("Oklahoma City",-97.52,35.47),("Clinton",-98.97,35.52),("Shamrock",-100.25,35.21),("Amarillo",-101.83,35.20),("Tucumcari",-103.72,35.17),("Santa Rosa",-104.68,34.94),("Albuquerque",-106.65,35.08),("Gallup",-108.74,35.53),("Holbrook",-110.16,34.90),("Flagstaff",-111.65,35.20),("Seligman",-112.87,35.33),("Kingman",-114.05,35.19),("Needles",-114.61,34.85),("Barstow",-117.02,34.90),("San Bernardino",-117.29,34.11),("Santa Monica",-118.49,34.01)]
u,v=albers(np.array([t[1] for t in T66]),np.array([t[2] for t in T66])); O["r66"]=[[round(float(a),2),round(float(b),2)] for a,b in zip(u,v)]; O["towns"]=[t[0] for t in T66]
CAP=dict(Burj=(0,0)); json.dump(O,open(OUT,"w"),separators=(",",":")); print(os.path.getsize(OUT)//1024,"KB")
