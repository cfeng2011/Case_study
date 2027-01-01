"""the globe without water: brown sea floor, land without ice"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/../b3")
from tex import *
def dry(n,W=2048,H=1024):
    s=skia.Surface(W,H); c=s.getCanvas(); c.drawPaint(P("#664A34")); p=skia.Path()
    for r in json.load(open(os.path.dirname(os.path.abspath(__file__))+"/../b3/earth.json")): p.moveTo(*((r[0][0]+180)/360*W,(90-r[0][1])/180*H)); [p.lineTo((x+180)/360*W,(90-y)/180*H) for x,y in r[1:]]; p.close()
    c.drawPath(p,P("#B98F5E",.75,20)); c.drawPath(p,P("#D9BE7E")); c.save(); c.clipPath(p,True)
    for y0,y1,h,a in((-20,20,"#9AAE5C",.75),(42,66,"#9AAE5C",.65)): q=P(h,a); q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,40)); c.drawRect(skia.Rect.MakeLTRB(-80,(90-y1)/180*H,W+80,(90-y0)/180*H),q)
    c.restore(); x=np.array(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType))[...,:3].astype(float); m=noise(W,H,26,8)[...,None]; arr(x*(.72+.50*m)*(.90+.18*noise(W,H,9,3)[...,None]),n)
def bball(n,W=2048,H=1024,L0=-30.):
    """a basketball around the same globe: orange, two great circles, two curved seams; L0 is the longitude that faces us"""
    s=skia.Surface(W,H); c=s.getCanvas(); c.drawPaint(P("#E9772B")); X=lambda lo: ((lo+180)%360)/360*W; Y=lambda la: (90-la)/180*H; p=P("#1E130C",1.,17); c.drawLine(0,Y(0),W,Y(0),p)
    for lo in(L0,L0+180): c.drawLine(X(lo),0,X(lo),H,p)
    for sg in(-1,1):
        for up in(-1,1):
            for back in(0,1):
                q=[(L0+sg*((180-(27+63*(a/41)**2)) if back else 27+63*(a/41)**2),up*a) for a in np.linspace(0,41,60)]
                for (a,b),(d,e) in zip(q,q[1:]):
                    if abs(X(a)-X(d))<W/2: c.drawLine(X(a),Y(b),X(d),Y(e),p)
    x=np.array(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType))[...,:3].astype(float); g=np.random.default_rng(4).random((H//6+1,W//6+1)).repeat(6,0).repeat(6,1)[:H,:W]; arr(x*(.86+.20*noise(W,H,7,5)[...,None])*(.93+.14*g[...,None]),n)
if __name__=="__main__": dry("earthdry"); bball("bball"); print("ok")
