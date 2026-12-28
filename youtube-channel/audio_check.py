"""audio_check.py DIR…: do the sentence starts in the timing files match the sound? DIR holds KEY.mp3 and KEY.json. Prints only sections with a problem, then a summary."""
import sys,json,glob,re,subprocess,numpy as np
total=0
for d in sys.argv[1:]:
    n=bad=0; g=[]
    for j in sorted(glob.glob(d+"/*.json")):
        a=json.load(open(j)); s="".join(a["characters"]); t=a["character_start_times_seconds"]; e=a["character_end_times_seconds"]
        x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",j[:-4]+"mp3","-ac","1","-ar","24000","-f","f32le","-"],capture_output=True).stdout,np.float32); r=lambda u,v:float(np.sqrt(np.mean(x[max(0,int(u*24000)):max(1,int(v*24000))]**2)+1e-12))
        if any(b<a-1e-6 for a,b in zip(t,t[1:])): print(j,"times run backwards"); bad+=1
        L=[(m.start(),m.end()) for m in re.finditer(r"\S.*?[.?!](?=\s|$)",s)]
        for i,(p,q) in enumerate(L):
            n+=1; before=r(t[p]-.09,t[p]-.02) if i else 0; after=max(r(t[p]+.0+k*.03,t[p]+.05+k*.03) for k in range(6)); end=r(e[q-1]+.02,e[q-1]+.12) if i+1<len(L) else 0
            if before>.03 or after<.02 or end>.03: bad+=1; print(f"  {j.split('/')[-1]} @{t[p]:.2f}s before {before:.3f} after {after:.3f} end {end:.3f} | {s[p:q][:60]}")
            if i: g.append(t[p]-e[L[i-1][1]-1])
    print(d,n,"sentences,",bad,"problems, pauses %.2f-%.2f s"%(min(g or [0]),max(g or [0])),flush=True); total+=bad
sys.exit(total>0)
