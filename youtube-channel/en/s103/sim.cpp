// A hanging slinky is let go: n masses on springs, closed turns stick together. Stretch 1 m, mass and stiffness cancel out.
// prints how long the top takes to reach the bottom and how far the bottom has moved by then; formula: T = sqrt(2S/3g)
#include <cstdio>
#include <vector>
#include <cmath>
int main(int c,char**v){
    int n=c>1?atoi(v[1]):400; double g=9.81,S=1.,L0=.25,M=1.,m=M/n,d=L0/n,k=M*g/(2*S),K=k*n,dt=2e-7; std::vector<double> z(n),u(n,0.); z[n-1]=0;
    for(int i=n-2;i>=0;i--) z[i]=z[i+1]+d+(i+.5+.5)*m*0+((n-1-i)*m*g)/K;      // every spring carries what hangs below it
    double bottom=z[n-1]; int b=1; double t=0; double top0=z[0],mark=.25;      // b: turns in the closed block at the top
    while(b<n){
        double vb=u[0]; double Fdown=K*(z[b-1]-z[b]-d); vb+=dt*(-g-(Fdown)/(b*m));
        static std::vector<double> a; a.assign(n,0.); int hi=n; for(int i=b;i<n;i++){ double up=K*(z[i-1]-z[i]-d),dn=i+1<n?K*(z[i]-z[i+1]-d):0; a[i]=(up-dn)/m-g; if(i>b+60&&fabs(a[i])<1e-9&&u[i]==0){hi=i;break;} }
        for(int i=b;i<hi;i++){u[i]+=dt*a[i];} for(int i=b;i<hi;i++) z[i]+=dt*u[i]; for(int i=0;i<b;i++){u[i]=vb;z[i]+=dt*vb;} t+=dt;
        while(b<n&&z[b-1]-z[b]<=d){ double p=b*m*u[0]+m*u[b]; b++; for(int i=0;i<b;i++) u[i]=p/(b*m); }
        if((double)b/n>=mark){ double x=mark; printf("front at %.2f: simulated %.4f s, formula %.4f s; bottom moved %.4f mm\n",x,t,sqrt(4*S/g*(x*x/2-x*x*x/3)),1e3*(bottom-z[n-1])); mark+=.25; }
    }
    printf("all closed after %.4f s, formula %.4f s; the block falls with %.2f m/s, formula %.2f m/s\n",t,sqrt(2*S/3/g),-u[0],g*sqrt(2*S/3/g)); }
