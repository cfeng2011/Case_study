// x12: split the world into two teams of 97 countries with the same number of people (the total is odd: one person more on one side) and the same land (less than half a km2 of difference).
// in: units: name count people area(1/100 km2), signed for pairs that have to be apart; out: +1/-1 for every unit.   split UNITS SEED N > OUT
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
#include <algorithm>
#include <random>
#include <cstdint>
using namespace std; typedef int64_t L; struct U{ char n[64]; L c,p,a; int s; }; struct K{ L p; int c; uint32_t m; L a; };
int main(int argc,char**v){ FILE*f=fopen(v[1],"r"); vector<U> u; U x; long long c,p,a; while(fscanf(f,"%63s %lld %lld %lld",x.n,&c,&p,&a)==4){ x.c=c; x.p=p; x.a=a; x.s=1; u.push_back(x);} fclose(f); int n=u.size(), G=atoi(v[3]); mt19937_64 g(atoi(v[2]));
 vector<int> sm; for(int i=0;i<n;i++) if(llabs(u[i].c)==1&&u[i].p<14000000&&u[i].p>300000&&u[i].a<40000000) sm.push_back(i); fprintf(stderr,"%d units, %d small ones\n",n,(int)sm.size());
 for(int tr=0;tr<400;tr++){ shuffle(sm.begin(),sm.end(),g); vector<char> in(n,0); for(int i=0;i<2*G;i++) in[sm[i]]=1; vector<int> R; for(int i=0;i<n;i++) if(!in[i]) R.push_back(i);
  for(int i:R) u[i].s=(g()&1)?1:-1; L C=0,Pp=0,A=0; for(int i:R){ C+=u[i].s*u[i].c; Pp+=u[i].s*u[i].p; A+=u[i].s*u[i].a; } auto cost=[&](L c,L p,L a){ return fabs((double)c)/3+fabs((double)p)/2.0e7+fabs((double)a)/4.0e7; };
  double best=cost(C,Pp,A),T=3; for(int k=0;k<400000;k++){ int i=R[g()%R.size()],j=R[g()%R.size()]; bool two=(g()&1)&&i!=j; L c2=C-2*u[i].s*u[i].c,p2=Pp-2*u[i].s*u[i].p,a2=A-2*u[i].s*u[i].a; if(two){ c2-=2*u[j].s*u[j].c; p2-=2*u[j].s*u[j].p; a2-=2*u[j].s*u[j].a; } double q=cost(c2,p2,a2); T=3*pow(.01,k/400000.); if(q<best||exp((best-q)/T)*1e9>g()%1000000000){ best=q; C=c2; Pp=p2; A=a2; u[i].s*=-1; if(two) u[j].s*=-1; } }
  if(best>2.5) continue;
  auto half=[&](int o,vector<K>&q){ q.resize(1u<<G); for(uint32_t m=0;m<(1u<<G);m++){ if(!m){ K k{0,0,0,0}; for(int i=0;i<G;i++){ auto&w=u[sm[o+i]]; k.p-=w.p; k.c-=w.c; k.a-=w.a; } q[0]=k; } else { int b=__builtin_ctz(m); auto&w=u[sm[o+b]]; K k=q[m&(m-1)]; k.p+=2*w.p; k.c+=2*w.c; k.a+=2*w.a; k.m=m; q[m]=k; } } };
  vector<K> q1,q2; half(0,q1); half(G,q2); auto lt=[](const K&a,const K&b){ return a.p<b.p; }; sort(q1.begin(),q1.end(),lt); sort(q2.begin(),q2.end(),lt); long hits=0; size_t j=q1.size(); 
  for(auto&k:q2){ L lo=-Pp-k.p-1; while(j>0&&q1[j-1].p>=lo) j--; for(size_t i=j;i<q1.size()&&q1[i].p<=lo+2;i++){ hits++; if(C+k.c+q1[i].c!=0) continue; L a=A+k.a+q1[i].a; if(llabs(a)<50){ for(int b=0;b<G;b++){ u[sm[b]].s=(q1[i].m>>b&1)?1:-1; u[sm[G+b]].s=(k.m>>b&1)?1:-1; } L c0=0,p0=0,a0=0; for(auto&w:u){ c0+=w.s*w.c; p0+=w.s*w.p; a0+=w.s*w.a; } fprintf(stderr,"found: count %lld people %lld area %lld /100, try %d\n",(long long)c0,(long long)p0,(long long)a0,tr); for(auto&w:u) printf("%s %d\n",w.n,w.s); return 0; } } }
  fprintf(stderr,"try %d rest %lld %lld %lld same people %ld\n",tr,(long long)C,(long long)Pp,(long long)A,hits); } return 1; }
