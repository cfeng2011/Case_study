// A soft ball: an elastic skin around a fixed volume (like a water balloon). Small steps (XPBD). Obstacles: floor, a plate with a round hole (rounded rim), a press from above.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <cstring>
#include <algorithm>
using namespace std; typedef double D; struct V{D x,y,z;}; static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} static inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};} static inline V operator*(V a,D s){return{a.x*s,a.y*s,a.z*s};} static inline D dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline V cr(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
int main(int c,char**a){      // files: mesh in, frames out; then name=value
  auto P=[&](const char*n,D d){size_t l=strlen(n); for(int i=3;i<c;i++) if(!strncmp(a[i],n,l)&&a[i][l]=='=') return atof(a[i]+l+1); return d;};
  FILE*f=fopen(a[1],"rb"); int nv,nt; fread(&nv,4,1,f); fread(&nt,4,1,f); vector<float> q(3*nv); vector<int> T(3*nt); fread(q.data(),4,3*nv,f); fread(T.data(),4,3*nt,f); fclose(f);
  D R=P("R",.95),K=P("k",60),KB=P("kb",.06),G=P("g",9),H=P("hole",.66),ZP=P("zp",2.9),TH=P("th",.16),RE=P("re",.075),X0=P("x0",0),Y0=P("y0",0),Z0=P("z0",4.4),mu=P("mu",.05),muf=P("muf",.5),damp=P("damp",.6),ed=P("ed",4),Tm=P("T",3.5),hp=P("plate",1),vz=P("vz",0),pz=P("press",1e9),pv=P("pressv",0),pe=P("pressend",0),pt=P("presst",0); int fps=30,sub=(int)P("sub",40); D h=1./(fps*sub);
  vector<V> x(nv),p(nv),v(nv); for(int i=0;i<nv;i++){x[i]={q[3*i]*R+X0,q[3*i+1]*R+Y0,q[3*i+2]*R+Z0}; v[i]={0,0,vz};}
  struct E{int i,j; D l;}; vector<E> ed1,ed2; {vector<pair<pair<int,int>,int>> L; for(int t=0;t<nt;t++) for(int k=0;k<3;k++){int i=T[3*t+k],j=T[3*t+(k+1)%3],o=T[3*t+(k+2)%3]; L.push_back({{min(i,j),max(i,j)},o});} sort(L.begin(),L.end()); for(size_t i=0;i+1<L.size();i+=2){int A=L[i].first.first,B=L[i].first.second; V d=x[A]-x[B]; ed1.push_back({A,B,sqrt(dot(d,d))}); V e=x[L[i].second]-x[L[i+1].second]; ed2.push_back({L[i].second,L[i+1].second,sqrt(dot(e,e))});}}
  auto vol=[&](){D s=0; for(int t=0;t<nt;t++) s+=dot(x[T[3*t]],cr(x[T[3*t+1]],x[T[3*t+2]])); return s/6;}; D V0=vol(); D w=nv; D as=1/(K*h*h),ab=1/(max(1e-9,K*KB)*h*h); vector<V> g(nv); FILE*o=fopen(a[2],"wb"); int nf=(int)(Tm*fps)+1; fwrite(&nf,4,1,o); fwrite(&nv,4,1,o); vector<float> out(3*nv);
  for(int F=0;F<nf;F++){
    for(int i=0;i<nv;i++){out[3*i]=x[i].x; out[3*i+1]=x[i].y; out[3*i+2]=x[i].z;} fwrite(out.data(),4,3*nv,o);
    for(int s=0;s<sub;s++){ D t=(F+(D)s/sub)/fps; D top=pz-pv*max(0.,t-pt); if(top<pe) top=pe;
      for(int i=0;i<nv;i++){v[i].z-=G*h; v[i]=v[i]*(1-damp*h); p[i]=x[i]; x[i]=x[i]+v[i]*h;}
      for(auto&e:ed1){V d=x[e.i]-x[e.j]; D l=sqrt(dot(d,d))+1e-12; V dv=d*(1/l); D rel=dot((x[e.i]-p[e.i])-(x[e.j]-p[e.j]),dv); D C=l-e.l; D ga=as*ed*h; D la=-(C+ga*rel)/((1+ga)*2*w+as); V m=dv*(la*w); x[e.i]=x[e.i]+m; x[e.j]=x[e.j]-m;}
      for(auto&e:ed2){V d=x[e.i]-x[e.j]; D l=sqrt(dot(d,d))+1e-12; D la=-(l-e.l)/(2*w+ab); V m=d*(la*w/l); x[e.i]=x[e.i]+m; x[e.j]=x[e.j]-m;}
      fill(g.begin(),g.end(),V{0,0,0}); D s6=0; V ce{0,0,0}; for(auto&u:x) ce=ce+u; ce=ce*(1./nv); for(int t=0;t<nt;t++){int A=T[3*t],B=T[3*t+1],C_=T[3*t+2]; V xa=x[A]-ce,xb=x[B]-ce,xc=x[C_]-ce; V n1=cr(xb,xc),n2=cr(xc,xa),n3=cr(xa,xb); s6+=dot(xa,n1); g[A]=g[A]+n1; g[B]=g[B]+n2; g[C_]=g[C_]+n3;} D Cv=s6/6-V0,sg=0; for(auto&u:g) sg+=dot(u,u)/36*w; D lv=-Cv/(sg+1e-12); for(int i=0;i<nv;i++) x[i]=x[i]+g[i]*(lv*w/6);
      for(int i=0;i<nv;i++){ V d=x[i]-p[i];
        if(hp>0){ D r=sqrt(x[i].x*x[i].x+x[i].y*x[i].y)+1e-9; D qx=H+RE-r,qz=fabs(x[i].z-(ZP-TH/2))-(TH/2-RE); D ox=max(qx,0.),oz=max(qz,0.); D sd=sqrt(ox*ox+oz*oz)+min(max(qx,qz),0.)-RE;
          if(sd<0){ D nx,nz; if(ox>0||oz>0){D l=sqrt(ox*ox+oz*oz); nx=-ox/l; nz=oz/l;} else if(qx>qz){nx=-1;nz=0;} else {nx=0;nz=1;} if(x[i].z<ZP-TH/2) nz=-nz; V n{nx*x[i].x/r,nx*x[i].y/r,nz}; x[i]=x[i]+n*(-sd); V dt=x[i]-p[i]; V tn=dt-n*dot(dt,n); D tl=sqrt(dot(tn,tn)); if(tl>1e-12) x[i]=x[i]-tn*min(1.,mu*(-sd)/tl+mu*2*h);}}
        if(x[i].z>top){x[i].z=top; V dt=x[i]-p[i]; x[i].x-=dt.x*.3; x[i].y-=dt.y*.3;}
        if(x[i].z<0){D dp=-x[i].z; x[i].z=0; V dt=x[i]-p[i]; D tl=sqrt(dt.x*dt.x+dt.y*dt.y)+1e-12; D k=min(1.,muf*dp/tl+.02); x[i].x-=dt.x*k; x[i].y-=dt.y*k;} }
      for(int i=0;i<nv;i++) v[i]=(x[i]-p[i])*(1/h);
    } }
  fclose(o);
}
