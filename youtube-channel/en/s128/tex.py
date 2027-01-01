"""maps for small planets: Jupiter, Mars, the Moon, Pluto, a comet (drawn, not photographs)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/../b3")
from tex import *
W,H=1024,512; hx=lambda h: np.array([int(h[i:i+2],16) for i in(1,3,5)],float)
def mix(f,cols):
    """colors along 0..1"""
    f=np.clip(f,0,1)*(len(cols)-1); i=np.minimum(f.astype(int),len(cols)-2); u=(f-i)[...,None]; K=np.array([hx(c) for c in cols]); return K[i]*(1-u)+K[i+1]*u
def spots(a,n,seed,r0,r1,rim,pit,lat=1.15):
    """craters: dark pit, light rim"""
    rg=np.random.default_rng(seed); y,x=np.mgrid[0:H,0:W]
    for _ in range(n):
        la=rg.uniform(-lat,lat); cx,cy=rg.uniform(0,W),H*(.5-la/math.pi); r=rg.uniform(r0,r1)**1.; dx=np.minimum(abs(x-cx),W-abs(x-cx))*math.cos(la); d=np.hypot(dx,y-cy)/r; a[:]=a*(1-pit*np.clip(1.15-d,0,1)[...,None]**.5*(d<1)[...,None]); a[:]=a+rim*np.exp(-((d-1.05)/.12)**2)[...,None]
    return a
def main():
    y=np.linspace(0,1,H)[:,None]*np.ones((1,W)); n=noise(W,H,8,1); m=noise(W,H,5,2)
    b=mix(.5+.5*np.sin((y+.012*(n-.5)*6)*math.pi*13+1.2*np.sin(y*21)),["#C98B5A","#F1DDBE","#B36A3E","#F6EBD6","#D9A066"]); yy,xx=np.mgrid[0:H,0:W]; d=np.hypot((xx-560)/64.,(yy-318)/30.); k=np.clip(1.5-d,0,1)[...,None]; arr((b*(1-k)+hx("#C4452A")*k)*(.93+.14*m[...,None]),"jup")
    a=mix(n*1.5-.25,["#7E2F17","#C9552B","#E07B45","#B8481F"]); cap=np.clip((np.abs(y-.5)-.44)/.02+(m-.5)*3,0,1)[...,None]; arr(spots(a*(1-cap)+hx("#F7EEE8")*cap,26,3,6,22,14,.18),"mars")
    a=mix(m*1.7-.35,["#7D7F86","#A9ABB2","#C9CAD0","#B3B5BC"]); arr(spots(a,90,5,5,34,22,.22),"moonx")
    a=mix(n*1.5-.25,["#7A4E35","#C79D78","#E7D2B4","#B98560"]); xx,yy2=np.meshgrid(np.linspace(0,1,W),np.linspace(0,1,H)); px,py=(xx-.5)*W/120.,-(yy2-.56)*H/120.; h=(px*px+py*py-1)**3-px*px*py**3; k=np.clip(-h*3+.3,0,1)[...,None]; arr(a*(1-k)+hx("#F7ECD8")*k,"pluto")
    a=mix(n*1.5-.25,["#3A3A42","#5D5C66","#7A7985","#4B4A54"]); arr(spots(a,60,9,4,20,12,.30),"comet")
if __name__=="__main__": main(); print("ok")
