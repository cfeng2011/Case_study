// x12: the big scale: flat balls (discs) fall into two glass jars that hang on a beam. Real contacts with friction and rolling (position based, 16 steps a picture); the beam turns to the heavier side.
// scale IN OUT HITS.  IN: n T fps B H L PX PY DROP R | then events, then balls.   Jar: half circle with radius B, straight walls of height H above it; its center hangs DROP below the end of the beam.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <numeric>
#include <cstring>
using namespace std; struct Ba{ double r,w; int side; double t0,x0,y0,v0,t1; double x,y,vx,vy,a,o,px,py,pa; bool on,land,gone; double im; }; struct Ev{ double t0,t1; int kind,side; double v; }; struct Ct{ int i,j; double nx,ny,vn; };
int main(int argc,char**v){ FILE*f=fopen(v[1],"r"); int n,m,R; double T,fps,B,H,L,PX,PY,DR,th0,TM; if(fscanf(f,"%d %d %lf %lf %lf %lf %lf %lf %lf %lf %lf %lf %d",&n,&m,&T,&fps,&B,&H,&L,&PX,&PY,&DR,&th0,&TM,&R)!=13) return 1; vector<Ev> E(m); for(auto&e:E) if(fscanf(f,"%lf %lf %d %d %lf",&e.t0,&e.t1,&e.kind,&e.side,&e.v)!=5) return 2;
 vector<Ba> b(n); for(auto&q:b){ if(fscanf(f,"%lf %lf %d %lf %lf %lf %lf %lf",&q.r,&q.w,&q.side,&q.t0,&q.x0,&q.y0,&q.v0,&q.t1)!=8) return 3; q.on=q.land=q.gone=false; q.im=1/(q.r*sqrt(q.r)); q.vx=q.vy=q.a=q.o=0; } fclose(f);
 FILE*g=fopen(v[2],"wb"),*hf=fopen(v[3],"w"); const int sub=R; const double G=2600,h=1/(fps*sub),mu=.35; double th=th0,om=0; double JX[2],JY[2],jx[2],jy[2]; auto jar=[&](){ for(int s=0;s<2;s++){ int z=s?1:-1; JX[s]=PX+z*L*cos(th); JY[s]=PY+z*L*sin(th)+DR; } }; jar(); double ws[2]={0,0}; vector<int> od(n); iota(od.begin(),od.end(),0); vector<Ct> ct;
 for(int fr=0;fr<int(T*fps+.5);fr++){ double t=fr/fps; bool open[2]={0,0}; double ex[2]={0,0},kk=9,cc=2.1,ov=1e9; for(auto&e:E) if(t>=e.t0&&t<e.t1){ if(e.kind==1) open[e.side]=true; if(e.kind==2){ ex[e.side]+=e.v; kk=46; cc=6; } if(e.kind==3) ov=e.v; }
  float hd[5]={(float)th,(float)ws[0],(float)ws[1],(float)open[0],(float)open[1]}; fwrite(hd,4,5,g); for(auto&q:b){ float o[3]={q.on?(float)q.x:NAN,(float)q.y,(float)q.a}; fwrite(o,4,3,g); }
  double W[2]={ex[0],ex[1]}; for(auto&q:b) if(q.on&&q.land&&!open[q.side]) W[q.side]+=q.w; for(int s=0;s<2;s++) ws[s]+=(W[s]-ws[s])*(1-exp(-1/(fps*.10)));
  double mx=max(W[0],W[1]),d=mx>0?(W[1]-W[0])/mx:0,tt=fabs(d)<1e-9?0:(d>0?1:-1)*TM*(.28+.72*min(1.,fabs(d)/.25)); if(ex[0]+ex[1]>0) tt*=1.45; if(ov<1e8) tt=ov;
  for(int s=0;s<sub;s++){ double ts=t+s*h; om+=(kk*(tt-th)-cc*om)*h; th+=om*h; jx[0]=JX[0];jx[1]=JX[1];jy[0]=JY[0];jy[1]=JY[1]; jar();
   for(auto&q:b){ if(!q.on){ if(ts>=q.t0&&!q.gone&&ts<q.t1){ q.on=true; q.x=JX[q.side]+q.x0; q.y=q.y0>1e8?JY[q.side]+B-q.r:q.y0; q.vy=q.v0; q.vx=0; q.land=q.y0>1e8; } else continue; } if(ts>=q.t1||q.y>2400){ q.on=false; q.gone=true; continue; }
    q.vy+=G*h; q.px=q.x; q.py=q.y; q.pa=q.a; q.x+=q.vx*h; q.y+=q.vy*h; q.a+=q.o*h; }
   ct.clear(); sort(od.begin(),od.end(),[&](int i,int j){ double a=b[i].on?b[i].x-b[i].r:1e9,c=b[j].on?b[j].x-b[j].r:1e9; return a<c; });
   for(int it=0;it<2;it++){
    for(int A=0;A<n;A++){ Ba&p=b[od[A]]; if(!p.on) break; for(int C=A+1;C<n;C++){ Ba&q=b[od[C]]; if(!q.on||q.x-q.r>p.x+p.r+2) break; double R2=p.r+q.r,dx=q.x-p.x,dy=q.y-p.y,d2=dx*dx+dy*dy; if(d2>=R2*R2) continue; double D=sqrt(d2)+1e-12,nx=dx/D,ny=dy/D,S=p.im+q.im,ln=(R2-D)/S; if(!it) ct.push_back({od[A],od[C],nx,ny,(p.vx-q.vx)*nx+(p.vy-q.vy)*ny});
      p.x-=nx*ln*p.im; p.y-=ny*ln*p.im; q.x+=nx*ln*q.im; q.y+=ny*ln*q.im; double tx=-ny,ty=nx,u=(p.x-p.px-q.x+q.px)*tx+(p.y-p.py-q.y+q.py)*ty+(p.a-p.pa)*p.r+(q.a-q.pa)*q.r,lt=-u/(3*S),k=mu*ln; lt=max(-k,min(k,lt)); p.x+=tx*lt*p.im; p.y+=ty*lt*p.im; q.x-=tx*lt*q.im; q.y-=ty*lt*q.im; p.a+=lt*2*p.im/p.r; q.a+=lt*2*q.im/q.r; if(p.land!=q.land) p.land=q.land=true; } }
    for(int i=0;i<n;i++){ Ba&q=b[i]; if(!q.on) continue; int s=q.side; double X=JX[s],Y=JY[s],nx,ny,pen; if(q.y>Y){ if(open[s]&&q.y>Y+20){ if(q.y>Y+B*.9) continue; nx=q.x>X?1:-1; ny=0; pen=fabs(q.x-X)+q.r-B; } else { double dx=q.x-X,dy=q.y-Y,D=sqrt(dx*dx+dy*dy)+1e-12; nx=dx/D; ny=dy/D; pen=D+q.r-B; } } else { nx=q.x>X?1:-1; ny=0; pen=fabs(q.x-X)+q.r-B; } if(pen<=0) continue; if(!it) ct.push_back({i,-1-s,nx,ny,(q.vx-(JX[s]-jx[s])/h)*nx+(q.vy-(JY[s]-jy[s])/h)*ny});
      q.x-=nx*pen; q.y-=ny*pen; double tx=-ny,ty=nx,u=(q.x-q.px-JX[s]+jx[s])*tx+(q.y-q.py-JY[s]+jy[s])*ty+(q.a-q.pa)*q.r,lt=-u/3,k=mu*pen; lt=max(-k,min(k,lt)); q.x+=tx*lt; q.y+=ty*lt; q.a+=2*lt/q.r; if(q.y>Y-H) q.land=true; } }
   for(auto&q:b) if(q.on){ q.vx=(q.x-q.px)/h; q.vy=(q.y-q.py)/h; q.o=(q.a-q.pa)/h; double k=1-.25*h,ko=1-1.2*h; q.vx*=k; q.vy*=k; q.o*=ko; double vv=hypot(q.vx,q.vy); if(vv>4000){ q.vx*=4000/vv; q.vy*=4000/vv; } }
   for(auto&c:ct){ if(c.vn<130) continue; Ba&p=b[c.i]; double e=.22*min(1.,(c.vn-130)/300); if(c.j>=0){ Ba&q=b[c.j]; double vn=(p.vx-q.vx)*c.nx+(p.vy-q.vy)*c.ny,J=(-e*c.vn-vn)/(p.im+q.im); if(J<0){ p.vx+=c.nx*J*p.im; p.vy+=c.ny*J*p.im; q.vx-=c.nx*J*q.im; q.vy-=c.ny*J*q.im; } if(c.vn>420) fprintf(hf,"%.3f %d %.2f %.0f\n",ts,p.side,min(p.r,q.r),c.vn); }
     else { int s=-1-c.j; double ux=(JX[s]-jx[s])/h,uy=(JY[s]-jy[s])/h,vn=(p.vx-ux)*c.nx+(p.vy-uy)*c.ny,J=-e*c.vn-vn; if(J<0){ p.vx+=c.nx*J; p.vy+=c.ny*J; } if(c.vn>300) fprintf(hf,"%.3f %d %.2f %.0f g\n",ts,p.side,p.r,c.vn); } }
  } }
 fclose(g); fclose(hf); }
