// x11: when does the rising sea reach every point of the map? Priority flood from the open sea: the water needs a way in, it comes at the lowest pass.
// g++ -O3 -march=native -shared -fPIC -o flood.so flood.cpp
#include <cstdint>
#include <vector>
#include <cmath>
#include <algorithm>
#include <cstdio>
typedef uint16_t u16; typedef uint32_t u32; typedef uint8_t u8;
// numbers of the separate seas (id 0), biggest first; out: size and one point of each
extern "C" int seas(const u8* id,int W,int H,int32_t* lab,int64_t* size,int32_t* where,int maxn){
 const int64_t N=(int64_t)W*H; std::fill(lab,lab+N,0); std::vector<u32> st; int n=0;
 for(int64_t s=0;s<N;s++){ if(id[s]||lab[s]) continue; n++; int64_t c=0; st.push_back((u32)s); lab[s]=n;
  while(!st.empty()){ u32 p=st.back(); st.pop_back(); c++; int y=p/W,x=p%W; for(int dy=-1;dy<=1;dy++) for(int dx=-1;dx<=1;dx++){ int yy=y+dy; if(yy<0||yy>=H) continue; int xx=(x+dx+W)%W; int64_t q=(int64_t)yy*W+xx; if(!id[q]&&!lab[q]){ lab[q]=n; st.push_back((u32)q); } } }
  if(n<=maxn){ size[n-1]=c; where[n-1]=(int32_t)s; } }
 return n; }
// h: meters, seed: 1 = open sea; out: level in 1/8 m at which the sea gets there
extern "C" void flood(const float* h,const u8* seed,int W,int H,u16* F){
 const int64_t N=(int64_t)W*H; std::vector<std::vector<u32>> B(65536); auto q=[&](int64_t i){ float v=h[i]*8.f; return (u16)(v<=0?0:v>65534?65534:(int)std::ceil(v)); };
 for(int64_t i=0;i<N;i++){ F[i]=65535; if(seed[i]){ F[i]=0; B[0].push_back((u32)i); } }
 for(int l=0;l<65535;l++){ auto&b=B[l]; for(size_t k=0;k<b.size();k++){ u32 p=b[k]; int y=p/W,x=p%W; for(int dy=-1;dy<=1;dy++) for(int dx=-1;dx<=1;dx++){ int yy=y+dy; if(yy<0||yy>=H) continue; int xx=(x+dx+W)%W; int64_t n=(int64_t)yy*W+xx; if(F[n]==65535){ u16 f=std::max((u16)l,q(n)); F[n]=f; B[f].push_back((u32)n); } } } std::vector<u32>().swap(b); } }
