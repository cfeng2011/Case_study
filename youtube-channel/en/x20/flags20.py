"""x20, the flags in their official shapes: 195 real ones and the nine fakes (plus the flag in the hallway).
Source: npm package svg-country-flags (drawings from Wikimedia Commons, public domain); changed since then: Kyrgyzstan, South Sudan, Belarus (current files from Wikimedia Commons), Syria (own drawing after the constitution of 2025), Honduras (navy blue again since 27 January 2026).
python3 flags20.py SRC NOW OUT : writes the changed SVG files to OUT/svg and draws everything with draw.js to OUT/fl"""
import sys,os,re,math,json,subprocess
def star(x,y,r,col,rot=0.):
    p=[(x+(r if i%2==0 else r*.381966)*math.sin(i*math.pi/5+rot),y-(r if i%2==0 else r*.381966)*math.cos(i*math.pi/5+rot)) for i in range(10)]; return f'<polygon fill="{col}" points="'+" ".join(f"{a:.3f},{b:.3f}" for a,b in p)+'"/>'
def svg(w,h,body): return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}">{body}</svg>'
HNB="#0D3B99"; HN5=[(36,18),(46,14.8),(46,20.8),(26,14.8),(26,20.8)]; HN6=[(26,14.8),(36,14.8),(46,14.8),(26,20.8),(36,20.8),(46,20.8)]
def honduras(S): return svg(72,36,f'<rect width="72" height="36" fill="{HNB}"/><rect width="72" height="12" y="12" fill="#fff"/>'+"".join(star(x,y,2.1,HNB) for x,y in S))
def us49():
    """4 July 1959 to 4 July 1960: seven rows of seven stars, every second row moved to the right"""
    h=390.; w=741.; b='<rect width="741" height="390" fill="#B31942"/>'+"".join(f'<rect y="{30*i+30}" width="741" height="30" fill="#fff"/>' for i in range(0,12,2))+'<rect width="296.4" height="210" fill="#0A3161"/>'
    dx=296.4/15.; dy=210/8.; 
    for r in range(7):
        for k in range(7): b+=star(dx*(1+2*k+(r%2))+(.0),dy*(r+1),12.0,"#fff")
    return svg(741,390,b)
def syria(): return svg(900,600,'<rect width="900" height="600" fill="#000"/><rect width="900" height="400" fill="#fff"/><rect width="900" height="200" fill="#007A3D"/>'+"".join(star(225*(i+1),303,66,"#CE1126") for i in range(3)))
def main(src,now,out):
    R=lambda k: open(f"{src}/{k}.svg",encoding="utf-8").read(); os.makedirs(out+"/svg",exist_ok=True); os.makedirs(out+"/fl",exist_ok=True); W={}
    L=open(os.path.dirname(os.path.abspath(__file__))+"/codes.txt").read().split(); assert len(L)==195
    for k in L: W[k]=R(k)
    W["kg"]=open(now+"/Flag_of_Kyrgyzstan.svg").read(); W["ss"]=open(now+"/Flag_of_South_Sudan.svg").read(); W["by"]=open(now+"/Flag_of_Belarus.svg").read(); W["sy"]=syria(); W["hn"]=honduras(HN5)
    SH=json.load(open(os.path.dirname(os.path.abspath(__file__))+"/shades.json"))      # today's shades (shades.py)
    SH.pop("ch",0)
    for k,m in SH.items():
        for a,b in m.items(): W[k]=re.sub(re.escape(a)+r"\b",b,W[k])
    def sub(k,a,b,n=1): s=W[k]; assert s.count(a)>=1,(k,a,s.count(a)); return s.replace(a,b) if n==0 else s.replace(a,b,n)
    # ---- the nine fakes
    mx=W["mx"]; m=re.search(r'fill="(#00[0-9a-fA-F]{4})"',mx); W["mx_f"]=mx.replace(m.group(1),"#0B57B7",1)
    ar=W["ar"]; i=ar.index('<path id="loweyecontour"'); W["ar_f"]=ar[:i]+"</svg>"
    W["tt_f"]=svg(30,18,'<g transform="matrix(-1 0 0 1 30 0)">'+W["tt"][W["tt"].index(">")+1:].replace("</svg>","")+"</g>")
    W["hn_f"]=honduras(HN6)
    W["dk_f"]=sub("dk",'x="120"','x="165"')
    W["ie_f"]=svg(600,300,'<rect width="600" height="300" fill="#fff"/><rect width="200" height="300" fill="#ff883e"/><rect x="400" width="200" height="300" fill="#169b62"/>')
    assert W["dm"].count("#9461c9")==2; W["dm_f"]=W["dm"].replace("#9461c9","#1F9E4F")
    no=[c for c in re.findall(r'fill="(#[0-9a-fA-F]{6})"',W["no"])]; W["is_f"]=svg(2500,1800,f'<path d="M0,0H2500V1800H0" fill="{no[0]}"/><path d="M700,0h400V1800h-400M0,700H2500v400H0" fill="#fff"/><path d="M800,0h200V1800h-200M0,800H2500v200H0" fill="{no[-1]}"/>')
    W["tr_f"]=svg(1200,800,'<rect width="1200" height="800" fill="#E30A17"/><circle cx="375" cy="400" r="200" fill="#fff"/><circle cx="325" cy="400" r="160" fill="#E30A17"/><polygon fill="#fff" points="583.334,400 764.235,458.779 652.431,304.894 652.431,495.106 764.235,341.221"/>')
    W["us49"]=us49()
    for k,vb in(("ar","272 170 256 160"),("ar_f","272 170 256 160"),("dm","440 220 320 160"),("dm_f","440 220 320 160")): W[k+"_z"]=re.sub(r'viewBox="[^"]+"',f'viewBox="{vb}"',W[k],count=1)      # the sun and the parrot, large
    for k,s in W.items(): open(f"{out}/svg/{k}.svg","w",encoding="utf-8").write(s if "viewBox" in s or k not in("ss",) else s.replace('width="1140" height="570"','viewBox="0 0 1140 570"'))
    r=subprocess.check_output(["node",os.path.dirname(os.path.abspath(__file__))+"/draw.js",out+"/svg",out+"/fl",*W],text=True); json.dump({k:v for k,v in json.loads(r).items()},open(os.path.dirname(os.path.abspath(__file__))+"/sizes.json","w")); print(len(W),"flags drawn")
if __name__=="__main__": main(*sys.argv[1:4])
