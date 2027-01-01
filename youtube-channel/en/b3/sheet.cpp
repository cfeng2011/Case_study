// A sheet of paper that bends but does not stretch: XPBD with many small steps.
// ./sheet IN OUT   IN (little endian): int32 nv ne nb nh nf ns nd; float32 dt damp bendc attc gx gy gz ground(-1e9 none) push px py pz;
//   x nv*3; w nv (inverse mass); edges ne*(i,j) rest ne; bends nb*(k,l) rest nb; handles nh (vertex); targets nf*nh*3 (x<-1e8: free in that picture)
//   if nd: a heavy coin (disc in the x-z plane, moves up and down only): float32 R, half thickness, mass, x y z, its gravity, first picture in which it may move; side nv (+1/-1: on which face of the coin a point belongs)
// OUT: float32 nf*nv*3; OUT.coin: float32 nf (height of the coin). push: force away from the point p in the x-z plane (opens a loop)
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <string>
#include <cmath>
using namespace std; typedef float F;
int main(int c,char**v){
    FILE*f=fopen(v[1],"rb"); int H[7]; F P[12]; if(fread(H,4,7,f)!=7||fread(P,4,12,f)!=12) return 1; int nv=H[0],ne=H[1],nb=H[2],nh=H[3],nf=H[4],ns=H[5];
    auto rf=[&](size_t n){vector<F>a(n); if(fread(a.data(),4,n,f)!=n) exit(2); return a;}; auto ri=[&](size_t n){vector<int>a(n); if(fread(a.data(),4,n,f)!=n) exit(2); return a;};
    auto x=rf(3*nv),w=rf(nv); auto E=ri(2*ne); auto el=rf(ne); auto B=ri(2*nb); auto bl=rf(nb); auto hv=ri(nh); auto T=rf((size_t)nf*nh*3); vector<F> D(8,0.f),sd; int nd=H[6]; if(nd){D=rf(8); sd=rf(nv);} fclose(f); FILE*oc=nd?fopen((string(v[2])+".coin").c_str(),"wb"):0; F cz=D[5],cu=0,wc=nd?1/D[2]:0;
    vector<F> u(3*nv,0.f),q(3*nv),a(nh*3); F h=P[0]/ns,damp=exp(-P[1]*h),ab=P[2]/(h*h),ah=P[3]/(h*h); FILE*o=fopen(v[2],"wb"); double worst=0;
    for(int i=0;i<nh;i++) for(int k=0;k<3;k++) a[3*i+k]=x[3*hv[i]+k];
    auto dist=[&](int i,int j,F L,F al){ F dx=x[3*i]-x[3*j],dy=x[3*i+1]-x[3*j+1],dz=x[3*i+2]-x[3*j+2],d=sqrtf(dx*dx+dy*dy+dz*dz)+1e-12f,W=w[i]+w[j]; if(W==0) return; F s=-(d-L)/(W+al)/d; F a_=s*w[i],b_=s*w[j]; x[3*i]+=a_*dx;x[3*i+1]+=a_*dy;x[3*i+2]+=a_*dz;x[3*j]-=b_*dx;x[3*j+1]-=b_*dy;x[3*j+2]-=b_*dz; };
    for(int fr=0;fr<nf;fr++){
        const F*t1=&T[(size_t)fr*nh*3],*t0=fr?&T[(size_t)(fr-1)*nh*3]:t1;
        for(int s=0;s<ns;s++){
            F m=(s+1.f)/ns; for(int i=0;i<nv;i++) if(w[i]>0){ F rx=x[3*i]-P[9],rz=x[3*i+2]-P[11],r=sqrtf(rx*rx+rz*rz)+1e-3f; u[3*i]+=h*(P[4]+P[8]*rx/r); u[3*i+1]+=h*P[5]; u[3*i+2]+=h*(P[6]+P[8]*rz/r); }
            q=x; for(int i=0;i<3*nv;i++) x[i]+=h*u[i]; F cq=cz; if(nd&&fr>=D[7]){ cu+=h*D[6]; cz+=h*cu; }
            for(int i=0;i<ne;i++) dist(E[2*i],E[2*i+1],el[i],0);      // always in the same order: going there and back in turns makes it explode
            for(int i=0;i<nb;i++) dist(B[2*i],B[2*i+1],bl[i],ab);
            for(int i=0;i<nh;i++) if(t1[3*i]>-1e8f){ int j=hv[i]; for(int k=0;k<3;k++){ F g=(t0[3*i]>-1e8f?t0[3*i+k]:t1[3*i+k])*(1-m)+t1[3*i+k]*m; x[3*j+k]+=(g-x[3*j+k])/(1+ah); } }
            if(P[7]>-1e8f) for(int i=0;i<nv;i++) if(x[3*i+2]<P[7]){ x[3*i+2]=P[7]; F k=.3f; x[3*i]=x[3*i]*(1-k)+q[3*i]*k; x[3*i+1]=x[3*i+1]*(1-k)+q[3*i+1]*k; }
            if(nd){ for(int i=0;i<nv;i++){ F rx=x[3*i]-D[3],rz=x[3*i+2]-cz,y=(x[3*i+1]-D[4])*sd[i],r2=rx*rx+rz*rz; if(r2>=D[0]*D[0]||y>=D[1]) continue; F r=sqrtf(r2)+1e-9f,pr=D[0]-r,py=D[1]-y; if(pr<py){ F k=pr/(w[i]+wc+1e-12f); x[3*i]+=rx/r*k*w[i]; x[3*i+2]+=rz/r*k*w[i]; if(fr>=D[7]) cz-=rz/r*k*wc; } else if(w[i]>0) x[3*i+1]=D[4]+sd[i]*D[1]; } cu=(cz-cq)/h*damp; }
            for(int i=0;i<3*nv;i++) u[i]=(x[i]-q[i])/h*damp;
        }
        double m=0; for(int i=0;i<ne;i++){ int p=E[2*i],r=E[2*i+1]; double d=0; for(int k=0;k<3;k++) d+=pow(x[3*p+k]-x[3*r+k],2); m=fmax(m,fabs(sqrt(d)/el[i]-1)); } worst=fmax(worst,m); fwrite(x.data(),4,3*nv,o); if(nd) fwrite(&cz,4,1,oc);
    }
    fclose(o); if(oc) fclose(oc); printf("%d points, %d pictures, largest stretch of any edge %.2f%%\n",nv,nf,100*worst); }
