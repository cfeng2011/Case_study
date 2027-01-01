"""quick black and white pictures of a track: sheet(track, [seconds], file)"""
import sys,os,math,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from PIL import Image,ImageDraw
def pic(tr,t,H,g=.33,hue=None):
    im=Image.new("RGB",(int(tr.W*g)+8,int(H*g)),"#101830"); d=ImageDraw.Draw(im); R,h,m,D=tr.at(t); o=4; L=lambda a,b,th,c: d.line([(o+a[0]*g,a[1]*g),(o+b[0]*g,b[1]*g)],fill=c,width=max(1,int(2*th*g)))
    for i,q in enumerate(tr.S):
        if q[8]<=t<q[9]: L((q[0]+m[i][0],q[1]+m[i][1]),(q[2]+m[i][0],q[3]+m[i][1]),q[4],"#FFD24A" if q[7] else "#8FA8FF")
    for x,y,r,e,k in tr.P: d.ellipse([o+(x-r)*g,(y-r)*g,o+(x+r)*g,(y+r)*g],fill="#FF5A8A" if k else "#8FA8FF")
    for z in tr.Z: d.rectangle([o+z[0]*g,z[1]*g,o+z[2]*g,z[3]*g],outline="#4ADE80")
    for (q,A),a in zip(tr.H,h):
        for x1,y1,x2,y2,th,hg in A:
            c,s=math.cos(a),math.sin(a); k="#FF9A3C" if q[3]==0 else "#4ADE80"
            if hg: L((q[0]+hg*c+x1,q[1]+hg*s+y1),(q[0]+hg*c+x2,q[1]+hg*s+y2),th,k)
            else: L((q[0]+c*x1-s*y1,q[1]+s*x1+c*y1),(q[0]+c*x2-s*y2,q[1]+s*x2+c*y2),th,k)
    for q,(c,n) in zip(tr.D,D): L((q[0],q[1]),(q[2],q[3]),q[4] if c else 1,"#FF3B4E" if c else "#35D07F"); d.text((o+q[0]*g,q[1]*g+4),str(int(n)),fill="white")
    for bx,by,r,n_ in tr.kb: d.ellipse([o+(bx-r)*g,(by-r)*g,o+(bx+r)*g,(by+r)*g],fill="#000000",outline="#C77DFF",width=3); d.text((o+bx*g-6,by*g-6),str(int(n_)),fill="white")
    import colorsys
    for i,(x,y,a) in enumerate(R):
        if x==x: r=tr.r[i]; c=tuple(int(255*v) for v in colorsys.hsv_to_rgb((i*.618)%1 if hue is None else hue[i],.55,1)); d.ellipse([o+(x-r)*g,(y-r)*g,o+(x+r)*g,(y+r)*g],fill=c); d.line([o+x*g,y*g,o+(x+r*math.cos(a))*g,(y+r*math.sin(a))*g],fill="black")
    d.text((6,4),f"{t:.1f}s",fill="white"); return im
def sheet(tr,T,f,H=1800,g=.33,cols=6,hue=None):
    I=[pic(tr,t,H,g,hue) for t in T]; w,h=I[0].size; r=-(-len(I)//cols); S=Image.new("RGB",(w*cols,h*r)); [S.paste(x,((i%cols)*w,(i//cols)*h)) for i,x in enumerate(I)]; S.save(f); print(f,S.size)
