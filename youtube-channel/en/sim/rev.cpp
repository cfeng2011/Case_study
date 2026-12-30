// rev.cpp: bouncing balls that can be run backwards exactly. Positions are whole numbers (2^-32 pixel), the step is x(n+1) = 2x(n) - x(n-1) + force(x(n)),
// so swapping the last two positions retraces every step bit for bit (idea: Levesque & Verlet, J. Stat. Phys. 72, 1993).
#include <cstdint>
#include <cmath>
#include <vector>
#include <algorithm>
static const double Q=4294967296.0;
extern "C" int run(int n,int64_t*a,int64_t*b,double sg,double k,double gy,double x0,double y0,double x1,double y1,double h,int steps,double*pe){   // a: positions one step ago, b: now; both are updated
  double cs=sg*1.0001; int W=(int)((x1-x0)/cs)+3,H=(int)((y1-y0)/cs)+3; std::vector<int> hd((size_t)W*H),nx(n),cx(n),cy(n); std::vector<double> X(n),Y(n),fx(n),fy(n); double U=0; int hits=0;
  for(int s=0;s<steps;s++){
    std::fill(hd.begin(),hd.end(),-1); for(int i=0;i<n;i++){ X[i]=b[2*i]/Q; Y[i]=b[2*i+1]/Q; fx[i]=0; fy[i]=gy; } U=0; hits=0;
    for(int i=n-1;i>=0;i--){ cx[i]=std::clamp((int)((X[i]-x0)/cs)+1,0,W-1); cy[i]=std::clamp((int)((Y[i]-y0)/cs)+1,0,H-1); size_t c=(size_t)cy[i]*W+cx[i]; nx[i]=hd[c]; hd[c]=i; }
    // every pair once, always in the same order for the same positions
    for(int i=0;i<n;i++){ for(int dy=-1;dy<=1;dy++) for(int dx=-1;dx<=1;dx++){ int a_=cx[i]+dx,b_=cy[i]+dy; if(a_<0||b_<0||a_>=W||b_>=H) continue; for(int j=hd[(size_t)b_*W+a_];j>=0;j=nx[j]) if(j>i){ double ex=X[j]-X[i],ey=Y[j]-Y[i],d2=ex*ex+ey*ey; if(d2<sg*sg){ double d=std::sqrt(d2)+1e-12,o=sg-d,f=k*o/d; fx[i]-=f*ex; fy[i]-=f*ey; fx[j]+=f*ex; fy[j]+=f*ey; U+=.5*k*o*o; hits++; } } }
      double r=sg/2; if(X[i]<x0+r){ double o=x0+r-X[i]; fx[i]+=2*k*o; U+=k*o*o; } if(X[i]>x1-r){ double o=X[i]-x1+r; fx[i]-=2*k*o; U+=k*o*o; } if(Y[i]<y0+r){ double o=y0+r-Y[i]; fy[i]+=2*k*o; U+=k*o*o; } if(Y[i]>y1-r){ double o=Y[i]-y1+r; fy[i]-=2*k*o; U+=k*o*o; } }
    for(int i=0;i<n;i++){ int64_t p=(int64_t)std::llround(fx[i]*h*h*Q),q=(int64_t)std::llround(fy[i]*h*h*Q),u=2*b[2*i]-a[2*i]+p,v=2*b[2*i+1]-a[2*i+1]+q; a[2*i]=b[2*i]; a[2*i+1]=b[2*i+1]; b[2*i]=u; b[2*i+1]=v; }
  }
  if(pe) *pe=U;
  return hits; }
