// x11: the Earth with real mountains and a sea that rises, seen from far away, painted point by point.
// g++ -Ofast -march=native -shared -fPIC -o sea.so sea.cpp -lmvec -lm
#include <cstdint>
#include <cmath>
#include <algorithm>
#include <vector>
typedef const uint8_t* U8; typedef const uint16_t* U16; typedef const int16_t* I16;
// one set of maps at n sizes: color, number of the country, level at which a point gets wet (1/8 m), height (m). The window a0…a1, b0…b1 is a part of the world map (0…1 from west to east, 0…1 from north to south)
struct Set{ U8 rgb[6],id[6]; U16 f[6]; I16 h[6]; int w[6],ht[6]; int n,wrap; float a0,a1,b0,b1; };
struct Acc{ float c[3],s[4],land,vis,F,H,g,sx,sy,gh; };
static const float EX[6]={9,10.5f,12.5f,15,18,20};
static inline float cub(const float w[4],const float v[4]){ return w[0]*v[0]+w[1]*v[1]+w[2]*v[2]+w[3]*v[3]; }
static inline void sample(const Set&S,float lo,float la,float px,float cl,const float*st,float wt,Acc&A){      // px: how much of the world (0…1) one point of the screen covers north-south
 const float fx=S.w[0]/(S.a1-S.a0),fy=S.ht[0]/(S.b1-S.b0); float foot=px*fy*2.f/std::sqrt(std::max(.25f,cl))*.5f; float lv=foot<=1?0:std::log2(foot); if(lv>S.n-1.001f) lv=S.n-1.001f; const int l=(int)lv; float fl=lv-l; fl=fl<.02f?0:fl>.98f?1:fl; const float U=(lo-S.a0)*fx,V=(la-S.b0)*fy; float gg=0;
 for(int k=0;k<2;k++){ const float wk=(k?fl:1-fl)*wt; if(wk<=0) continue; const int q=std::min(S.n-1,l+k),w=S.w[q],h=S.ht[q]; const float z=1.f/(1<<q); float u=U*z-.5f,v=V*z-.5f; const int iu=(int)std::floor(u),iv=(int)std::floor(v); const float a=u-iu,b=v-iv;
  auto X=[&](int i){ return S.wrap?(i<0?i+w:i>=w?i-w:i):std::min(w-1,std::max(0,i)); }; auto Y=[&](int i){ return std::min(h-1,std::max(0,i)); };
  const int u0=X(iu),u1=X(iu+1),v0=Y(iv),v1=Y(iv+1); const float w00=(1-a)*(1-b),w10=a*(1-b),w01=(1-a)*b,w11=a*b; const U8 p0=S.rgb[q]+3*((size_t)v0*w),p1=S.rgb[q]+3*((size_t)v1*w); for(int z2=0;z2<3;z2++) A.c[z2]+=wk*(p0[3*u0+z2]*w00+p0[3*u1+z2]*w10+p1[3*u0+z2]*w01+p1[3*u1+z2]*w11);
  const U8 i0=S.id[q]+(size_t)v0*w,i1=S.id[q]+(size_t)v1*w; const int g[4]={i0[u0],i0[u1],i1[u0],i1[u1]}; const float wg[4]={w00*wk,w10*wk,w01*wk,w11*wk}; for(int j=0;j<4;j++){ const float*T=st+5*g[j]; const float aa=T[3]*wg[j]; A.s[0]+=T[0]*aa; A.s[1]+=T[1]*aa; A.s[2]+=T[2]*aa; A.s[3]+=aa; A.vis+=T[4]*wg[j]; if(g[j]) A.land+=wg[j]; }
  float F,Hh,gx,gy; const float tx=foot/(1<<q);
  if(q==0&&foot<.75f){ // magnified: smooth curves instead of corners
   const float a2=a*a,a3=a2*a,b2=b*b,b3=b2*b; const float wa[4]={(1-3*a+3*a2-a3)/6,(4-6*a2+3*a3)/6,(1+3*a+3*a2-3*a3)/6,a3/6},wb[4]={(1-3*b+3*b2-b3)/6,(4-6*b2+3*b3)/6,(1+3*b+3*b2-3*b3)/6,b3/6}; const float da[4]={-(1-a)*(1-a)/2,(3*a2-4*a)/2,(1+2*a-3*a2)/2,a2/2},db[4]={-(1-b)*(1-b)/2,(3*b2-4*b)/2,(1+2*b-3*b2)/2,b2/2};
   F=Hh=gx=gy=0; float hx=0,hy=0; for(int j=0;j<4;j++){ const int y=Y(iv-1+j); const U16 fr=S.f[q]+(size_t)y*w; const I16 hr=S.h[q]+(size_t)y*w; float vf[4],vh[4]; for(int i=0;i<4;i++){ const int x=X(iu-1+i); vf[i]=fr[x]; vh[i]=hr[x]; } const float rf=cub(wa,vf); F+=wb[j]*rf; Hh+=wb[j]*cub(wa,vh); gx+=wb[j]*cub(da,vf); gy+=db[j]*rf; hx+=wb[j]*cub(da,vh); hy+=db[j]*cub(wa,vh); } const float mp=(S.b1-S.b0)*20015100.f/h; A.sx+=wk*EX[q]*hx/(mp*std::sqrt(std::max(.03f,cl))); A.sy+=wk*EX[q]*hy/mp; A.gh+=wk*std::sqrt(hx*hx+hy*hy)*tx; }
  else{ const U16 f0=S.f[q]+(size_t)v0*w,f1=S.f[q]+(size_t)v1*w; const I16 h0=S.h[q]+(size_t)v0*w,h1=S.h[q]+(size_t)v1*w; const float f00=f0[u0],f10=f0[u1],f01=f1[u0],f11=f1[u1]; F=f00*w00+f10*w10+f01*w01+f11*w11; Hh=h0[u0]*w00+h0[u1]*w10+h1[u0]*w01+h1[u1]*w11; gx=(f10-f00)*(1-b)+(f11-f01)*b; gy=(f01-f00)*(1-a)+(f11-f10)*a; const float hx=(h0[u1]-h0[u0])*(1-b)+(h1[u1]-h1[u0])*b,hy=(h1[u0]-h0[u0])*(1-a)+(h1[u1]-h0[u1])*a,mp=(S.b1-S.b0)*20015100.f/h; A.sx+=wk*EX[q]*hx/(mp*std::sqrt(std::max(.03f,cl))); A.sy+=wk*EX[q]*hy/mp; A.gh+=wk*std::sqrt(hx*hx+hy*hy)*tx; }
  A.F+=wk*F*.125f; A.H+=wk*Hh; gg+=wk*std::sqrt(gx*gx+gy*gy)*.125f*tx; }
 A.g+=gg; }
