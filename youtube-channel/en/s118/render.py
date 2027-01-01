"""How soft to squeeze through the hole?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
import soft as SO
R,H,ZP,TH,RE=.95,.66,2.75,.20,.095; Z0=ZP+1.72; LEV=(3000,250,80,70,11)
class S118(Real):
    THINK=.05; SUBT="e0"; SUBD=1.9; HOLD={"q":.35,"b":1.75,"c":2.25,"d":3.05,"e":2.35,"w":2.0}
    BEATS=dict(how=("q","How soft"),b0=("b","Twenty"),c0=("c","Fifty"),d0=("d","Seventy"),e0=("e","One"),hole_=("w","The hole"),shape=("w","So you"),vol=("w","But your"))
    def runs(s):
        if "_rr" not in s.__dict__:
            S_=[SO.simulate(R=R,k=k,hole=H,zp=ZP,th=TH,re=RE,z0=Z0,x0=.015,y0=-.02,T=4.6,ed=(4 if i<4 else 7)) for i,k in enumerate(LEV)]; T0=[.25,s.b0+.62,s.c0+.30,s.d0+.55,s.e0+.55]; th=[next((i/30 for i in range(len(A)) if A[i,:,2].max()<ZP-TH),None) for A in S_]; assert [x is not None for x in th]==[False]*3+[True]*2,th; land=[next((i/30 for i in range(len(A)) if A[i,:,2].min()<.03),None) for A in S_]; A=S_[3]; X=A-A.mean(1)[:,None]; F=SO.FS; vol=np.einsum("ij,ij->i",X[:,F[:,0]].reshape(-1,3),np.cross(X[:,F[:,1]],X[:,F[:,2]]).reshape(-1,3)).reshape(len(A),-1).sum(1)/6
            s._rr=(T0,th,land,[T0[0]+1.1,T0[1]+1.25,T0[2]+1.75,T0[3]+th[3],T0[4]+th[4]],vol/vol[0],(A[:,:,2].max(1)-A[:,:,2].min(1))/(2*R))
        return s._rr
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; T0,th,land,res,vol,hei=s.runs(); rep=s.hole_-.25; end=s.b["total"]
        a=e(t,-1,.25)*(1-sm(t,s.b0-.20,.15)); s.title(c,["How soft to squeeze","*through the hole?*"],185,108,a)
        for k,b,z in(("25%",s.b0,s.c0),("50%",s.c0,s.d0),("75%",s.d0,s.e0),("100%",s.e0,s.hole_)): g=pop(t,b,.25)*(1-sm(t,z-.15,.12)); s.title(c,["*"+k+"* soft"],215,160,min(1,g),max(.01,g))
        z=sm(t,rep-.1,.25); c.save()
        if z<1: s.board(c,t,[(k,b,r_,i>2) for i,(k,b,r_) in enumerate(zip(("0%","25%","50%","75%","100%"),(.15,s.b0,s.c0,s.d0,s.e0),res))],530,38,16)
        c.restore()
        if z>0:
            rr(c,0,455,1080,150,0,"#000000",0.) if False else None; u=float(np.interp(t,[rep,rep+.35,s.shape,s.vol,end],[1.3,1.35,2.15,2.85,4.3])); k=min(len(vol)-1,int(u*30))
            for x,lab,v,col in((300,"height",hei[k],"#FFFFFF"),(780,"volume",vol[k],YEL)): g=pop(t,rep+.35,.3); c.save(); c.translate(x,535); c.scale(max(.01,g),max(.01,g)); rr(c,-205,-58,410,116,40,"#0B1226",.88); text(c,lab,-178,18,46,"#A9BEE8",1,800,"l"); text(c,f"{100*v:.0f}%",178,20,56,col,1,900,"r"); c.restore()
        g=pop(t,s.hole_,.3)*(1-sm(t,s.shape-.1,.15)); s.title(c,["The hole is","*30% too small*"],185,112,min(1,g),max(.01,g))
        g=pop(t,s.shape,.3)*(1-sm(t,s.vol-.1,.15)); s.title(c,["So you need a","*new shape*"],185,112,min(1,g),max(.01,g))
        g=pop(t,s.vol,.3); s.title(c,["But always the","*same volume!*"],185,112,min(1,g),max(.01,g))
    def sounds(s):
        T0,th,land,res,vol,hei=s.runs(); o=[]
        for i,t0 in enumerate(T0):
            h=t0+.455; o+=[[(h,"clack",1400.,.6,0.),(h+.012,"clack",2100.,.35,0.),(h+.26,"clack",1500.,.25,0.)],[(h,"wood",300.,.6,0.),(h+.02,"thud",150.,.4,0.)],[(h,"thud",120.,.5,0.),(h+.05,"soft",note(4),.5,0.)],[(h,"thud",110.,.45,0.),(h+.05,"soft",note(3),.5,0.)],[(h,"soft",note(2),.6,0.),(h+.07,"soft",note(6),.5,0.)]][i]
            if i<3: o+=[(res[i],"mar",note(3),.34,0.),(res[i]+.14,"mar",note(1),.34,0.)]
            else:
                p=t0+th[i]; o+=[(p-.02,"wood",520.,.35,0.),(p,"soft",note(9),.6,0.),(t0+land[i],"thud",95.,.7,0.),(t0+land[i]+.03,"soft",note(1),.7,0.),(t0+land[i]+.18,"soft",note(4),.4,0.),(t0+land[i]+.36,"soft",note(2),.3,0.)]+[(p+.25+.09*k,"bell",note(n),.28,.1*k-.1) for k,n in enumerate((8,10,12,15))]
        rep=s.hole_-.25; f=lambda u: float(np.interp(u,[1.3,1.35,2.15,2.85,4.3],[rep,rep+.35,s.shape,s.vol,s.b["total"]])); o+=[(f(th[3]),"soft",note(9),.5,0.),(f(th[3])-.02,"wood",520.,.3,0.),(f(land[3]),"thud",95.,.5,0.),(f(land[3])+.04,"soft",note(1),.5,0.)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.hole_-.35,"whoosh")]
if __name__=="__main__": S118(D).cli()
