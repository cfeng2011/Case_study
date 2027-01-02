"""A tank of water: two linked rings and the trefoil, drawn with tiny air bubbles, as in Chicago in 2013."""
from stage import *
from water import Swarm,rnd
W_,H_,D__=4.9,3.05,1.9
def shape(m,i,N=1500):
    """the middle line of piece i of a bagel cut with m turns, pulled open"""
    R1,ro,H,th,rot=SH[(m,2)][:5]; laps=1 if float(m).is_integer() else 2; q=np.linspace(0,TAU*laps,N,endpoint=False); x=m*q+i*math.pi; c,s=np.cos(x),np.sin(x); P=np.stack([(R1+ro*c)*np.cos(q)+ro*s*np.sin(q),(R1+ro*c)*np.sin(q)-ro*s*np.cos(q),1.25*H*s],1); return P/3.27
def build():
    global SW,SETS,GT,RISE,OUT
    kitchen(2); [show(o,False) for o in K_["whole"]+K_["ln"]]; show(bpy.data.objects["bd"],False); OUT=[Act(1.,name="l",big=1.7),Act(1.5,name="k",big=1.7)]
    deep=mat("deep","#0A3C74",.8,emit=.18); gl=mat("tglass","#9AD8FF",.05,spec=.9,coat=.9,alpha=.13); rim=mat("trim","#F2F5FA",.35,metal=.1,coat=.4); c=np.array([0,1.2,H_+.03]); P_=[]
    P_.append(box("back",(0,1.2+D__-.06,c[2]),(2*W_,.08,2*H_),deep,.01)); P_.append(box("front",(0,1.2-D__,c[2]),(2*W_,.05,2*H_),gl,.01)); P_.append(box("floor",(0,1.2,.06),(2*W_,2*D__,.12),mat("tfloor","#0D4B88",.8,emit=.12),.01)); P_.append(box("surf",(0,1.2,2*H_-.35),(2*W_-.1,2*D__-.1,.03),mat("surf","#BFE9FF",.05,spec=.9,alpha=.30,emit=.15),.01))
    for x in(-W_,W_):
        P_.append(box("side",(x,1.2,c[2]),(.05,2*D__,2*H_),mat("sglass","#5FB6F2",.1,spec=.9,alpha=.30),.01))
        for y in(1.2-D__,1.2+D__): P_.append(box("post",(x,y,c[2]),(.13,.13,2*H_+.1),rim,.04))
    for z in(.03,2*H_+.03):
        for y in(1.2-D__,1.2+D__): P_.append(box("rail",(0,y,z),(2*W_+.13,.13,.13),rim,.04))
        for x in(-W_,W_): P_.append(box("rail",(x,1.2,z),(.13,2*D__,.13),rim,.04))
    for o in P_:
        if o.name.startswith(("front","side","surf")): o.visible_shadow=False
    GT=group("tank",P_); b=mat("bub","#EAF8FF",.2,emit=1.9); b2=mat("bub2","#FFE38A",.2,emit=2.3); SW=[Swarm("bu0",900,b2),Swarm("bu1",900,b)]; SETS={"l":[shape(1.,0),shape(1.,1)],"k":[shape(1.5,0)]}; RISE=Swarm("rise",46,mat("bub3","#CFEFFF",.1,emit=.7))
    for f in K_["fr"]: f.p=np.array([math.copysign(7.0,f.p[0]),1.6,.35])
def cloud(P,n,j,t,grow,loose):
    """n bubbles that wind around the curve P, grow: how much of it is there, loose: how far they have drifted away"""
    N=len(P); T,A,B=frame(P); out=[];rad=[]
    for i in range(n):
        u=(i+.5*rnd(i,3+j))/n
        if u>grow: continue
        k=int((u+.02*t)*N)%N; q=i*2.399+t*(5.+1.5*rnd(i,5)); d=(.016+.040*rnd(i,1)**1.5)*(1+7*loose*rnd(i,8)); w=np.array([math.sin(3.1*u*TAU+1.7*t),math.cos(2.3*u*TAU+1.3*t),math.sin(4.1*u*TAU-1.1*t)])*.018*(1+6*loose); out.append(P[k]+d*(math.cos(q)*A[k]+math.sin(q)*B[k])+w); rad.append((.0062+.0075*rnd(i,2))*min(1,(grow-u)*14+.3)*(1-loose))
    return np.array(out).reshape(-1,3),np.array(rad)
def pose(t):
    also2,y,two,tre=[Q(k) for k in("also2","y2013","tworings","trefw")]; t0,t1=SHOT["sI"]; ty=GT; C=np.array([0,1.15,2.45]); a0=y+.75; sw=tre-.10
    if t<a0: L=[];
    elif t<sw+.35: L=[(0,SETS["l"][0],0),(1,SETS["l"][1],0)]
    else: L=[(0,SETS["k"][0],0)]
    for s in SW: s.set([(0,0,-50)],.01,False)
    for j,P,_ in L:
        if t<sw+.35: g=min(1.,(t-a0)/2.0); g=g*g*(3-2*g); lo=sm(t,sw-.05,.40); a=.35*(t-a0)
        else: g=min(1.,(t-sw-.35)/1.15); g=g*g*(3-2*g); lo=0.; a=.35*(t-sw-.35)-.1
        X,rr=cloud(P,(470 if len(L)>1 else 860),j,t,g*1.02,lo); k=2.25; cx,sx=math.cos(1.06+.10*math.sin(t*.8)),math.sin(1.06+.10*math.sin(t*.8)); ca,sa=math.cos(a),math.sin(a)
        if len(X):
            Y=np.stack([X[:,0]*ca-X[:,1]*sa,X[:,0]*sa+X[:,1]*ca,X[:,2]],1); Y=np.stack([Y[:,0],Y[:,1]*cx-Y[:,2]*sx,Y[:,1]*sx+Y[:,2]*cx],1); SW[j].set(C+k*Y*np.array([1,.62,1])+np.array([0,0,.10*(t-a0)*.25]),k*rr*2.0)
    for i,a in enumerate(OUT):      # what we had so far, made of bread, leaves
        a.knives(0,0,0); b=pop_((t-t0-.10-.14*i)/.34); u=sm(t,also2+1.35+.10*i,.55)
        if b>.01 and u<1: a.place(t,1.,np.array([(-2.35,2.35)[i],-1.6,2.1+.06*math.sin(t*1.7+i)+7.*u*u]),b,wob=(.45,0,.4*math.sin(t*.6+i)),lw=.055)
        else: a.C.pose(False)
    Z=[]
    for i in range(46): p=2.6+2.2*rnd(i,1); u=((t+40*rnd(i,2))%p)/p; Z.append((-W_+.3+(2*W_-.6)*rnd(i,3)+.10*math.sin(3*t+i),1.2+1.2*(rnd(i,4)-.5)*2,.2+(2*H_-.75)*u))
    RISE.set(Z,[.025+.030*rnd(i,6) for i in range(46)])
    gaze(t,(0,.4,2.4),((also2+.2,.4),(a0+1.7,.45),(tre+1.,.55))); c=np.array([0,0,1.55]); camera(tuple(c+21.*np.array([.02*math.sin(t*.3),-math.cos(.34),math.sin(.34)])),tuple(c),15.4-1.1*sm(t,t0,7.))
if __name__=="__main__": build(); run(pose)
