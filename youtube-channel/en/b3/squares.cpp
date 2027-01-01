// Packs n unit squares into the smallest square box it can find: basin hopping on the overlap energy.  ./squares N START_SIDE TARGET SEED SECONDS
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <chrono>
#include <algorithm>
using namespace std; typedef double D; typedef vector<D> V;
static int N; static D SD;
static D energy(const V&x,V*g){
    D E=0; if(g) fill(g->begin(),g->end(),0.);
    static thread_local vector<D> c,s; c.resize(N); s.resize(N); for(int i=0;i<N;i++){c[i]=cos(x[3*i+2]);s[i]=sin(x[3*i+2]);}
    for(int i=0;i<N;i++){ D h=.5*(fabs(c[i])+fabs(s[i])), dh=.5*(-copysign(1.,c[i])*s[i]+copysign(1.,s[i])*c[i]);
        for(int k=0;k<2;k++){ D p=x[3*i+k]; D lo=h-p, hi=p+h-SD; if(lo>0){E+=lo*lo; if(g){(*g)[3*i+k]-=2*lo;(*g)[3*i+2]+=2*lo*dh;}} if(hi>0){E+=hi*hi; if(g){(*g)[3*i+k]+=2*hi;(*g)[3*i+2]+=2*hi*dh;}} } }
    for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){ D dx=x[3*j]-x[3*i],dy=x[3*j+1]-x[3*i+1]; if(dx*dx+dy*dy>=2.) continue;
        D co=c[i]*c[j]+s[i]*s[j], si=s[j]*c[i]-c[j]*s[i], r=.5+.5*(fabs(co)+fabs(si)); D best=-1e9; int ax=0; D pr=0;      // half widths along an axis of i or j are the same: r depends on the relative angle only
        D P[4]={dx*c[i]+dy*s[i],-dx*s[i]+dy*c[i],dx*c[j]+dy*s[j],-dx*s[j]+dy*c[j]}; for(int k=0;k<4;k++){D q=fabs(P[k])-r; if(q>best){best=q;ax=k;pr=P[k];}} if(best>=0) continue;
        E+=best*best; if(!g) continue; D f=2*best, sg=pr>=0?1.:-1.; int o=ax<2?i:j; D ux,uy; if(ax%2==0){ux=c[o];uy=s[o];}else{ux=-s[o];uy=c[o];}
        // d best = sg*(d(dx)*ux+d(dy)*uy) + sg*(rotation of the axis) - dr
        (*g)[3*j]+=f*sg*ux; (*g)[3*j+1]+=f*sg*uy; (*g)[3*i]-=f*sg*ux; (*g)[3*i+1]-=f*sg*uy; D dax=(ax%2==0)?(-dx*s[o]+dy*c[o]):(-dx*c[o]-dy*s[o]); (*g)[3*o+2]+=f*sg*dax;
        D dr=.5*(-copysign(1.,co)*si+copysign(1.,si)*co); (*g)[3*j+2]-=f*dr; (*g)[3*i+2]+=f*dr; }
    return E; }
