"""x20, the nine corrections: every function draws the flag into -w/2…w/2, -h/2…h/2; u = 0 the fake, u = 1 the real one"""
from hall20 import *
def im20(c,q,w,h,a=1.): c.drawImageRect(pic20(q),skia.Rect.MakeLTRB(-w/2,-h/2,w/2,h/2),SP,skia.Paint(AntiAlias=True,Alphaf=a))
def rc(c,x0,y0,x1,y1,col): c.drawRect(skia.Rect.MakeLTRB(x0,y0,x1,y1),P(col))
def star20(x,y,r,rot=0.):
    z=skia.Path(); [(z.lineTo if i else z.moveTo)(x+(r if i%2==0 else r*.381966)*math.sin(i*PI/5+rot),y-(r if i%2==0 else r*.381966)*math.cos(i*PI/5+rot)) for i in range(10)]; z.close(); return z
def fx1(c,w,h,u,t):
    """Mexico: green paint comes down over the blue"""
    im20(c,"mx_f",w,h)
    if u>0:
        z=skia.Path().moveTo(-w/2,-h/2).lineTo(-w/6,-h/2); Y=-h/2+h*1.12*u
        for i in range(13): x=-w/6-(w/3)*i/12; z.lineTo(x,min(h/2,Y+h*.035*math.sin(i*2.3+t*3)*(u<1)+h*.05*(i%4==1)*(u<1)))
        z.close(); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); im20(c,"mx",w,h); c.restore()
def zoomed(c,q,w,h,z,box,u,w0,blink=0.,wipe=None):
    """the flag, z times enlarged around its middle; box: the part (share of the width) that exists as a large picture"""
    c.scale(z,z); im20(c,q+"_f",w,h); b=box
    im20(c,q+"_f_z",w*b,h*b)
    if u>0:
        c.save(); wipe and c.clipPath(wipe,skia.ClipOp.kIntersect,True); im20(c,q+"_z",w*b,h*b,1. if wipe else u); c.restore()
def fx2(c,w,h,u,t,z=1.,blink=0.,look=0.):
    """Argentina: the sun gets its face back; blink 0…1"""
    zoomed(c,"ar",w,h,z,.32,u,w); k=w/800.
    if blink>0 and u>.9: [c.drawOval(skia.Rect.MakeXYWH((x-400-6.2)*k,(245.9-250-4.4*blink)*k,12.4*k,8.2*k*blink),P("#F6B40E")) for x in(390.6,409.6)]; [c.drawLine((x-400-5)*k,(246.6-250)*k,(x-400+5)*k,(246.6-250)*k,P("#85340A",blink,.9*k)) for x in(390.6,409.6)]
def fx3(c,w,h,u,t): im20(c,"tt" if u>=.5 else "tt_f",w,h)
def fx4(c,w,h,u,t,gone=0.,shake=0.):
    """Honduras: one star leaves (gone 0…1), the one above slides into the middle (u)"""
    k=w/72.; B="#0D3B99"; rc(c,-w/2,-h/2,w/2,h/2,B); rc(c,-w/2,-6*k,w/2,6*k,"#FFFFFF")
    for x in(-10,10): [c.drawPath(star20(x*k,y*k,2.1*k),P(B)) for y in(-3.2,2.8)]
    c.drawPath(star20(0,(-3.2+3.2*u)*k,2.1*k),P(B))
    if gone<=0: c.drawPath(star20(math.sin(t*50)*shake*.35*k,2.8*k,2.1*k*(1+.25*shake),.12*shake*math.sin(t*37)),P(mixk(B,"#E8303F",min(1,shake))))
def fx5(c,w,h,u,t):
    """Denmark: the cross slides to the left"""
    k=w/370.; rc(c,-w/2,-h/2,w/2,h/2,"#C60C30" if "dk" not in _D5 else _D5["dk"]); X=(165-45*u-185)*k; rc(c,X,-h/2,X+40*k,h/2,"#FFFFFF"); rc(c,-w/2,(120-140)*k,w/2,(160-140)*k,"#FFFFFF")
