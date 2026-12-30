// forward search for row 4: board x -4..4, y -4..4, bit = (y+4)*9+(x+4)
#include <cstdio>
#include <cmath>
#include <vector>
#include <unordered_set>
#include <algorithm>
typedef unsigned __int128 B; struct H{ size_t operator()(const B&b)const{ return (size_t)(b*0x9E3779B97F4A7C15ull)^(size_t)(b>>61)*0xC2B2AE3D27D4EB4Full; } };
double w[121]; int R=4,goal; struct M{int a,b,c; double d;}; std::vector<M> mv; std::unordered_set<B,H> seen; std::vector<M> path; long nodes;
bool go(B s,double T){ if(s>>goal&1) return true; if(++nodes>40000000) return false; if(!seen.insert(s).second) return false;
  for(auto&m:mv) if((s>>m.a&1)&&(s>>m.b&1)&&!(s>>m.c&1)&&T+m.d>=1-1e-9){ path.push_back(m); if(go((s^((B)1<<m.a)^((B)1<<m.b))|((B)1<<m.c),T+m.d)) return true; path.pop_back(); } return false; }

const int NX=11,X0=5,Y0=6,NY=11; int id(int x,int y){return (y+Y0)*NX+x+X0;} std::vector<std::vector<int>> lev; std::vector<double> lw; std::vector<int> cur; long tried=0; bool found=false; int N=20;
void run(){ B s=0; double T=0; for(int i:cur){ s|=(B)1<<i; T+=w[i]; } tried++; seen.clear(); nodes=0; path.clear();
  if(go(s,T)){ found=true; printf("FOUND after %ld armies, %ld positions\nARMY",tried,nodes); for(int i:cur) printf(" %d,%d",i%NX-X0,i/NX-Y0); printf("\nJUMPS"); for(auto&m:path) printf(" %d,%d>%d,%d>%d,%d",m.a%NX-X0,m.a/NX-Y0,m.b%NX-X0,m.b/NX-Y0,m.c%NX-X0,m.c/NX-Y0); printf("\n"); } }
void rec(int l,int k,double need){ if(found) return; if(k==0){ if(need<=1e-9) run(); return; } if(l>=(int)lev.size()) return; int n=lev[l].size();
  for(int take=std::min(k,n);take>=0&&!found;take--){ double mx=take*lw[l]; int r=k-take; for(int j=l+1;r>0&&j<(int)lev.size();j++){ int q=std::min(r,(int)lev[j].size()); mx+=q*lw[j]; r-=q; } if(mx<need-1e-9) break;
    std::vector<int> p(n); std::fill(p.begin(),p.begin()+take,1); do{ size_t z=cur.size(); for(int i=0;i<n;i++) if(p[i]) cur.push_back(lev[l][i]); rec(l+1,k-take,need-take*lw[l]); cur.resize(z); }while(!found&&std::prev_permutation(p.begin(),p.end())); } }
int main(){ double g=(std::sqrt(5.)-1)/2; for(int y=-Y0;y<=4;y++) for(int x=-5;x<=5;x++) w[id(x,y)]=std::pow(g,std::abs(x)+R-y); goal=id(0,4);
  int dx[4]={0,1,-1,0},dy[4]={1,0,0,-1}; for(int y=-Y0;y<=4;y++) for(int x=-5;x<=5;x++) for(int k=0;k<4;k++){ int X=x+2*dx[k],Y=y+2*dy[k]; if(std::abs(X)>5||Y>4||Y<-Y0) continue; int a=id(x,y),b=id(x+dx[k],y+dy[k]),c=id(X,Y); mv.push_back({a,b,c,w[c]-w[a]-w[b]}); }
  std::stable_sort(mv.begin(),mv.end(),[](const M&p,const M&q){ return w[p.c]>w[q.c]; });
  for(int d=0;d<=7;d++){ std::vector<int> v; for(int y=0;y>=-Y0;y--) for(int x=-5;x<=5;x++) if(std::abs(x)-y==d) v.push_back(id(x,y)); lev.push_back(v); lw.push_back(std::pow(g,4+d)); }
  for(N=18;N<=20&&!found;N++){ long t0=tried; rec(0,N,1.); printf("%d soldiers: %ld armies tried, %s\n",N,tried-t0,found?"solved":"none works"); } }
