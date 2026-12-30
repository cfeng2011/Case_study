// misc.cpp: small fast loops used by sims.py
#include <cstdint>
#include <vector>
#include <cmath>
#include <algorithm>
extern "C" {
// sandpile: grains fall on the centre cell; a cell with 4 grains gives one to each neighbour. Snapshots after the given grain counts.
int64_t sand(int n,const int64_t*at,int k,uint8_t*out){ std::vector<int32_t> a((size_t)n*n,0); std::vector<int> st; int c=n/2; int64_t have=0,top=0; for(int q=0;q<k;q++){ a[(size_t)c*n+c]+=(int32_t)(at[q]-have); have=at[q]; st.push_back(c*n+c); while(!st.empty()){ int i=st.back(); st.pop_back(); if(a[i]<4) continue; int m=a[i]/4; a[i]-=4*m; top+=m; int x=i%n,y=i/n; if(x>0){a[i-1]+=m; if(a[i-1]>=4)st.push_back(i-1);} if(x<n-1){a[i+1]+=m; if(a[i+1]>=4)st.push_back(i+1);} if(y>0){a[i-n]+=m; if(a[i-n]>=4)st.push_back(i-n);} if(y<n-1){a[i+n]+=m; if(a[i+n]>=4)st.push_back(i+n);} } for(size_t i=0;i<a.size();i++) out[(size_t)q*n*n+i]=(uint8_t)a[i]; } return top; }
// Langton's ant: snapshots of the grid and the ant after the given step counts
void ant(int n,const int64_t*at,int k,uint8_t*out,int32_t*pos){ std::vector<uint8_t> a((size_t)n*n,0); int x=n/2,y=n/2,d=0; static const int dx[4]={0,1,0,-1},dy[4]={-1,0,1,0}; int64_t s=0; for(int q=0;q<k;q++){ for(;s<at[q];s++){ size_t i=(size_t)y*n+x; if(a[i]){ d=(d+3)&3; a[i]=0; } else { d=(d+1)&3; a[i]=1; } x=std::clamp(x+dx[d],0,n-1); y=std::clamp(y+dy[d],0,n-1); } std::copy(a.begin(),a.end(),out+(size_t)q*n*n); pos[3*q]=x; pos[3*q+1]=y; pos[3*q+2]=d; } }
// diffusion-limited aggregation: random walkers stick to the crystal; order[] keeps when each cell joined
int dla(int n,int want,uint32_t seed,int32_t*order){ uint64_t q=seed*2654435761u+88172645463325252ull; auto rnd=[&](){ q^=q<<13; q^=q>>7; q^=q<<17; return (double)(q>>11)/9007199254740992.0; }; std::vector<int32_t>&g=*new std::vector<int32_t>((size_t)n*n,0); int c=n/2,k=1; g[(size_t)c*n+c]=1; order[0]=c*n+c; double R=2;
  while(k<want&&R<c-8){ double a=rnd()*6.283185307179586; double x=c+(R+4)*std::cos(a),y=c+(R+4)*std::sin(a); for(;;){ double r=std::hypot(x-c,y-c); if(r>R*2+40) break; double st=r>R+8?r-R-4:1.0; a=rnd()*6.283185307179586; x+=st*std::cos(a); y+=st*std::sin(a); int i=(int)std::lround(x),j=(int)std::lround(y); if(i<1||j<1||i>=n-1||j>=n-1) break; if(r>R+3) continue; if(g[(size_t)j*n+i]) continue; if(g[(size_t)j*n+i-1]||g[(size_t)j*n+i+1]||g[(size_t)(j-1)*n+i]||g[(size_t)(j+1)*n+i]){ g[(size_t)j*n+i]=1; order[k++]=j*n+i; R=std::max(R,std::hypot((double)i-c,(double)j-c)); break; } } }
  delete &g; return k; }
}
