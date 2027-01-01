// x09: the globe, seen from far away (parallel rays), painted point by point from the big map.
// g++ -Ofast -march=native -shared -fPIC -o globe.so globe.cpp -lmvec -lm
#include <cstdint>
#include <cmath>
#include <algorithm>
#include <vector>
typedef const uint8_t* U8;
struct Tex{ U8 rgb,id; int w,h; };
// st: 256 x 5 numbers: red, green, blue (0..255), how much of it covers the ground with this number, how visible the ground is (1 = normal, 0 = not there)
// fire: 256 x 5 numbers: seconds since the laser touched this country (below 0 = no fire) and the normal of that line; the fire runs away from the line, v radians a second; ramp: 256 colors (red, green, blue, cover 0..1) for 0..2 seconds after the fire arrived
// par: cx, cy, R, light x,y,z, brightness of the sea, side (1 = front, -1 = the far side seen through the globe), rim, v, all over darkness
extern "C" void globe(uint8_t* out,int W,int H,int stride,const float* par,const float* M,int n,const U8* rgb,const U8* id,const int* w,const float* st,const float* fire,const float* ramp){
 const float cx=par[0],cy=par[1],R=par[2],lx=par[3],ly=par[4],lz=par[5],sea=par[6],side=par[7],rim=par[8],iv=1/par[9],lum=par[10]; Tex T[6]; for(int i=0;i<n;i++) T[i]={rgb[i],id[i],w[i],w[i]/2};
 const int y0=std::max(0,(int)std::floor(cy-R-1)),y1=std::min(H,(int)std::ceil(cy+R+1)); const float iR=1/R; const float hx=lx,hy=ly,hz=lz+1; const float hl=1/std::sqrt(hx*hx+hy*hy+hz*hz);
 std::vector<float> X(W),Z(W),A(W),LO(W),LA(W),CL(W),PX(W),PY(W),PZ(W);
 for(int y=y0;y<y1;y++){
  const float ny=(cy-(y+.5f))*iR; const float q=(1+1.2f*iR)*(1+1.2f*iR)-ny*ny; if(q<=0) continue; const float s=std::sqrt(q)*R; const int x0=std::max(0,(int)std::floor(cx-s)),x1=std::min(W,(int)std::ceil(cx+s)+1); const int m=x1-x0; if(m<=0) continue;
  float*__restrict xx=X.data(),*__restrict zz=Z.data(),*__restrict al=A.data(),*__restrict lo=LO.data(),*__restrict la=LA.data(),*__restrict cl=CL.data(),*__restrict qx=PX.data(),*__restrict qy=PY.data(),*__restrict qz=PZ.data();
  for(int i=0;i<m;i++){ float nx=(x0+i+.5f-cx)*iR,r2=nx*nx+ny*ny,r=std::sqrt(r2); al[i]=std::min(1.f,std::max(0.f,(1-r)*R+.5f)); float f=r>.99999f?.99999f/r:1.f; nx*=f; float n2=ny*f; float nz=std::sqrt(std::max(1e-6f,1-nx*nx-n2*n2)); xx[i]=nx; zz[i]=nz; float d=nz*side; float px=nx*M[0]+n2*M[3]+d*M[6],py=nx*M[1]+n2*M[4]+d*M[7],pz=nx*M[2]+n2*M[5]+d*M[8]; qx[i]=px; qy[i]=py; qz[i]=pz; lo[i]=atan2f(py,px)*(.5f/3.14159265f)+.5f; la[i]=.5f-asinf(std::min(1.f,std::max(-1.f,pz)))*(1/3.14159265f); cl[i]=std::sqrt(std::max(.0004f,1-pz*pz)); }
  uint8_t* o=out+(size_t)y*stride+4*(size_t)x0;
  for(int i=0;i<m;i++,o+=4){ if(al[i]<=0) continue; const float nz=zz[i],nx=xx[i];
   // size of a point on the ground against the size of a map point -> which map
   float foot=iR/std::sqrt(nz)*T[0].w*(.5f/3.14159265f); foot/=std::sqrt(std::max(.25f,cl[i])); float lv=foot<=1?0:std::log2(foot); if(lv>n-1.001f) lv=n-1.001f; int l=(int)lv; float fl=lv-l; float c[3]={0,0,0};
   float sr=0,sg=0,sb=0,sa=0,land=0,vis=0;
   for(int k=0;k<2;k++){ const float wk=k?fl:1-fl; if(wk<.02f) continue; const Tex&t=T[std::min(n-1,l+k)]; float u=lo[i]*t.w-.5f,v=la[i]*t.h-.5f; int iu=(int)std::floor(u),ivv=(int)std::floor(v); float a=u-iu,b=v-ivv; int u0=iu<0?iu+t.w:iu>=t.w?iu-t.w:iu,u1=u0+1==t.w?0:u0+1,v0=ivv<0?0:ivv,v1=std::min(t.h-1,ivv+1); v0=std::min(v0,t.h-1);
    const float w00=(1-a)*(1-b),w10=a*(1-b),w01=(1-a)*b,w11=a*b; const U8 p0=t.rgb+3*((size_t)v0*t.w),p1=t.rgb+3*((size_t)v1*t.w); for(int z=0;z<3;z++) c[z]+=wk*(p0[3*u0+z]*w00+p0[3*u1+z]*w10+p1[3*u0+z]*w01+p1[3*u1+z]*w11);
    const U8 i0=t.id+(size_t)v0*t.w,i1=t.id+(size_t)v1*t.w; const int g[4]={i0[u0],i0[u1],i1[u0],i1[u1]}; const float wg[4]={w00*wk,w10*wk,w01*wk,w11*wk};
    for(int z=0;z<4;z++){ const float*S=st+5*g[z]; const float*F=fire+5*g[z]; if(F[0]>=0){ float d=std::fabs(qx[i]*F[1]+qy[i]*F[2]+qz[i]*F[3]); float u2=F[0]-d*iv; if(u2>0){ const float*Q=ramp+4*std::min(255,(int)(u2*127.5f)); const float aa=Q[3]*wg[z]; sr+=Q[0]*aa; sg+=Q[1]*aa; sb+=Q[2]*aa; sa+=aa; } } else { const float aa=S[3]*wg[z]; sr+=S[0]*aa; sg+=S[1]*aa; sb+=S[2]*aa; sa+=aa; } vis+=S[4]*wg[z]; if(g[z]) land+=wg[z]; } }
   float dif=std::max(0.f,nx*lx+ny*ly+nz*lz); float sh=.46f+.66f*dif; float h=std::max(0.f,(nx*hx+ny*hy+nz*hz)*hl); float sp=std::pow(h,90.f)*.30f*(1-land)+std::pow(h,24.f)*.07f; float fr=std::pow(1-nz,3.f)*rim;
   if(land<1) for(int z=0;z<3;z++) c[z]*=land+(1-land)*sea;
   float hot=std::min(1.f,std::max(0.f,(sr+sg+sb)/(3*255.f)*1.6f-.35f)); float sh2=sh+(1.05f-sh)*hot*(sa>0?1.f:0.f);      // fire shines by itself
   c[0]=(c[0]*(1-sa)+sr); c[1]=(c[1]*(1-sa)+sg); c[2]=(c[2]*(1-sa)+sb); float aa=al[i]*std::min(1.f,vis); const float add[3]={110.f,175.f,255.f};
   for(int z=0;z<3;z++){ float v=(c[z]*sh2*(1-.55f*fr)+add[z]*fr+255.f*sp)*lum; v=std::min(255.f,std::max(0.f,v)); float old=o[2-z]; o[2-z]=(uint8_t)(v*aa+old*(1-aa)+.5f); } o[3]=(uint8_t)(255*aa+o[3]*(1-aa)+.5f); }
 }
}
