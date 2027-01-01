// exact odds of the letter lottery: every set of letters that can still be in the machine (2^26), no dice
#include <cstdio>
#include <vector>
#include <cstdint>
#include <cmath>
using namespace std; typedef uint8_t u8; typedef uint32_t u32;
int main(int c,char**v){ int n; if(scanf("%d",&n)!=1) return 1; vector<u32> b(n); for(auto&x:b) if(scanf("%u",&x)!=1) return 1;
 const u32 Z=1u<<26; double C[27]={1}; for(int k=1;k<27;k++) C[k]=C[k-1]*(27-k)/k;
 for(int mode=0;mode<2;mode++){ vector<u8> g(Z,0),h(Z,0);
  // mode 0: T = letters still in the machine, alive = names whose letters are all in T.  mode 1: T = letters drawn, alive = names that contain all of T
  for(int i=0;i<n;i++){ g[b[i]]++; h[b[i]]^=u8(i); }
  for(int l=0;l<26;l++){ u32 L=1u<<l; for(u32 a=0;a<Z;a+=2*L) for(u32 j=0;j<L;j++){ u32 x=a+j,y=x+L; if(mode==0){ g[y]+=g[x]; h[y]^=h[x]; } else { g[x]+=g[y]; h[x]^=h[y]; } } }
  vector<double> w(n,0),len(27,0); double none=0;
  for(u32 T=0;T<Z;T++){ int m=__builtin_popcount(T); if(mode==0){ if(g[T]>1) continue; double q=0; for(int l=0;l<26;l++) if(!(T>>l&1)&&g[T|1u<<l]>1) q+=1/C[m+1]/(m+1); if(g[T]==1) w[h[T]]+=q; else none+=q; len[26-m]+=q; }
   else { if(g[T]>1||!T) continue; double q=0; for(int l=0;l<26;l++) if((T>>l&1)&&g[T^(1u<<l)]>1) q+=1/C[m-1]/(27-m); if(g[T]==1) w[h[T]]+=q; else none+=q; len[m]+=q; } }
  printf("%d %.12g",mode,none); for(double x:w) printf(" %.12g",x); printf(" |"); for(double x:len) printf(" %.6g",x); printf("\n"); } }
