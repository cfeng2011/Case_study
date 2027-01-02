"""Pencils: six sides, a groove with the lead, two halves glued together, and the sharpened tip (a cone cut into a prism, so the paint ends in a wave). Axis along y, tip at y=0, the other end at y=L."""
from party import *
TA=math.tan(math.radians(13.5))
def wood(name,a="#EBB57C",b="#C98549",sc=(9.,.55,9.),rough=.75,emit=0.):
    """light wood with streaks along y"""
    m=mat(name,a,rough,spec=.25,emit=emit); T=m.node_tree; N=T.nodes; L=T.links
    if N.get("z_"): return m
    c=N.new("ShaderNodeTexCoord"); p=N.new("ShaderNodeMapping"); p.inputs["Scale"].default_value=sc; z=N.new("ShaderNodeTexNoise"); z.name="z_"; z.inputs["Scale"].default_value=1.4; z.inputs["Detail"].default_value=4.; r=N.new("ShaderNodeMapRange"); r.inputs["From Min"].default_value=.36; r.inputs["From Max"].default_value=.68; x=N.new("ShaderNodeMix"); x.data_type="RGBA"; x.inputs[6].default_value=lin(a); x.inputs[7].default_value=lin(b); I=N["Principled BSDF"].inputs
    L.new(c.outputs["Object"],p.inputs["Vector"]); L.new(p.outputs[0],z.inputs["Vector"]); L.new(z.outputs[0],r.inputs[0]); L.new(r.outputs[0],x.inputs[0]); L.new(x.outputs[2],I["Base Color"]); return m
def rho(f,a,n=6):
    """distance of the surface from the middle in direction f, n flat sides (0: round); corners at f=0"""
    if not n: return a
    s=math.tau/n; u=(f%s)-s/2; return a/math.cos(u)
def half(name,a,r,L,paint,w,up=True,ta=TA,tip=True,n=6,N=48,f0=None,f1=None):
    """one half of a pencil (upper: angles 0..180 degrees), with its half of the groove"""
    F0,F1=(0,math.pi) if up else (math.pi,math.tau)
    if f0 is not None: F0,F1=f0,f1
    A=sorted(set([F0+(F1-F0)*i/N for i in range(N+1)]+[k*math.tau/n for k in range(2*n+1) if n and F0<k*math.tau/n<F1])); R=[rho(f,a,n) for f in A]; yw=[q/ta if tip else 0. for q in R]; yl=r/ta if tip else 0.; o=[]
    V=[];F=[]      # paint
    for f,q,y in zip(A,R,yw): V+=[(q*math.cos(f),y,q*math.sin(f)),(q*math.cos(f),L,q*math.sin(f))]
    F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(A)-1)]; o.append(crisp(mesh(name+"p",V,F,paint),20))
    V=[];F=[]      # wood: cone, flat cut faces, groove, end
    k=7
    if tip:
        for f,q,y in zip(A,R,yw): V+=[((y+(yl-y)*i/k)*ta*math.cos(f),y+(yl-y)*i/k,(y+(yl-y)*i/k)*ta*math.sin(f)) for i in range(k+1)]
        F+=[(j*(k+1)+i,j*(k+1)+i+1,(j+1)*(k+1)+i+1,(j+1)*(k+1)+i) for j in range(len(A)-1) for i in range(k)]
    b=len(V); V+=[(r*math.cos(f),y,r*math.sin(f)) for f in A for y in(yl,L)]; F+=[(b+2*i,b+2*i+1,b+2*i+3,b+2*i+2) for i in range(len(A)-1)]
    b=len(V); V+=[(q*math.cos(f),L,q*math.sin(f)) for f,q in zip(A,R)]+[(r*math.cos(f),L,r*math.sin(f)) for f in A]; m=len(A); F+=[(b+i,b+i+1,b+m+i+1,b+m+i) for i in range(m-1)]
    if not tip: b=len(V); V+=[(q*math.cos(f),0,q*math.sin(f)) for f,q in zip(A,R)]+[(r*math.cos(f),0,r*math.sin(f)) for f in A]; F+=[(b+i,b+i+1,b+m+i+1,b+m+i) for i in range(m-1)]
    for f,q,y in((A[0],R[0],yw[0]),(A[-1],R[-1],yw[-1])): b=len(V); V+=[(x*math.cos(f),z,x*math.sin(f)) for x,z in((r,L),(q,L),(q,y),(r,yl))]; F.append((b,b+1,b+2,b+3))
    o.append(crisp(mesh(name+"w",V,F,w),30)); return o
