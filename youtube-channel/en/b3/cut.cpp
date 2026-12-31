// One cut, two pieces: which shapes made of squares turn into a full rectangle? Piece A stays, piece B is turned by r*90 degrees and shifted.
#include <cstdio>
#include <cstring>
#include <vector>
#include <string>
#include <cmath>
#include <map>
using namespace std; typedef vector<string> G; const int N=40,O=12;
struct Sol{int r,dx,dy,ox,oy,per; G pic;};
static bool conn(const vector<int>&g,int cnt){ static int st[N*N]; static char seen[N*N]; memset(seen,0,sizeof seen); int s=-1; for(int i=0;i<N*N;i++) if(g[i]){s=i;break;} if(s<0) return false; int n=0,k=0; st[n++]=s; seen[s]=1; while(n){int i=st[--n];k++; for(int d:{1,-1,N,-N}){int j=i+d; if(j>=0&&j<N*N&&g[j]&&!seen[j]){seen[j]=1;st[n++]=j;}}} return k==cnt; }
vector<Sol> solve(const G&p,int W,int H,bool turn=true){
  int h=p.size(),w=p[0].size(),n=0; vector<int> src(N*N,0); for(int y=0;y<h;y++) for(int x=0;x<w;x++) if(p[y][x]!='.'){src[(y+O)*N+x+O]=1;n++;}
  vector<Sol> out; if(n!=W*H) return out; vector<int> B(N*N),A(N*N),T(N*N); int st[4*N*N];
  for(int oy=O-3;oy<=O+h-H+3;oy++) for(int ox=O-3;ox<=O+w-W+3;ox++) for(int r=0;r<(turn?4:1);r++) for(int dy=-2*O;dy<=2*N;dy++) for(int dx=-2*O;dx<=2*N;dx++){
    if(!r&&!dx&&!dy) continue; if(!r&&(abs(dx)>6||abs(dy)>6)) continue;
    auto f=[&](int x,int y,int&a,int&b){ if(r==0){a=x;b=y;} else if(r==1){a=-y;b=x;} else if(r==2){a=-x;b=-y;} else {a=y;b=-x;} a+=dx;b+=dy; };
    auto g=[&](int a,int b,int&x,int&y){ a-=dx;b-=dy; if(r==0){x=a;y=b;} else if(r==1){x=b;y=-a;} else if(r==2){x=-a;y=-b;} else {x=-b;y=a;} };
    auto inR=[&](int x,int y){return x>=ox&&x<ox+W&&y>=oy&&y<oy+H;}; auto inS=[&](int x,int y){return x>=0&&y>=0&&x<N&&y<N&&src[y*N+x];};
    int k=0; bool ok=true; fill(B.begin(),B.end(),0); int nb=0;
    for(int y=O;y<O+h&&ok;y++) for(int x=O;x<O+w;x++) if(inS(x,y)&&!inR(x,y)) st[k++]=y*N+x;
    for(int y=oy;y<oy+H&&ok;y++) for(int x=ox;x<ox+W;x++) if(!inS(x,y)){int a,b; g(x,y,a,b); if(!inS(a,b)){ok=false;break;} st[k++]=b*N+a;}
    while(k&&ok){int i=st[--k]; if(B[i]) continue; int x=i%N,y=i/N,a,b; f(x,y,a,b); if(!inR(a,b)){ok=false;break;} B[i]=1; nb++; if(inS(a,b)) st[k++]=b*N+a;}
    if(!ok||nb==0||nb==n) continue; int na=n-nb; for(int i=0;i<N*N;i++) A[i]=src[i]&&!B[i]; if(!conn(A,na)||!conn(B,nb)) continue;
    int per=0; for(int i=0;i<N*N;i++) if(A[i]) for(int d:{1,-1,N,-N}) if(B[i+d]) per++;
    G q=p; for(int y=0;y<h;y++) for(int x=0;x<w;x++) if(p[y][x]!='.') q[y][x]=B[(y+O)*N+x+O]?'B':'a'; out.push_back({r,dx,dy,ox-O,oy-O,per,q}); }
  return out; }
void print(const char*t,const G&p,int W,int H,vector<Sol>&v,int most=2){ for(size_t i=0;i<v.size()&&(int)i<most;i++){ printf("%s -> %dx%d  turn %d shift %d,%d cut %d\n",t,W,H,v[i].r*90,v[i].dx-(v[i].r?0:0),v[i].dy,v[i].per); for(auto&l:v[i].pic) printf("   %s\n",l.c_str()); } fflush(stdout); }
int main(int c,char**a){
  if(c>1&&string(a[1])=="holes"){
    for(int w=5;w<=14;w++) for(int h=4;h<=min(w,12);h++) for(int x=1;x<w-1;x++) for(int y=1;y<h-1;y++){ int n=w*h-x*y,s=lround(sqrt(n)); if(s*s!=n||x*y>.3*w*h||s<4) continue;
      for(int hx=1;hx<=(w-x)/2;hx++) for(int hy=1;hy<=(h-y)/2;hy++){ G p(h,string(w,'#')); for(int j=0;j<y;j++) for(int i=0;i<x;i++) p[hy+j][hx+i]='.'; auto v=solve(p,s,s); char t[99]; sprintf(t,"%dx%d hole %dx%d at %d,%d",w,h,x,y,hx,hy); if(v.size()){ size_t b=0; for(size_t i=0;i<v.size();i++) if(v[i].per<v[b].per) b=i; vector<Sol> o{v[b]}; print(t,p,s,s,o,1);} } }
  } else { // shapes from stdin: name line, rows, empty line
    char l[200]; string name; G p; auto run=[&](){ if(p.empty()) return; size_t m=0; for(auto&s:p) m=max(m,s.size()); int n=0; for(auto&s:p){s.resize(m,'.'); for(char ch:s) n+=ch!='.';} for(int H=2;H*H<=n;H++) if(n%H==0){ for(int k=0;k<2;k++){ int W=k?H:n/H,h=k?n/H:H; if(k&&W==h) continue; auto v=solve(p,W,h); if(v.size()) print((name+" ("+to_string(n)+")").c_str(),p,W,h,v,2);} } };
    while(fgets(l,200,stdin)){ string s=l; while(s.size()&&(s.back()=='\n'||s.back()==' ')) s.pop_back(); if(s.empty()){run();p.clear();name="";} else if(name.empty()) name=s; else p.push_back(s);} run(); }
}
