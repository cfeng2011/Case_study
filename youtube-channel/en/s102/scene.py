"""A balance with two glasses of water; a finger dips into the left one without touching the glass: that side goes down by the weight of the displaced water."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
import party; party.RX=-.20
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
FILM=WIDE>1; wfin=None; RG,HG,LV=.98,1.86,1.52; FR=.185; DEEP=1.02; TILT=.115
def build():
    global sc,gl,wa,top,hand,fr,drops
    room(); lights(2000,700); board(13.5,12.5); sc=Scales(at=(0,-.2),L=2.05,rp=1.22,z=1.30,dial=False); g=mat("glass","#EAF4FF",.04,alpha=.14,spec=.9,coat=1.); g2=mat("glass2","#EAF4FF",.05,alpha=.5,spec=.9,coat=1.); w=mat("water","#2FA4FF",.06,alpha=.20,spec=.8,coat=.6,emit=.16); wt=mat("watert","#8FD8FF",.06,alpha=.55,spec=.9,coat=.8,emit=.22); gl=[];wa=[];top=[]
    for i in range(2):
        b=lathe("bowl",[(0,0),(RG-.03,0),(RG,.05),(RG,HG),(RG-.05,HG),(RG-.05,.10),(0,.10)],g,72); r=ring("rimg",RG-.025,.03,mat("rimg","#FFFFFF",.05,alpha=.85,spec=1.,coat=1.),72,10); r.location.z=HG; f=ring("ftg",RG-.06,.04,g2,72,10); f.location.z=.05; gl.append(group("glass%d"%i,[b,r,f])); wa.append(lathe("wat",[(0,0),(RG-.055,0),(RG-.055,1),(0,1)],w,72)); top.append(lathe("wt",[(0,0),(RG-.056,0)],wt,72))
    hand=Glove(long=.52); fr=[Friend("yellow",0.,3.0,2.55,1.20)]; st=lathe("stool",[(0,1.30),(1.0,1.30),(1.05,1.38),(1.0,1.48),(0,1.48)],mat("stl","#3D8BFF",.5),40); st.location=(0,3.0,0); [lathe("sl",[(0,-3.4),(.10,-3.4),(.10,1.32),(0,1.32)],mat("stl"),12).__setattr__("location",(.7*math.cos(a),3.0+.7*math.sin(a),0)) for a in(.5,2.1,3.7,5.3)]
    drops=[ball("drp",(0,0,0),.05,mat("drop","#8FD6FF",.1,spec=.8,emit=.2),12) for _ in range(6)]
def tip(t):
    """height of the finger tip above the calm water (negative: under it)"""
    dip,left=Q("dip"),Q("down"); hov=.42+.07*math.sin(t*2.1); a=sm(t,dip-.2,.9); return lerp(lerp(2.0,hov,a),-DEEP,sm(t,left-.15,.75))
def pose(t):
    global wfin
    two,dip,without,down,push,so,try_=[Q(k) for k in("two","dip","without","down","push","so","try_")]; end=Q("total",30.); f=lambda u:-TILT*step(u,down+.16,6.2,2.6); th=f(t)+.006*math.sin(t*1.7)*math.exp(-.5*t)+(0. if FILM or t>4 else .13*math.cos(5.2*t)*math.exp(-1.25*t)); D_=sc.pose(th); z0=D_[0][2]+.0; zT=sc.z+.395+.10+LV+tip(t); xL=-sc.L
    for i,(x,y,z) in enumerate(D_):
        gl[i].location=(x,y,z); lv=LV
        if i==0:      # the finger takes the place of some water, so the level rises
            for _ in range(4): dep=max(0,z+.10+lv-zT); lv=LV+FR**2*dep/((RG-.055)**2)
            lvL=lv
        wa[i].location=(x,y,z+.10); wa[i].scale=(1,1,lv); rp=.012*math.sin(t*9)*math.exp(-1.3*max(0,t-down))*(t>down)*(i==0); top[i].location=(x,y,z+.102+lv+rp); anchor(f"g{i}",(x,y-RG,z+1.0)); anchor(f"s{i}",(x,y,z+HG+.35))
    up=sm(t,Q("how_",1e9)+1.0,1.0)*1.9 if FILM else 0.
    if up>0 and wfin is None: d_=D_[0][2]+.10+lvL-zT; wfin=lathe("wfin",[(0,0)]+[(FR*math.sin(a),FR-FR*math.cos(a)) for a in np.linspace(.2,math.pi/2,9)]+[(FR,d_),(0,d_)],mat("wfin","#D9FBFF",.10,alpha=.88,spec=.8,coat=.8,emit=1.05),40)
    if wfin: show(wfin,up>0); wfin.location=(xL-.02,-.2,zT+.004); anchor("wf",(xL-.02+FR,-.2-FR,zT+.55))
    hand.pose((xL-.02,-.2,zT+up),(0,.02*math.sin(t*1.3),0)); anchor("tip",(xL,-.2-.2,zT+.25)); anchor("mid",(0,-1.,.6))
    for i,o in enumerate(drops):
        w=t-down-.10-.02*i; a=i*math.tau/6+.4; show(o,0<w<.62 and w>0); 
        if 0<w<.62: o.location=(xL+.5*w*1.6*math.cos(a),-.2+.5*w*1.6*math.sin(a)-.1,sc.z+.5+LV+2.6*w-5.2*w*w)
    b_=(1.3,4.6,8.3,11.9,15.5,19.2,22.7)
    for i,fq in enumerate(fr):
        jy=hop(t,down+.9+.1*i,.42,.55)+hop(t,try_+.1+.1*i,.42,.45); tg=(xL,-.2,zT+.6) if t>dip-.3 else (0,-.2,2.6); fq.pose(t,None,fq.see(tg),1. if t>down+.3 or t<dip else .2,jy,[b+.5*i for b in b_],turn=0.)
    camera((.3*math.sin(t*.2),-15.4,6.6),(0,.1,2.30),7.35-.30*sm(t,0,4))
if __name__=="__main__": build(); run(pose)
