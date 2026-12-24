// Planar sections (PROOF.md, section 8, "The size of the gap"): the smallest factor lam for which V_0 + lam*(first harmonic of V) has only two critical points.
// The program minimises this factor over convex polygons (convex hull of n points) at a given density.  A factor of 1 or less would be a counterexample.
// build: clang++ -O3 -std=c++17 -pthread gap.cpp -o gap      usage: gap n seconds threads seed density
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
#include <random>
#include <thread>
#include <mutex>
#include <string>
using namespace std; typedef vector<double> vd; struct P{double x,y;};
static vector<P> hull(vector<P> a){sort(a.begin(),a.end(),[](P u,P v){return u.x<v.x||(u.x==v.x&&u.y<v.y);});int n=a.size(),k=0;vector<P> h(2*n);auto cr=[](P o,P a,P b){return (a.x-o.x)*(b.y-o.y)-(a.y-o.y)*(b.x-o.x);};for(int i=0;i<n;i++){while(k>=2&&cr(h[k-2],h[k-1],a[i])<=0)k--;h[k++]=a[i];}for(int i=n-2,t=k+1;i>=0;i--){while(k>=t&&cr(h[k-2],h[k-1],a[i])<=0)k--;h[k++]=a[i];}h.resize(k-1);return h;}
// V'(theta) for M orientations; area normalised to pi, centroid 0
static bool norm_(vector<P>&h){int n=h.size();if(n<3)return false;double A=0,cx=0,cy=0;for(int i=0;i<n;i++){P a=h[i],b=h[(i+1)%n];double c=a.x*b.y-a.y*b.x;A+=c;cx+=(a.x+b.x)*c;cy+=(a.y+b.y)*c;}A/=2;if(A<1e-9)return false;cx/=6*A;cy/=6*A;double s=sqrt(M_PI/A);for(auto&p:h){p.x=(p.x-cx)*s;p.y=(p.y-cy)*s;}return true;}
static void cap(const vector<P>&h,double rho,double th,double&V,double&u,double&l,double&s){
  int n=h.size();double c=cos(th),sn=sin(th);static thread_local vd z,y;z.resize(n);y.resize(n);int top=0;for(int i=0;i<n;i++){z[i]=c*h[i].x+sn*h[i].y;y[i]=-sn*h[i].x+c*h[i].y;if(z[i]>z[top])top=i;}
  double a=rho*M_PI,A=0;int i=top,j=top;double zc=z[top],yr=y[top],yl=y[top];// going down on both sides: j=i+1 (ccw => larger w first), i-1
  // y on ccw side: from top, ccw next has larger y (w=ccw of v)
  double Mz=0,My=0;
  for(int g=0;g<2*n+4;g++){int jn=(j+1)%n,in=(i+n-1)%n;double zj=z[jn],zi=z[in];double zn=max(zj,zi);
    double kr=(z[jn]<z[j]-1e-14)?(y[jn]-y[j])/(z[j]-z[jn]):0,kl=(z[in]<z[i]-1e-14)?(y[in]-y[i])/(z[i]-z[in]):0;double d=zc-zn;if(d<0)d=0;
    // horizontal edges: jump
    double w0=yr-yl,k=kr-kl;double dA=w0*d+k*d*d/2;
    if(A+dA>=a||g>2*n){double need=a-A;double x;if(fabs(k)<1e-13)x=need/w0;else{double D=w0*w0+2*k*need;if(D<0)D=0;x=2*need/(w0+sqrt(D));}
      // integrate moments over depth x
      double r0=yr,l0=yl;auto mom=[&](double x){double z0=zc;// width w0+k t at z0-t ; Mz=int (z0-t)(w0+k t); My=int ((r0+kr t)^2-(l0+kl t)^2)/2
        Mz+=z0*(w0*x+k*x*x/2)-(w0*x*x/2+k*x*x*x/3);My+=0.5*((r0*r0-l0*l0)*x+(r0*kr-l0*kl)*x*x+(kr*kr-kl*kl)*x*x*x/3);};mom(x);
      V=Mz;u=My;l=(w0+k*x)/2;s=zc-x;return;}
    {double x=d,z0=zc,r0=yr,l0=yl;Mz+=z0*(w0*x+k*x*x/2)-(w0*x*x/2+k*x*x*x/3);My+=0.5*((r0*r0-l0*l0)*x+(r0*kr-l0*kl)*x*x+(kr*kr-kl*kl)*x*x*x/3);}
    A+=dA;zc=zn;yr+=kr*d;yl+=kl*d;if(zj>=zi){j=jn;yr=y[j];}if(zi>=zj){i=in;yl=y[i];}
  }V=u=l=s=0;}
