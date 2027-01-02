"""A cat and a mouse (one welded mesh each, nose to -y, feet at z=0); first used in s191. cat(FUR[i],happy) and mouse(color,held) return mesh data: put(bpy.data.objects.new("cat",data))."""
from party import *
def weld(name,objs):
    """many parts become one mesh"""
    bpy.context.view_layer.update(); V=[];F=[];M=[];I=[];S=[]; k=0
    for o in objs:
        d=o.data; n=len(d.vertices); P=np.zeros(n*3,np.float32); d.vertices.foreach_get("co",P); A=np.array(o.matrix_world); V.append(P.reshape(-1,3)@A[:3,:3].T+A[:3,3]); q=[]
        for m in d.materials:
            if m not in M: M.append(m)
            q.append(M.index(m))
        for p in d.polygons: F.append([v+k for v in p.vertices]); I.append(q[p.material_index] if q else 0)
        k+=n; bpy.data.objects.remove(o)
    o=mesh(name,np.concatenate(V),F,M,mi=I); d=o.data; bpy.data.objects.remove(o); return d
FUR=[("#FF9A3D","#FFF1DC","#D96A12"),("#8E9BB5","#F1F4FA","#5E6B87"),("#FFF6E8","#FFFFFF","#F0B45E"),("#3A3F55","#F4F6FC","#20243A"),("#F2C48D","#FFF6E6","#C98A45")]
def cat(c,happy):
    f=mat("fur"+c[0],c[0],.75,sheen=.35,spec=.2,emit=.05); b=mat("bel"+c[1],c[1],.8,sheen=.3,emit=.04); d=mat("str"+c[2],c[2],.8,sheen=.2); pk=mat("earp","#FF9DB4",.7); wh=mat("eyew","#FFFFFF",.25,coat=.5); bl=mat("pupil","#0B1020",.2,coat=.6); O=[]
    O+=[ball("b",(0,.12,.30),1.,f,30,(.30,.33,.33)),ball("b",(0,-.045,.28),1.,b,24,(.205,.20,.25))]
    ta=.58; fw=np.array([0,-math.cos(ta),math.sin(ta)]); up=np.array([0,math.sin(ta),math.cos(ta)]); rt=np.array([1.,0,0]); C=np.array([0,-.06,.76]); at=lambda x,y,z: tuple(C+x*rt+y*fw+z*up); R=(math.pi*0-ta,0,0)
    h=ball("h",tuple(C),1.,f,36,(.315,.275,.275)); h.rotation_euler=R; O.append(h)
    for s in(-1,1):
        for r,hh,y,m in((.115,.25,-.01,f),(.070,.17,.055,pk)): e=lathe("ear",[(0,-.05),(r,-.05),(r*.62,hh*.45),(.02,hh),(0,hh)],m,20); e.scale=(1,.55,1); e.rotation_euler=(-ta,s*.30,0); e.location=at(s*.175,y,.20); O.append(e)
        if happy: O.append(mesh("lid",*tube([tuple(np.array(at(s*.125,.285,.02))+.075*math.cos(a)*rt+.07*math.sin(a)*up) for a in np.linspace(.15,math.pi-.15,9)],.018,7),bl))
        else: O+=[ball("e",at(s*.125,.205,.045),.098,wh,20),ball("p",at(s*.118,.275,.015),.058,bl,16)]
        O.append(ball("mz",at(s*.055,.245,-.095),.085,b,16)); O+=[mesh("wk",*tube([at(s*.12,.29,-.09+.01*q),at(s*.25,.28,-.07+.035*q),at(s*.37,.23,-.07+.06*q)],[.008,.007,.004],5),wh) for q in(-1,1)]; O.append(ball("pw",(s*.125,-.25,.065),1.,b,16,(.085,.125,.07)))
    O.append(ball("ns",at(0,.325,-.045),.036,pk,12)); O+=[ball("st",at(x,.03,.262-.03*abs(x)*8),1.,d,10,(.018,.10,.028)) for x in(-.065,0,.065)]
    P=[(.16,.36,.07),(.33,.42,.09),(.46,.38,.20),(.49,.32,.37),(.43,.27,.50)]; u=np.linspace(0,1,13); q=np.stack([np.interp(u,np.linspace(0,1,5),[p[i] for p in P]) for i in range(3)],1); q=(np.vstack([q[:1],q[:-1]])+q+np.vstack([q[1:],q[-1:]]))/3; O.append(mesh("tl",*tube(q[:10],.055,10),f)); O.append(mesh("tl",*tube(q[9:],[.056,.055,.05,.03],10),d)); O.append(ball("tt",tuple(q[9]),.055,d,10))
    return weld("cat",O)
