"""Several quick puzzles in one Short. The pictures come from finished Shorts: 'plates' only links them, so nothing is drawn by Blender again. Voice, lettering and clock are new.
PUZ: (source, section of the question, section of the answer, title lines, answer line, seconds of the source that are shown in a tile at the end, name of the tile)"""
from real import *
import importlib.util as iu
COL=("#8FD0FF","#FFC93C","#FF9AD5","#7CF29A")
def source(n): q=iu.spec_from_file_location("r_"+n,f"{EN}/{n}/render.py"); m=iu.module_from_spec(q); q.loader.exec_module(m); return getattr(m,n.upper())(f"{EN}/{n}")
class Mix(Real):
    THINK=2.4; LG=(.05,.14); PUZ=(); SUB=""; CDY=1492; BACK={}      # BACK: the source starts its answer this much earlier (+) or later
    def __init__(s,d):
        s.PZ=s.PUZ; s.HOLD={**{p[1]:s.THINK+.12 for p in s.PZ},**s.HOLD}; super().__init__(d); s._src={p[0]:source(p[0]) for p in s.PZ}; A=[]
        for i,p in enumerate(s.PZ):
            cd=s.t0[p[1]]+s.al[p[1]][1][-1]+.05; a=0. if i==0 else s.t0[p[1]]-.16; A.append([a,cd,cd+s.THINK])
        s.T3=A; s.end=s.t0["x"]-.14; s.E3=[q[0] for q in A[1:]]+[s.end]; s.UI=[(a+j*s.THINK/3,"tick") for _,a,_ in A for j in range(3)]+[(s.t0[p[2]]-.05,"ding") for p in s.PZ]+[(a-.14,"whoosh") for a,_,_ in A[1:]]+[(s.end-.14,"whoosh")]
    def where(s,t):
        """which puzzle is on, and the second of its source"""
        i=max(0,sum(t>=a for a,_,_ in s.T3)-1); q=s._src[s.PZ[i][0]]; g=s.T3[i][2]; u=min(t,s.E3[i]); return i,min(max(0.,q.go+s.BACK.get(s.PZ[i][0],0.)+(u-g)),q.total-.05)
    def plates(s,jobs=1,keep=False,test=False):
        """links to the pictures of the sources"""
        os.makedirs(s.pl,exist_ok=True); miss={}
        for f in range(int(s.total*FPS)):
            i,ts=s.where(f/FPS+1e-4); q=s._src[s.PZ[i][0]]; n=int(ts*FPS+1e-6)
            if test: X=sorted(int(x[1:6]) for x in os.listdir(q.out+"/plates_t") if x.endswith(".jpg")); n=min(X,key=lambda v:abs(v-n))
            p=f"{q.out}/plates{'_t' if test else ''}/p{n:05}"
            if not os.path.exists(p+".jpg"): miss[q.name]=miss.get(q.name,0)+1; continue
            for e_ in(".jpg",".json"): o=f"{s.pl}/p{f:05}{e_}"; os.path.lexists(o) and os.remove(o); os.symlink(p+e_,o)
        assert not miss,f"pictures missing: {miss}"; print("links",int(s.total*FPS))
    def clock3(s,c,t,i):
        """3, 2, 1 in a ring"""
        a=s.T3[i][1]; u=t-a; T=s.THINK
        if not -.12<u<T: return
        g=pop(u,-.12,.25)*(1-sm(u,T-.10,.10)); r=84; c.save(); c.translate(540,s.CDY); c.scale(max(.01,g),max(.01,g)); c.drawCircle(0,0,r+14,P("#050A18",.80)); c.drawCircle(0,0,r,P("#33467F",1,18)); v=max(0.,u)/T; p=skia.Path(); p.addArc(skia.Rect.MakeLTRB(-r,-r,r,r),-90,-360*(1-v)); c.drawPath(p,P(YEL if v<.667 else RED,1,18)); k=min(2,int(v*3)); f=v*3-k; text(c,str(3-k),0,39,108*(1+.18*max(0,1-f*4)),"#FFFFFF",1,800,"c"); c.restore()
    def chips(s,c,t,i):
        """1 2 3 at the top: how far we are"""
        n=len(s.PZ)
        for j in range(n):
            x=540+(j-(n-1)/2)*118; on=j<=i; g=1+.16*max(0.,1-abs(t-s.T3[j][0]-.15)/.25) if j else 1.; c.save(); c.translate(x,118); c.scale(g,g); c.drawCircle(0,0,44,P("#050A18",.75)); c.drawCircle(0,0,38,P(COL[j] if on else "#4A5A8C",1 if on else .9)); text(c,str(j+1),0,17,48,"#0B142B" if on else "#9FB0DC",1,800,"c"); c.restore()
    def band(s,c,t,t0,w,col,D=.30):
        """a band of color with a number goes across"""
        u=((t-t0)/D+1)/2
        if not 0<u<1: return
        x=-1500+u*4080; p=skia.Path(); [p.moveTo(x-900,1920),p.lineTo(x-460,0),p.lineTo(x+900,0),p.lineTo(x+460,1920),p.close()]; c.drawPath(p,P(col)); text(c,w,x,1080,420,"#0B142B",1,800,"c")
    def frame(s,c,t):
        i,_=s.where(t); q=s._src[s.PZ[i][0]]; im,s._A=s.plate(t); big=t>=s.end; c.drawImageRect(im,skia.Rect.MakeWH(1080,1920),skia.SamplingOptions(skia.CubicResampler.Mitchell()),skia.Paint(ColorFilter=vivid(q.SAT,q.CON)))
        if big: s.final(c,t)
        else:
            s.shade(c,0,520,.72); s.shade(c,1920,1330,.50); Q,A=s.PZ[i][3:5]; a,cd,g=s.T3[i]
            if i==0 and "ask" in s.b and t<s.ask: s.title(c,s.HEAD,290,112,1.)
            else: b=a if i else s.ask; k=pop(t,b,.25); s.title(c,Q,290,96,min(1,k)*(1-sm(t,g-.08,.10)),max(.01,k)); k=pop(t,s.t0[s.PZ[i][2]]-.05,.28); s.title(c,[A],330,150,min(1,k),max(.01,k))
            s.chips(c,t,i); s.also(c,t,i,q); s.clock3(c,t,i)
        if not any(a-.12<t<g for _,a,g in s.T3): s.captions(c,t,528,s.CAPY,s.CS)
        [s.band(c,t,a,str(j+2),COL[j+1]) for j,(a,_,_) in enumerate(s.T3[1:])]; s.band(c,t,s.end,"?","#FFFFFF"); s.follow(c,t)
    def also(s,c,t,i,q): pass
    def sounds(s):
        """the sounds of the sources, from the moment of the answer on"""
        o=[]
        for (a,cd,g),e_,z in zip(s.T3,s.E3,s.PZ): q=s._src[z[0]]; d=g-q.go-s.BACK.get(z[0],0.); o+=[(x[0]+d,*x[1:]) for x in q.sounds() if q.go-.10<=x[0] and x[0]+d<e_-.10]
        return o+[(s.end+.05+.13*j,"mar",note(4+2*j),.45,0.) for j in range(len(s.PZ))]+[(s.end+.85+.09*j,"mar",note(8+j),.30,0.) for j in range(len(s.PZ)+1)]
    HEAD=["3 puzzles:","can you get *3/3?*"]
    def final(s,c,t):
        """the three answers under each other, then the question"""
        p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(540,900),1300,[C4("#26407F",1),C4("#0B142B",1)])); c.drawPaint(p); n=len(s.PZ); H=268
        for j,z in enumerate(s.PZ):
            q=s._src[z[0]]; g=pop(t,s.end+.05+.13*j,.3); y=540+j*(H+30)
            if g<=0: continue
            if j not in s._tl:
                m=int(z[5]*FPS); d=q.pl if os.path.exists(f"{q.pl}/p{m:05}.jpg") else q.pl+"_t"; X=sorted(int(x[1:6]) for x in os.listdir(d) if x.endswith(".jpg")); m=min(X,key=lambda v:abs(v-m)); im=skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(open(f"{d}/p{m:05}.jpg","rb").read())); k=im.width()/1080; f=surf(860,H*2); f.getCanvas().drawImageRect(im,skia.Rect.MakeXYWH(z[7][0]*k,z[7][1]*k,z[7][2]*k,z[7][2]*k*H*2/860),skia.Rect.MakeWH(860,H*2),skia.SamplingOptions(skia.CubicResampler.Mitchell()),skia.Paint(ColorFilter=vivid(q.SAT,q.CON)),skia.Canvas.kFast_SrcRectConstraint); s._tl[j]=f.makeImageSnapshot()
            c.save(); c.translate(540,y); c.scale(g,g); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-470,-H/2,940,H),40,40); c.drawRRect(r,P("#FFFFFF",.10)); c.save(); c.clipRRect(r,True); c.drawImageRect(s._tl[j],skia.Rect.MakeXYWH(-470,-H/2,430,H),skia.SamplingOptions(skia.CubicResampler.Mitchell()),None); c.restore(); c.drawRRect(r,P(COL[j],1,8)); c.drawCircle(-470+52,-H/2+52,36,P(COL[j])); text(c,str(j+1),-470+52,-H/2+68,46,"#0B142B",1,800,"c"); L=z[6].split("|"); w=min(fit(q_,130 if len(L)==1 else 84,800,430) for q_ in L); [text(c,q_,210,w*.34+(k_-(len(L)-1)/2)*w*1.1,w,"#FFFFFF",1,800,"c",out=8) for k_,q_ in enumerate(L)]; c.restore()
        for j in range(n+1):      # 0 1 2 3: write it in the comments
            k=pop(t,s.end+.85+.09*j,.28)
            if k>0: c.save(); c.translate(540+(j-n/2)*150,1395); c.scale(k,k); c.drawCircle(0,0,56,P("#FFFFFF")); text(c,str(j),0,23,66,"#0B142B",1,800,"c"); c.restore()
        a=s.why if "why" in s.b else 1e9; k=pop(t,s.end+.1,.3); s.title(c,["How many did","*your gut* get?"],210,112,min(1,k)*(1-sm(t,a-.1,.12)),max(.01,k)); k=pop(t,a,.3); s.title(c,["*Why?* All three are","on my channel!"],210,104,min(1,k),max(.01,k))
    _tl={}
