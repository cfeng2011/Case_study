import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D+"/../../ep02"]
from enlib import *; import lib
import verify as V
E=Episode(D); at=E.at
IDX=np.unique(np.geomspace(5,V.N,200).astype(int)); CW=(np.cumsum(V.W)/np.arange(1,V.N+1))[IDX-1]*100; CR=np.zeros(len(IDX))
def find(cond):
    r=np.random.default_rng(1)
    while 1:
        p=r.permutation(100).tolist(); L=sorted(V.lens(p),reverse=True)
        if cond(L): return L
GOOD=find(lambda L:36<=L[0]<=44 and 4<=len(L)<=6); BAD=find(lambda L:60<=L[0]<=68 and 4<=len(L)<=6)
NUM=np.random.default_rng(5).permutation(100)+1
def box(c,x,y,s,lab,a=1,col=PANEL,op=None,lc=FG):
    rr(c,x-s/2,y-s/2,s,s,s*.14,col,a); text(c,str(lab) if op is None else str(op),x,y+s*.14,s*(.4 if op is None else .46),lc,a,800)
def grid(c,a,hl=()):
    for i in range(100):
        x,y=590+(i%10)*82,235+(i//10)*68; h=i in hl
        rr(c,x-34,y-28,68,56,9,YEL if h else PANEL,a); text(c,str(NUM[i] if h else i+1),x,y+11,30,BG if h else DIM,a,700)
def hook(c,t):
    k="hook"; text(c,"100 prisoners  ·  100 boxes",W/2,150,60,FG,e(t,0),700)
    o=at(k,"may open"); n=int(max(0,min(50,(t-o)/2*50))); order=np.random.default_rng(8).permutation(100)[:n]; w=at(k,"Each box"); grid(c,1,set(order.tolist())|({i for i in range(100) if 0<=t-w-(i%10+i//10)*.14<.7} if t<o else set()))
    man(c,330,640,3,TEAL,e(t,at(k,"One at"))); text(c,"find your number",330,730,42,TEAL,e(t,at(k,"has to")),700)
    text(c,f"opened: {n}",1600,470,60,YEL,e(t,o),800); text(c,"50 at most",1600,545,44,DIM,e(t,o),600)
    text(c,"1 fails",1600,680,56,RED,e(t,at(k,"If even")),800); text(c,"= all die",1600,755,56,RED,e(t,at(k,"everyone dies")),800)
def naive(c,t):
    k="naive"; title(c,"Opening at random: 50% each",t); s=at(k,"like flipping"); n=int(max(0,min(100,(t-s)/2.6*100)))
    for i in range(100):
        x,y=330+(i%20)*66,270+(i//20)*66; on=i<n; c.drawCircle(x,y,26,P(YEL if on else PANEL,e(t,.3))); 
        if on: text(c,"H",x,y+10,28,BG,1,800)
    text(c,"½ × ½ × ½ × …  100 times",W/2,690,56,DIM,e(t,at(k,"For all")),600)
    z=e(t,at(k,"one in ten")); text(c,"≈ 1 / 10",W/2-40,850,130,RED,z,900); text(c,"30",W/2+275,795,70,RED,z,900)
CH=[(7,3),(3,8),(8,5),(5,7)]
def trick(c,t):
    k="trick"; title(c,"The strategy: follow the numbers",t); man(c,230,610,2.6,TEAL,e(t,.3)); text(c,"No. 7",230,690,48,TEAL,e(t,.3),800)
    ts=[at(k,"open the box"),at(k,"Whatever"),at(k,"open that"),at(k,"Then keep")]
    for i,(b,v) in enumerate(CH):
        x=560+i*330; a=e(t,ts[i]); op=e(t,ts[i]+.7); f=i==3
        text(c,f"box {b}",x,400,44,DIM,a,700); rr(c,x-95,440,190,190,22,PANEL,a); rr(c,x-70,465,140,140,14,TEAL if f else YEL,op); text(c,str(v),x,570,100,BG,op,900)
        if i<3 and t>ts[i+1]: g=e(t,ts[i+1]); line(c,x+110,535,x+110+100*g,535,YEL,1,9); 
        if i<3: text(c,f"go to {v}",x+165,500,34,YEL,e(t,ts[i+1]),700)
    text(c,"Found it!",1550,730,64,TEAL,e(t,ts[3]+1.2),900); text(c,"Survival above 30%",W/2,300,66,YEL,e(t,at(k,"above thirty")),800)
def ring(c,x,y,n,R,col,a=1,prog=1,lab=True):
    for j in range(n):
        th=-math.pi/2+2*math.pi*j/n; c.drawCircle(x+R*math.cos(th),y+R*math.sin(th),11 if n>35 or n<14 else 5,P(col if j<=prog*n else PANEL,a))
    if n>1: c.drawCircle(x,y,R,P(col,.35*a,4))
    if lab: text(c,str(n),x,y+(R*.17 if n>12 else 9),max(26,R*.5) if n>12 else 0.1,col,a,900)
def rings(c,L,cx,t,t0,bad):
    big=L[0]; ring(c,cx,430,big,190,RED if bad else TEAL,e(t,t0)); n=len(L)-1
    for i,m in enumerate(L[1:]):
        x=cx+(i-(n-1)/2)*150; R=min(62,8+m*4.2); ring(c,x,735,m,R if m>1 else 0,DIM,e(t,t0+.2+i*.12),1,False); text(c,str(m),x,835,34,DIM,e(t,t0+.2+i*.12),700)
def loop(c,t):
    k="loop"; title(c,"The boxes form loops",t); a=1; n=12; m=sm(t,at(k,"form loops")-.1,1.1); x,y,R=620,530,255; s=at(k,"Start at"); f=at(k,"must hold"); g=max(0,min(1,(t-s)/(f+.6-s)))
    for j in range(n):
        th=-math.pi/2+2*math.pi*j/n; box(c,(x-165+j%4*110)*(1-m)+(x+R*math.cos(th))*m,(y-110+j//4*110)*(1-m)+(y+R*math.sin(th))*m,84,NUM[j],a,YEL if t>s and j<=g*n else PANEL,None,BG if t>s and j<=g*n else FG)
    if t>s: th=-math.pi/2+2*math.pi*g; man(c,x+(R-105)*math.cos(th),y+(R-105)*math.sin(th)+35,1,TEAL)
    text(c,"start = end",x,y+15,40,TEAL,e(t,f),800)
    text(c,"loop ≤ 50",1380,420,84,TEAL,e(t,f+.4),900); text(c,"you always find it",1380,495,48,DIM,e(t,f+.4),600)
    b=at(k,"your loop is longer"); text(c,"loop > 50",1380,660,84,RED,e(t,b),900); text(c,"you run out of boxes",1380,735,48,DIM,e(t,b),600)
def key(c,t):
    k="key"; title(c,"At most one loop can be longer than 50",t); a,b=at(k,"If there isn"),at(k,"If there is,")
    q=1-e(t,a-.45,.3); o=at(k,"at most one")
    if q>0:   # 100 个箱子排成一条：一个环占了 51 个，剩下的不够再来一个
        g=sm(t,o-.5,1.1)
        for i in range(100): on=i<51*g; rr(c,262+i*14,400,11,150,3,RED if on else "#5B6B8F",q)
        text(c,"100 boxes",W/2,330,56,DIM,q*e(t,.1),700); text(c,"one loop of 51",262+51*7,640,60,RED,q*e(t,o+.3),900); text(c,"49 left: no room",262+51*14+49*7,640,60,FG,q*e(t,o+.9),900); text(c,"for a second one",262+51*14+49*7,710,60,FG,q*e(t,o+.9),900)
    rings(c,GOOD,520,t,a-.2,False); rings(c,BAD,1400,t,b-.2,True); line(c,W/2,240,W/2,860,PANEL,1-q,4)
    text(c,"everyone lives",520,905,56,TEAL,e(t,at(k,"everybody lives")),900); text(c,f"all {BAD[0]} fail together",1400,905,56,RED,e(t,at(k,"everyone on it")),900)
def sim(c,t):
    k="sim"; title(c,"20,000 simulations",t); curves(c,t,at(k,"they survived about")+.6,[(CR,RED,"random: 0%",at(k,"they never")),(CW,TEAL,"loops: 31%",at(k,"thirty-one"))],68,(0,20,40,60),"all 100 survive",IDX,lambda v:f"{v}%")
def end(c,t):
    k="end"
    for i,(l,one,al,col,ts) in enumerate((("Random",50,0,RED,.1),("Loops",50,31,TEAL,.5))):
        y=300+i*300; a=e(t,ts); text(c,l,300,y+95,64,col,a,900)
        for j,(q,v,t2) in enumerate((("each",one,at(k,"still has")),("all 100",al,at(k,"They just")))):
            yy=y+j*105; g=e(t,t2,.8); text(c,q,640,yy+48,40,DIM,a,600,"r"); rr(c,670,yy,max(8,900*v/50*g),68,10,DIM if j==0 else col,a); text(c,f"{v}%" if v or j==0 else "≈ 0",695+900*v/50*g,yy+52,52,FG,g,800,"l")
def thumb(c):
    text(c,"100 prisoners.",55,170,120,FG,1,900,"l"); text(c,"All must win.",55,310,105,FG,1,900,"l"); text(c,"0% → 31%",55,540,175,YEL,1,900,"l")
    n=14
    for j in range(n): th=2*math.pi*j/n; box(c,1110+120*math.cos(th),330+120*math.sin(th),46,NUM[j],1,TEAL,None,BG)
    for i in range(16): man(c,50+i*79,700,1.15,TEAL)
E.snd("trick",at("trick","above thirty"),"ding"); [E.snd("trick",at("trick",p)+.7,"pop") for p in ("open the box","Whatever","open that")]; E.snd("sim",at("sim","thirty-one"),"ding")
E.cli(dict(hook=hook,naive=naive,trick=trick,loop=loop,key=key,sim=sim,end=end),thumb)
