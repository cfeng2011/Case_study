// 195 planets around one sun: real gravity between all of them (every pair), the bigger one eats the smaller one, volumes add up.
// sim PARAMFILE SEED0 SEEDS [LOGFILE]     g++ -O3 -march=native -ffast-math -o sim sim.cpp
// PARAMFILE: lines "key value", then "masses n" and n numbers (they are scaled to the sum 1)
// Output: E = one event (time, eater, eaten, kind 0 eaten 1 burned 2 lost in space, masses, left), R = one run, S = all runs together (planet, wins, sum of the places)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <map>
#include <string>
#include <algorithm>
#include <cstring>
using namespace std; typedef double D;
struct Ev{D t; int a,b,kind; D ma,mb; int left;};
const int MX=256; alignas(64) static D x[MX],y[MX],vx[MX],vy[MX],m[MX],r[MX],ax[MX],ay[MX]; static int id[MX];      // the living ones stand without gaps
int main(int c,char**v){
  map<string,D> P; vector<D> M; { FILE*f=fopen(v[1],"r"); char k[64]; while(fscanf(f,"%63s",k)==1){ D q; if(fscanf(f,"%lf",&q)!=1) return 1; if(!strcmp(k,"masses")){ M.resize((int)q); for(auto&z:M) if(fscanf(f,"%lf",&z)!=1) return 1; } else P[k]=q; } fclose(f); }
  auto g=[&](const char*k,D d){ return P.count(k)?P[k]:d; };
  const int n=M.size(); D S=0; for(D q:M) S+=q; for(D&q:M) q/=S;
  const D GM=g("GM",3.2e7), eps=g("eps",.15), Rf=g("Rf",150), rmin=g("rmin",4.5), a0=g("a0",170), a1=g("a1",900), e0=g("e0",.02), tau=g("tau",140), ramp=g("ramp",60), Tm=g("Tmax",260), out=g("out",2600), rs0=g("rs",70), bite=g("bite",.55), t0=g("t0",8), s2=g("soft",6)*g("soft",6), G=GM*eps; const int HZ=240, LOG=2; const D dt=1./HZ;
  const int s0=atoi(v[2]), ns=atoi(v[3]); FILE*lf=c>4?fopen(v[4],"wb"):nullptr; vector<long> wins(n,0), place(n,0);
  auto rad=[&](D q){ return max(rmin,Rf*cbrt(q)); };
  for(int s=s0;s<s0+ns;s++){
    mt19937_64 rg(s*7919ull+13); uniform_real_distribution<D> U(0,1); vector<Ev> E; int k=n;
    vector<int> o(n); for(int i=0;i<n;i++) o[i]=i; stable_sort(o.begin(),o.end(),[&](int a,int b){return M[a]>M[b];});      // places: big ones first, no two touch
    for(int q=0;q<n;q++){ id[q]=o[q]; m[q]=M[o[q]]; r[q]=rad(m[q]); for(int tr=0;;tr++){ D a=sqrt(a0*a0+(a1*a1-a0*a0)*U(rg)), w=2*M_PI*U(rg); x[q]=a*cos(w); y[q]=a*sin(w); bool ok=a-r[q]>a0*.8; for(int p=0;p<q&&ok;p++) if(hypot(x[q]-x[p],y[q]-y[p])<(r[q]+r[p])*1.25+(tr<4000?6:0)) ok=false; if(ok||tr>20000) break; }
      D a=hypot(x[q],y[q]), ve=sqrt(GM/a), h=e0*(2*U(rg)-1), l=e0*(2*U(rg)-1); vx[q]=-y[q]/a*ve*(1+h)+x[q]/a*ve*l; vy[q]=x[q]/a*ve*(1+h)+y[q]/a*ve*l; }
    D t=0; long step=0;
    auto die=[&](int q){ k--; if(q!=k){ x[q]=x[k]; y[q]=y[k]; vx[q]=vx[k]; vy[q]=vy[k]; m[q]=m[k]; r[q]=r[k]; ax[q]=ax[k]; ay[q]=ay[k]; id[q]=id[k]; } };
    auto force=[&](){ for(int i=0;i<k;i++){ const D X=x[i],Y=y[i]; D AX=0,AY=0;
        #pragma omp simd reduction(+:AX,AY)
        for(int j=0;j<k;j++){ D dx=x[j]-X,dy=y[j]-Y,d2=dx*dx+dy*dy+s2,q=G*m[j]/(d2*sqrt(d2)); AX+=q*dx; AY+=q*dy; }
        D d2=X*X+Y*Y,q=GM/(d2*sqrt(d2)); ax[i]=AX-q*X; ay[i]=AY-q*Y; } };
    auto move=[&](D f){ for(int i=0;i<k;i++){ vx[i]=(vx[i]+ax[i]*dt/2)*f; vy[i]=(vy[i]+ay[i]*dt/2)*f; x[i]+=vx[i]*dt; y[i]+=vy[i]*dt; } force(); for(int i=0;i<k;i++){ vx[i]+=ax[i]*dt/2; vy[i]+=ay[i]*dt/2; } };
    auto log=[&](){ static vector<float> f; f.assign(1+4*n,-1.f); f[0]=t; for(int i=0;i<k;i++){ float*q=&f[1+4*id[i]]; q[0]=x[i]; q[1]=y[i]; q[2]=r[i]; q[3]=m[i]; } fwrite(f.data(),4,f.size(),lf); };
    force();
    while(t<Tm&&k>1){
      if(lf&&step%LOG==0) log();
      D z=(t<t0?0:1)/tau*(1+(t/ramp)*(t/ramp)); move(1-z*dt); t+=dt; step++; if(step%LOG) continue;
      for(bool again=true;again&&k>1;){ again=false; for(int i=0;i<k&&!again;i++){ const D X=x[i],Y=y[i],R=r[i]; int hit=0;
            #pragma omp simd reduction(+:hit)
            for(int j=i+1;j<k;j++){ D dx=x[j]-X,dy=y[j]-Y,a=max(R,r[j])+bite*min(R,r[j]); hit+=dx*dx+dy*dy<a*a; }
            if(!hit) continue;
            for(int j=i+1;j<k;j++){ D dx=x[j]-X,dy=y[j]-Y,d=max(R,r[j])+bite*min(R,r[j]); if(dx*dx+dy*dy>=d*d) continue;
              int a=i,b=j; if(m[j]>m[i]*(1+1e-9)) swap(a,b); else if(fabs(m[i]-m[j])<=1e-9*m[i]){ D wi=(x[i]*vy[i]-y[i]*vx[i])/(x[i]*x[i]+y[i]*y[i]), wj=(x[j]*vy[j]-y[j]*vx[j])/(x[j]*x[j]+y[j]*y[j]); if(wj>wi) swap(a,b); }      // same size: the one that catches up bites
              D mm=m[a]+m[b]; E.push_back({t,id[a],id[b],0,m[a],m[b],k-1}); place[id[b]]+=k; vx[a]=(vx[a]*m[a]+vx[b]*m[b])/mm; vy[a]=(vy[a]*m[a]+vy[b]*m[b])/mm; x[a]=(x[a]*m[a]+x[b]*m[b])/mm; y[a]=(y[a]*m[a]+y[b]*m[b])/mm; m[a]=mm; r[a]=rad(mm); die(b); again=true; break; } } }
      for(int i=0;i<k&&k>1;i++){ D d=hypot(x[i],y[i]); int w=d<rs0+.2*r[i]?1:d>out?2:0; if(w){ E.push_back({t,-1,id[i],w,0,m[i],k-1}); place[id[i]]+=k; die(i); i--; } }
    }
    int w=0; for(int i=1;i<k;i++) if(m[i]>m[w]) w=i; const int W=id[w]; const D mw=m[w]; wins[W]++; place[W]+=1;
    if(lf){ for(int q=0;q<HZ/LOG*6;q++){ log(); for(int z=0;z<LOG;z++){ move(1); t+=dt; } } fclose(lf); for(auto&e:E) printf("E %.4f %d %d %d %.7g %.7g %d\n",e.t,e.a,e.b,e.kind,e.ma,e.mb,e.left); }
    D tt[7]={-1,-1,-1,-1,-1,-1,-1}; int L[7]={100,50,20,10,5,3,2}, burned=0,lost=0,lead=0; D last=0; for(auto&e:E){ for(int q=0;q<7;q++) if(e.left<=L[q]&&tt[q]<0) tt[q]=e.t; burned+=e.kind==1; lost+=e.kind==2; }
    { vector<D> mm=M; vector<int> a2(n,1); int best=o[0]; for(auto&e:E){ if(e.kind==0) mm[e.a]+=mm[e.b]; a2[e.b]=0; if(e.b!=best&&(e.kind||mm[e.a]<=mm[best]+1e-12)) continue; int b2=-1; for(int i=0;i<n;i++) if(a2[i]&&(b2<0||mm[i]>mm[b2]+1e-12)) b2=i; if(b2!=best){ lead++; best=b2; last=e.t; } } }
    Ev z=E.empty()?Ev{0,0,0,0,0,0,n}:E.back(); printf("R %d %d %d %.2f %d %d %.4f %.1f %.1f %.1f %.1f %.1f %.1f %.1f %d %.3f %.1f\n",s,W,k,t-(lf?6:0),burned,lost,mw,tt[0],tt[1],tt[2],tt[3],tt[4],tt[5],tt[6],lead,z.kind==0&&z.ma>0?z.mb/z.ma:0.,last);
  }
  for(int i=0;i<n;i++) printf("S %d %ld %ld\n",i,wins[i],place[i]);
}
