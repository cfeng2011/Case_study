"""Shorts: one marble = one person. This channel, with one marble for every subscriber, against a small country, on the seesaw of seesaw.py.
python3 en/b3/marbles.py NAME say | cut | look T1,T2,… [COLS] [TILE] | video | audio | meta"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from seesaw import *
import seesaw as SS
def ep(n,who,sign,N,AT,one,fl,**k):
    """n marbles of ours at the moments AT; the country: single marbles at the moments one, then the flood from fl[0] to fl[1], faster and faster"""
    a=[f"a{i}" for i in range(n)]; b=[f"v{i}" for i in range(N)]; x=np.arange(1,N-len(one)+1)/(N-len(one))
    return dict(dict(L=("THIS|CHANNEL",a),R=(sign,b),n=n,who=who,val={c:1 for c in a+b},at=dict(L=AT,R=one+[float(q) for q in np.round(fl[0]+(fl[1]-fl[0])*x**.60,4)]),fl=(AT[0],AT[-1]),fr=(one[0],fl[1]),flood=fl,sens=.0045,heap=318.,unit="people",pd=0),**k)
DU["s176"]=ep(3,"va","VATICAN|CITY",517,[2.20,2.62,3.02],[5.05,5.75,6.45],(8.35,12.0),jump=12.35,END=18.35,names=1.9,q1="IS THIS CHANNEL",q2="BIGGER THAN A COUNTRY?",name="VATICAN CITY",won="IS BIGGER!",by="517 people against 3 subscribers",
  V=dict(m0=(.08,"Is this channel bigger than a country?"),g0=(2.35,"One, two, three subscribers!"),m1=(4.20,"Vatican City, the smallest country in the world."),g1=(7.15,"Ha! Three against three!"),g2=(9.25,"Okay, stop. Stop! Stop!"),g3=(12.62,"Nooooo!"),m3=(13.60,"Five hundred seventeen people."),m4=(15.62,"Subscribe, and you are marble number four!")))
HY=560.; HXL,HXR,HR=PX/2,(PX+1080)/2,150.
class Marbles(Seesaw):
    def build(s):
        super().build(); rg=np.random.default_rng(4)
        for i,k in enumerate(s.code):
            j=s.side[i]; a,r=rg.uniform(0,math.tau),HR*.72*math.sqrt(rg.random()); s.wld[k]=(None,((HXL if j==0 else HXR)+r*math.cos(a),HY+HR*.35+.55*r*math.sin(a)),0)
    def num(s,v): return f"{v:,.0f}"
    def coin(s,i):
        k=s.code[i][0]
        if k not in s._coin:
            R=46.; q=surf(100,100); c=q.getCanvas(); c.clear(skia.ColorTRANSPARENT); c.save(); c.clipPath(skia.Path().addCircle(50,50,R),skia.ClipOp.kIntersect,True)
            if k=="a": c.drawCircle(50,50,R,P("#FF8A1F")); c.drawRect(skia.Rect.MakeXYWH(0,42,100,16),P("#FFD9A8"))
            else: c.drawRect(skia.Rect.MakeWH(50,100),P("#FFE000")); c.drawRect(skia.Rect.MakeXYWH(50,0,50,100),P("#FFFFFF"))
            c.drawCircle(50,50,R,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((34,30),74,[skia.Color4f(1,1,1,.75).toColor(),skia.Color4f(1,1,1,0).toColor(),skia.Color4f(0,0,.1,.06).toColor(),skia.Color4f(0,0,.1,.45).toColor()],[0,.30,.62,1]))); c.restore(); c.drawCircle(50,50,R-1,P("#0A1236",.8,5)); s._coin[k]=(q.makeImageSnapshot().withDefaultMipmaps(),s.r[i]*50/46)
        return s._coin[k]
    def back(s):
        if not hasattr(s,"_bg"):
            im=super().back(); q=surf(1440,2560); c=q.getCanvas(); c.drawImage(im,0,0); c.scale(4/3,4/3); c.save(); c.clipRect(skia.Rect.MakeWH(1080,801)); c.drawRect(skia.Rect.MakeWH(1080,801),lin_(0,0,0,801,("#120A3A","#3A1E86","#7A3FC0")))
            for x,a in((HXL,0),(HXR,.13)):
                for i in range(14): w0=a+math.tau*i/14; z=skia.Path().moveTo(x,HY).lineTo(x+1200*math.cos(w0),HY+1200*math.sin(w0)).lineTo(x+1200*math.cos(w0+.2),HY+1200*math.sin(w0+.2)).close(); c.drawPath(z,P("#FFFFFF",.045))
            c.restore(); c.drawRect(skia.Rect.MakeLTRB(0,801,1080,811),P("#FFFFFF",.9)); s._bg=q.makeImageSnapshot()
        return s._bg
    def homes(s,c,t):
        """the channel and the country as two big balls; the marbles come out of them"""
        K=s.SL; e=s.e; a=1-sm(t,K+1.9,.25)
        if a<=0: return
        for j,x in enumerate((HXL,HXR)):
            n=sum(1 for i in range(len(s.code)) if s.side[i]==j and s.T_[i]-.5<=t<s.T_[i]-.3); g=pop(t,-.3+.12*j,.3)*a; c.save(); c.translate(x+(3*math.sin(61*t) if n else 0),HY+6*math.sin(2.1*t+j)+(4*math.sin(53*t) if n else 0)); c.scale(g,g); c.drawCircle(5,12,HR,P("#050220",.35)); c.save(); c.clipPath(skia.Path().addCircle(0,0,HR),skia.ClipOp.kIntersect,True)
            if j==0: c.drawRect(skia.Rect.MakeXYWH(-HR,-HR,HR,2*HR),P("#FFB347")); c.drawRect(skia.Rect.MakeXYWH(0,-HR,HR,2*HR),P("#5E9BFF")); sad=t>K; lk=(.3,.5) if t>1.9 else (.4,0.); cast.gut(c,-66,118,196,t,0.,-1. if sad else 1.,0.,lk); cast.mth(c,72,118,196,t,0.,-.4 if sad else .9,(-.3,.5) if t>1.9 else (-.4,0.))
            else:
                im=flag(e["who"]); z=2*HR/im.height(); c.drawImageRect(im,skia.Rect.MakeXYWH(-im.width()*z/2,-HR,im.width()*z,2*HR),LN)
            c.drawCircle(0,0,HR,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((-.35*HR,-.45*HR),1.6*HR,[skia.Color4f(1,1,1,.35).toColor(),skia.Color4f(1,1,1,0).toColor(),skia.Color4f(0,0,.1,.10).toColor(),skia.Color4f(0,0,.1,.45).toColor()],[0,.32,.62,1]))); c.restore(); c.drawCircle(0,0,HR,P("#FFFFFF",1,9))
            if j: face(c,0,0,HR*.92,look=(-.5,.25) if t<4.6 else (-.1,.8),mood=1.,blink=1. if t%3.1<.1 else 0.,say=.8*(n>0),big=1.05,sep=.40)
            c.restore()
    def lens(s,c,t):
        """our few marbles through a magnifying glass"""
        n=s.e["n"]; t0=min(float(s.hit[i,0]) for i in range(len(s.code)) if s.side[i]==0); a=pop(t,t0+.05,.25)*(1-sm(t,s.e['flood'][0]-.1,.2)); f=min(len(s.X)-1,int(t*60)); I=[i for i in range(len(s.code)) if s.side[i]==0]
        if a<=0 or n>12: return
        R=128.; X,Y=s.spot_(t,-(XI+XO)/2,-26-178); p=[s.X[f,i,:2] for i in I if not np.isnan(s.X[f,i,0])]; q=np.mean(p,0) if p else (X,Y+150); c.save(); c.translate(0,0); z=skia.Path().moveTo(float(q[0]),float(q[1])).lineTo(X-R*.55*a,Y+R*.72*a).lineTo(X+R*.55*a,Y+R*.72*a).close(); c.drawPath(z,P("#FFFFFF",.28)); c.translate(X,Y); c.scale(a,a); c.drawCircle(4,8,R+8,P("#050220",.35)); c.drawCircle(0,0,R,P("#FFF3DC")); r=min(40.,R*1.72/(2*max(1,n))*.95)
        for k,i in enumerate(I):
            u=pop(t,float(s.hit[i,0])+.02,.25)
            if u>0: x=(k-(n-1)/2)*r*2.06; c.save(); c.translate(x,26-5*abs(math.sin(5*t+k*1.1))); c.scale(u,u); im,_=s.coin(i); b=r*50/46; c.drawImageRect(im,skia.Rect.MakeXYWH(-b,-b,2*b,2*b),LN); face(c,0,2,r*.95,look=(.5,.2),mood=1.,blink=1. if (t+k*.7)%2.3<.1 else 0.,big=1.15,sep=.40); c.restore(); text(c,str(k+1),x,-40,44,"#B4480A",u,900)
        c.drawCircle(0,0,R,P("#FFFFFF",1,10)); c.drawCircle(0,0,R+6,P("#0A1236",.8,4)); c.restore()
    def you(s,c,t):
        """the next marble is you"""
        t0=s.AT["m4"]; a=sm(t,t0-.15,.25)
        if a<=0: return
        n=s.e["n"]+1; y=lerp(-500,0,1-(1-a)**3); tm=s.at("m4","marble"); c.save(); c.translate(0,y); text(c,"SUBSCRIBE",540,470,128,"#FFFFFF",1,900,out=17); g=pop(t,tm-.05,.3); g>0 and (c.save(),c.translate(540,742),c.scale(g,g),text(c,f"= MARBLE No. {n}",0,0,96,"#FFD23F",1,900,out=15),c.restore()); u=pop(t,t0+.15,.35); b=92*50/46
        if u>0: c.save(); c.translate(540,584-16*abs(math.sin(5.2*(t-t0)))); c.scale(u,u); im,_=s.coin(next(i for i in range(len(s.code)) if s.side[i]==0)); c.drawCircle(4,9,92,P("#050220",.3)); c.drawImageRect(im,skia.Rect.MakeXYWH(-b,-b,2*b,2*b),LN); face(c,0,0,88,look=(.5*math.sin(2.2*t),.1),mood=1.,blink=1. if t%1.9<.1 else 0.,say=.5,big=1.15,sep=.40); c.restore(); text(c,"YOU?",752,600,70,"#FFB04A",sm(t,t0+.35,.2),900,out=12)
        c.restore()
    def draw(s,c,t):
        c.drawImageRect(s.back(),skia.Rect.MakeWH(1080,1920),LN); K=s.SL; res=sm(t,K+.10,.25); out=sm(t,s.END-.32,.3); s.homes(c,t); a_=s.ang(t); sh=(6*math.exp(-9*(t-K))*math.sin(70*(t-K)) if t>K else 0.); c.save(); c.translate(0,sh); s.saw(c,t,a_); q=min(len(s.X)-1,t*60); f=int(q); g=min(len(s.X)-1,f+1); w=q-f
        for i in range(len(s.code)):
            T=s.T_[i]
            if t<T-.5: continue
            im,R=s.coin(i)
            if t<T:
                u=(t-T+.5)/.5; x0,y0=s.wld[s.code[i]][1]; x1,y1=(float(v) for v in s.X[min(len(s.X)-1,int(math.ceil(T*60))+1),i,:2])
                if x1!=x1: x1,y1=x0,900.
                v=u*u*(3-2*u); x=lerp(x0,x1,v); y=lerp(y0,y1,u*u); z=R*lerp(1.9,1.,u); c.drawImageRect(im,skia.Rect.MakeXYWH(x-z,y-z,2*z,2*z),LN)
            elif not np.isnan(s.X[f,i,0]):
                x,y,an=(lerp(float(s.X[f,i,k]),float(s.X[g,i,k]),w) for k in range(3))
                if y>-300 and y==y: c.save(); c.translate(x,y); c.rotate(math.degrees(an)); c.drawImageRect(im,skia.Rect.MakeXYWH(-R,-R,2*R,2*R),LN); c.restore()
        s.glass(c,t,a_); c.restore(); s.lens(c,t); s.hud(c,t,res,out); s.you(c,t)
        if out>0: [c.drawRect(skia.Rect.MakeXYWH(0 if j%2 else 1080*(1-out),j*240,1080*out,240),P((ORA,BLU)[j%2])) for j in range(8)]
    def sounds(s):
        E=[]; K=s.SL; m=0
        for i in range(len(s.code)):
            h,v=s.hit[i]; h=h or s.T_[i]+.3
            if s.side[i]==0: E+=[(h,"mar",s.note(h,76+4*m),.55,-.4),(h,"thud",120.,.5,-.3)]; m+=1
            elif i%9==0: E.append((h,"mar",s.note(h,74+((i//9)*5)%15),.13,.45))
        E+=[(s.J+.02,"bell",s.note(s.J,76),.3,0.),(K,"thud",48.,1.3,0.),(K+.05,"thud",62.,1.,0.)]+[(K+.25+.09*i,"bell",s.note(K,(72,76,79,84,88)[i]),.34,0.) for i in range(5)]+[(s.AT["m4"]+.2,"bell",s.note(s.AT["m4"],79),.3,0.),(s.at("m4","marble"),"bell",s.note(s.AT["m4"],84),.35,0.)]; return E
    def bed(s,n):
        x=super().bed(n); rg=np.random.default_rng(9); u=np.arange(int(.018*48000))/48000
        for i in range(len(s.code)):
            h,v=s.hit[i]
            if h: f=rg.uniform(2600,5200); y=(np.sin(2*PI*f*u)*np.exp(-u/.0035)+.5*rg.normal(size=len(u))*np.exp(-u/.0012))*rg.uniform(.5,1.)*(.030 if s.side[i] else .05)*min(1.2,max(.5,v)); a=int(h*48000); m=min(len(y),n-a); p=(.35 if s.side[i] else -.35)+rg.uniform(-.1,.1); m>0 and x.__setitem__(slice(a,a+m),x[a:a+m]+np.stack([y[:m]*(1-p),y[:m]*(1+p)],1).astype(np.float32)*.5)
        return x
TX=dict(s176=("Is This Channel BIGGER Than a Country? 🇻🇦 #geography #math","The day is January 2, 2027, and this channel has 3 subscribers. Vatican City, the smallest country in the world, has 517 people. One marble is one person, and both land on the same seesaw.","We will do this again. Every subscriber is one marble: when we are more than 517, we launch the Vatican into the air.",["vatican city","smallest country in the world","subscribers","1 subscriber 1 marble","marbles","channel vs country"]))
def meta(n):
    t,q,r,tg=TX[n]; d=f"{q}\n\n{r}\n\nWhat should we put on the seesaw next? Write it in the comments!\n\nNumber for Vatican City: United Nations, World Population Prospects 2024, middle projection for July 1, 2026.\n\nMore countries: the long videos on my channel, Gut vs Math.\n\nAnimation and physics made with code. Narration is an AI voice.\n\n#geography #countries #vaticancity #physics #shorts"; assert len(t)<=100 and "<" not in d and ">" not in d
    json.dump(dict(title=t,description=d,tags=["geography","countries","population","physics simulation","satisfying","marble","shorts"]+tg,chapters={}),open(f"{MH}/../{n}/meta.json","w"),ensure_ascii=False,indent=1); print(len(t),t)
if __name__=="__main__":
    n=sys.argv.pop(1)
    if sys.argv[1]=="say": d=os.environ["WORK"]+"/wrong/"+n; os.makedirs(d+"/rec",exist_ok=True); [(os.makedirs(f"{d}/{v}",exist_ok=True),json.dump([[k,x[1]] for k,x in DU[n]["V"].items() if k[0]==v],open(f"{d}/{v}/script.json","w"))) for v in "gm"]; print(len(DU[n]["V"]),"lines")
    elif sys.argv[1]=="cut": os.makedirs(MH+"/../"+n,exist_ok=True); Marbles.cut(n)
    elif sys.argv[1]=="meta": meta(n)
    else: Marbles(n).cli()
