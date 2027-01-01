// the lottery machine: n balls in a glass sphere (radius 1), blown around by air, they bounce and spin; at the end one is sucked out at the top
// lotto N SEED MIXSECONDS OUT : float32 frames (60 a second): n x (x,y,z, qw,qx,qy,qz); z up, y away from us. prints: frames, ball that leaves, frame in which it leaves
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <array>
using namespace std; struct V{ double x,y,z; }; V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};} V operator*(V a,double k){return{a.x*k,a.y*k,a.z*k};} double dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};} double len(V a){return sqrt(dot(a,a));}
int main(int c,char**v){ int n=atoi(v[1]); mt19937 g(atoi(v[2])); double mix=atof(v[3]); const double r=.150,G=11,e=.74,mu=.28,dt=1/3000.; uniform_real_distribution<double> U(-1,1); normal_distribution<double> N(0,1);
 vector<V> p(n),w(n),q(n); vector<array<double,4>> o(n); vector<double> ph(n);
 for(int i=0;i<n;i++){ for(int k=0;k<100000;k++){ V a{U(g),U(g),U(g)}; if(len(a)>1-r) continue; bool ok=true; for(int j=0;j<i;j++) ok&=len(a-p[j])>2*r; if(ok||k>99990){ p[i]=a; break; } } q[i]={N(g)*.8,N(g)*.8,N(g)*.8}; w[i]={N(g)*3,N(g)*3,N(g)*3}; double s=0; for(auto&x:o[i]){ x=N(g); s+=x*x; } for(auto&x:o[i]) x/=sqrt(s); ph[i]=U(g)*3.14; }
 FILE*f=fopen(v[4],"wb"); int F=0,win=-1,wf=-1; double t=0; int sub=50; double out=0;
 for(int fr=0;fr<int((mix+6)*60);fr++){
  for(int s=0;s<sub;s++){ t+=dt; double suck=t>mix?1:0;
   for(int i=0;i<n;i++){ if(i==win) continue; V a{0,0,-G}; double rr=hypot(p[i].x,p[i].y); double jet=exp(-rr*rr/.12)*max(0.,1.15-(p[i].z+1)*.52); a.z+=70*jet; a.x+=7*sin(2.3*t+ph[i])*(.4+jet); a.y+=7*cos(1.9*t+2*ph[i])*(.4+jet); a=a+V{-p[i].y,p[i].x,0}*(2.2*sin(.7*t)); a=a-q[i]*.55;
     if(suck>0){ V h=V{0,0,1.02}-p[i]; double d=len(h); a=a+h*(26*min(1.,(t-mix)*1.6)*exp(-d*d/.5)/max(.1,d)); } q[i]=q[i]+a*dt; p[i]=p[i]+q[i]*dt; w[i]=w[i]*(1-.35*dt);
     double L=len(p[i]); if(L>1-r){ V m=p[i]*(1/L); if(suck>0&&win<0&&m.z>.985){ win=i; wf=fr; continue; } p[i]=m*(1-r); double vn=dot(q[i],m); if(vn>0){ V c0=q[i]+cross(w[i],m*r); V tg=c0-m*dot(c0,m); double tl=len(tg); q[i]=q[i]-m*((1+e)*vn); if(tl>1e-9){ double J=min(mu*(1+e)*vn,tl/3.5); V d=tg*(-J/tl); q[i]=q[i]+d; w[i]=w[i]+cross(m*r,d)*(2.5/(r*r)); } } } }
   for(int i=0;i<n;i++) for(int j=i+1;j<n;j++){ if(i==win||j==win) continue; V d=p[j]-p[i]; double L=dot(d,d); if(L<4*r*r){ L=sqrt(L); V m=d*(1/L); double ov=(2*r-L)/2; p[i]=p[i]-m*ov; p[j]=p[j]+m*ov; V u=q[i]-q[j]; double vn=dot(u,m); if(vn>0){ double k=(1+e)*vn/2; V c0=u+cross(w[i],m*r)+cross(w[j],m*r); V tg=c0-m*dot(c0,m); double tl=len(tg); q[i]=q[i]-m*k; q[j]=q[j]+m*k; if(tl>1e-9){ double J=min(mu*k,tl/7); V z=tg*(-J/tl); q[i]=q[i]+z; q[j]=q[j]-z; w[i]=w[i]+cross(m*r,z)*(2.5/(r*r)); w[j]=w[j]+cross(m*r,z)*(2.5/(r*r)); } } } }
   for(int i=0;i<n;i++){ double W=len(w[i]); if(W>40){ w[i]=w[i]*(40/W); W=40; } if(W<1e-9) continue; double a=W*dt/2,S=sin(a)/W; double A=cos(a),B=w[i].x*S,C=w[i].y*S,D=w[i].z*S; auto&z=o[i]; array<double,4> y{A*z[0]-B*z[1]-C*z[2]-D*z[3],A*z[1]+B*z[0]+C*z[3]-D*z[2],A*z[2]-B*z[3]+C*z[0]+D*z[1],A*z[3]+B*z[2]-C*z[1]+D*z[0]}; z=y; } }
  if(win>=0){ out+=1/60.; p[win]={0,0,1-r+2.6*out*out*2+1.3*out}; }
  for(int i=0;i<n;i++){ float a[7]={(float)p[i].x,(float)p[i].y,(float)p[i].z,(float)o[i][0],(float)o[i][1],(float)o[i][2],(float)o[i][3]}; fwrite(a,4,7,f); } F++;
  if(win>=0&&fr>wf+150) break; }
 fclose(f); printf("%d %d %d\n",F,win,wf); }
