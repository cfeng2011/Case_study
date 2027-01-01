// x10: the donut planet. Every pixel is one parallel ray that walks to the surface of a ring; on the ring lies a map with 7 countries (hexagons) in which every country touches all six others.
// g++ -Ofast -march=native -shared -fPIC -o torus.so torus.cpp -lm
#include <cstdint>
#include <cmath>
#include <algorithm>
struct V{ float x,y,z; }; static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} static inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};} static inline V operator*(V a,float k){return{a.x*k,a.y*k,a.z*k};} static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline float len(V a){return std::sqrt(dot(a,a));} static inline V nrm(V a){return a*(1/std::max(1e-9f,len(a)));}
static inline float h11(int n){ uint32_t x=(uint32_t)n*2654435761u; x^=x>>15; x*=2246822519u; x^=x>>13; return (x&0xFFFFFF)/16777216.f; }
struct S{ float r; int nb; const float* b; };   // tube radius; bites: x,y,z,radius
static inline float ring(V p,float r){ float q=std::sqrt(p.x*p.x+p.y*p.y)-1; return std::sqrt(q*q+p.z*p.z)-r; }
static inline float field(V p,const S&s,int&w){ float d=ring(p,s.r); w=-1; for(int i=0;i<s.nb;i++){ const float*b=s.b+4*i; V c={p.x-b[0],p.y-b[1],p.z-b[2]}; float e=b[3]-len(c); if(e>d){ d=e; w=i; } } return d; }
// the map: hexagon lattice, country (i+3j) mod 7; once around the ring = lattice vector A, once around the tube = B
static const float AX=-2.5f,AY=.8660254f,BX=-.5f,BY=2.5980762f;
static inline void cell(float u,float v,float R,float r,float th,int&id,float&edge,float&cu,float&cv){
 float x=u*AX+v*BX,y=u*AY+v*BY; float j=y/.8660254f,i=x-.5f*j; int i0=(int)std::floor(i),j0=(int)std::floor(j); float d1=1e9,d2=1e9,x1=0,y1=0,x2=0,y2=0; int I1=0,J1=0;
 for(int a=-1;a<=2;a++)for(int b=-1;b<=2;b++){ float X=(i0+a)+.5f*(j0+b),Y=.8660254f*(j0+b); float d=(x-X)*(x-X)+(y-Y)*(y-Y); if(d<d1){ d2=d1;x2=x1;y2=y1; d1=d;x1=X;y1=Y;I1=i0+a;J1=j0+b; } else if(d<d2){ d2=d;x2=X;y2=Y; } }
 id=((I1+3*J1)%7+7)%7; float nx=x2-x1,ny=y2-y1,l=std::sqrt(nx*nx+ny*ny); nx/=l; ny/=l; float e=(d2-d1)/(2*l);
 float su=2*3.14159265f*R,sv=2*3.14159265f*r; float gu=(nx*AX+ny*AY)/su,gv=(nx*BX+ny*BY)/sv; edge=e/std::max(1e-6f,std::sqrt(gu*gu+gv*gv)); }