extern double RHO;
static double lam(const vector<P>&h0,double rho,int M,vd*out=nullptr){auto h=hull(h0);if(!norm_(h))return 1e3;static thread_local vd u,f;u.resize(M);f.resize(M);double V,l,s,bx=0,by=0;for(int k=0;k<M;k++){double t=2*M_PI*k/M;cap(h,rho,t,V,u[k],l,s);bx+=V*cos(t);by+=V*sin(t);}bx*=2./M;by*=2./M;double B=hypot(bx,by);if(B<1e-12)return 1e3;
  static thread_local vd c;c.resize(M);double fm=0;for(int k=0;k<M;k++){double t=2*M_PI*k/M;c[k]=-bx*sin(t)+by*cos(t);f[k]=u[k]-c[k];fm=max(fm,fabs(f[k]));}
  auto N=[&](double L){int n=0;double pr=f[M-1]+L*c[M-1];for(int k=0;k<M;k++){double x=f[k]+L*c[k];if((x>0)!=(pr>0))n++;pr=x;}return n;};
  double L=0.2;double best=1e3;for(;L<300;L*=1.03)if(N(L)<=2){double lo=L/1.03,hi=L;for(int i=0;i<30;i++){double m=(lo+hi)/2;(N(m)<=2?hi:lo)=m;}best=hi;break;}
  if(out){*out=u;out->push_back(B);out->push_back(fm);}return best;}
double RHO;int main(int c,char**v){RHO=atof(v[5]);int n=atoi(v[1]);double sec=atof(v[2]);int nt=atoi(v[3]);int seed0=atoi(v[4]);mutex mu;vector<thread> T;for(int t=0;t<nt;t++)T.emplace_back([&,t]{mt19937_64 g(seed0*100+t);normal_distribution<double> N;uniform_real_distribution<double> U;auto t0=time(0);
  while(time(0)-t0<sec){vector<P> a(n);double e=0.2+1.3*U(g);for(auto&p:a){double an=2*M_PI*U(g);double r=1+0.5*N(g)*U(g);p={r*cos(an)*e,r*sin(an)};}double rho=RHO;double f=lam(a,rho,240);double sg=0.2;long it=0;int stall=0;
    while(time(0)-t0<sec&&sg>1e-4){auto b=a;double r2=RHO;if(U(g)<.5){int i=g()%n;b[i].x+=sg*N(g);b[i].y+=sg*N(g);}else for(auto&p:b){p.x+=sg*N(g)/sqrt(n);p.y+=sg*N(g)/sqrt(n);}double q=lam(b,r2,240);if(q<f){f=q;a=b;rho=r2;sg*=1.5;stall=0;}else{sg*=0.985;}it++;}
    double F=lam(a,rho,3000);auto h=hull(a);lock_guard<mutex> G(mu);printf("%.4f (coarse %.4f) rho %.4f n %d | ",F,f,rho,(int)h.size());auto hh=h;norm_(hh);for(auto&p:hh)printf("%.4f,%.4f ",p.x,p.y);puts("");fflush(stdout);}});for(auto&x:T)x.join();}