// st: 256 x 5: red, green, blue (0…255), how much of it covers the ground, how visible the ground is
// par: cx, cy, R, light x y z, brightness of the sea, rim, darkness, level of the sea (m), points of the screen per unit, time, how much of the fine maps counts
extern "C" void sea(uint8_t* out,int W,int H,int stride,const float* par,const float* M,const Set* sets,int ns,const float* st){
 const float cx=par[0],cy=par[1],R=par[2],lx=par[3],ly=par[4],lz=par[5],bri=par[6],rim=par[7],lum=par[8],lev=par[9],ps=par[10],dr=par[11],fine=par[12]; static const float DK[7]={12000,7500,5500,3800,2000,250,-1},DC[7][3]={{54,44,70},{84,66,84},{120,94,92},{150,118,98},{184,148,110},{218,190,142},{232,212,168}}; const float P2=.15915494f,iR=1/R,hz=lz+1,hl=1/std::sqrt(lx*lx+ly*ly+hz*hz); const int y0=std::max(0,(int)std::floor(cy-R-1)),y1=std::min(H,(int)std::ceil(cy+R+1)); const float D=26.f+.055f*lev;
 std::vector<float> X(W),Z(W),A(W),LO(W),LA(W),CL(W);
 for(int y=y0;y<y1;y++){
  const float ny=(cy-(y+.5f))*iR; const float q=(1+1.2f*iR)*(1+1.2f*iR)-ny*ny; if(q<=0) continue; const float s=std::sqrt(q)*R; const int x0=std::max(0,(int)std::floor(cx-s)),x1=std::min(W,(int)std::ceil(cx+s)+1); const int m=x1-x0; if(m<=0) continue;
  float*__restrict xx=X.data(),*__restrict zz=Z.data(),*__restrict al=A.data(),*__restrict lo=LO.data(),*__restrict la=LA.data(),*__restrict cl=CL.data();
  for(int i=0;i<m;i++){ float nx=(x0+i+.5f-cx)*iR,r=std::sqrt(nx*nx+ny*ny); al[i]=std::min(1.f,std::max(0.f,(1-r)*R+.5f)); const float f=r>.99999f?.99999f/r:1.f; nx*=f; const float n2=ny*f,nz=std::sqrt(std::max(1e-6f,1-nx*nx-n2*n2)); xx[i]=nx; zz[i]=nz; const float px=nx*M[0]+n2*M[3]+nz*M[6],py=nx*M[1]+n2*M[4]+nz*M[7],pz=nx*M[2]+n2*M[5]+nz*M[8]; lo[i]=atan2f(py,px)*P2+.5f; la[i]=.5f-asinf(std::min(1.f,std::max(-1.f,pz)))*2*P2; cl[i]=1-pz*pz; }
  uint8_t* o=out+(size_t)y*stride+4*(size_t)x0;
  for(int i=0;i<m;i++,o+=4){ if(al[i]<=0) continue; const float nz=zz[i],nx=xx[i],px=iR/std::sqrt(nz)*2*P2; Acc a={}; float w=0;
   if(ns>1&&fine>0){ const Set&S=sets[1]; const float u=(lo[i]-S.a0)/(S.a1-S.a0),v=(la[i]-S.b0)/(S.b1-S.b0); const float e=std::min(std::min(u,1-u)*(S.w[0]/(float)S.ht[0]),std::min(v,1-v)); if(e>0) w=std::min(1.f,e/.06f)*fine; }
   if(w<1) sample(sets[0],lo[i],la[i],px,cl[i],st,1-w,a);
   if(w>0) sample(sets[1],lo[i],la[i],px,cl[i],st,w,a);
   float c[3]; for(int z=0;z<3;z++) c[z]=a.c[z]; if(a.land<1) for(int z=0;z<3;z++) c[z]*=a.land+(1-a.land)*bri;
   c[0]=c[0]*(1-a.s[3])+a.s[0]; c[1]=c[1]*(1-a.s[3])+a.s[1]; c[2]=c[2]*(1-a.s[3])+a.s[2];
   float wet=1-a.land;
   if(dr<-.5f&&a.land<1){ const float e=(a.H-dr)/std::max(a.gh,1e-3f); const float ww=std::min(1.f,std::max(0.f,e+.5f))*(1-a.land); // the sea has been drunk: its ground
    if(ww>0){ const float d=std::min(11999.f,std::max(0.f,-a.H)); int k=0; while(k<5&&d<DK[k+1]) k++; const float f=(DK[k]-d)/(DK[k]-DK[k+1]); const float di=(.5f*a.sx+.5f*a.sy+.707f)/std::sqrt(1+a.sx*a.sx+a.sy*a.sy); float sh=std::min(1.42f,std::max(.30f,.34f+.94f*di)); const float q2=e/ps,fo=q2<1.7f?.85f:0.f; for(int z=0;z<3;z++){ const float v=(DC[k][z]*(1-f)+DC[k+1][z]*f)*sh; c[z]=c[z]*(1-ww)+(v*(1-fo)+240.f*fo)*ww; } wet-=ww; if(wet<0) wet=0; } }
   if(a.land>.001f&&lev>.01f){ const float e=(lev-a.F)/std::max(a.g,1e-4f); float ww=std::min(1.f,std::max(0.f,e+.5f));
    if(ww>0){ const float d=std::max(0.f,lev-a.H),t1=std::exp(-d/(.55f*D)),t2=std::exp(-d/(2.4f*D)); float b[3]={13.f+30.f*t2+34.f*t1,50.f+78.f*t2+66.f*t1,118.f+72.f*t2+24.f*t1}; const float g=.62f*t1; for(int z=0;z<3;z++) b[z]=b[z]*(1-g)+c[z]*(z==0?.55f:.86f)*g;
     const float q2=e/ps,sh2=std::exp(-d/(6.f+.022f*lev)); float fo=q2<1.7f?.92f:q2<9.f?.34f*(9.f-q2)/7.3f:0.f; if(q2<1.7f&&q2>1.1f) fo=.34f+(.92f-.34f)*(1.7f-q2)/.6f; const float fc[3]={214.f,246.f,255.f}; fo*=sh2; for(int z=0;z<3;z++) b[z]=b[z]*(1-fo)+fc[z]*fo;
     ww*=a.land; for(int z=0;z<3;z++) c[z]=c[z]*(1-ww)+b[z]*ww; wet=std::min(1.f,wet+ww); } }
   const float dif=std::max(0.f,nx*lx+ny*ly+nz*lz),sh=.46f+.66f*dif,h=std::max(0.f,(nx*lx+ny*ly+nz*hz)*hl),sp=std::pow(h,90.f)*.30f*wet+std::pow(h,24.f)*.07f,fr=std::pow(1-nz,3.f)*rim; const float aa=al[i]*std::min(1.f,a.vis); const float add[3]={110.f,175.f,255.f};
   for(int z=0;z<3;z++){ float v=(c[z]*sh*(1-.55f*fr)+add[z]*fr+255.f*sp)*lum; v=std::min(255.f,std::max(0.f,v)); const float old=o[2-z]; o[2-z]=(uint8_t)(v*aa+old*(1-aa)+.5f); } o[3]=(uint8_t)(255*aa+o[3]*(1-aa)+.5f); }
 }
}
