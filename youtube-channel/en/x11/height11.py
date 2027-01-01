"""x11, step 1: the real height of the ground. Reads ETOPO 2022 (NOAA, public domain, 1 arc minute, surface.tif) without any extra library and averages it onto the grid of our globe: work/x11/h_raw.npy (8192 x 16384, meters as float16/int16)
python3 height11.py TIF [OUT]   (surface60.tif -> h_raw.npy, bed60.tif = the ground below the ice -> h_bed.npy)"""
import sys,os,struct,zlib,numpy as np
W11=os.environ.get("WORK","/tmp")+"/x11/"; os.makedirs(W11,exist_ok=True)
def tags(f):
    h=f.read(8); assert h[:4]==b"II*\0"; f.seek(struct.unpack("<I",h[4:])[0]); o={}
    E=[struct.unpack("<HHI4s",f.read(12)) for _ in range(struct.unpack("<H",f.read(2))[0])]; sz={2:1,3:2,4:4,12:8}; fm={3:"H",4:"I",12:"d"}
    for t,ty,n,v in E:
        k=sz.get(ty,1)*n
        if k>4: f.seek(struct.unpack("<I",v)[0]); v=f.read(k)
        o[t]=struct.unpack(f"<{n}{fm[ty]}",v[:k]) if ty in fm else v[:k]
    return o
def rows(p):
    """the picture in strips of 256 rows, from north to south"""
    f=open(p,"rb"); T=tags(f); w,h=T[256][0],T[257][0]; tw,th=T[322][0],T[323][0]; nx=(w+tw-1)//tw
    for j in range((h+th-1)//th):
        o=np.empty((th,nx*tw),np.float32)
        for i in range(nx):
            k=j*nx+i; f.seek(T[324][k]); b=np.frombuffer(zlib.decompress(f.read(T[325][k])),np.uint8).reshape(th,tw*4); b=np.cumsum(b,axis=1,dtype=np.uint8).reshape(th,4,tw).transpose(0,2,1); o[:,i*tw:(i+1)*tw]=np.ascontiguousarray(b).view(">f4")[...,0]
        yield j*th,o[:min(th,h-j*th),:w]
def boxes(n,m):
    """weights to average n cells onto m cells: for every new cell its first old cell and the cumulative sum positions"""
    e=np.arange(m+1)*n/m; i=np.minimum(e.astype(int),n-1); return i,(e-i).astype(np.float32),n/m
if __name__=="__main__":
    H,W=8192,16384; out=np.zeros((H,W),np.float32); iy,fy,ky=boxes(10800,H); ix,fx,kx=boxes(21600,W); cy=np.zeros((1,W),np.float64); edge=np.zeros((H+1,W),np.float64); done=0; base=0
    for y0,a in rows(sys.argv[1]):
        a=np.where(np.isfinite(a)&(np.abs(a)<12000),a,0.); c=np.concatenate([np.zeros((len(a),1)),np.cumsum(a,1,dtype=np.float64)],1); q=c[:,ix]+fx*(a[:,np.minimum(ix,21599)]); r=(q[:,1:]-q[:,:-1])/kx      # averaged along the row
        C=np.cumsum(r,0); C=np.concatenate([cy,cy+C]); y1=y0+len(a)
        while done<=H and (iy[done]<y1 or (done==H)):
            k=iy[done]-y0
            if k<0: k=0
            k=min(k,len(a)-1); edge[done]=C[k]+fy[done]*r[k]; done+=1
        cy=C[-1:]
    assert done==H+1,done; h=(edge[1:]-edge[:-1])/ky; np.save(W11+(sys.argv[2] if len(sys.argv)>2 else "h_raw.npy"),h.astype(np.float32)); print("heights",h.shape,float(h.min()),float(h.max()),"mean",float(h.mean()))
    for n,lo,la in(("Everest",86.925,27.988),("Mont Blanc",6.865,45.833),("Dead Sea",35.5,31.5),("Mariana",142.2,11.35),("Denmark",9.83,55.98)): y,x=int((90-la)/180*H),int((lo+180)/360*W); print(n,round(float(h[y-2:y+3,x-2:x+3].max())),round(float(h[y,x])))
