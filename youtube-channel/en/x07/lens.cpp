// lens.cpp: paths of light around a black hole (Schwarzschild, M = 1): where does the ray of every pixel cross the disc for the first, second and third time?
// g++ -O3 -march=native -fopenmp lens.cpp -o lens ; ./lens W H HALFWIDTH ELEVATION_DEG RIN ROUT OUT.f32   (9 floats a pixel: r,cos,sin of three crossings, 99 or 2: none; then 1 float: ended in the hole)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
int main(int n,char**a){ int W=atoi(a[1]),H=atoi(a[2]); double hw=atof(a[3]),el=atof(a[4])*M_PI/180,ri=atof(a[5]),ro=atof(a[6]); std::vector<float> o((size_t)W*H*10,0.f);
  double nx=0,ny=-cos(el),nz=sin(el), ux=0,uy=sin(el),uz=cos(el);      // n: towards the camera, u: up in the picture, x: right
  #pragma omp parallel for schedule(dynamic,8)
  for(int j=0;j<H;j++) for(int i=0;i<W;i++){ double A=(i+.5-W/2.)*2*hw/W,B=-(j+.5-H/2.)*2*hw/W; double x=A+nx*80+ux*B,y=ny*80+uy*B,z=nz*80+uz*B,vx=-nx,vy=-ny,vz=-nz; double hx=y*vz-z*vy,hy=z*vx-x*vz,hz=x*vy-y*vx,h2=hx*hx+hy*hy+hz*hz; float*q=&o[((size_t)j*W+i)*10]; int k=0; q[9]=0;
    for(int s=0;s<4000;s++){ double r2=x*x+y*y+z*z,r=sqrt(r2); if(r<2.02){ q[9]=1; break; } if(r>90&&x*vx+y*vy+z*vz>0) break; double d=.025*r; if(r<8) d=.012*r; double px=x,py=y,pz=z; auto acc=[&](double X,double Y,double Z,double&ax,double&ay,double&az){ double R2=X*X+Y*Y+Z*Z,f=-3*h2/(R2*R2*sqrt(R2)); ax=f*X; ay=f*Y; az=f*Z; }; double ax,ay,az; acc(x,y,z,ax,ay,az); double wx=vx+ax*d/2,wy=vy+ay*d/2,wz=vz+az*d/2; x+=wx*d; y+=wy*d; z+=wz*d; acc(x,y,z,ax,ay,az); vx=wx+ax*d/2; vy=wy+ay*d/2; vz=wz+az*d/2;
      if(pz*z<0&&k<3){ double f=pz/(pz-z),X=px+(x-px)*f,Y=py+(y-py)*f,R=hypot(X,Y); if(R>ri&&R<ro){ q[k*3]=R; q[k*3+1]=X/R; q[k*3+2]=Y/R; k++; } } } }
  // where there is no crossing: 99 for light that gets away, 2 for light that ends in the hole (so that neighbours can be averaged)
  for(size_t p=0;p<(size_t)W*H;p++) for(int k=0;k<3;k++) if(o[p*10+k*3]==0) o[p*10+k*3]=o[p*10+9]>0?2.f:99.f;
  FILE*f=fopen(a[7],"wb"); fwrite(o.data(),4,o.size(),f); fclose(f); }
