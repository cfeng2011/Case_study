"""every spoken line of a film equally loud: python3 linegain.py NAME [KEY=dB …] writes en/NAME/gain.json (measured like LUFS: K-weighting, 400-ms blocks, quiet blocks ignored)"""
import sys,json,subprocess,numpy as np,glob,os
from scipy.signal import lfilter
D=os.path.dirname(os.path.abspath(__file__))+"/en/"+sys.argv[1]; MORE={z.split("=")[0]:float(z.split("=")[1]) for z in sys.argv[2:]}
def kw(x):      # the two filters of ITU-R BS.1770 at 48 kHz
    x=lfilter([1.53512485958697,-2.69169618940638,1.19839281085285],[1.,-1.69065929318241,.73248077421585],x); return lfilter([1.,-2.,1.],[1.,-1.99004745483398,.99007225036621],x)
L={}
for f in sorted(glob.glob(D+"/audio/*.mp3")):
    x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar","48000","-"]),np.float32).astype(float); y=kw(x); n=int(.4*48000); h=n//4; y=np.pad(y,(0,max(0,n-len(y)))); q=np.array([(y[i:i+n]**2).mean() for i in range(0,len(y)-n+1,h)]); l=-.691+10*np.log10(q+1e-12); g=q[l>-50]; r=-.691+10*np.log10(g.mean())-10; g=q[l>max(-50,r)]; L[os.path.basename(f)[:-4]]=-.691+10*np.log10(g.mean())
m=float(np.median(list(L.values()))); G={k:round(10**(max(-7.,min(7.,m-v+MORE.get(k,0.)))/20),3) for k,v in L.items()}; json.dump(G,open(D+"/gain.json","w")); o=sorted(L,key=L.get); print("middle",round(m,1),"softest",[(k,round(L[k]-m,1)) for k in o[:8]],"loudest",[(k,round(L[k]-m,1)) for k in o[-8:]])
