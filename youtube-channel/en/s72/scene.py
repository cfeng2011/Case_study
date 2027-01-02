"""One cake, eight equal pieces, three straight cuts: first with a cut from the side, then fairly, with the four quarters in a row."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R0,R1,MID,TOP_=1.95,2.07,.95,1.92; GY=[4.35,1.45,-1.45,-4.35]; PX=2.72; FX=4.85; PH=.15; AP=1.12
def cake():
    sp=mat("sponge",rough=.9,tex="sponge",rep=(1.,1.),spec=.15); cr=mat("cream","#FFF7EC",.55,spec=.3); ja=mat("jam","#D92B45",.3,coat=.4); fr=mat("frost","#FF8DB4",.42,spec=.4,coat=.15); rd=mat("cherry","#D3122B",.12,spec=.6,coat=.8); st=mat("stem","#4F7A2A",.6); o={}
    box_=lambda z0,z1,r0=0.,r1=R0:[(r0,z0),(r1,z0),(r1,z1),(r0,z1)]
    low=[(box_(.05,.40),sp),(box_(.40,.47),ja),(box_(.47,.55),cr),(box_(.55,MID),sp),(box_(.05,MID,R0,R1),fr)]
    top=[(box_(MID,1.30),sp),(box_(1.30,1.37),ja),(box_(1.37,1.45),cr),(box_(1.45,1.80),sp),([(R0,MID),(R1,MID),(R1,1.84),(2.0,TOP_),(0,TOP_),(0,1.80),(R0,1.80)],fr)]
    for k in range(8):
        a0,a1=k*math.pi/4,(k+1)*math.pi/4; am=(a0+a1)/2; P=[]
        for lv,parts in((0,low),(1,top)):
            m=sectors(f"c{k}{lv}",parts,a0,a1); C=[m]; r,z,q=((R1+.01,.13,.12),(1.95,TOP_+.02,.13))[lv]
            for j in range(4): b=a0+(j+.5)*math.pi/16; C.append(ball("pearl",(r*math.cos(b),r*math.sin(b),z),q,cr,20))
            if lv:
                x,y=1.38*math.cos(am),1.38*math.sin(am); w=lathe("swirl",[(0,0),(.36,0),(.38,.08),(.28,.14),(.30,.20),(.18,.27),(.15,.33),(0,.36)],cr,28); w.location=(x,y,TOP_-.01); c=ball("ch",(x,y,TOP_+.44),.25,rd,32); V,F=tube([(x,y,TOP_+.62),(x+.03,y,TOP_+.80),(x+.12,y+.03,TOP_+.98)],.022,8); C+=[w,c,mesh("stem",V,F,st)]
            o[k,lv]=group(f"g{k}{lv}",C)
    return o
def build():
    global A,fr,kn,pl,key,fill
    room(wall=11.2); key,fill=lights(3300,900,key=(-9,-10,20)); board(7.9,13.4); box("runner",(0,0,.012),(4.7,13.5,.03),mat("runner","#F5EEDF",.95,sheen=.2),.01); A=cake()
    N=("yellow","red","green","purple","pink","orange","mint","white"); fr=[Friend(n,(-FX,FX)[i//4],GY[i%4],.0,.94,lean=(.28,-.28)[i//4]) for i,n in enumerate(N)]; pl=[plate(1.10,CAPS[N[i]],f"p{i}") for i in range(8)]
    for i,p in enumerate(pl): p.location=((-PX,PX)[i//4],GY[i%4],.0)
    kn=Knife(4.7,.66)
def pose(t):
    guests,can,three,one,two,four,trick,side,eight,wait,half,fair,line,once,cuts,b2,b4,b8,every=[Q(k) for k in("guests","can","three","one","two","four","trick","side","eight","wait","half","fair","line","once","cuts","b2","b4","b8","every")]; end=Q("total",40.)
    T1=one+.10; T2=two+.10; T3=side+.05; SV=side+.95; RW=fair-.10; LN=line-.05; CT=once-.05; CD=2.05; OUT=CT+CD+.10      # knife through, knife through, side cut, serve, rewind, line up, long cut, serve again
    g1=sm(t,T1+.22,.35); g2=sm(t,T2+.22,.35); tip=lerp(6.1,-6.0,max(0,min(1,(t-CT)/CD)))
    for (k,lv),g in A.items():
        q=k//2; h=k%2; am=math.pi/4+q*math.pi/2; sx,sy=(1 if q in(0,3) else -1),(1 if q in(0,1) else -1); rot=((-math.pi/2-am+math.pi)%math.tau)-math.pi
        a=np.array([sx*.085*g1,sy*.085*g2,0.03]); lift=sm(t,T3+.72,.30)*(1-sm(t,SV+.1,.3)); a0=a+[0,0,.0]
        b=np.array([(PX,-PX)[lv],GY[q]+AP+.22,PH-(MID if lv else .05)]); s0=SV+.07*q+(.0 if lv else .30); u=sm(t,s0,.62)*(1-sm(t,RW+.04*q,.60)); p=a*(1-u)+b*u; p[2]+=1.5*math.sin(math.pi*u)*(1 if lv else .55)+(.55*lift if lv else 0); r=rot*u
        c=np.array([0,GY[q]+AP,.03]); v=sm(t,LN+.06*q,.85); 
        if v>0:
            side_=(-1,1)[h]; cutd=sm(t,CT+CD*(6.1-(GY[q]-.9))/12.1,.25); c2=c+[side_*.09*cutd,0,0]; w=sm(t,OUT+.10*q,.70); d=np.array([side_*PX,GY[q]+AP,PH-.05]); e_=c2*(1-w)+d*w; e_[2]+=1.1*math.sin(math.pi*w); p=a*(1-v)+e_*v; p[2]+=.9*math.sin(math.pi*v)*(w==0); r=rot*v+(math.pi/8 if h==0 else -math.pi/8)*w
        bump=.18*abs(math.sin(max(0,t-one+9)*0)); p[2]+=drop(t,-.05,2.8,.40); g.location=tuple(p); g.rotation_euler=(0,0,r)
    # knife
    X=Matrix(((0,0,1),(1,0,0),(0,1,0))).to_euler(); on=True; z=lambda T:.06+3.3*(1-sm(t,T-.35,.42))+3.3*sm(t,T+.30,.40)
    if T1-.42<t<T1+.62: kn.pose((0,-2.45+.25*math.sin(18*t),z(T1)),(0,0,math.pi/2))
    elif T2-.42<t<T2+.72: kn.pose((2.45+.25*math.sin(18*t),0,z(T2)),(0,0,math.pi))
    elif T3-.55<t<T3+.95: u=sm(t,T3-.5,.5); w=sm(t,T3,.72); o=sm(t,T3+.72,.25); kn.pose((lerp(lerp(7.5,2.35,u),-2.75,w)-4.5*o,-2.3+.18*math.sin(20*t),MID+.03),X)
    elif CT-.55<t<CT+CD+.45:
        u=sm(t,CT-.5,.5); o=sm(t,CT+CD,.4); M=Matrix.Rotation(math.pi/2,3,"Z")@Matrix.Rotation(.42,3,"Y"); tp=Vector((0,tip,.02)); off=M@Vector((4.6,0,.36)); q_=tp-off+Vector((0,0,4.5*(1-u)+5.*o)); q_.y+=.16*math.sin(22*t); kn.pose(tuple(q_),M.to_euler())
    else: kn.pose((0,0,-60),on=False)
    # guests
    bl=(1.6,3.9,6.4,9.3,12.4,16.3,19.9,23.1,27.4,31.0,34.6); sad=lambda i:sm(t,wait+.15+.06*(i%4),.25)*(1-sm(t,CT+CD*.6+.2*(i%4)*.4,.4)) if i>=4 else 0; got=lambda i:(SV+.07*(i%4)+(.62 if i<4 else .92)); got2=lambda i:OUT+.10*(i%4)+.70
    for i,f in enumerate(fr):
        x,y=(-FX,FX)[i//4],GY[i%4]; look=(0,0,1.)
        if SV+.2<t<wait: look=((-PX,PX)[i//4],y,.3)
        elif wait<=t<RW: look=(((-PX if i<4 else -PX),y,.6))
        elif t>=OUT: look=((-PX,PX)[i//4],y,.3) if t<cuts+2.2 else (0,-9,6)
        elif t>=CT: look=(0,tip,0)
        f.at=np.array([x,y,0.]); j=hop(t,.36+.04*(i%4),.40,.42)+hop(t,got(i),.36,.45)*(t<RW)+hop(t,got2(i),.36,.55)+hop(t,b8+.05*i,.40,.6)+hop(t,every+.9+.06*(7-i),.38,.45); f.pose(t,(x,y),f.see(look),1-1.9*sad(i),j,[b+.27*i%1.9 for b in bl],turn=(.42,-.42)[i//4])
    zi=sm(t,can-.55,1.0)*(1-sm(t,SV-.10,.9)); zl=sm(t,LN,.8)*(1-sm(t,OUT-.2,.8)); wd=lerp(lerp(13.1-.35*sm(t,0,1.6),7.4,zi),11.2,zl)-.25*sm(t,cuts,4.); camera((.5*math.sin(t*.2),-13.4,21.),(0,lerp(.05,.10,zi),lerp(-.2,.8,zi)),wd)
    anchor("cen",(0,0,1.)); [anchor(f"q{i}",(*(np.array([math.cos(math.pi/4+i*math.pi/2),math.sin(math.pi/4+i*math.pi/2)])*1.05),TOP_)) for i in range(4)]; [anchor(f"p{i}",((-PX,PX)[i//4],GY[i%4]-.1,1.0)) for i in range(8)]
if __name__=="__main__": build(); run(pose)
