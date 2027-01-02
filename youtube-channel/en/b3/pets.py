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