extern "C" void torus(uint8_t* out,int W,int H,int stride,const float* par,const float* M,int nb,const float* bites,const float* col,const float* st){
 // par: cx,cy,scale, light xyz, tube radius, sprinkles 0..1, border, all over brightness, icing 0..1 (dough shows at the lower side)
 const float cx=par[0],cy=par[1],k=1/par[2]; const V L=nrm({par[3],par[4],par[5]}); const S s={par[6],nb,bites}; const float spr=par[7],bord=par[8],lum=par[9],ice=par[10]; const V r0={M[0],M[1],M[2]},r1={M[3],M[4],M[5]},r2={M[6],M[7],M[8]}; const V Lo=r0*L.x+r1*L.y+r2*L.z; const V Ho=nrm(Lo+r2); const float lim=1+s.r+.01f;
 for(int y=0;y<H;y++){ uint8_t* o=out+(size_t)y*stride; for(int x=0;x<W;x++,o+=4){ float X=(x+.5f-cx)*k,Y=(cy-(y+.5f))*k; if(X*X+Y*Y>lim*lim) continue; V p=r0*X+r1*Y+r2*1.9f; const V d=r2*-1.f; float t=0,f=0,best=9; int w=-1; bool hit=false;
   for(int i=0;i<90&&t<3.8f;i++){ V q=p+d*t; f=field(q,s,w); best=std::min(best,f); if(f<.0006f){ hit=true; break; } t+=f*.96f; }
   float al=1; if(!hit){ al=1-best/(1.3f*k); if(al<=0) continue; }
   V q=p+d*t; V n; float c[3]; float gl=1;
   float R=std::sqrt(q.x*q.x+q.y*q.y); V ce={q.x/R,q.y/R,0}; 
   if(w<0||!hit){ n=nrm(q-ce); float u=std::atan2(q.y,q.x)*.159154943f+.5f,v=std::atan2(n.z,n.x*ce.x+n.y*ce.y)*.159154943f+.5f; int id; float e,cu,cv; cell(u,v,R,s.r,0,id,e,cu,cv); const float*K=col+3*id; const float vis=st[id]; for(int z=0;z<3;z++) c[z]=K[z]; float m=std::min(1.f,std::max(0.f,(bord-e)/(1.2f*k)+.5f)); 
     if(vis<1) for(int z=0;z<3;z++) c[z]=c[z]*vis+(z==0?16:z==1?18:40)*(1-vis);
     if(spr>0){ float gu=u*64,gv=v*26; int a0=(int)std::floor(gu),b0=(int)std::floor(gv); for(int a=-1;a<=1;a++)for(int b=-1;b<=1;b++){ int ia=((a0+a)%64+64)%64,ib=((b0+b)%26+26)%26; int h=ia*131+ib*7919; if(h11(h)>.50f) continue; float px=(a0+a+.5f+.6f*(h11(h+1)-.5f))/64*6.2831853f,py=(b0+b+.5f+.6f*(h11(h+2)-.5f))/26*6.2831853f; float dx=(u*6.2831853f-px)*R,dy=(v*6.2831853f-py)*s.r; float an=h11(h+3)*3.14159f; float ux=std::cos(an),uy=std::sin(an); float l=dx*ux+dy*uy; l=std::max(-.026f,std::min(.026f,l)); float qx=dx-ux*l,qy=dy-uy*l; float g=std::sqrt(qx*qx+qy*qy); float aa=std::min(1.f,std::max(0.f,(.0095f-g)/(1.1f*k)+.5f))*spr*(e>bord+.02f); if(aa>0){ static const float Q[5][3]={{255,255,255},{255,240,150},{255,120,160},{120,230,255},{70,50,120}}; const float*z=Q[(int)(h11(h+4)*4.99f)]; float sh=.82f+.30f*std::min(1.f,(.0095f-g)/.0095f); for(int i=0;i<3;i++) c[i]=c[i]*(1-aa)+z[i]*sh*aa; } } }
     for(int z=0;z<3;z++) c[z]=c[z]*(1-m)+(z==2?255:246)*m;
     if(ice>0){ float dn=-n.z-.30f-.10f*std::sin(u*6.2831853f*9)-.06f*std::sin(u*6.2831853f*17+1); float m2=std::min(1.f,std::max(0.f,dn/(.02f)+.5f))*ice; const float D_[3]={232,176,106}; for(int z=0;z<3;z++) c[z]=c[z]*(1-m2)+D_[z]*m2; gl=1-.7f*m2; } }
   else { const float*b=bites+4*w; V cc={b[0],b[1],b[2]}; n=nrm(cc-q); float in=-ring(q,s.r); int a=(int)std::floor(q.x*34),e=(int)std::floor(q.y*34),g=(int)std::floor(q.z*34); float z=h11(a*73+e*179+g*283); float z2=h11((int)std::floor(q.x*80)*31+(int)std::floor(q.y*80)*57+(int)std::floor(q.z*80)*97); float br=.90f+.10f*z2-(z>.86f?.16f:0); float cr=std::min(1.f,std::max(0.f,(in-.035f)/.012f)); const float A[3]={255,236,186},B_[3]={214,148,78}; for(int i=0;i<3;i++) c[i]=(A[i]*cr+B_[i]*(1-cr))*br; gl=.15f; }
   // light: key light, soft shadow of the ring on itself, sky from above, dark inside of the hole
   float df=std::max(0.f,dot(n,Lo)); float sh=1; if(df>0){ float T=.05f; for(int i=0;i<22&&T<2.6f;i++){ int ww; float g=field(q+n*.012f+Lo*T,s,ww); sh=std::min(sh,9*g/T); if(sh<.01f){ sh=0; break; } T+=std::max(.03f,std::min(.22f,g)); } sh=std::max(0.f,sh); sh=sh*sh*(3-2*sh); }
   float inner=std::max(0.f,std::min(1.f,(1.02f-R)/s.r)); float ao=1-.34f*inner*inner; float a=(.47f+.62f*df*(.25f+.75f*sh))*ao; float hs=std::max(0.f,dot(n,Ho)); float sp=(std::pow(hs,70.f)*.55f+std::pow(hs,18.f)*.10f)*gl*(.3f+.7f*sh); float nz=std::max(0.f,dot(n,r2)); float fr=std::pow(1-nz,3.f)*.55f; const float ad[3]={120,170,255};
   for(int i=0;i<3;i++){ float v=((c[i]*a)*(1-.5f*fr)+ad[i]*fr*.8f+255*sp)*lum; v=std::min(255.f,std::max(0.f,v)); o[2-i]=(uint8_t)(v*al+o[2-i]*(1-al)+.5f); } o[3]=(uint8_t)(255*al+o[3]*(1-al)+.5f); } }
}