_D5={}
def fx6(c,w,h,u,t): im20(c,"ie" if u>=.5 else "ie_f",w,h)
def fx7(c,w,h,u,t,z=1.):
    """Dominica: the parrot gets its purple back"""
    k=w/1200.; y=(372-300-(372-234)*1.05*u)*k; p=skia.Path().moveTo(-160*k,90*k).lineTo(160*k,90*k)
    for i in range(17): p.lineTo((160-20*i)*k,y+5*k*math.sin(i*1.9+t*4)*(u<1))
    p.close(); zoomed(c,"dm",w,h,z,320/1200.,u,w,wipe=p)
def fx8(c,w,h,u,t):
    """Iceland: red and blue change places"""
    k=w/2500.; F,X=_C8; v=ease(u); m=math.sin(PI*v); a=mixk(mixk(F[0],F[1],v),"#FFFFFF",.75*m*m); b=mixk(mixk(X[0],X[1],v),"#FFFFFF",.75*m*m); rc(c,-w/2,-h/2,w/2,h/2,a); rc(c,(700-1250)*k,-h/2,(1100-1250)*k,h/2,"#FFFFFF"); rc(c,-w/2,-200*k,w/2,200*k,"#FFFFFF"); rc(c,(800-1250)*k,-h/2,(1000-1250)*k,h/2,b); rc(c,-w/2,-100*k,w/2,100*k,b)
def _c8():
    import re; D=FLD+"../svg/"; f=re.findall(r'fill="(#[0-9a-fA-F]{6})"',open(D+"is_f.svg").read()); r=re.findall(r'fill="(#[0-9a-fA-F]{6})"',open(D+"is.svg").read()); d=re.findall(r'fill="(#[0-9a-fA-F]{6})"',open(D+"dk.svg").read()); _D5["dk"]=d[0]; return (f[0],r[0]),(f[-1],r[-1])
_C8=_c8()
def fx9(c,w,h,u,t):
    """Türkiye: the moon turns like a real moon: crescent, ring, crescent"""
    k=w/1200.; R="#E30A17"; rc(c,-w/2,-h/2,w/2,h/2,R); v=ease(u); x=(375+50*v-600)*k; d=(-50+100*v)*k; c.drawCircle(x,0,200*k,P("#FFFFFF")); c.drawCircle(x+d,0,160*k,P(R)); z=skia.Path(); [(z.lineTo if i else z.moveTo)((a-600)*k,(b-400)*k) for i,(a,b) in enumerate(((583.334,400),(764.235,458.779),(652.431,304.894),(652.431,495.106),(764.235,341.221)))]; z.close(); z.setFillType(skia.PathFillType.kWinding); c.drawPath(z,P("#FFFFFF"))
def stamp(c,tx,x,y,sz,t,t0,col=RED,rot=-11.,t1=1e9):
    """a rubber stamp comes down"""
    if not t0<=t<t1: return
    u=min(1.,(t-t0)/.13); k=2.6-1.6*u*u; a=min(1.,u*1.5)*min(1.,(t1-t)/.12); w=tw(tx,sz,900)+sz*.7; c.save(); c.translate(x+(3*math.sin(t*90) if t-t0<.3 else 0),y); c.rotate(rot); c.scale(k,k); rr(c,-w/2,-sz*.72,w,sz*1.44,sz*.16,"#FFFFFF",.94*a); rr(c,-w/2+sz*.07,-sz*.65,w-sz*.14,sz*1.30,sz*.12,col,a,sz*.10); text(c,tx,0,sz*.355,sz,col,a,900); c.restore()
def sparkle(c,t,t0,x,y,w,h,col=GOLD,n=26,seed=2):
    u=t-t0
    if not 0<=u<1.1: return
    rg=random.Random(seed)
    for i in range(n): a=rg.uniform(0,2*PI); r=1+.9*ease(u/1.0)*rg.uniform(.4,1.); q=rg.uniform(9,24)*(1-u/1.1); c.drawPath(star20(x+math.cos(a)*w/2*r,y+math.sin(a)*h/2*r,q,a+u*4),P(rg.choice((col,"#FFFFFF","#7FE3FF")),1-u/1.1))
def turnc(u):
    """width of a card that turns around once: 1 … 0 … 1"""
    return max(.02,abs(math.cos(PI*ease(u))))
