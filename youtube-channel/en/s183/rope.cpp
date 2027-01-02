// A string without friction around round nails, both ends led by the picture. 2D, layers only as different radii. g++ -O3 rope.cpp -o rope
// stdin (binary): int n,frames,sub,it,pegs; float dt,g,damp; n x (x,z,R); pegs x (x,z,toff: time it is pulled out); frames+1 x (x0,z0,x1,z1) ends; then rest length. stdout: frames x n x 2 floats
#include <cstdio>
#include <cmath>
#include <vector>
using namespace std; typedef float F;
int main(){ int h[5]; F q[3]; if(fread(h,4,5,stdin)!=5||fread(q,4,3,stdin)!=3) return 1; int n=h[0],fr=h[1],sub=h[2],it=h[3],P=h[4]; F dt=q[0]/sub,g=q[1],dm=q[2]; vector<F> a(3*n),p(3*P),e(4*(fr+1)); F l0;
 if(fread(a.data(),4,3*n,stdin)!=(size_t)3*n||fread(p.data(),4,3*P,stdin)!=(size_t)3*P||fread(e.data(),4,4*(fr+1),stdin)!=(size_t)4*(fr+1)||fread(&l0,4,1,stdin)!=1) return 2;
 vector<double> x(n),z(n),vx(n,0),vz(n,0),ox(n),oz(n); for(int i=0;i<n;i++){x[i]=a[3*i];z[i]=a[3*i+1];} vector<F> out(2*n);
 for(int f=0;f<fr;f++){ for(int s=0;s<sub;s++){ double t=(f+(s+1.)/sub),T=t*q[0]; int k=(int)t; if(k>=fr)k=fr-1; double u=t-k; double k_=exp(-dm*dt);
   for(int i=0;i<n;i++){ ox[i]=x[i]; oz[i]=z[i]; vx[i]*=k_; vz[i]=vz[i]*k_-g*dt; x[i]+=vx[i]*dt; z[i]+=vz[i]*dt; }
   double E[4]; for(int c=0;c<4;c++) E[c]=e[4*k+c]*(1-u)+e[4*(k+1)+c]*u;
   for(int r=0;r<it;r++){ x[0]=E[0];z[0]=E[1];x[n-1]=E[2];z[n-1]=E[3];
     auto seg=[&](int i,int j,double L,double st,bool only){ double dx=x[j]-x[i],dz=z[j]-z[i],d=sqrt(dx*dx+dz*dz)+1e-12; if(only&&d>L) return; double wi=i==0?0:1,wj=j==n-1?0:1,w=wi+wj; if(w==0) return; double c=st*(d-L)/d/w; x[i]+=wi*c*dx; z[i]+=wi*c*dz; x[j]-=wj*c*dx; z[j]-=wj*c*dz; };
     if(r%2) for(int i=n-2;i>=0;i--) seg(i,i+1,l0,1,false); else for(int i=0;i<n-1;i++) seg(i,i+1,l0,1,false);
     if(r%4==0) for(int i=0;i+4<n;i++) seg(i,i+4,l0*3.55,.5,true);
     for(int j=0;j<P;j++) if(T<p[3*j+2]) for(int i=1;i<n-1;i++){ double dx=x[i]-p[3*j],dz=z[i]-p[3*j+1],d=sqrt(dx*dx+dz*dz),R=a[3*i+2]; if(d<R){ double c=R/(d+1e-12); x[i]=p[3*j]+dx*c; z[i]=p[3*j+1]+dz*c; } } }
   for(int i=0;i<n;i++){ vx[i]=(x[i]-ox[i])/dt; vz[i]=(z[i]-oz[i])/dt; double v=sqrt(vx[i]*vx[i]+vz[i]*vz[i]); if(v>40){ vx[i]*=40/v; vz[i]*=40/v; } } }
  for(int i=0;i<n;i++){ out[2*i]=x[i]; out[2*i+1]=z[i]; } fwrite(out.data(),4,2*n,stdout); } }
