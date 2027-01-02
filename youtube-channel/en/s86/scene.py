"""One large pizza (18 inches) or two medium ones (12): three cuts in half, the straight sides make a triangle, its corner tells which deal is bigger."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
RL=2.62; RM=RL*12/18; CL=np.array([0.,2.45]); CM=np.array([1.95,-2.15]); Y0=-.45; HD=1.10; TZ=.42
def tri(r):
    """triangle of the straight sides for a large pizza of radius r: height, angle of the medium sides, angle at the top"""
    L=2*RM; h=math.sqrt(L*L-r*r); return h,math.atan2(h,r),2*math.asin(r/L)
def build():
    global wl,wm,hl,hm,wh,fr,card,side,arc,key,fill
    room(wall=11.0); key,fill=lights(3300,900,key=(-8,-9,19),size=6); board(9.9,13.0,mat("waltop",rough=.45,tex="walnut",rep=(.40,1.),spec=.35,coat=.2)); cap=mat("cut","#F0D9A6",.8,"bread",(1.,1.),spec=.2)
    wl=pizza(RL); m0=pizza(RM); wm=[m0,None]; wm[1]=put(m0.copy()); wl.location=(*CL,0); [setattr(o,"location",(s*CM[0],CM[1],0)) for o,s in zip(wm,(-1,1))]
    hl=[halve(wl,[((0,0,0),(0,s,0))],"hl",cap) for s in(1,-1)]; q=halve(m0,[((0,0,0),(0,1,0))],"hm",cap); hm=[q,put(q.copy()),put(q.copy()),put(q.copy())]      # half discs that face down (-y); hm: used left, used right, spare left, spare right
    wh=Wheel(.62); s=HD*math.sqrt(2)/2; card=prism("card",[(0,HD),(-HD,0),(0,-HD),(HD,0)],.05,.12,mat("card","#FFFFFF",.8,emit=.18),mat("cards","#C9D6EA",.8),.2,.02); mk=mesh("mk",*tube([(-.30,HD-.30-.12,.135),(0,HD-.60-.12,.135),(.30,HD-.30-.12,.135)],.022,6),mat("mk","#1F5FD0",.4,emit=.4)); mk.parent=card; mk2=mesh("mk2",*tube([(-.72,HD-.80,.135),(0,HD-.10,.135),(.72,HD-.80,.135)],.022,6),mat("mk")); mk2.parent=card; card["k"]=1
    g=mat("glow","#FFE14A",emit=7.); side=[mesh(f"s{i}",*tube([(0,0,0),(1,0,0)],.05,8),g) for i in range(2)]
    fr=[Friend("yellow",-3.0,8.0,.35,1.15),Friend("pink",0,8.5,.35,1.15),Friend("mint",3.0,8.0,.35,1.15,lean=-.28)]
def pose(t):
    large,two,price,which,check,three,cutt,take,put_,tri_,look,wider,wins,pyt,narrow,takem,exact,same=[Q(k) for k in("large","two","price","which","check","three","cutt","take","put","tri","look","wider","wins","pyt","narrow","takem","exact","same")]; end=Q("total",33.)
    T=[(cutt-.05,.58),(cutt+.63,.46),(cutt+1.17,.46)]; u=[sm(t,a,d) for a,d in T]; gp=[.05*sm(t,a+d*.7,.25) for a,d in T]
    r=RL+(RL*16/18-RL)*sm(t,narrow+.05,.75)+(RM*math.sqrt(2)-RL*16/18)*sm(t,exact+.05,.75); h,be,al=tri(r); k=r/RL
    p0=drop(t,-.05,2.6,.36)+hop(t,large+.05,.45,.30)+hop(t,wins+.10,.5,.7)+hop(t,same+.1,.42,.35); p1=[drop(t,-.05,2.6,.46+.10*i)+hop(t,two+.05+.12*i,.42,.30)+hop(t,takem+.05+.12*i,.45,.55)+hop(t,same+.15,.42,.35) for i in range(2)]
    # large pizza
    on=t<T[0][0]+T[0][1]*.5; show(wl,on); wl.location=(*CL,p0); [show(o,not on) for o in hl]; v=sm(t,take+.05,.95); q=CL*(1-v)+np.array([0,Y0])*v; hl[0].location=(q[0],q[1]-gp[0]*(1-v)-.012*v,p0+1.3*math.sin(math.pi*v)); hl[0].scale=(k,k,1)
    w=sm(t,take-.05,1.0); hl[1].location=(-9.5*w,CL[1]+gp[0]+1.5*w,.6*math.sin(math.pi*min(1,w*1.2))); show(hl[1],not on and w<1)
    # medium pizzas
    for i,s in enumerate((-1,1)):
        on=t<T[1+i][0]+T[1+i][1]*.5; show(wm[i],on); wm[i].location=(s*CM[0],CM[1],p1[i]); a,b=hm[i],hm[2+i]; show(a,not on); v=sm(t,put_-.10+.22*i,1.0); r0=s*math.pi/2; r1=math.pi-be if s>0 else be-math.pi; n=np.array([s*math.sin(be),math.cos(be)])
        m=np.array([s*r/2,Y0+h/2])+n*.012; q=(CM*[s,1]+np.array([s*gp[1+i],0]))*(1-v)+m*v; a.location=(q[0],q[1],p1[i]*(t>take)+1.0*math.sin(math.pi*v)+hop(t,take+.12+.1*i,.4,.3)); a.rotation_euler=(0,0,r0+(r1-r0)*v)
        w=sm(t,take+.0,1.0); b.location=(s*(CM[0]-gp[1+i])+s*0-s*0+(-s)*0,CM[1]-7.5*w,.5*math.sin(math.pi*min(1,w*1.2))); b.rotation_euler=(0,0,-s*math.pi/2); show(b,not on and w<1)
    # pizza cutter
    on=False
    for i,(a,d) in enumerate(T):
        if a-.22<t<a+d+(.20 if i==2 else .06):
            on=True; x=max(-.0,min(1.,(t-a)/d)); up=1.6*(1-sm(t,a-.22,.22))+2.4*sm(t,a+d,.2); R_=(RL,RM,RM)[i]*1.12; y=lerp(-R_,R_,x*x*(3-2*x)); at=(CL[0]+y,CL[1]) if i==0 else ((-1,1)[i-1]*CM[0],CM[1]-y); wh.pose((*at,.10+up),0. if i==0 else -math.pi/2,y)
    if not on: wh.pose((0,0,-50),0,on=False)
    # the corner: glowing sides and a square card
    ap=np.array([0,Y0+h]); 
    for i,s in enumerate((-1,1)): u_=sm(t,look+.10,.55); on=u_>0 and t<end; show(side[i],on); d=np.array([s*math.cos(be),-math.sin(be)])*2*RM*.985*u_; on and move(side[i],tube([(ap[0],ap[1]-.0,TZ),(ap[0]+d[0],ap[1]+d[1],TZ)],.045,8)[0])
    c=sm(t,wider-.55,.8); dp=max(HD,HD/math.tan(al/2))+.03; card.location=(0,ap[1]-dp-5.0*(1-c)*0,3.6*(1-c)); show(card,c>.01); [show(o,c>.01) for o in card.children]; card.scale=(max(.01,c),)*3
    b_=(1.4,3.9,6.6,9.9,13.4,16.9,20.4,23.9,27.6,31.0); T_=(*CL,0) if t<cutt+.5 else (*(CM*[-1,1]),0) if t<cutt+1.15 else (*CM,0) if t<take else (0,0,0); jy=lambda i:hop(t,.36+.03*i,.40,.42)+hop(t,wins+.15+.1*i,.42,.7)+hop(t,takem+.1+.1*i,.4,.5)+hop(t,same+.15+.1*i,.4,.5)
    for i,f in enumerate(fr): f.at=np.array([*f.p]); f.pose(t,None,f.see(T_),1.,jy(i),[b+.4*i for b in b_],turn=(.2,0,-.2)[i])
    z=sm(t,take+.4,1.6); z2=sm(t,look,1.0)*(1-sm(t,wins-.1,.9)); camera((.3*math.sin(t*.25),-13.0,21.2),(0,.40-.80*z+.10*z2,0.),9.3-.35*sm(t,0,4)-1.45*z-.75*z2)
    anchor("L",(*(CL if t<take else (0,Y0-r*.48)),.6)); [anchor(f"M{i}",(*((CM*[s,1]) if t<take else np.array([s*r/2,Y0+h/2])+np.array([s*math.sin(be),math.cos(be)])*RM*.48),.6)) for i,s in enumerate((-1,1))]; anchor("ap",(0,Y0+h,.5)); anchor("deg",(0,Y0+h-1.15,.3)); anchor("up",(0,Y0+h+.62,.3))
if __name__=="__main__": build(); run(pose)
