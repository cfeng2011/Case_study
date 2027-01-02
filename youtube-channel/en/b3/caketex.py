"""Textures for the fresh cake (s209): a cut face that has dried out, and an old journal page with the trick of 1906."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from tex import *
def main():
    W,H=1024,1024; n1,n2,n3=noise(W,H,5,31,5),noise(W,H,9,7,4),noise(W,H,40,3,2); S=lambda x,a,b:np.clip((x-a)/(b-a),0,1)
    a=np.array([176,118,62.])[None,None]*(.72+.5*n1[:,:,None]+.12*n3[:,:,None]); k=(1-S(np.abs(n2-.5),.004,.022))[:,:,None]; a=a*(1-.72*k)+np.array([58,30,14.])[None,None]*.72*k; arr(a,"dry")
    W,H=1024,1360; n=noise(W,H,6,5,5)[:,:,None]; a=np.array([240,226,190.])[None,None]*(.90+.14*n); e_=np.minimum(np.minimum(np.arange(W)[None,:]*np.ones((H,1)),W-1-np.arange(W)[None,:]*np.ones((H,1))),np.minimum(np.arange(H)[:,None]*np.ones((1,W)),H-1-np.arange(H)[:,None]*np.ones((1,W)))); a*=(.86+.14*S(e_,0,90))[:,:,None]; arr(a,"nature06")
    s=skia.Surface(W,H); c=s.getCanvas(); c.drawImage(skia.Image.open(D+"nature06.png"),0,0); I="#2B2118"; se=lambda sz,b=0:skia.Font(skia.Typeface("DejaVu Serif",skia.FontStyle.Bold() if b else skia.FontStyle.Normal()),sz)
    def mid(q,y,sz,b=0): f=se(sz,b); c.drawString(q,W/2-f.measureText(q)/2,y,f,P(I))
    mid("NATURE",170,150,1); c.drawLine(80,205,W-80,205,P(I,1,5)); mid("December 20, 1906",262,46); c.drawLine(80,290,W-80,290,P(I,1,3)); mid("Cutting a Round Cake",392,70,1); mid("on Scientific Principles",474,70,1)
    for x,k in((W*.27,0),(W*.73,1)):      # the two drawings: first cut, then turned and cut again
        y=735; r=168
        if k==0: c.drawCircle(x,y,r,P(I,1,7)); [c.drawLine(x+q,y-math.sqrt(r*r-q*q),x+q,y+math.sqrt(r*r-q*q),P(I,1,7)) for q in(-40,40)]
        else:
            p=skia.Path(); pts=[]; 
            for i in range(200): q=i/199*math.pi-math.pi/2; X=r*math.cos(q); X>40 and pts.append((x+X-40,y+r*math.sin(q)))
            pts+= [(2*x-u,v) for u,v in pts[::-1]]; p.addPoly([skia.Point(*q) for q in pts],True); c.drawPath(p,P(I,1,7)); c.drawLine(x,pts[0][1],x,pts[len(pts)//2-1][1],P(I,1,4)); [c.drawLine(x-math.sqrt(r*r-q*q)+40,y+q,x+math.sqrt(r*r-q*q)-40,y+q,P(I,1,7)) for q in(-40,40)]
    mid("Fig. 1",960,40); c.drawRect(skia.Rect.MakeLTRB(0,930,W,980),P("#EADFC0",0.)); rg=random.Random(4)
    for k in range(9): c.drawLine(90,1030+k*36,W-90-(rg.randrange(260) if k%4==3 else 0),1030+k*36,P(I,.45,9))
    save(s,"nature06")
if __name__=="__main__": main()
