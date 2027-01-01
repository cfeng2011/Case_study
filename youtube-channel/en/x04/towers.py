"""Landmarks for the smallest planets, each as one picture with a clear background: en/x04/art/NAME.png (git-ignored) + sizes in art.json {NAME: [width in km, height of the ground line above the lower edge in km, pixels per km]}. 1 unit = 10 m, for the mountain 1 unit = 100 m. `$BL en/x04/towers.py OUT NAME…`"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../x02")
from ants import *
from sE import mount
def ortho(out,name,w,h,z0,W,km,elev=5.):
    """w x h units, lower edge z0 under the ground"""
    s=bpy.context.scene; d=bpy.data.cameras.new("o"); d.type="ORTHO"; d.ortho_scale=max(w,h); d.clip_end=90000; o=put(bpy.data.objects.new("o",d)); e=math.radians(elev); cz=z0+h/2; dist=12000; aim(o,(0,-dist*math.cos(e),cz+dist*math.sin(e)),(0,0,cz)); s.camera=o
    r=s.render; r.resolution_x,r.resolution_y=W,int(W*h/w); r.film_transparent=True; r.image_settings.file_format="PNG"; r.image_settings.color_mode="RGBA"; s.cycles.samples=24; r.threads_mode="FIXED"; r.threads=int(os.environ.get("BT","3")); r.filepath=f"{out}/{name}.png"; bpy.ops.render.render(write_still=True); print("DONE",name,flush=True); return [w*km,-z0*km,W/(w*km)]
def light(): reset("#A9D8FF",.85,expo=.05); sun("sun",(.50,.72,-.80),4.0,5,"#FFF3DC")
COL=("#F2D9B8","#E3EAF2","#D7A98C","#BFD3E8","#F0C4B4")
def city(n,w,hmax,seed,cols=COL,lo=3.,depth=5):
    rg=np.random.default_rng(seed); M=[mat("bd%d%s"%(i,seed),c,.8,tex="windows",emit=.03) for i,c in enumerate(cols)]; L=[]
    for j in range(depth):
        x=-w/2
        while x<w/2:
            a=rg.uniform(4.2,7.4); u=abs(x)/(w/2); h=rg.uniform(lo,hmax*(.35+.16*j))*(1-.55*u**2)*(1+.25*j); L.append((x+a/2,30+j*11.,0,a,6.,h,int(rg.integers(len(cols)))))
            if h>.35*hmax and rg.uniform()<.5: L.append((x+a/2,30+j*11.,h,a*.62,3.8,h*rg.uniform(.10,.28),int(rg.integers(len(cols)))))
            x+=a+rg.uniform(.2,1.4)
    boxes("city",L,M,.27)
def trees(n,w,y,seed):
    rg=np.random.default_rng(seed); g=[mat("tg%d"%i,c,.9) for i,c in enumerate(("#4E9E46","#66B455","#3F8B45"))]
    for i in range(n): x=rg.uniform(-w/2,w/2); m=g[i%3]; [ball("tr",(x+dx,y+rg.uniform(-3,3),1.1+dz),r,m,12) for dx,dz,r in((0,0,1.),(.75,-.35,.7),(-.65,-.25,.75))]
def nyback(o): light(); city(0,300,12.5,5); trees(110,290,20,3); return ortho(o,"nyback",300,42,-2,3600,.01)
def esb(o):
    light(); w=mat("esb","#F3E6C8",.75,tex="windows",emit=.05); boxes("e",[(0,0,0,13.5,9,5.,0),(0,0,5,11,7.6,6,0),(0,0,11,8.6,6.2,21,0),(0,0,32,6.4,5,3,0),(0,0,35,4.2,3.6,3.1,0)],[w],.30); lathe("em",[(1.25,38.1),(1.15,40.3),(.5,41.),(.22,41.6),(.09,44.3),(0,44.3)],mat("esm","#DDE4EC",.35,metal=.5),24); return ortho(o,"esb",17,47.5,-1.5,760,.01)
def dubai(o): light(); city(0,420,17,9,("#CFE3F2","#F4E4C9","#DCEBF5","#EBD5B3","#BFD9EA"),2.,5); trees(60,400,20,8); return ortho(o,"dubai",420,62,-2,4000,.01)
def burj(o):
    light(); g=mat("bjg","#CFE0EE",.28,tex="windows",spec=.6,coat=.5,emit=.03); m=mat("bjm","#E8EEF4",.3,metal=.6); st=[]; n=0
    for j in range(8,0,-1):
        for k in range(3): a=math.radians(90+120*k+180); h=82.8*(.70-.070*(j-1)-.0235*k)+0; d=.55+j*.66; st.append((d*math.cos(a),d*math.sin(a),h,1.05-.035*j))
    for x,y,h,r in st:
        if h>1: lathe("bw",[(0,0),(r,0),(r,h),(r*.86,h+.25),(0,h+.25)],g,26).location=(x,y,0)
    lathe("bc",[(0,0),(1.35,0),(1.35,58.5),(1.0,59.),(1.0,64.),(.70,64.5),(.70,69.),(.42,69.5),(.38,74.),(.17,74.6),(.06,82.8),(0,82.8)],m,30)
    for z in range(4,62,7): lathe("br",[(0,z),(1.42,z),(1.42,z+.35),(0,z+.35)],m,26)
    return ortho(o,"burj",17,87,-1.5,820,.01,3.)
def everest(o):
    light(); ms=rampmat("hm",[(0.,"#5E9A48"),(.20,"#6F9458"),(.38,"#66748A"),(.56,"#7E8BA0"),(.66,"#F6FAFF"),(1.,"#FFFFFF")],noise=.22,scale=7.); rg=np.random.default_rng(3)
    for i in range(15): x=-150+i*21.5+rg.uniform(-7,7); hh=rg.uniform(20,46)*(1-.35*abs(x)/170); q=mount("m%d"%i,1.,1.,40+i,ms,(34,80)); q.location=(x,rg.uniform(70,150),-.3); q.scale=(hh*1.5,hh*1.4,hh); q.rotation_euler=(0,0,rg.uniform(0,6.3))
    mount("ev",96.,88.5,7,rampmat("evm",[(0.,"#5B8A4C"),(.07,"#56657C"),(.24,"#5D6C84"),(.50,"#74839B"),(.60,"#EDF4FF"),(1.,"#FFFFFF")],noise=.20,scale=6.),(70,170),.42); return ortho(o,"everest",340,96,-3,3400,.1,6.)
if __name__=="__main__":
    out=sys.argv[1]; os.makedirs(out,exist_ok=True); R={}; f=out+"/art.json"
    for k in sys.argv[2:]: R=json.load(open(f)) if os.path.exists(f) else {}; R[k]=globals()[k](out); json.dump(R,open(f,"w"),indent=0)