static D lbfgs(V&x,int it,D tol=1e-22){
    int n=x.size(); const int m=12; vector<V> S,Y; vector<D> R; V g(n),q,xn(n),gn(n); D E=energy(x,&g);
    for(int k=0;k<it&&E>tol;k++){ q=g; vector<D> a(S.size()); for(int i=(int)S.size()-1;i>=0;i--){D z=0;for(int t=0;t<n;t++)z+=S[i][t]*q[t]; a[i]=z*R[i]; for(int t=0;t<n;t++)q[t]-=a[i]*Y[i][t];}
        if(!S.empty()){D yy=0,sy=0; auto&s=S.back();auto&y=Y.back(); for(int t=0;t<n;t++){yy+=y[t]*y[t];sy+=s[t]*y[t];} for(auto&z:q)z*=sy/yy;} else for(auto&z:q)z*=.25;
        for(size_t i=0;i<S.size();i++){D z=0;for(int t=0;t<n;t++)z+=Y[i][t]*q[t]; z*=R[i]; for(int t=0;t<n;t++)q[t]+=S[i][t]*(a[i]-z);}
        D gd=0,mx=0; for(int t=0;t<n;t++){gd+=g[t]*q[t];mx=max(mx,fabs(q[t]));} if(gd<=0){S.clear();Y.clear();R.clear();q=g;for(auto&z:q)z*=.25;gd=0;mx=0;for(int t=0;t<n;t++){gd+=g[t]*q[t];mx=max(mx,fabs(q[t]));} if(gd<1e-30)break;}
        D st=min(1.,.25/mx),En=0; int tr=0; for(;tr<25;tr++){for(int t=0;t<n;t++)xn[t]=x[t]-st*q[t]; En=energy(xn,&gn); if(En<=E-1e-4*st*gd)break; st*=.5;} if(tr==25){ if(S.empty())break; S.clear();Y.clear();R.clear(); continue; }
        V s(n),y(n); D sy=0; for(int t=0;t<n;t++){s[t]=xn[t]-x[t];y[t]=gn[t]-g[t];sy+=s[t]*y[t];} if(sy>1e-18){S.push_back(s);Y.push_back(y);R.push_back(1/sy); if((int)S.size()>m){S.erase(S.begin());Y.erase(Y.begin());R.erase(R.begin());}}
        D dE=E-En; x=xn;g=gn;E=En; if(dE<1e-9*E&&k>40)break; }
    return E; }
int main(int c,char**v){ N=atoi(v[1]); D side=atof(v[2]),target=atof(v[3]); mt19937_64 rg(atoi(v[4])); D sec=atof(v[5]); auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<D>(chrono::steady_clock::now()-t0).count();}; uniform_real_distribution<D> U(0,1); normal_distribution<D> G(0,1); V best; D bs=1e9; long starts=0,hops=0;
    SD=side; while(el()<sec){ starts++; V x(3*N); for(int i=0;i<N;i++){x[3*i]=.5+U(rg)*(SD-1);x[3*i+1]=.5+U(rg)*(SD-1);x[3*i+2]=U(rg)<.5?0:U(rg)*M_PI/2;} D E=lbfgs(x,250);
        for(int h=0;h<220&&E>1e-16&&el()<sec;h++){ hops++; V y=x; D u=U(rg); if(u<.35){ // throw one or two squares somewhere else
                int k=1+(U(rg)<.3); while(k--){int i=rg()%N; y[3*i]=.5+U(rg)*(SD-1);y[3*i+1]=.5+U(rg)*(SD-1);y[3*i+2]=U(rg)<.5?0:U(rg)*M_PI/2;} } else if(u<.8){ D px=U(rg)*SD,py=U(rg)*SD; for(int i=0;i<N;i++) if(hypot(y[3*i]-px,y[3*i+1]-py)<1.5){y[3*i]+=.22*G(rg);y[3*i+1]+=.22*G(rg);y[3*i+2]+=.35*G(rg);} } else for(auto&z:y)z+=.05*G(rg);
            D F=lbfgs(y,250); if(F<E||U(rg)<exp((E-F)/(.02*E+1e-9))){x=y;E=F;} }
        if(E<=1e-16){ // found one for this side: press the box together as far as it goes
            D s=SD,step=.01; V z=x; while(step>2e-8){ D o=SD; SD=s-step; V w=z; for(int i=0;i<N;i++){w[3*i]*=SD/o;w[3*i+1]*=SD/o;} D F=lbfgs(w,4000,1e-24); if(F>1e-19) for(int r=0;r<6&&F>1e-19;r++){V q=z; for(auto&a:q)a+=.002*G(rg); F=lbfgs(q,4000,1e-24); w=q;} if(F<=1e-19){s=SD;z=w;} else {SD=s;step*=.5;} }
            if(s<bs-1e-7){bs=s;best=z;printf("side %.7f after %.0f s, start %ld\n",s,el(),starts);fflush(stdout); FILE*f=fopen(v[6],"w"); fprintf(f,"%.9f\n",s); for(int i=0;i<N;i++)fprintf(f,"%.9f %.9f %.9f\n",z[3*i],z[3*i+1],z[3*i+2]); fclose(f);} if(bs<=target)break; SD=min(side,bs-1e-3); } }
    printf("best %.7f, %ld starts, %ld hops, %.0f s\n",bs,starts,hops,el()); }
