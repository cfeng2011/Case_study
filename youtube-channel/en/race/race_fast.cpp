// race.cpp again, twice as fast: for the ten thousand races, where only the result counts (LAST=1). Motor arms are worked out once per step, hits are not written down; the last digits differ from race.cpp, so the single races are different ones.
// A marble race in two dimensions: round marbles roll, bounce and push each other through walls, pegs, motors, seesaws, belts, fans, portals and doors that count. Position based contacts with friction and rolling, many small steps a picture.
// race IN OUT.bin OUT.hit OUT.pass     IN = lines of text, see track.py. y points down, lengths are pixels, times are seconds.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <numeric>
#include <string>
using namespace std; typedef vector<double> V; static inline double hyp(double a,double b){ return __builtin_sqrt(a*a+b*b); }
struct Ba{ double r,x,y,vx,vy,t0,im,a,o,px,py,pa,ox,oy; bool on,gone; };
struct Seg{ double x1,y1,x2,y2,th,e,mu,belt,t0,t1,dx,dy,per,ph; int gate; double cx,cy,lx,ly; double bx1,by1,bx2,by2; };      // cx,cy: shift now, lx,ly: shift one step ago
struct Peg{ double x,y,r,e,kick; };
struct Arm{ double x1,y1,x2,y2,th,hang; double X1,Y1,X2,Y2,u1,v1,u2,v2; };      // hang: 0 = turns with the beam; else it hangs at the end of the beam, that far from the middle, and stays level
struct Hin{ double x,y,a,w,I,om,amp,per,ph,lo,hi,damp,e,mu,t0; vector<Arm> arm; double la; };        // I=0: a motor
struct Zone{ double x1,y1,x2,y2,ax,ay,drag,t0,t1; };
struct Port{ double x,y,r,X,Y,vx,vy; };
struct Gate{ double x1,y1,x2,y2,th,tOpen,tClose; int N; int cnt; bool closed; double tc; };
struct Bob{ double t0,x,y,vy,vx,R0,grow,A,range,ylim; double bx,by,R; int n; double ux; };      // a black hole that comes down, goes after the nearest marble, pulls (1/d^2), eats and grows in proportion to what it ate
struct Ct{ int i,j; double nx,ny,vn,ux,uy,e,kick; };
int main(int argc,char**v){ FILE*f=fopen(v[1],"r"); char k; double T=60,fps=60,G=2000,bot=1e9,eb=.25; int sub=16; vector<Ba> b; vector<Seg> S; vector<Peg> P; vector<Hin> H; vector<Zone> Z; vector<Port> Q; vector<Gate> D; vector<Bob> K; double extra=3;
 while(fscanf(f," %c",&k)==1){ if(k=='#'){ char buf[999]; if(!fgets(buf,999,f)) break; }
  else if(k=='T'){ if(fscanf(f,"%lf %lf %d %lf %lf %lf %lf",&T,&fps,&sub,&G,&bot,&eb,&extra)!=7) return 1; }
  else if(k=='B'){ Ba q; if(fscanf(f,"%lf %lf %lf %lf %lf %lf",&q.r,&q.x,&q.y,&q.vx,&q.vy,&q.t0)!=6) return 2; q.im=1; q.a=q.o=0; q.on=q.gone=false; b.push_back(q); }
  else if(k=='S'){ Seg q; if(fscanf(f,"%lf %lf %lf %lf %lf %lf %lf %lf %lf %lf %lf %lf %lf %lf",&q.x1,&q.y1,&q.x2,&q.y2,&q.th,&q.e,&q.mu,&q.belt,&q.t0,&q.t1,&q.dx,&q.dy,&q.per,&q.ph)!=14) return 3; q.gate=-1; q.cx=q.cy=q.lx=q.ly=0; q.bx1=min(q.x1,q.x2); q.bx2=max(q.x1,q.x2); q.by1=min(q.y1,q.y2); q.by2=max(q.y1,q.y2); S.push_back(q); }
  else if(k=='P'){ Peg q; if(fscanf(f,"%lf %lf %lf %lf %lf",&q.x,&q.y,&q.r,&q.e,&q.kick)!=5) return 4; P.push_back(q); }
  else if(k=='H'){ Hin q; if(fscanf(f,"%lf %lf %lf %lf %lf %lf %lf %lf %lf %lf %lf %lf %lf %lf",&q.x,&q.y,&q.a,&q.I,&q.om,&q.amp,&q.per,&q.ph,&q.lo,&q.hi,&q.damp,&q.e,&q.mu,&q.t0)!=14) return 5; q.w=0; q.la=q.a; H.push_back(q); }
  else if(k=='A'){ Arm q; if(fscanf(f,"%lf %lf %lf %lf %lf %lf",&q.x1,&q.y1,&q.x2,&q.y2,&q.th,&q.hang)!=6) return 6; H.back().arm.push_back(q); }
  else if(k=='Z'){ Zone q; if(fscanf(f,"%lf %lf %lf %lf %lf %lf %lf %lf %lf",&q.x1,&q.y1,&q.x2,&q.y2,&q.ax,&q.ay,&q.drag,&q.t0,&q.t1)!=9) return 7; Z.push_back(q); }
  else if(k=='O'){ Port q; if(fscanf(f,"%lf %lf %lf %lf %lf %lf %lf",&q.x,&q.y,&q.r,&q.X,&q.Y,&q.vx,&q.vy)!=7) return 8; Q.push_back(q); }
  else if(k=='D'){ Gate q; if(fscanf(f,"%lf %lf %lf %lf %lf %lf %lf %d",&q.x1,&q.y1,&q.x2,&q.y2,&q.th,&q.tOpen,&q.tClose,&q.N)!=8) return 9; q.cnt=0; q.closed=false; q.tc=1e9; D.push_back(q); }
  else if(k=='K'){ Bob q; if(fscanf(f,"%lf %lf %lf %lf %lf %lf %lf %lf %lf %lf",&q.t0,&q.x,&q.y,&q.vy,&q.vx,&q.R0,&q.grow,&q.A,&q.range,&q.ylim)!=10) return 11; q.bx=q.x; q.by=q.y; q.R=q.R0; q.n=0; q.ux=0; K.push_back(q); }
  else return 10; }
 fclose(f); FILE*g=fopen(v[2],"wb"),*hf=fopen(v[3],"w"),*pf=fopen(v[4],"w"); int n=b.size(); const double h=1/(fps*sub),mb=.30; double rm=1; for(auto&q:b) rm=max(rm,q.r);
 // walls that never move live in a grid
 const double C=90; double X0=1e9,Y0=1e9,X1=-1e9,Y1=-1e9; auto bb=[&](double x,double y){ X0=min(X0,x);Y0=min(Y0,y);X1=max(X1,x);Y1=max(Y1,y); }; for(auto&q:S){ bb(q.x1,q.y1); bb(q.x2,q.y2); } for(auto&q:P) bb(q.x,q.y); X0-=200;Y0-=200;X1+=200;Y1+=200; int NX=(int)((X1-X0)/C)+2,NY=(int)((Y1-Y0)/C)+2; vector<vector<int>> gs(NX*NY),gp(NX*NY); vector<int> mv;
 auto cell=[&](double x1,double y1,double x2,double y2,double m,auto fn){ int a=max(0,(int)((min(x1,x2)-m-X0)/C)),c=min(NX-1,(int)((max(x1,x2)+m-X0)/C)),d=max(0,(int)((min(y1,y2)-m-Y0)/C)),e=min(NY-1,(int)((max(y1,y2)+m-Y0)/C)); for(int i=a;i<=c;i++) for(int j=d;j<=e;j++) fn(i*NY+j,X0+(i+.5)*C,Y0+(j+.5)*C); };
 auto near=[](double px,double py,double x1,double y1,double x2,double y2,double&u){ double dx=x2-x1,dy=y2-y1,L=dx*dx+dy*dy; u=L>0?((px-x1)*dx+(py-y1)*dy)/L:0; u=max(0.,min(1.,u)); return hyp(px-x1-u*dx,py-y1-u*dy); };
 for(int i=0;i<(int)S.size();i++){ auto&q=S[i]; if(q.dx||q.dy){ mv.push_back(i); continue; } cell(q.x1,q.y1,q.x2,q.y2,rm+q.th+6,[&](int c,double x,double y){ double u; if(near(x,y,q.x1,q.y1,q.x2,q.y2,u)<C*.72+rm+q.th+6) gs[c].push_back(i); }); }
 for(int i=0;i<(int)P.size();i++){ auto&q=P[i]; cell(q.x,q.y,q.x,q.y,rm+q.r+6,[&](int c,double,double){ gp[c].push_back(i); }); }
 vector<int> od(n); vector<double> key(n); iota(od.begin(),od.end(),0); vector<Ct> ct; double tend=T; int ND=D.size(); int NF=0; const bool last=getenv("LAST")!=0; int NK=K.size(),done=0; vector<int> fin(n,0); vector<vector<char>> seen(ND,vector<char>(n,0)); { int q[5]={n,(int)H.size(),(int)S.size(),ND,NK}; fwrite(q,4,5,g); }
 for(int fr=0;fr<(int)(T*fps+.5)&&fr/fps<tend;fr++,NF++){ double t=fr/fps; if(last&&fr) fseek(g,20,SEEK_SET); for(auto&q:b){ float o[3]={q.on?(float)q.x:NAN,(float)q.y,(float)q.a}; fwrite(o,4,3,g); } for(auto&q:H){ float a=q.a; fwrite(&a,4,1,g); } for(auto&q:S){ float o[2]={(float)q.cx,(float)q.cy}; fwrite(o,4,2,g); } for(auto&q:D){ float o[2]={(float)((t<q.tOpen||(q.closed&&q.N>=0))?1:0),(float)q.cnt}; fwrite(o,4,2,g); } for(auto&q:K){ float o[4]={(float)q.bx,(float)q.by,(float)q.R,(float)q.n}; fwrite(o,4,4,g); }
  for(int s=0;s<sub;s++){ double ts=t+s*h,te=ts+h;
   for(auto&q:H){ q.la=q.a; if(ts<q.t0) continue; if(q.I==0){ q.a+=q.om*h; if(q.amp) q.a+=q.amp*(sin(2*M_PI*te/q.per+q.ph)-sin(2*M_PI*ts/q.per+q.ph)); } else { q.w-=q.amp*q.a*h; q.w*=1-q.damp*h; q.a+=q.w*h; } }
   for(auto&z:H) if(z.I==0){ double co=cos(z.a),si=sin(z.a); for(auto&a:z.arm){ double x1=z.x+co*a.x1-si*a.y1,y1=z.y+si*a.x1+co*a.y1,x2=z.x+co*a.x2-si*a.y2,y2=z.y+si*a.x2+co*a.y2; if(a.hang){ double X=z.x+a.hang*co,Y=z.y+a.hang*si; x1=X+a.x1; y1=Y+a.y1; x2=X+a.x2; y2=Y+a.y2; } a.X1=x1; a.Y1=y1; a.X2=x2; a.Y2=y2; a.u1=min(x1,x2)-a.th; a.u2=max(x1,x2)+a.th; a.v1=min(y1,y2)-a.th; a.v2=max(y1,y2)+a.th; } }
   for(int i:mv){ auto&q=S[i]; q.lx=q.cx; q.ly=q.cy; double c=sin(2*M_PI*te/q.per+q.ph); q.cx=q.dx*c; q.cy=q.dy*c; }
   for(auto&q:D){ bool c=q.N>=0&&(te>=q.tClose||(q.N>0&&q.cnt>=q.N)); if(c&&!q.closed){ q.closed=true; q.tc=te; fprintf(pf,"close %ld %.4f\n",(long)(&q-&D[0]),te); if(&q==&D[ND-1]) tend=te+extra; } }
   for(auto&z:K){ if(ts<z.t0) continue; z.by=min(z.ylim,z.by+z.vy*h); double bd=1e18,tx=z.bx; for(auto&q:b) if(q.on){ double d=(q.x-z.bx)*(q.x-z.bx)+(q.y-z.by)*(q.y-z.by)*1.6; if(d<bd){ bd=d; tx=q.x; } } double w=max(-z.vx,min(z.vx,(tx-z.bx)*1.6)); z.ux+=(w-z.ux)*min(1.,3.5*h); z.bx+=z.ux*h; z.R+=(z.R0*(1+z.n*z.grow)-z.R)*min(1.,4*h); }
   for(auto&q:b){ if(!q.on){ if(q.gone||ts<q.t0) continue; q.on=true; } q.ox=q.x; q.oy=q.y; double ax=0,ay=G,dr=.12; for(auto&z:Z) if(ts>=z.t0&&ts<z.t1&&q.x>z.x1&&q.x<z.x2&&q.y>z.y1&&q.y<z.y2){ ax+=z.ax; ay+=z.ay; dr+=z.drag; } for(auto&z:K) if(ts>=z.t0){ double dx=z.bx-q.x,dy=z.by-q.y,d=hyp(dx,dy)+1e-9; if(d<z.range*z.R){ double a=z.A*min(1.,(z.R/d)*(z.R/d)); ax+=a*dx/d; ay+=a*dy/d; } } q.vx+=ax*h; q.vy+=ay*h; q.vx*=1-dr*h; q.vy*=1-dr*h; q.o*=1-.5*h; q.px=q.x; q.py=q.y; q.pa=q.a; q.x+=q.vx*h; q.y+=q.vy*h; q.a+=q.o*h; }
   ct.clear(); for(int i=0;i<n;i++) key[i]=b[i].on?b[i].x:1e9; for(int i=1;i<n;i++){ int o=od[i]; double kx=key[o]; int j=i-1; while(j>=0&&key[od[j]]>kx){ od[j+1]=od[j]; j--; } od[j+1]=o; }
   for(int it=0;it<2;it++){
    for(int A=0;A<n;A++){ Ba&p=b[od[A]]; if(!p.on) break; for(int c=A+1;c<n;c++){ Ba&q=b[od[c]]; if(!q.on||q.x-p.x>p.r+rm+1) break; double R=p.r+q.r,dy=q.y-p.y; if(dy>=R||dy<=-R) continue; double dx=q.x-p.x,d2=dx*dx+dy*dy; if(d2>=R*R) continue; double d=sqrt(d2)+1e-12,nx=dx/d,ny=dy/d,ln=(R-d)/2; if(!it) ct.push_back({od[A],od[c],nx,ny,(p.vx-q.vx)*nx+(p.vy-q.vy)*ny,0,0,eb,0});
      p.x-=nx*ln; p.y-=ny*ln; q.x+=nx*ln; q.y+=ny*ln; double tx=-ny,ty=nx,u=(p.x-p.px-q.x+q.px)*tx+(p.y-p.py-q.y+q.py)*ty+(p.a-p.pa)*p.r+(q.a-q.pa)*q.r,lt=-u/6,m=mb*ln; lt=max(-m,min(m,lt)); p.x+=tx*lt; p.y+=ty*lt; q.x-=tx*lt; q.y-=ty*lt; p.a+=2*lt/p.r; q.a+=2*lt/q.r; } }
    // a wall: depth pen, direction (nx,ny) from the wall to the marble, the wall itself moves (sx,sy) in this step
    auto wall=[&](int i,double nx,double ny,double pen,double sx,double sy,double e,double mu,double kick){ Ba&q=b[i]; if(!it) ct.push_back({i,-1,-nx,-ny,(q.vx-sx/h)*-nx+(q.vy-sy/h)*-ny,sx/h,sy/h,e,kick}); q.x+=nx*pen; q.y+=ny*pen; double tx=-ny,ty=nx,u=(q.x-q.px-sx)*tx+(q.y-q.py-sy)*ty-(q.a-q.pa)*q.r,lt=-u/3,m=mu*pen; lt=max(-m,min(m,lt)); q.x+=tx*lt; q.y+=ty*lt; q.a-=2*lt/q.r; };
    for(int i=0;i<n;i++){ Ba&q=b[i]; if(!q.on) continue; int cx=(int)((q.x-X0)/C),cy=(int)((q.y-Y0)/C); if(cx>=0&&cy>=0&&cx<NX&&cy<NY){ int c=cx*NY+cy; for(int w:gs[c]){ auto&z=S[w]; if(ts<z.t0||ts>=z.t1) continue; { double m=q.r+z.th; if(q.x<z.bx1-m||q.x>z.bx2+m||q.y<z.by1-m||q.y>z.by2+m) continue; } double u,d=near(q.x,q.y,z.x1,z.y1,z.x2,z.y2,u),pen=q.r+z.th-d; if(pen<=0||d<1e-9) continue; double nx=(q.x-z.x1-u*(z.x2-z.x1))/d,ny=(q.y-z.y1-u*(z.y2-z.y1))/d,sx=0,sy=0; if(z.belt){ double L=hyp(z.x2-z.x1,z.y2-z.y1); sx=(z.x2-z.x1)/L*z.belt*h; sy=(z.y2-z.y1)/L*z.belt*h; double k=sx*nx+sy*ny; sx-=k*nx; sy-=k*ny; } wall(i,nx,ny,pen,sx,sy,z.e,z.mu,0); }
      for(int w:gp[c]){ auto&z=P[w]; double dx=q.x-z.x,dy=q.y-z.y,d=hyp(dx,dy),pen=q.r+z.r-d; if(pen<=0||d<1e-9) continue; wall(i,dx/d,dy/d,pen,0,0,z.e,.25,z.kick); } }
     for(int w:mv){ auto&z=S[w]; if(ts<z.t0||ts>=z.t1) continue; double u,d=near(q.x-z.cx,q.y-z.cy,z.x1,z.y1,z.x2,z.y2,u),pen=q.r+z.th-d; if(pen<=0||d<1e-9) continue; wall(i,(q.x-z.cx-z.x1-u*(z.x2-z.x1))/d,(q.y-z.cy-z.y1-u*(z.y2-z.y1))/d,pen,z.cx-z.lx,z.cy-z.ly,z.e,z.mu,0); }
     for(auto&z:D){ if(!((z.closed&&z.N>=0)||ts<z.tOpen)) continue; double u,d=near(q.x,q.y,z.x1,z.y1,z.x2,z.y2,u),pen=q.r+z.th-d; if(pen<=0) continue; double ym=z.y1+u*(z.y2-z.y1); double up=q.oy<ym?-1:1; double dy=q.y-ym; (void)dy; if(u>0&&u<1) wall(i,0,up,up<0?q.r+z.th-(ym-q.y):q.r+z.th-(q.y-ym),0,0,.1,.3,0); else if(d>1e-9) wall(i,(q.x-z.x1-u*(z.x2-z.x1))/d,(q.y-ym)/d,pen,0,0,.1,.3,0); }
     for(auto&z:H) if(z.I==0){ for(auto&a:z.arm){ if(a.u2+q.r<q.x||a.u1-q.r>q.x||a.v2+q.r<q.y||a.v1-q.r>q.y) continue; double x1=a.X1,y1=a.Y1,x2=a.X2,y2=a.Y2; double u,d=near(q.x,q.y,x1,y1,x2,y2,u),pen=q.r+a.th-d; if(pen<=0||d<1e-9) continue; double bx=x1+u*(x2-x1),by=y1+u*(y2-y1),nx=(q.x-bx)/d,ny=(q.y-by)/d,px=bx+nx*a.th-z.x,py=by+ny*a.th-z.y,da=z.a-z.la; if(a.hang){ px=a.hang*cos(z.a); py=a.hang*sin(z.a); } wall(i,nx,ny,pen,-py*da,px*da,z.e,z.mu,0); } }
     for(auto&z:H) if(z.I>0){ double co=cos(z.a),si=sin(z.a); for(auto&a:z.arm){ double x1=z.x+co*a.x1-si*a.y1,y1=z.y+si*a.x1+co*a.y1,x2=z.x+co*a.x2-si*a.y2,y2=z.y+si*a.x2+co*a.y2; if(a.hang){ double X=z.x+a.hang*co,Y=z.y+a.hang*si; x1=X+a.x1; y1=Y+a.y1; x2=X+a.x2; y2=Y+a.y2; } if(max(x1,x2)+a.th+q.r<q.x||min(x1,x2)-a.th-q.r>q.x||max(y1,y2)+a.th+q.r<q.y||min(y1,y2)-a.th-q.r>q.y) continue; double u,d=near(q.x,q.y,x1,y1,x2,y2,u),pen=q.r+a.th-d; if(pen<=0||d<1e-9) continue; double bx=x1+u*(x2-x1),by=y1+u*(y2-y1),nx=(q.x-bx)/d,ny=(q.y-by)/d,px=bx+nx*a.th-z.x,py=by+ny*a.th-z.y,da=z.a-z.la; if(a.hang){ px=a.hang*co; py=a.hang*si; } if(z.I==0) wall(i,nx,ny,pen,-py*da,px*da,z.e,z.mu,0); else { double c=px*ny-py*nx,wb=c*c/z.I,l=pen/(1+wb); if(!it) ct.push_back({i,-1,-nx,-ny,(q.vx+py*z.w)*-nx+(q.vy-px*z.w)*-ny,-py*z.w,px*z.w,z.e*.5,0}); q.x+=nx*l; q.y+=ny*l; z.a-=c*l/z.I; double tx=-ny,ty=nx,uu=(q.x-q.px+py*(z.a-z.la))*tx+(q.y-q.py-px*(z.a-z.la))*ty-(q.a-q.pa)*q.r,lt=-uu/3,m=z.mu*l; lt=max(-m,min(m,lt)); q.x+=tx*lt; q.y+=ty*lt; q.a-=2*lt/q.r; } } } }
    for(auto&z:H) if(z.I>0){ if(z.a<z.lo) z.a=z.lo; if(z.a>z.hi) z.a=z.hi; } }
   for(auto&z:H) if(z.I>0) z.w=(z.a-z.la)/h;
   for(auto&q:b) if(q.on){ q.vx=(q.x-q.px)/h; q.vy=(q.y-q.py)/h; q.o=(q.a-q.pa)/h; double vv=hyp(q.vx,q.vy); if(vv>3600){ q.vx*=3600/vv; q.vy*=3600/vv; } }
   for(auto&c:ct){ Ba&p=b[c.i]; if(c.j>=0){ if(c.vn<90) continue; Ba&q=b[c.j]; double e=c.e*min(1.,(c.vn-90)/250),vn=(p.vx-q.vx)*c.nx+(p.vy-q.vy)*c.ny,J=(-e*c.vn-vn)/2; if(J<0){ p.vx+=c.nx*J; p.vy+=c.ny*J; q.vx-=c.nx*J; q.vy-=c.ny*J; } if(!last&&c.vn>330) fprintf(hf,"%.3f %.0f %.0f %.0f b\n",ts,p.x,p.y,c.vn); }
     else { if(c.vn<60&&!c.kick) continue; double e=c.e*min(1.,max(0.,(c.vn-60)/200)),vn=(p.vx-c.ux)*c.nx+(p.vy-c.uy)*c.ny,J=-e*c.vn-vn; if(c.kick>0) J=min(J,-c.kick-vn); if(J<0){ p.vx+=c.nx*J; p.vy+=c.ny*J; } if(!last&&(c.vn>260||c.kick>0)) fprintf(hf,"%.3f %.0f %.0f %.0f %s\n",ts,p.x,p.y,c.vn,c.kick>0?"k":"w"); } }
   for(int i=0;i<n;i++){ Ba&q=b[i]; if(!q.on) continue; for(int j=0;j<ND;j++){ auto&z=D[j]; double ym=(z.y1+z.y2)/2; if(!seen[j][i]&&q.oy<=ym&&q.y>ym&&q.x>min(z.x1,z.x2)&&q.x<max(z.x1,z.x2)){ seen[j][i]=1; z.cnt++; fprintf(pf,"pass %d %d %.5f %.7f\n",j,i,te,q.x); if(!fin[i]&&j==ND-1){ fin[i]=1; done++; } if(z.N!=0&&z.cnt>=abs(z.N)&&!z.closed){ z.closed=true; z.tc=te; fprintf(pf,"close %d %.4f\n",j,te); if(j==ND-1) tend=te+extra; } } }
    for(auto&z:Q) if(hyp(q.x-z.x,q.y-z.y)<z.r){ fprintf(pf,"port %ld %d %.4f\n",(long)(&z-&Q[0]),i,te); q.x=q.px=q.ox=z.X; q.y=q.py=q.oy=z.Y; q.vx=z.vx; q.vy=z.vy; }
    for(auto&z:K) if(ts>=z.t0&&hyp(q.x-z.bx,q.y-z.by)<z.R*.86&&q.on){ q.on=false; q.gone=true; z.n++; fprintf(pf,"eat %ld %d %.4f %.1f %.1f\n",(long)(&z-&K[0]),i,te,q.x,q.y); if(!fin[i]){ fin[i]=1; done++; } }
    if(q.y>bot){ q.on=false; q.gone=true; if(!fin[i]){ fin[i]=1; done++; } } }
   if(NK&&done>=n&&tend>=T) tend=te+extra;
  } }
 fclose(g); fclose(hf); fclose(pf); return 0; }
