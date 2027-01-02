"""The plan for January as a page for the owner (Chinese, on the phone): picture, date, question, answer to open. python3 page/make.py OUTDIR [NAME=VIDEOID …]; texts in zh.json, order from en/b3/nextup.py, films below."""
import sys,os,json,colorsys; D=os.path.dirname(os.path.abspath(__file__)); E=D+"/../en/"; sys.path.insert(0,E+"b3")
from PIL import Image; import nextup
S=os.environ["S"]; o=sys.argv[1]; os.makedirs(o+"/img",exist_ok=True); Z=json.load(open(D+"/zh.json")); ID=dict(a.split("=") for a in sys.argv[2:])
FILMS={3:"x27",7:"x01",11:"x28",15:"x30",19:"x29",23:"x03",27:"x23",31:"x24"}
def tone(im):
    """a dark field in the picture's own colour, white text stays readable on it"""
    p=im.resize((12,12)).crop((0,1,12,6)).resize((1,1)).getpixel((0,0)); h,l,s=colorsys.rgb_to_hls(*[x/255 for x in p]); return "#%02x%02x%02x"%tuple(round(255*x) for x in colorsys.hls_to_rgb(h,.235,min(.62,max(.38,s*1.25))))
def pic(n,src,w,h):
    im=Image.open(src).convert("RGB"); k=max(w/im.width,h/im.height); im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS); x,y=(im.width-w)//2,round((im.height-h)*.45); im=im.crop((x,y,x+w,y+h)); im.save(f"{o}/img/{n}.jpg",quality=80,optimize=True); return tone(im)
L=[]
for d,n in enumerate(nextup.CHAIN[:30],2):
    L.append(dict(d=d,n=n,q=Z[n][0],a=Z[n][1],c=pic(n,f"{S}/next/{n}.jpg",420,600),v=ID.get(n,"")))
    if d in FILMS: f=FILMS[d]; L.append(dict(d=d,n=f,f=1,q=Z[f][0],a=Z[f][1],c=pic(f,E+f+"/thumbnail.png",960,540),v=ID.get(f,"")))
hero=Image.open(S+"/work/x26/thumb/a.jpg").convert("RGB").resize((1280,720),Image.LANCZOS); hero.save(o+"/img/hero.jpg",quality=82,optimize=True)
open(o+"/index.html","w").write(open(D+"/page.html").read().replace("/*DATA*/",json.dumps(L,ensure_ascii=False)))
print(len(L),"entries",sum(os.path.getsize(f"{o}/img/{x}") for x in os.listdir(o+"/img"))//1024,"KB pictures")
