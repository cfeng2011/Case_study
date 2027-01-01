"""A small reader for Natural Earth shapefiles (polygons) with their table: shapes(path without .shp) → [(record, [ring, …])]"""
import struct
import numpy as np
def table(f):
    b=open(f,"rb").read(); n,h,r=struct.unpack("<IHH",b[4:12]); F=[]; p=32
    while b[p]!=13: F.append((b[p:p+11].split(b"\0")[0].decode("latin1"),b[p+16])); p+=32
    o=[]
    for i in range(n):
        q=h+i*r+1; d={}
        for k,w in F: d[k]=b[q:q+w].decode("utf-8","replace").strip("\0 "); q+=w
        o.append(d)
    return o
def shapes(f):
    b=open(f+".shp","rb").read(); T=table(f+".dbf"); p=100; o=[]
    while p<len(b):
        L=struct.unpack(">I",b[p+4:p+8])[0]*2; c=b[p+8:p+8+L]; p+=8+L; R=[]
        if struct.unpack("<I",c[:4])[0]==5: m,n=struct.unpack("<II",c[36:44]); ix=list(struct.unpack(f"<{m}I",c[44:44+4*m]))+[n]; P=np.frombuffer(c[44+4*m:44+4*m+16*n],"<f8").reshape(n,2); R=[P[a:z_].copy() for a,z_ in zip(ix,ix[1:])]
        o.append((T[len(o)],R))
    return o
