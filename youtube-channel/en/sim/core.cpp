// core.cpp: 2D ball physics for the simulation videos (position-based, small steps, uniform grid). Built by sim.py with g++.
// Units: pixels and seconds. Python owns all arrays and may change them between frames (add, remove, resize, recolour balls).
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdint>
#include <cstring>
extern "C" {
struct Seg{ float ax,ay,bx,by,r,vx,vy,px,py,w,e,mu; int32_t id,on; };          // wall with round ends; moving walls: velocity v plus rotation w about (px,py)
struct Cir{ float x,y,R,e,mu,vx,vy,w,g0,gw; int32_t inside,id,on; };             // inside=1: container, optional gap of half width gw (radians) around angle g0, turning with w; inside=0: solid peg
struct Ev { float t,x,y,s; int32_t i,j; };                                       // hit: time in the frame, place, closing speed, ball, other ball or -1-id of the wall
struct Con{ int32_t i,j,k; float nx,ny,vn,pen,wx,wy,e,mu; };
}
static std::vector<int32_t> head_,next_,cellx,celly; static std::vector<Con> con; static std::vector<std::vector<int32_t>> sg; static std::vector<float> px_,py_;
extern "C" int step(int n,float*x,float*v,float*r,float*im,int32_t*al,int ns,Seg*S,int nc,Cir*C,float dt,int sub,int iters,float gx,float gy,float e,float mu,float drag,float vth,
                    float x0,float y0,float x1,float y1,float evth,int maxev,Ev*ev,float bigr,int gas){
  int nev=0; float h=dt/sub; float rm=1; for(int i=0;i<n;i++) if(al[i]&&r[i]<=bigr) rm=std::max(rm,r[i]); float cs=2.02f*rm; int W=std::max(1,(int)((x1-x0)/cs)+1),H=std::max(1,(int)((y1-y0)/cs)+1);
  if((int)px_.size()<n){ px_.resize(n); py_.resize(n); next_.resize(n); cellx.resize(n); celly.resize(n);} std::vector<int32_t> big; for(int i=0;i<n;i++) if(al[i]&&r[i]>bigr) big.push_back(i);
  // walls that can touch a cell (static ones only; moving ones are tested against every ball)
  sg.assign((size_t)W*H,{}); std::vector<int32_t> mv; for(int s=0;s<ns;s++) if(S[s].on){ Seg&q=S[s]; if(q.vx||q.vy||q.w||!big.empty()){mv.push_back(s);} if(q.vx||q.vy||q.w) continue;
    float m=q.r+rm+cs*.75f; int a=std::max(0,(int)((std::min(q.ax,q.bx)-m-x0)/cs)),b=std::min(W-1,(int)((std::max(q.ax,q.bx)+m-x0)/cs)),c=std::max(0,(int)((std::min(q.ay,q.by)-m-y0)/cs)),d=std::min(H-1,(int)((std::max(q.ay,q.by)+m-y0)/cs));
    float dx=q.bx-q.ax,dy=q.by-q.ay,L=dx*dx+dy*dy+1e-9f; for(int cy=c;cy<=d;cy++) for(int cx=a;cx<=b;cx++){ float X=x0+(cx+.5f)*cs,Y=y0+(cy+.5f)*cs,t=std::clamp(((X-q.ax)*dx+(Y-q.ay)*dy)/L,0.f,1.f),ex=X-q.ax-t*dx,ey=Y-q.ay-t*dy; if(ex*ex+ey*ey<(m+cs*.75f)*(m+cs*.75f)) sg[(size_t)cy*W+cx].push_back(s);} }
  float dr=std::exp(-drag*h);
  for(int s=0;s<sub;s++){
    for(int i=0;i<n;i++) if(al[i]){ if(im[i]>0){ v[2*i]=(v[2*i]+gx*h)*dr; v[2*i+1]=(v[2*i+1]+gy*h)*dr; } px_[i]=x[2*i]; py_[i]=x[2*i+1]; x[2*i]+=v[2*i]*h; x[2*i+1]+=v[2*i+1]*h; }
    // moving walls advance with the balls
    for(int k=0;k<ns;k++) if(S[k].on&&(S[k].vx||S[k].vy||S[k].w)){ Seg&q=S[k]; if(q.w){ float c=std::cos(q.w*h),z=std::sin(q.w*h); auto R=[&](float&a,float&b){ float X=a-q.px,Y=b-q.py; a=q.px+c*X-z*Y; b=q.py+z*X+c*Y; }; R(q.ax,q.ay); R(q.bx,q.by);} q.ax+=q.vx*h;q.bx+=q.vx*h;q.ay+=q.vy*h;q.by+=q.vy*h;q.px+=q.vx*h;q.py+=q.vy*h; }
    for(int k=0;k<nc;k++) if(C[k].on){ C[k].x+=C[k].vx*h; C[k].y+=C[k].vy*h; C[k].g0+=C[k].w*h; }
    head_.assign((size_t)W*H,-1); for(int i=n-1;i>=0;i--) if(al[i]&&r[i]<=bigr){ int a=std::clamp((int)((x[2*i]-x0)/cs),0,W-1),b=std::clamp((int)((x[2*i+1]-y0)/cs),0,H-1); cellx[i]=a; celly[i]=b; size_t c=(size_t)b*W+a; next_[i]=head_[c]; head_[c]=i; }
    con.clear();
    // gas mode: every hit changes the speeds at once, so energy is kept exactly; pile mode: speeds follow from the corrected positions, then bounce and friction
    auto touch=[&](Con c){ if(gas){ float wi=im[c.i],wj=c.k?0:im[c.j],w=wi+wj,ox=c.k?c.wx:v[2*c.j],oy=c.k?c.wy:v[2*c.j+1],rx=ox-v[2*c.i],ry=oy-v[2*c.i+1],vn=rx*c.nx+ry*c.ny; c.vn=vn; if(vn<0){ float dn=-(1+c.e)*vn,tx=rx-vn*c.nx,ty=ry-vn*c.ny,tm=std::sqrt(tx*tx+ty*ty),f=tm>1e-6f?std::min(c.mu*dn,tm)/tm:0.f,jx=(dn*c.nx-f*tx)/w,jy=(dn*c.ny-f*ty)/w; v[2*c.i]-=jx*wi; v[2*c.i+1]-=jy*wi; if(!c.k){ v[2*c.j]+=jx*wj; v[2*c.j+1]+=jy*wj; } } } con.push_back(c); };
    for(int it=0;it<iters;it++){
      auto pair=[&](int i,int j){ float dx=x[2*j]-x[2*i],dy=x[2*j+1]-x[2*i+1],R=r[i]+r[j],d2=dx*dx+dy*dy; if(d2>=R*R) return; float w=im[i]+im[j]; if(w<=0) return; float d=std::sqrt(d2); if(d<1e-5f){ dx=1e-3f; dy=0; d=1e-3f; } float nx=dx/d,ny=dy/d,p=R-d,c=p/w;
        x[2*i]-=nx*c*im[i]; x[2*i+1]-=ny*c*im[i]; x[2*j]+=nx*c*im[j]; x[2*j+1]+=ny*c*im[j]; if(it==0) touch({i,j,0,nx,ny,(v[2*j]-v[2*i])*nx+(v[2*j+1]-v[2*i+1])*ny,p,0,0,e,mu}); };
      for(int cy=0;cy<H;cy++) for(int cx=0;cx<W;cx++) for(int i=head_[(size_t)cy*W+cx];i>=0;i=next_[i]){
        for(int j=next_[i];j>=0;j=next_[j]) pair(i,j);
        static const int ox[4]={1,-1,0,1},oy[4]={0,1,1,1}; for(int q=0;q<4;q++){ int a=cx+ox[q],b=cy+oy[q]; if(a<0||a>=W||b>=H) continue; for(int j=head_[(size_t)b*W+a];j>=0;j=next_[j]) pair(i,j); } }
      for(int b:big) for(int j=0;j<n;j++) if(al[j]&&j!=b&&(r[j]<=bigr||j>b)) pair(b,j);
      auto wall=[&](int i,int s){ Seg&q=S[s]; float dx=q.bx-q.ax,dy=q.by-q.ay,L=dx*dx+dy*dy+1e-9f,t=std::clamp(((x[2*i]-q.ax)*dx+(x[2*i+1]-q.ay)*dy)/L,0.f,1.f),ex=x[2*i]-q.ax-t*dx,ey=x[2*i+1]-q.ay-t*dy,R=r[i]+q.r,d2=ex*ex+ey*ey; if(d2>=R*R||im[i]<=0) return; float d=std::sqrt(d2); if(d<1e-5f){ ex=-dy; ey=dx; d=std::sqrt(L); }
        float nx=ex/d,ny=ey/d,p=R-(d2<1e-9f?0:d); x[2*i]+=nx*p; x[2*i+1]+=ny*p; if(it==0){ float X=q.ax+t*dx,Y=q.ay+t*dy,wx=q.vx-q.w*(Y-q.py),wy=q.vy+q.w*(X-q.px); touch({i,-1-q.id,1,-nx,-ny,-((v[2*i]-wx)*nx+(v[2*i+1]-wy)*ny)*-1.f,p,wx,wy,q.e<0?e:q.e,q.mu<0?mu:q.mu}); } };
      for(int i=0;i<n;i++) if(al[i]&&r[i]<=bigr&&x[2*i]>=x0-cs&&x[2*i]<=x1+cs&&x[2*i+1]>=y0-cs&&x[2*i+1]<=y1+cs) for(int s:sg[(size_t)celly[i]*W+cellx[i]]) wall(i,s);
      for(int s:mv){ bool m=S[s].vx||S[s].vy||S[s].w; for(int i=0;i<n;i++) if(al[i]&&(m||r[i]>bigr)) wall(i,s); }
      for(int k=0;k<nc;k++) if(C[k].on){ Cir&q=C[k]; for(int i=0;i<n;i++) if(al[i]&&im[i]>0){ float dx=x[2*i]-q.x,dy=x[2*i+1]-q.y,d2=dx*dx+dy*dy; float nx,ny,p,d;
          if(q.inside){ float R=q.R-r[i]; if(d2<=R*R) continue; d=std::sqrt(d2); if(d>q.R+r[i]) continue; if(q.gw>0){ float a=std::atan2(dy,dx)-q.g0; a-=6.2831853f*std::floor((a+3.14159265f)/6.2831853f); if(std::fabs(a)<q.gw){ // in the gap: only its two edges can be hit
                bool hit=false; for(int z=-1;z<=1;z+=2){ float gx_=q.x+q.R*std::cos(q.g0+z*q.gw),gy_=q.y+q.R*std::sin(q.g0+z*q.gw),ex=x[2*i]-gx_,ey=x[2*i+1]-gy_,z2=ex*ex+ey*ey; if(z2<r[i]*r[i]){ float dd=std::sqrt(z2)+1e-6f; nx=ex/dd; ny=ey/dd; p=r[i]-dd; x[2*i]+=nx*p; x[2*i+1]+=ny*p; if(it==0) touch({i,-1-q.id,1,-nx,-ny,(v[2*i]*nx+v[2*i+1]*ny),p,0,0,q.e<0?e:q.e,q.mu<0?mu:q.mu}); hit=true; } } (void)hit; continue; } }
            nx=-dx/d; ny=-dy/d; p=d-R; }
          else { float R=q.R+r[i]; if(d2>=R*R) continue; d=std::sqrt(d2)+1e-6f; nx=dx/d; ny=dy/d; p=R-d; }
          x[2*i]+=nx*p; x[2*i+1]+=ny*p; if(it==0){ float wx=q.vx-q.w*(x[2*i+1]-q.y),wy=q.vy+q.w*(x[2*i]-q.x); touch({i,-1-q.id,1,-nx,-ny,(v[2*i]-wx)*nx+(v[2*i+1]-wy)*ny,p,wx,wy,q.e<0?e:q.e,q.mu<0?mu:q.mu}); } } }
    }
    if(!gas) for(int i=0;i<n;i++) if(al[i]&&im[i]>0){ v[2*i]=(x[2*i]-px_[i])/h; v[2*i+1]=(x[2*i+1]-py_[i])/h; }
    // bounce and friction. n points from ball i to the other thing; vn<0 means approaching
    for(auto&c:con){ int i=c.i; float wi=im[i],wj=c.k?0:im[c.j],w=wi+wj; if(w<=0) continue; if(!gas){ float ox=c.k?c.wx:v[2*c.j],oy=c.k?c.wy:v[2*c.j+1],rx=ox-v[2*i],ry=oy-v[2*i+1],vn=rx*c.nx+ry*c.ny,tx=rx-vn*c.nx,ty=ry-vn*c.ny,tm=std::sqrt(tx*tx+ty*ty);
      float want=c.vn<-vth?-c.e*c.vn:std::max(c.vn,0.f),dn=want-vn;   // already separating: keep that speed, remove only what the overlap correction added
      float f=tm>1e-6f?std::min(c.mu*std::max(std::fabs(dn),c.pen/h),tm)/tm:0.f; float jx=(dn*c.nx-f*tx)/w,jy=(dn*c.ny-f*ty)/w; v[2*i]-=jx*wi; v[2*i+1]-=jy*wi; if(!c.k){ v[2*c.j]+=jx*wj; v[2*c.j+1]+=jy*wj; } }
      if(-c.vn>evth&&nev<maxev) ev[nev++]={ (s+.5f)*h, x[2*i]+c.nx*r[i], x[2*i+1]+c.ny*r[i], -c.vn, i, c.k?c.j:c.j }; }
  }
  return nev; }