def lead(name,r,L,m,ta=TA,tip=True,n=24): return lathe_y(name,[(0,L),(r,L),(r,r/ta if tip else 0),(.10*r if tip else r,.10*r/ta if tip else 0),(0,.06*r/ta if tip else 0)],m,n)
def lathe_y(name,prof,m,n=24):
    """profile (radius, y) turned around the y axis"""
    V=[(x*math.cos(f),y,x*math.sin(f)) for f in np.arange(n)/n*math.tau for x,y in prof]; k=len(prof); F=[(j*k+i,j*k+i+1,((j+1)%n)*k+i+1,((j+1)%n)*k+i) for j in range(n) for i in range(k-1)]; return crisp(mesh(name,V,F,m),35)
def graphite(): return mat("graph","#2A2D36",.38,spec=.6,metal=.35)
class Sharp:
    """a pencil that can be sharpened: n flat sides (0: round), .cut(ya): ya is where the point of the cutting cone is (below 0: not there yet, 0: done)"""
    def __init__(s,name,n,a,r,L,paint,w,ta=TA,N=120,K=9,K2=4,ec=0.,ld=None):
        s.A=[math.tau*i/N for i in range(N+1)]; s.R=[rho(f+1e-9,a,n) for f in s.A]; s.r,s.L,s.ta,s.K,s.K2,s.N=r,L,ta,K,K2,N; s.ec=ec; s.B=[ec*math.cos(f)+math.sqrt(max(0.,r*r-(ec*math.sin(f))**2)) for f in s.A]; g=lambda k:[(j*(k+1)+i,j*(k+1)+i+1,(j+1)*(k+1)+i+1,(j+1)*(k+1)+i) for j in range(N) for i in range(k)]
        P0,W0,L0,G0=s.verts(-9.); s.p=crisp(mesh(name+"p",P0,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(N)],paint),25); s.w=mesh(name+"w",W0,g(K),w); s.l=mesh(name+"l",L0,g(K2),ld or graphite()); s.g=mesh(name+"g",*tube(G0,.032,8,True),mat("glow","#FFF3B0",.4,emit=3.2)); s.o=group(name,[s.p,s.w,s.l,s.g]); s.cut(-9.)
    def verts(s,ya):
        h=lambda q:max(0.,ya+q/s.ta); P_=[];W=[];Ld=[]
        for f,q,b in zip(s.A,s.R,s.B): c,d=math.cos(f),math.sin(f); P_+=[(q*c,h(q),q*d),(q*c,s.L,q*d)]; W+=[((q+(b-q)*i/s.K)*c,h(q+(b-q)*i/s.K),(q+(b-q)*i/s.K)*d) for i in range(s.K+1)]; Ld+=[(b*(1-i/s.K2)*c,h(max(.012,b*(1-i/s.K2))),b*(1-i/s.K2)*d) for i in range(s.K2+1)]
        return P_,W,Ld,[(1.006*q*math.cos(f),h(q),1.006*q*math.sin(f)) for f,q in zip(s.A[:-1],s.R)]
    def cut(s,ya):
        P_,W,Ld,G=s.verts(ya); move(s.p,P_); move(s.w,W); move(s.l,Ld); move(s.g,tube(G,.032,8,True)[0])
