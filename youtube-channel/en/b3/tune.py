"""Music for the long films, made from sines and noise: one bar = one doubling. tune(seconds, bar, L) with L = {layer: [(second, loudness)…]}; layers: pluck, fast, bass, pad, kick, hat, climb, drone, rise; hits = [(second, loudness)…]; every minute the key goes up half a tone."""
import numpy as np,math
SR=48000
def env(u,a,d): return np.minimum(1,u/a)*np.exp(-np.maximum(0,u-a)/d)
def tone(f,d,kind):
    u=np.arange(int(d*SR))/SR
    if kind=="pluck": y=np.sin(math.tau*f*u)*env(u,.004,.32)+.28*np.sin(math.tau*3.98*f*u)*env(u,.002,.07)+.12*np.sin(math.tau*2*f*u)*env(u,.003,.18)
    elif kind=="bass": y=(np.sin(math.tau*f*u)+.35*np.sin(math.tau*2*f*u)+.12*np.sin(math.tau*3*f*u))*env(u,.012,.55)
    elif kind=="bell": y=np.sin(math.tau*f*u)*env(u,.005,.9)+.30*np.sin(math.tau*2.76*f*u)*env(u,.003,.25)+.16*np.sin(math.tau*2*f*u)*env(u,.004,.5)
    else: y=sum(np.sin(math.tau*f*k*(1+.0012*(k%2))*u+k)/k**1.9 for k in range(1,6))*np.sin(np.minimum(1,np.minimum(u/.9,(d-u)/1.1).clip(0))*math.pi/2)**2
    return y.astype(np.float32)
CH=((57,60,64,67,72),(53,57,60,64,69),(48,55,60,64,67),(55,59,62,67,71)); PENT=(0,3,5,7,10)
def tune(total,bar,L,hits=(),end=None,key=lambda t:int(t//60)):
    n=int(total*SR)+SR*4; x=np.zeros((n,2),np.float32); c={}; lv=lambda k,t: float(np.interp(t,[a for a,_ in L.get(k,[(0,0)])],[b for _,b in L.get(k,[(0,0)])])); hz=lambda m: 440*2**((m-69)/12); rg=np.random.default_rng(1)
    def add(t,y,g,pan=0.):
        i=int(t*SR); m=min(len(y),n-i)
        if m>0 and g>1e-4: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-pan)/2)*1.414; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+pan)/2)*1.414
    def get(m,d,k):
        if (m,d,k) not in c: c[m,d,k]=tone(hz(m),d,k)
        return c[m,d,k]
    u=np.arange(int(.35*SR))/SR; kick=(np.sin(math.tau*(46*u+62*.045*(1-np.exp(-u/.045))))*np.exp(-u/.11)).astype(np.float32); v=np.arange(int(.09*SR))/SR; hat=np.diff(rg.normal(size=len(v)+1)).astype(np.float32)*np.exp(-v/.018)*.5
    for b in range(int(total/bar)+1):
        t0=b*bar; k=key(t0); C=[m+k for m in CH[b%4]]
        for i,d in enumerate((0,2,4,2,3,1,4,2)): t=t0+i*bar/8; add(t,get(C[d]+12,1.6,"pluck"),lv("pluck",t)*(1. if i%4==0 else .72)*(1 if i%2==0 or lv("pluck",t)>.55 else .0),(-.35,.3,-.15,.4)[i%4])
        for i in range(16):
            t=t0+i*bar/16; g=lv("fast",t); g>0 and add(t,get(C[(i*2)%5]+24*(i%3==2)+12*(i%3!=2),.8,"pluck"),g*.6,.5*math.sin(i*2.1))
        for i,g in((0,1.),(3,.55),(4,.7)): t=t0+i*bar/8; add(t,get(C[0]-24 if C[0]-24>=33 else C[0]-12,1.8,"bass"),lv("bass",t)*g)
        g=lv("pad",t0+bar/2); [add(t0-.3 if t0 else 0,get(m,bar+1.,"pad"),g*.30,p) for m,p in zip(C[:4],(-.5,.5,-.2,.2)) if g>0]
        for i in range(4): t=t0+i*bar/4; add(t,kick,lv("kick",t)*(1. if i%2==0 else .0 if lv("kick",t)<.75 else .8))
        for i in range(8): t=t0+(i+.0)*bar/8; add(t,hat,lv("hat",t)*(.5 if i%2==0 else 1.),.3)
        if b:      # the note that always climbs: one step up with every doubling, fading in at the bottom and out at the top
            g=lv("climb",t0); m=45+k+12*((b-1)//5)%60; q=45+(12*((b-1)//5)+PENT[(b-1)%5])%60+k
            for o in(0,60,-60): z=q+o; w_=math.exp(-((z-74)/15)**2); add(t0,get(z,2.6,"bell"),g*w_,.15) if 36<z<108 and w_>.03 else None
    t=np.arange(n)/SR; d=np.interp(t,[a for a,_ in L.get("drone",[(0,0)])],[b for _,b in L.get("drone",[(0,0)])]).astype(np.float32); y=sum(np.sin(math.tau*f*t+p)*a for f,a,p in((55,1.,0),(55.35,.8,1),(82.4,.5,2),(110.2,.35,3),(164.9,.12,.5)))*(.8+.2*np.sin(math.tau*.31*t)); x+=(y*d)[:,None].astype(np.float32)*.30
    for a,b,g in L.get("rise",[]):      # (from, to, loudness): noise that swells
        m=int((b-a)*SR); u=np.arange(m)/m; w_=rg.normal(size=m); f=np.convolve(w_,np.ones(14)/14,"same")*u**2.2*g; i=int(a*SR); x[i:i+m]+=f[:,None].astype(np.float32); s_=np.sin(math.tau*np.cumsum(110*2**(u*2.2))/SR)*u**2*g*.22; x[i:i+m]+=s_[:,None].astype(np.float32)
    for a,g in hits: u=np.arange(int(2.6*SR))/SR; y=np.sin(math.tau*(38*u+70*.07*(1-np.exp(-u/.07))))*np.exp(-u/.75)+np.convolve(rg.normal(size=len(u)),np.ones(9)/9,"same")*np.exp(-u/.35)*.5; add(a,y.astype(np.float32),g)
    w=np.zeros_like(x); e=int(.29*SR); w[e:]=x[:-e,::-1]*.24; e=int(.47*SR); w[e:]+=x[:-e]*.15; x=x+w      # some room
    x=x[:int(total*SR)]; f=int(1.8*SR); x[-f:]*=np.linspace(1,0,f)[:,None]; return x
