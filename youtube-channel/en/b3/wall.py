"""Opening and end of a ladder film: pictures of its parts, alone or as a wall of tiles. The film sets Wall.PARTS (all parts), Wall.DIR, and the pictures ASKED and SOLVED."""
from wide import *
def lerp_(a,b,k): return a+(b-a)*min(1,max(0,k))
class More(Wide):
    """adds bigt(): a title that pops up; and endat(): the Short's own drawing up to a moment"""
    def bigt(s,c,t,L,a,b=1e9,z=116,y=185): g=pop(t,a,.3)*(1-sm(t,b,.15)); s.title(c,L,y,z,min(1,g),max(.01,g))
    def endat(s,c,t,b):
        """the Short draws as if it ended at b: its last title goes away"""
        u=s.total; s.total=b-1.1
        try: super().draw(c,t)
        finally: s.total=u
    _calm=0
    def title(s,c,*a,**k): s._calm or super().title(c,*a,**k)
    def calm(s,c,t,**k):
        """the Short's own drawing without its titles; k: cues that get another time for this picture"""
        o={q:getattr(s,q) for q in k}; [setattr(s,q,v) for q,v in k.items()]; s._calm=1
        try: super().draw(c,t)
        finally: s._calm=0; [setattr(s,q,v) for q,v in o.items()]
class Wall(Wide,Real):
    THINK=.1; NR=0; PARTS={}; DIR=""; COLS=4; GRID=(52,212,436,245,24,26)      # left, top, width, height, gaps
    def __init__(s,d): super().__init__(d); s.UI=[u for u in s.UI if u[1]!="tick"]; s._p={k:P_(f"{s.DIR}/{k}") for k,P_ in s.PARTS.items() if P_.NR}; s._s={}; os.environ.get("STILLS") and [setattr(p,"pl",p.out+"/stills") for p in s._p.values()]
    def head(s,*a): pass
    def clock(s,*a): pass
    def still(s,k,t,crop=None):
        im=s._p[k].plate(t)[0]; w,h=im.width(),im.height(); return im,(skia.Rect.MakeXYWH(w*.14,h*.07,w*.86,h*.86) if crop else skia.Rect.MakeWH(w,h))
    def full(s,c,k,t): im,r=s.still(k,t); c.drawImageRect(im,r,skia.Rect.MakeWH(1920,1080),skia.SamplingOptions(skia.CubicResampler.Mitchell()),None)
    def place(s,i):
        """left upper corner of tile i; a last row that is not full stands in the middle"""
        X,Y,w,h,a,b=s.GRID; n=len(s._p); r=i//s.COLS; m=min(s.COLS,n-r*s.COLS); return X+(s.COLS-m)*(w+a)/2+(i%s.COLS)*(w+a),Y+r*(h+b)
    def tile(s,c,i,T,g,ok=0.):
        """tile i (0 …) at size g, ok: green mark"""
        if g<=0: return
        k=f"p{i+1:02}"; w,h=s.GRID[2:4]; x,y=s.place(i); z_=w/436; q=(k,T[k])
        if q not in s._s: im,r=s.still(k,T[k],1); f=surf(w*2,h*2); f.getCanvas().drawImageRect(im,r,skia.Rect.MakeWH(w*2,h*2),skia.SamplingOptions(skia.CubicResampler.Mitchell()),None); s._s[q]=f.makeImageSnapshot()
        col=LV.get(s.PARTS[k].LEVEL,"#C77DFF"); c.save(); c.translate(x+w/2,y+h/2); c.scale(g*z_,g*z_); w,h=436,h/z_; b=skia.Rect.MakeXYWH(-w/2,-h/2,w,h); z=skia.RRect.MakeRectXY(b,22,22); c.save(); c.clipRRect(z,True); c.drawImageRect(s._s[q],b,skia.SamplingOptions(skia.CubicResampler.Mitchell()),None); c.restore(); c.drawRRect(z,P(col,1,9)); rr(c,-w/2-6,-h/2-6,84 if i>8 else 66,62,20,col); text(c,str(i+1),-w/2+(36 if i>8 else 27),-h/2+42,46,"#10182E",1,800,"c")
        if ok>0: c.translate(w/2-34,h/2-34); c.scale(ok,ok); c.drawCircle(0,0,40,P("#0B142B",.5)); c.drawCircle(0,0,36,P("#63D471")); p=skia.Path(); p.moveTo(-16,1); p.lineTo(-4,14); p.lineTo(18,-13); c.drawPath(p,P("#FFFFFF",1,10))
        c.restore()
    def zoom(s,c,i,t,z):
        """tile i grows (z 0 … 1) until it fills the picture; t: the second of that part"""
        x,y=s.place(i); w,h=s.GRID[2:4]; im,r=s.still(f"p{i+1:02}",t); a=1-z; q=skia.Rect.MakeLTRB(x*a,y*a,(x+w)*a+1920*z,(y+h)*a+1080*z); W,H=r.width(),r.height(); c.drawImageRect(im,skia.Rect.MakeLTRB(W*.14*a,H*.07*a,W,H*(.93*a+z)),q,skia.SamplingOptions(skia.CubicResampler.Mitchell()),None)
    def back(s,c): p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(960,520),1200,[C4("#26407F",1),C4("#0B142B",1)])); c.drawPaint(p)
    def top(s,c,t,L):
        for q,a,b in L: g=pop(t,a,.35)*(1-sm(t,b,.18)); g>0 and (c.save(),c.translate(960,126),c.scale(g,g),s.center(c,q),c.restore())
    def center(s,c,q,f=104):
        A=[(p,j%2) for j,p in enumerate(q.split("*")) if p]; X=-sum(tw(p,f) for p,_ in A)/2
        for p,h in A: text(c,p,X,28,f,YEL if h else "#FFFFFF",1,800,"l",out=12); X+=tw(p,f)
def cli(F,PARTS,name):
    """the commands of a film file"""
    D=os.path.dirname(os.path.abspath(F)); m=sys.argv[1]
    if m=="times":
        z=0
        for k,P_ in PARTS.items(): p=P_(f"{D}/{k}"); print(k,p.NR,p.LEVEL,round(p.total,1),"starts",f"{int(z)//60}:{int(z)%60:02}",{q:round(v,1) for q,v in p.b.items() if q in("cd","go","total")}); z+=p.total
        print(round(z,1),"s")
    elif m=="part": [PARTS[k](f"{D}/{k}").part() for k in sys.argv[2:]]
    elif m=="join": join([P_(f"{D}/{k}") for k,P_ in PARTS.items()],D+"/"+name+".mp4")
    elif m=="look": P_=PARTS[sys.argv[2]](f"{D}/{sys.argv[2]}"); P_.strip(P_.out+"/test.png",[float(x) for x in sys.argv[3].split(",")],int(sys.argv[4]),int(sys.argv[5])); print(P_.out+"/test.png")
    else: k=sys.argv.pop(2); sys.argv[1]=m; PARTS[k](f"{D}/{k}").cli()
