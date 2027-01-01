// x16: everybody on Earth flips a coin, round after round. Heads = you stay, tails = you are out. Really one random bit for every person who is still in.
// g++ -O3 -march=native flip.cpp -o flip; ./flip SEED < people.txt   -> one line per round: the survivors of every country; goes on until the last one is wrong, too
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using u64=uint64_t; static u64 s[4];
static inline u64 rotl(u64 x,int k){return (x<<k)|(x>>(64-k));}
static inline u64 next(){u64 r=rotl(s[0]+s[3],23)+s[0],t=s[1]<<17; s[2]^=s[0]; s[3]^=s[1]; s[1]^=s[2]; s[0]^=s[3]; s[2]^=t; s[3]=rotl(s[3],45); return r;}   // xoshiro256++
int main(int c,char**v){
  u64 z=strtoull(v[1],0,10); for(int i=0;i<4;i++){u64 x=(z+=0x9e3779b97f4a7c15ULL); x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL; x=(x^(x>>27))*0x94d049bb133111ebULL; s[i]=x^(x>>31);}   // splitmix64
  std::vector<u64> N; u64 x; while(scanf("%lu",&x)==1) N.push_back(x);
  u64 all=0,flips=0,till=0; int one=0,rounds=0,last=0; for(u64 n:N) all+=n;
  auto out=[&](int r){ printf("%d %lu",r,all); for(u64 n:N) printf(" %lu",n); puts(""); }; out(0);
  for(int r=1;all;r++){ u64 sum=0; for(u64&n:N){ u64 k=n,h=0; flips+=n; for(;k>=64;k-=64) h+=__builtin_popcountll(next()); if(k) h+=__builtin_popcountll(next()>>(64-k)); n=h; sum+=h; } all=sum; out(r); if(all==1&&one++==0) rounds=r,till=flips; if(!all) last=r; }
  fprintf(stderr,"one person left after round %d and %lu guesses; that person was wrong in round %d\n",rounds,till,last); }