def mouse(c,held):
    g=mat("mo"+c,c,.8,sheen=.3,emit=.04); pk=mat("earp"); bl=mat("pupil"); O=[ball("b",(0,.06,.14),1.,g,24,(.135,.20,.14)),ball("h",(0,-.13,.17),1.,g,22,(.11,.125,.11)),ball("n",(0,-.262,.165),.026,pk,10)]
    for s in(-1,1):
        e=ball("e",(s*.095,-.08,.285),1.,g,16,(.085,.03,.085)); e.rotation_euler=(-.45,0,s*.25); i=ball("i",(s*.093,-.105,.285),1.,pk,14,(.056,.02,.056)); i.rotation_euler=(-.45,0,s*.25); O+=[e,i]
        O.append(ball("y",(s*.045,-.222,.215),.026,bl,10) if not held else mesh("y",*tube([(s*.045-.028,-.232,.222-.010*s),(s*.045+.028,-.232,.222+.010*s)],.011,6),bl))
    O.append(mesh("t",*tube([(0,.24,.07),(.05,.33,.05),(-.03,.43,.05),(.03,.53,.055)],[.022,.018,.015,.010],8),pk)); return weld("mouse",O)
COAT=[("#A5622F","#4A2A17","#E8C79E"),("#6B4630","#22160F","#C9A27C"),("#E9DCC6","#B58A55","#FFF6E8"),("#3E3B47","#15141C","#8E8AA0")]
def horse(c,collar="#F2404F",step=0.):
    """nose to +x, feet at z=0, about 1.9 long and 1.75 high; step: how far the legs are apart"""
    f=mat("ho"+c[0],c[0],.65,sheen=.25,spec=.3,emit=.04); d=mat("hd"+c[1],c[1],.8,sheen=.2); n=mat("hn"+c[2],c[2],.7,sheen=.2); wh=mat("eyew","#FFFFFF",.25,coat=.5); bl=mat("pupil","#0B1020",.2,coat=.6); O=[ball("b",(0,0,.92),1.,f,30,(.62,.30,.33)),ball("b",(.38,0,.95),1.,f,26,(.33,.29,.36)),ball("b",(-.40,0,.97),1.,f,26,(.34,.30,.35))]
    O.append(mesh("nk",*tube([(.40,0,1.02),(.60,0,1.25),(.74,0,1.48),(.80,0,1.58)],[.27,.215,.18,.165],18),f)); h=ball("h",(.93,0,1.55),1.,f,26,(.27,.155,.165)); h.rotation_euler=(0,.55,0); O.append(h); O.append(ball("mz",(1.10,0,1.42),1.,n,22,(.135,.125,.115)))
    for s in(-1,1):
        O+=[ball("no",(1.20,s*.055,1.44),.022,bl,10),ball("e",(.97,s*.135,1.635),.062,wh,16),ball("p",(1.0,s*.168,1.64),.040,bl,12)]; e=lathe("ear",[(0,-.03),(.055,-.03),(.045,.09),(.01,.20),(0,.20)],f,14); e.location=(.80,s*.085,1.70); e.rotation_euler=(-s*.22,-.15,0); O.append(e)
        for x,ph in((.42,1),(-.46,-1)):
            q=step*ph*s; O.append(mesh("lg",*tube([(x,s*.17,.80),(x+.05*q,s*.17,.50),(x+.34*q-.03,s*.17,.24),(x+.50*q,s*.17,.10)],[.135,.095,.070,.072],14),f)); O.append(lathe("hf",[(0,0),(.095,0),(.085,.13),(0,.13)],d,18)); O[-1].location=(x+.50*q+.01,s*.17,0)
    for i,(x,z,r) in enumerate(((.84,1.80,.075),(.72,1.76,.10),(.60,1.64,.11),(.50,1.50,.115),(.41,1.36,.115),(.33,1.24,.105))): O.append(ball("mn",(x,.0,z),1.,d,16,(r,.065,r)))
    O.append(mesh("tl",*tube([(-.70,0,1.10),(-.88,0,1.05),(-1.0,0,.82),(-1.02,0,.50)],[.05,.085,.105,.03],14),d)); k=ring("cl",.285,.065,mat("coll"+collar,collar,.45,coat=.4),36,12); k.location=(.47,0,1.08); k.rotation_euler=(0,-.72,0); k.scale=(1.10,1.,1.); O.append(k); return weld("horse",O)
