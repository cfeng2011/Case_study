"""x13: ten thousand races. python3 many.py COUNT PROCS: race 0 is the one in the film; every race starts in its own random order. Result: wins.npz (win = country or -1 when Bob eats everybody, room = how far every country came)"""
import os,sys; os.environ["LAST"]="1"; os.environ["WORK"]="/dev/shm/x13"; os.makedirs("/dev/shm/x13/race",exist_ok=True)
from rooms import *
from multiprocessing import Pool
OUT=H13+"/wins/"; B=100
def block(b):
    f=OUT+f"b{b:04d}.npz"
    if os.path.exists(f): return b
    w=np.full(B,-1,np.int16); far=np.zeros((B,N),np.int8); n=np.zeros((B,7),np.int16)
    for q in range(B):
        k=b*B+q; os.environ.update(EXACT="1") if k==0 else os.environ.pop("EXACT",None); C=chain(k); w[q]=C[-1].out[0] if C[-1].out else -1
        for i,t in enumerate(C): n[q,i]=len(t.out); far[q,t.out]=i+1
    np.savez(OUT+f"t{b}.npz",win=w,far=far,n=n); os.rename(OUT+f"t{b}.npz",f); return b
def load():
    """everything that is finished, in order, up to the first gap"""
    W_,F_,N_=[],[],[]; b=0
    while os.path.exists(OUT+f"b{b:04d}.npz"): z=np.load(OUT+f"b{b:04d}.npz"); W_.append(z["win"]); F_.append(z["far"]); N_.append(z["n"]); b+=1
    return np.concatenate(W_),np.concatenate(F_),np.concatenate(N_)
if __name__=="__main__":
    os.makedirs(OUT,exist_ok=True); n=int(sys.argv[1]); z=time.time()
    with Pool(int(sys.argv[2])) as p:
        for b in p.imap(block,range(n//B)): print(b,round(time.time()-z),flush=True)
