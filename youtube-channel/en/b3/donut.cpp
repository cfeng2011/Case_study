// Three planes through a donut (solid torus, R=1): which cuts give 13 pieces, with the smallest piece as big as possible? Pieces are counted on a grid by flood fill.
// 13 = 2+2+2 (every cut face has two parts) + 6 (every line where two cuts meet runs through the dough twice) + 1 (all three meet in one point inside the dough): Euler's formula. The search keeps these three facts and makes the smallest piece as big as it can.
// g++ -O3 -march=native donut.cpp -o donut; ./donut SEED r SECONDS
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
#include <chrono>
using namespace std; double R=1,r=.55;
struct Grid{int n,m;double h;vector<char> in;vector<float>x,z;int cells=0; Grid(int n_):n(n_){h=2*(R+r)*1.02/(n-1);m=int(2*r*1.04/h)+1;in.assign(n*n*m,0);for(int i=0;i<n;i++)x.push_back(-(R+r)*1.02+i*h);for(int k=0;k<m;k++)z.push_back(-(m-1)*h/2+k*h);
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int k=0;k<m;k++){double q=hypot(x[i],x[j])-R;if(q*q+z[k]*z[k]<r*r){in[(i*n+j)*m+k]=1;cells++;}}}};
struct P{double a[3][4];};
vector<double> parts(const Grid&g,const P&p){ static vector<signed char>L; static vector<int>st; int N=g.n*g.n*g.m; L.assign(N,-1);
  for(int i=0;i<g.n;i++)for(int j=0;j<g.n;j++)for(int k=0;k<g.m;k++){int c=(i*g.n+j)*g.m+k;if(!g.in[c])continue;int q=0;for(int s=0;s<3;s++)if(p.a[s][0]*g.x[i]+p.a[s][1]*g.x[j]+p.a[s][2]*g.z[k]>p.a[s][3])q|=1<<s;L[c]=q;}
  vector<double>o; int D[3]={g.n*g.m,g.m,1}; 
  for(int c=0;c<N;c++)if(L[c]>=0){int q=L[c],n=0;st.clear();st.push_back(c);L[c]=-1;while(st.size()){int a=st.back();st.pop_back();n++;for(int d:D)for(int s:{-d,d}){int b=a+s;if(b>=0&&b<N&&L[b]==q){L[b]=-1;st.push_back(b);}}}o.push_back(double(n)/g.cells);}
  sort(o.rbegin(),o.rend());return o;}
typedef double V3[3]; static double dot(const double*a,const double*b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];} static void cross(const double*a,const double*b,double*o){o[0]=a[1]*b[2]-a[2]*b[1];o[1]=a[2]*b[0]-a[0]*b[2];o[2]=a[0]*b[1]-a[1]*b[0];}
bool in(const double*p){double q=hypot(p[0],p[1])-R;return q*q+p[2]*p[2]<r*r;}
int comps(const double*a){ const int n=56; double u[3],v[3],t[3]={fabs(a[2])<.9?0.:1.,0,fabs(a[2])<.9?1.:0.}; cross(a,t,u);double l=sqrt(dot(u,u));for(double&x:u)x/=l;cross(a,u,v);static char g[n][n];double h=2*(R+r)*1.02/(n-1);for(int i=0;i<n;i++)for(int j=0;j<n;j++){double p[3];for(int k=0;k<3;k++)p[k]=a[3]*a[k]+(-(R+r)*1.02+i*h)*u[k]+(-(R+r)*1.02+j*h)*v[k];g[i][j]=in(p);}
  int c=0;vector<int>st;for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(g[i][j]==1){int m=0;st.push_back(i*n+j);g[i][j]=2;while(st.size()){int q=st.back();st.pop_back();m++;int x=q/n,y=q%n;int X[4]={x-1,x+1,x,x},Y[4]={y,y,y-1,y+1};for(int k=0;k<4;k++)if(X[k]>=0&&Y[k]>=0&&X[k]<n&&Y[k]<n&&g[X[k]][Y[k]]==1){g[X[k]][Y[k]]=2;st.push_back(X[k]*n+Y[k]);}}if(m>6)c++;}return c;}
