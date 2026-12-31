// Paper that bends but does not stretch: points with XPBD constraints (small steps). Driven from paper.py.
// dist: keeps lengths; lin: sum of coef*point = 0 (bending 1,-2,1; twist 1,-1,-1,1; weld 1,-1); goal: pulls a point to a place; touch: points of different places keep a distance.
// g++ -O3 -march=native -shared -fPIC paper.cpp -o paper.so
#include <vector>
#include <cmath>
#include <algorithm>
#include <cstring>
#include <unordered_map>
using namespace std; typedef double D; struct V{D x,y,z;}; static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} static inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};} static inline V operator*(V a,D s){return{a.x*s,a.y*s,a.z*s};} static inline D dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
struct Dist{int a,b;D r,c;int g;}; struct Lin{int n,p[4];D k[4],c;int g;}; struct Goal{int p;V t;D c;};
struct Sim{vector<V>x,v,q;vector<D>w;vector<Dist>ds;vector<Lin>ls;vector<Goal>gs;vector<int>st,row;vector<int>len;D touch=0;int ex=4;char on[64];D fl=-1e9;long hits=0;};
extern "C"{
Sim* make(int n,const D*x,const D*w,const int*st,const int*row,int ns,const int*len){Sim*s=new Sim;for(int i=0;i<n;i++){s->x.push_back({x[3*i],x[3*i+1],x[3*i+2]});s->v.push_back({0,0,0});s->w.push_back(w[i]);s->st.push_back(st[i]);s->row.push_back(row[i]);}s->q=s->x;s->len.assign(len,len+ns);memset(s->on,1,64);return s;}
void kill(Sim*s){delete s;}
void dist(Sim*s,int n,const int*p,const D*r,D c,int g){for(int i=0;i<n;i++)s->ds.push_back({p[2*i],p[2*i+1],r[i],c,g});}
void lin(Sim*s,int n,int m,const int*p,const D*k,D c,int g){for(int i=0;i<n;i++){Lin l;l.n=m;for(int j=0;j<m;j++){l.p[j]=p[m*i+j];l.k[j]=k[j];}l.c=c;l.g=g;s->ls.push_back(l);}}
void group(Sim*s,int g,int on){s->on[g]=on;}
void goals(Sim*s,int n,const int*p,const D*t,const D*c){s->gs.clear();for(int i=0;i<n;i++)s->gs.push_back({p[i],{t[3*i],t[3*i+1],t[3*i+2]},c[i]});}
void opts(Sim*s,D touch,int ex,D floor_){s->touch=touch;s->ex=ex;s->fl=floor_;}
void strips(Sim*s,const int*st,const int*row,int ns,const int*len){for(size_t i=0;i<s->x.size();i++){s->st[i]=st[i];s->row[i]=row[i];}s->len.assign(len,len+ns);}
void push(Sim*s,const D*f){for(size_t i=0;i<s->x.size();i++)s->v[i]=s->v[i]+V{f[3*i],f[3*i+1],f[3*i+2]};}
void get(Sim*s,D*o){for(size_t i=0;i<s->x.size();i++){o[3*i]=s->x[i].x;o[3*i+1]=s->x[i].y;o[3*i+2]=s->x[i].z;}}
void set(Sim*s,const D*x){for(size_t i=0;i<s->x.size();i++){s->x[i]={x[3*i],x[3*i+1],x[3*i+2]};s->v[i]={0,0,0};}}
long step(Sim*s,D T,int sub,D damp,D gz){ int n=s->x.size();D h=T/sub,ih2=1/(h*h),kd=exp(-damp*h);auto&x=s->x;auto&w=s->w;s->hits=0;vector<int>head,next(n);
  for(int k=0;k<sub;k++){
    for(int i=0;i<n;i++)if(w[i]>0){s->v[i]=s->v[i]*kd;s->v[i].z+=gz*h;s->q[i]=x[i];x[i]=x[i]+s->v[i]*h;}else s->q[i]=x[i];
    bool back=k&1;int m=s->ds.size();
    for(int u=0;u<m;u++){auto&c=s->ds[back?m-1-u:u];if(!s->on[c.g])continue;V d=x[c.a]-x[c.b];D l=sqrt(dot(d,d))+1e-12,W=w[c.a]+w[c.b];if(W<=0)continue;D f=(l-c.r)/(W+c.c*ih2)/l;x[c.a]=x[c.a]-d*(f*w[c.a]);x[c.b]=x[c.b]+d*(f*w[c.b]);}
    m=s->ls.size();
    for(int u=0;u<m;u++){auto&c=s->ls[back?m-1-u:u];if(!s->on[c.g])continue;V e={0,0,0};D W=0;for(int j=0;j<c.n;j++){e=e+x[c.p[j]]*c.k[j];W+=w[c.p[j]]*c.k[j]*c.k[j];}if(W<=0)continue;D f=1/(W+c.c*ih2);for(int j=0;j<c.n;j++)x[c.p[j]]=x[c.p[j]]-e*(f*c.k[j]*w[c.p[j]]);}
    for(auto&g:s->gs){D W=w[g.p];if(W<=0)continue;V d=x[g.p]-g.t;x[g.p]=x[g.p]-d*(W/(W+g.c*ih2));}
    if(s->fl>-1e8)for(int i=0;i<n;i++)if(x[i].z<s->fl)x[i].z=s->fl;
    if(s->touch>0){D t=s->touch;const int H=16384;head.assign(H,-1);auto key=[&](int a,int b,int c){return((unsigned)(a*73856093)^(unsigned)(b*19349663)^(unsigned)(c*83492791))&(H-1);};auto ce=[&](D a){return(int)floor(a/t);};
      for(int i=0;i<n;i++){unsigned q=key(ce(x[i].x),ce(x[i].y),ce(x[i].z));next[i]=head[q];head[q]=i;}
      for(int i=0;i<n;i++){int a=ce(x[i].x),b=ce(x[i].y),c=ce(x[i].z);for(int A=-1;A<2;A++)for(int B=-1;B<2;B++)for(int C=-1;C<2;C++)for(int j=head[key(a+A,b+B,c+C)];j>=0;j=next[j])if(j>i){
          if(s->st[i]==s->st[j]){int L=s->len[s->st[i]],r=abs(s->row[i]-s->row[j]);if(L>0)r=min(r,L-r);if(r<=s->ex)continue;}
          V d=x[i]-x[j];D l2=dot(d,d);if(l2>=t*t||l2<1e-16)continue;D l=sqrt(l2),W=w[i]+w[j];if(W<=0)continue;D f=min(t-l,t*.12)/W/l;x[i]=x[i]+d*(f*w[i]);x[j]=x[j]-d*(f*w[j]);s->hits++;}}}
    for(int i=0;i<n;i++)if(w[i]>0)s->v[i]=(x[i]-s->q[i])*(1/h);
  } return s->hits; }
}