bool good(const P&p){ // the three facts
  double A[3][3],b[3];for(int s=0;s<3;s++){for(int k=0;k<3;k++)A[s][k]=p.a[s][k];b[s]=p.a[s][3];} V3 c12,c20,c01;cross(A[1],A[2],c12);cross(A[2],A[0],c20);cross(A[0],A[1],c01);double D=dot(A[0],c12);if(fabs(D)<1e-6)return false;double x[3];for(int k=0;k<3;k++)x[k]=(b[0]*c12[k]+b[1]*c20[k]+b[2]*c01[k])/D;if(!in(x))return false;
  const double*Ls[3]={c12,c20,c01};for(auto d:Ls){double l=sqrt(dot(d,d));int seg=0;bool was=false;for(int i=-420;i<=420;i++){double q[3];for(int k=0;k<3;k++)q[k]=x[k]+d[k]/l*i*.0085;bool w=in(q);if(w&&!was)seg++;was=w;}if(seg!=2)return false;}
  for(int s=0;s<3;s++)if(comps(p.a[s])!=2)return false;return true;}
// the 13 volumes without flood fill: left of x=0 all 8 sign patterns, right of it 7, and the two patterns that contain the top and the bottom of the ring run from left to right
double least(const Grid&g,const P&p){ double v[2][8]={{0}};auto sg=[&](double x,double y,double z){int q=0;for(int s=0;s<3;s++)if(p.a[s][0]*x+p.a[s][1]*y+p.a[s][2]*z>p.a[s][3])q|=1<<s;return q;};int T=sg(0,R,0),B=sg(0,-R,0);if(T==B)return 0;
  for(int i=0;i<g.n;i++){auto*w=v[g.x[i]>0];for(int j=0;j<g.n;j++){float a[3],b[3];for(int s=0;s<3;s++){a[s]=p.a[s][0]*g.x[i]+p.a[s][1]*g.x[j]-p.a[s][3];b[s]=p.a[s][2];}const char*I=&g.in[(i*g.n+j)*g.m];for(int k=0;k<g.m;k++)if(I[k])w[(a[0]+b[0]*g.z[k]>0)|((a[1]+b[1]*g.z[k]>0)<<1)|((a[2]+b[2]*g.z[k]>0)<<2)]++;}}
  vector<double>l,q;for(int s=0;s<8;s++)if(s!=T&&s!=B){l.push_back(v[0][s]);q.push_back(v[1][s]);}sort(l.begin(),l.end());sort(q.begin(),q.end());return max(min(l[0],q[1]),min(q[0],l[1]))/g.cells;}
int main(int c,char**a){ mt19937 g(atoi(a[1]));r=atof(a[2]);double T=atof(a[3]);uniform_real_distribution<double>U(-1,1);normal_distribution<double>N(0,1);Grid A(72),F(128),B(200);auto t0=chrono::steady_clock::now();auto now=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};double best=0;P bp;long ev=0;int starts=0;double cr=asin(r/R)/M_PI;
  while(now()<T){P p;bool ok=false;for(int z=0;z<4000&&!ok&&now()<T;z++){double ps[3]={M_PI*(cr+.06+.06*U(g)),M_PI*(.5+.06*U(g)),M_PI*(1-cr-.06+.06*U(g))},Q0[3]={-1+.4*r*U(g),.4*U(g),.3*r*U(g)},e=r/4;for(int s=0;s<3;s++){double d[3]={1,0,0},w[3]={0,cos(ps[s]),sin(ps[s])},n[3];cross(d,w,n);n[0]=e*(1+.5*U(g))*(s==1?-1:1)*(z&1?1:-1);double l=sqrt(dot(n,n));for(int k=0;k<3;k++)p.a[s][k]=n[k]/l;p.a[s][3]=dot(p.a[s],Q0);}ok=good(p);}
    if(!ok)continue;starts++;double v=least(A,p),st=.06;int bad=0;const Grid*G=&A;
    while(now()<T){if(bad>160){if(G==&A){G=&F;v=least(F,p);bad=0;st=.012;}else break;}P q=p;int s=g()%3;for(int k=0;k<4;k++)q.a[s][k]+=N(g)*st;double l=sqrt(dot(q.a[s],q.a[s]));for(int k=0;k<3;k++)q.a[s][k]/=l;double w=least(*G,q);ev++;if(w>=v&&good(q)){if(w>v*1.0005)bad=0;v=w;p=q;}else{bad++;st=max(.002,st*.98);}}
    if(v>best){best=v;bp=p;printf("%.1fs smallest %.3f%%\n",now(),100*v);fflush(stdout);}}
  printf("%ld tries, %d starts\n",ev,starts);for(int s=0;s<3;s++)printf("[%.4f,%.4f,%.4f,%.4f],",bp.a[s][0],bp.a[s][1],bp.a[s][2],bp.a[s][3]);puts("");auto f=parts(B,bp);printf("fine grid: ");for(double x:f)if(x>.0001)printf("%.2f ",100*x);puts("");}
