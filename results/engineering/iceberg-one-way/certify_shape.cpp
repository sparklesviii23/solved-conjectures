// Proof by interval arithmetic that a convex polyhedron floats in exactly one stable position (exactly two equilibria).
// input: text file  "nv nf / x y z (integers, unit 2^-30) / a b c".  usage: certify_shape mesh.txt rho_lo rho_hi slices threads [report]
// build: clang++ -O2 -std=c++17 -ffp-contract=off -frounding-math -pthread certify_shape.cpp -o certify_shape
#include <cfenv>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <array>
#include <map>
#include <thread>
#include <atomic>
#include <mutex>
#include <string>
#include <algorithm>
#pragma STDC FENV_ACCESS ON
typedef __int128 I128; typedef long long ll;
// interval [-n, p]; rounding mode is always "upward"
struct R{double n,p; R():n(0),p(0){} R(double a):n(-a),p(a){} R(double lo,double hi,int):n(-lo),p(hi){} double lo()const{return -n;} double hi()const{return p;}};
static inline R operator+(R a,R b){R r;r.n=a.n+b.n;r.p=a.p+b.p;return r;} static inline R operator-(R a){R r;r.n=a.p;r.p=a.n;return r;} static inline R operator-(R a,R b){R r;r.n=a.n+b.p;r.p=a.p+b.n;return r;}
static inline double mx(double a,double b){return a>b?a:b;}
static inline R operator*(R a,R b){double al=-a.n,ah=a.p,bl=-b.n,bh=b.p;R r;r.p=mx(mx(al*bl,al*bh),mx(ah*bl,ah*bh));r.n=mx(mx((-al)*bl,(-al)*bh),mx((-ah)*bl,(-ah)*bh));return r;}
static inline R inv(R b){if(!(b.lo()>0||b.hi()<0)){fprintf(stderr,"division by an interval with zero\n");exit(3);}R r;double bl=b.lo(),bh=b.hi();r.p=1.0/bl;r.n=(-1.0)/bh;return r;} static inline R operator/(R a,R b){return a*inv(b);}
static inline R sq(R a){double l=a.lo(),h=a.hi();if(l>=0)return a*a;if(h<=0)return a*a;double m=mx(-l,h);R r;r.n=0;r.p=m*m;return r;}
static inline double up_sqrt(double x){return std::nextafter(std::sqrt(x),INFINITY);} static inline double dn_sqrt(double x){return x<=0?0:std::nextafter(std::nextafter(std::sqrt(x),0),0);}
static inline R rsqrt(R a){return R(dn_sqrt(a.lo()),up_sqrt(a.hi()),0);} static inline double mag(R a){return mx(fabs(a.n),fabs(a.p));}
struct V3{R x,y,z;}; static inline V3 operator+(V3 a,V3 b){return{a.x+b.x,a.y+b.y,a.z+b.z};} static inline V3 operator-(V3 a,V3 b){return{a.x-b.x,a.y-b.y,a.z-b.z};} static inline V3 operator*(R s,V3 a){return{s*a.x,s*a.y,s*a.z};} static inline R dot(V3 a,V3 b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline V3 cr(V3 a,V3 b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
struct D3{double x,y,z;}; static inline double dd(D3 a,D3 b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static std::vector<std::array<ll,3>> Z; static std::vector<std::array<int,3>> F; static std::vector<D3> X; static std::vector<R> fv; static std::vector<V3> fm; static R VOL; static V3 GG; static double HMAX;
static V3 iv(int i){return{R(X[i].x),R(X[i].y),R(X[i].z)};}
static I128 det(const std::array<ll,3>&a,const std::array<ll,3>&b,const std::array<ll,3>&c){return (I128)a[0]*((I128)b[1]*c[2]-(I128)b[2]*c[1])-(I128)a[1]*((I128)b[0]*c[2]-(I128)b[2]*c[0])+(I128)a[2]*((I128)b[0]*c[1]-(I128)b[1]*c[0]);}
static std::array<ll,3> df(const std::array<ll,3>&a,const std::array<ll,3>&b){return{a[0]-b[0],a[1]-b[1],a[2]-b[2]};}
static void need(bool ok,const char*s){printf("%s %s\n",ok?"PASS":"FAIL",s);if(!ok)exit(1);}
// constants that hold for every orientation (see PROOF): L = Lipschitz constant of the Hessian, etc.
struct C{double L,KD,KH,Amin,R0,R1,t0,t1;};
static double capball(double Rr,double t){return M_PI*(Rr-t)*(Rr-t)*(2*Rr+t)/3;}
struct Out{V3 D;R h11,h12,h22,W;double tan_mB;R tr;}; 
// cap {x.v>=t}: volume, moment; section: area, moments.  e1,e2: approximate orthonormal basis of the plane
static bool eval(D3 v,double rho,Out&o,double*tguess){
  size_t n=X.size(); static thread_local std::vector<double> h; h.resize(n); for(size_t i=0;i<n;i++)h[i]=dd(X[i],v);
  // approximate solution for t in plain floating point
  double T=rho*0.5*(VOL.lo()+VOL.hi()),t=*tguess;
  for(int it=0;it<12;it++){double W=0,A=0;for(size_t f=0;f<F.size();f++){double ha=h[F[f][0]]-t,hb=h[F[f][1]]-t,hc=h[F[f][2]]-t;int k=(ha>0)+(hb>0)+(hc>0);if(!k)continue;if(k==3){W+=fv[f].p;continue;}int s=k==1?(ha>0?0:hb>0?1:2):(ha<=0?0:hb<=0?1:2);D3 a=X[F[f][s]],b=X[F[f][(s+1)%3]],c=X[F[f][(s+2)%3]];double u=h[F[f][s]]-t,w1=h[F[f][(s+1)%3]]-t,w2=h[F[f][(s+2)%3]]-t,p=u/(u-w1),q=u/(u-w2);double part=fv[f].p*p*q;W+=k==1?part:fv[f].p-part;D3 P{a.x+(b.x-a.x)*p,a.y+(b.y-a.y)*p,a.z+(b.z-a.z)*p},Q{a.x+(c.x-a.x)*q,a.y+(c.y-a.y)*q,a.z+(c.z-a.z)*q};D3 cx{P.y*Q.z-P.z*Q.y,P.z*Q.x-P.x*Q.z,P.x*Q.y-P.y*Q.x};A+=(k==1?1:-1)*dd(cx,v)/2;}
    A=fabs(A);W-=A*t/3;double d=(W-T)/A;t+=d;if(fabs(d)<1e-13)break;}
  *tguess=t;
  // rigorous evaluation at this t; a vertex within 1e-14 of the plane is refused (the error of h is below 4e-15), the caller then moves the direction
  for(size_t i=0;i<n;i++)if(fabs(h[i]-t)<1e-14)return false;
  V3 vv{R(v.x),R(v.y),R(v.z)};R v2=dot(vv,vv);R tt(t);V3 org=(tt/v2)*vv; // foot point of the plane x.v=t
  D3 e1=fabs(v.z)<0.9?D3{-v.y,v.x,0}:D3{0,-v.z,v.y};double q1=sqrt(dd(e1,e1));e1={e1.x/q1,e1.y/q1,e1.z/q1};D3 e2{v.y*e1.z-v.z*e1.y,v.z*e1.x-v.x*e1.z,v.x*e1.y-v.y*e1.x};V3 E1{R(e1.x),R(e1.y),R(e1.z)},E2{R(e2.x),R(e2.y),R(e2.z)};
  {R o1(1.0);if(mag(dot(E1,E1)-o1)>1e-14||mag(dot(E2,E2)-o1)>1e-14||mag(dot(E1,E2))>1e-14||mag(dot(E1,vv))>1e-14||mag(dot(E2,vv))>1e-14||mag(v2-o1)>1e-14)return false;}
  R W;V3 M{R(),R(),R()};R A,Sx,Sy,Jxx,Jxy,Jyy;
  for(size_t f=0;f<F.size();f++){double d[3];int sg[3],k=0;for(int j=0;j<3;j++){d[j]=h[F[f][j]]-t;sg[j]=d[j]>0;k+=sg[j];}if(!k)continue;if(k==3){W=W+fv[f];M=M+fm[f];continue;}
    int s=k==1?(sg[0]?0:sg[1]?1:2):(!sg[0]?0:!sg[1]?1:2);int ia=F[f][s],ib=F[f][(s+1)%3],ic=F[f][(s+2)%3];
    V3 a=iv(ia),b=iv(ib),c=iv(ic);R u=dot(a,vv)-tt,w1=dot(b,vv)-tt,w2=dot(c,vv)-tt;R p=u/(u-w1),q=u/(u-w2);R part=fv[f]*p*q;V3 P=a+p*(b-a),Q=a+q*(c-a);V3 mp=(part*R(0.25))*(a+P+Q);
    if(k==1){W=W+part;M=M+mp;}else{W=W+fv[f]-part;M=M+fm[f]-mp;}
    if(k==2)std::swap(P,Q); // section boundary segment, orientation seen from +v
    V3 yp=P-org,yq=Q-org;R px=dot(yp,E1),py=dot(yp,E2),qx=dot(yq,E1),qy=dot(yq,E2);R c2=px*qy-py*qx;A=A+c2;Sx=Sx+c2*(px+qx);Sy=Sy+c2*(py+qy);Jxx=Jxx+c2*(sq(px)+px*qx+sq(qx));Jyy=Jyy+c2*(sq(py)+py*qy+sq(qy));Jxy=Jxy+c2*(px*py+qx*qy+(px*qy+qx*py)*R(0.5));}
  double sgn=1; if(A.hi()<0){sgn=-1;} R G1(sgn);A=G1*A*R(0.5);R third=inv(R(3.0));Sx=G1*Sx*third*R(0.5);Sy=G1*Sy*third*R(0.5);R twelfth=inv(R(12.0));Jxx=G1*Jxx*twelfth;Jyy=G1*Jyy*twelfth;Jxy=G1*Jxy*twelfth;
  {R q(1-1e-12,1+1e-12,0),z(-1e-12,1e-12,0);A=q*A;Sx=q*Sx+z;Sy=q*Sy+z;Jxx=q*Jxx+z;Jyy=q*Jyy+z;Jxy=q*Jxy+z;} // the frame is orthonormal only up to 1e-14
  if(!(A.lo()>0))return false;
  // cone from the origin over the section: volume t*A/3/|v|, moment 3/4 of volume times section centroid
  R len=rsqrt(v2);R Vs=tt/len*A*third;V3 cs=org+(Sx/A)*E1+(Sy/A)*E2;W=W-Vs;M=M-(R(0.75)*Vs)*cs; 
  R iw=inv(W);V3 B=iw*M-GG;R U=dot(B,vv)/len;V3 Dv=B-(dot(B,vv)/v2)*vv;R cx=Sx/A,cy=Sy/A;R i11=Jxx-A*sq(cx),i22=Jyy-A*sq(cy),i12=Jxy-A*cx*cy;
  o.D=Dv;o.W=W;o.h11=i11*iw-U;o.h22=i22*iw-U;o.h12=i12*iw;V3 mb=cs-GG-B;V3 mbt=mb-(dot(mb,vv)/v2)*vv;o.tan_mB=up_sqrt(dot(mbt,mbt).hi());return true;}
static C constants(double rl,double rh,double&gam){C c;double R1=0,R0=9;double cg=1;for(auto&p:X){V3 q{R(p.x),R(p.y),R(p.z)};R1=mx(R1,up_sqrt(dot(q,q).hi()));}for(auto&f:F){V3 a=iv(f[0]),b=iv(f[1]),d=iv(f[2]),n=cr(b-a,d-a);R nn=rsqrt(dot(n,n));double dist=(dot(a,n)/nn).lo();R0=std::min(R0,dist);double mxn=0;for(int j=0;j<3;j++){V3 q=iv(f[j]);mxn=mx(mxn,up_sqrt(dot(q,q).hi()));}cg=std::min(cg,-(-dist/mxn));}
  c.R0=R0;c.R1=R1;gam=acos(cg)+1e-9;double lo=0,hi=R0;for(int i=0;i<60;i++){double m=(lo+hi)/2;if(capball(R0,m)>rl*VOL.lo()*(1-1e-9))lo=m;else hi=m;}c.t0=lo-1e-9;lo=0;hi=R1;for(int i=0;i<60;i++){double m=(lo+hi)/2;if(capball(R1,m)>rl*VOL.lo()*(1-1e-9))lo=m;else hi=m;}c.t1=hi+1e-9;
  lo=0;hi=R0;for(int i=0;i<60;i++){double m=(lo+hi)/2;if(capball(R0,m)>rh*VOL.hi()*(1+1e-9))lo=m;else hi=m;}c.t0=std::min(c.t0,lo-1e-9);
  // section lies in a disc of radius s1 and contains a disc of radius s0 about the foot point
  double s1=sqrt(R1*R1-c.t0*c.t0)*(1+1e-9),s0=sqrt(R0*R0-c.t1*c.t1)*(1-1e-9);double off=2./3*(s1*s1*s1-s0*s0*s0)/(M_PI*s0*s0)*(1+1e-9);double be=acos(c.t1/R0)-gam-1e-9;need(be>0&&c.t0>0&&c.t1<R0&&s0>0,"constants: 0 < tau0, tau1 < R0, beta > 0");double cot=1/tan(be)*(1+1e-9);double per=2*M_PI*s1*(1+1e-9),d=s1+off;c.Amin=M_PI*s0*s0*(1-1e-9);double Wm=rl*VOL.lo()*(1-1e-7);
  c.L=(cot*d*d*d*per/Wm+2*R1)*(1+1e-6);double Imax=M_PI*s1*s1*s1*s1/4*1.0001; // |D|<=2 R1 trivially
  c.KD=(cot*d*per/c.Amin/c.Amin+2*R1/Wm)*(1+1e-6);c.KH=(cot*d*d*per/c.Amin/Wm+Imax/Wm/Wm+2*R1/Wm)*(1+1e-6);
  printf("     inner radius %.4f, outer radius %.4f, waterline height in [%.4f, %.4f], normal/radius angle <= %.2f deg, cot <= %.3f, L = %.2f, K_D = %.2f, K_H = %.2f\n",R0,R1,c.t0,c.t1,gam*180/M_PI,cot,c.L,c.KD,c.KH);return c;}
static double hnorm(const Out&o){double a=mag(o.h11),b=mag(o.h22),c=mag(o.h12);return mx(a,b)+c;}
int main(int ac,char**av){fesetround(FE_UPWARD);FILE*fp=fopen(av[1],"r");double rl=atof(av[2]),rh=atof(av[3]);int ns=atoi(av[4]),nt=atoi(av[5]);int nv,nf;if(fscanf(fp,"%d %d",&nv,&nf)!=2)return 2;Z.resize(nv);F.resize(nf);for(auto&z:Z)if(fscanf(fp,"%lld %lld %lld",&z[0],&z[1],&z[2])!=3)return 2;for(auto&f:F)if(fscanf(fp,"%d %d %d",&f[0],&f[1],&f[2])!=3)return 2;fclose(fp);
  {volatile double a=1,b=3;volatile double u=a/b;volatile double w=(-a)/b;need(u>-w,"rounding mode is active");}
  // 1. exact checks of the polyhedron
  std::map<std::pair<int,int>,int> E;bool ok=true;for(int i=0;i<nf;i++)for(int j=0;j<3;j++)ok&=E.emplace(std::make_pair(F[i][j],F[i][(j+1)%3]),i).second;for(auto&e:E)ok&=E.count({e.first.second,e.first.first})==1;need(ok,"closed surface: each edge belongs to two facets with opposite directions");
  // each triangle is a facet of the convex hull: all other vertices are strictly on the inner side of its plane. The neighbours of each facet are in the list, and the facets of a polytope are connected, so the list is complete.
  ok=true;for(auto&f:F)ok&=det(Z[f[0]],Z[f[1]],Z[f[2]])>0;need(ok,"the origin is strictly on the inner side of every facet (integer arithmetic)");
  {std::atomic<bool> good{true};std::vector<std::thread> T;for(int k=0;k<nt;k++)T.emplace_back([&,k](){for(int i=k;i<nf&&good;i+=nt){auto&f=F[i];auto a=df(Z[f[1]],Z[f[0]]),b=df(Z[f[2]],Z[f[0]]);for(int d=0;d<nv;d++)if(d!=f[0]&&d!=f[1]&&d!=f[2]&&det(a,b,df(Z[d],Z[f[0]]))>=0){good=false;break;}}});for(auto&x:T)x.join();need(good,"every triangle is a facet of the convex hull of all vertices (integer arithmetic, each vertex against each facet)");}
  {std::map<std::array<ll,3>,int> S;for(auto&z:Z)S[z]=1;ok=true;for(auto&z:Z)ok&=S.count({-z[0],z[1],z[2]})&&S.count({z[0],-z[1],z[2]});need(ok,"vertex set is symmetric in x and in y");}
  double un=ldexp(1.0,-30);X.resize(nv);for(int i=0;i<nv;i++)X[i]={Z[i][0]*un,Z[i][1]*un,Z[i][2]*un};fv.resize(nf);fm.resize(nf);R six=inv(R(6.0));VOL=R();V3 mm{R(),R(),R()};for(int i=0;i<nf;i++){V3 a=iv(F[i][0]),b=iv(F[i][1]),c=iv(F[i][2]);fv[i]=dot(a,cr(b,c))*six;fm[i]=(fv[i]*R(0.25))*(a+b+c);VOL=VOL+fv[i];mm=mm+fm[i];}
  GG={R(),R(),inv(VOL)*mm.z}; // x and y components vanish by symmetry
  double Rb=cbrt(3*VOL.p/4/M_PI);printf("     %d vertices, %d facets, volume %.9f (width %.1e), radius of the ball of the same volume R = %.6f\n",nv,nf,VOL.p,VOL.hi()-VOL.lo(),Rb);double gam;C c=constants(rl,rh,gam);
  double glo=9;long tot=0;double amax=0;int done=0;std::string why;
  auto slice=[&](double ra,double rb)->bool{double r0=(ra+rb)/2,dr=(rb-ra)/2*(1+1e-9)+1e-15;double dW=dr*VOL.hi()*(1+1e-9)+1e-11;
    // poles
    double eps[2];int sign[2];for(int k=0;k<2;k++){Out o;D3 v{0,0,k?-1.0:1.0};double t=(c.t0+c.t1)/2;if(!eval(v,r0,o,&t)){why="pole evaluation";return false;}double res=mag(o.W-R(r0)*VOL)+dW;if(!(res<dW+1e-11)){why="water level";return false;}double e=c.KH*res+mag(o.h12);double lo=std::min(o.h11.lo(),o.h22.lo())-e,hi=mx(o.h11.hi(),o.h22.hi())+e;sign[k]=lo>0?1:hi<0?-1:0;double mu=lo>0?lo:-hi;eps[k]=mu/c.L*0.99;if(!sign[k]){why="Hessian at a pole is not definite";return false;}}
    if(sign[0]*sign[1]!=-1){why="poles are not one minimum and one maximum";return false;}
    // the rest of the sphere, phi in [0,pi/2]
    struct Bx{double a,b,p,q;int d;};std::vector<Bx> st;double a0=eps[0]*0.98,a1=M_PI-eps[1]*0.98;{std::vector<double> g{a0};while(g.back()<0.05)g.push_back(g.back()*1.5);std::vector<double> g2{M_PI-a1};while(g2.back()<0.05)g2.push_back(g2.back()*1.5);for(size_t i=0;i+1<g.size();i++)for(int j=0;j<4;j++)st.push_back({g[i],g[i+1],j*M_PI/8,(j+1)*M_PI/8+1e-15,0});for(size_t i=0;i+1<g2.size();i++)for(int j=0;j<4;j++)st.push_back({M_PI-g2[i+1],M_PI-g2[i],j*M_PI/8,(j+1)*M_PI/8+1e-15,0});double u=g.back(),w=M_PI-g2.back();for(int i=0;i<64;i++)for(int j=0;j<32;j++)st.push_back({u+(w-u)*i/64,u+(w-u)*(i+1)/64+1e-15,j*M_PI/64,(j+1)*M_PI/64+1e-15,0});}
    std::mutex mu;std::atomic<long> cnt{0};std::atomic<bool> bad{false};std::atomic<int> busy{0};double sl=9,am=0;
    auto work=[&](){fesetround(FE_UPWARD);double t=(c.t0+c.t1)/2;double ml=9,mam=0;std::vector<Bx> loc;while(!bad){Bx b;if(loc.empty()){std::lock_guard<std::mutex> g(mu);if(st.empty()){if(!busy)break;}else{size_t k=std::min<size_t>(st.size(),8);loc.assign(st.end()-k,st.end());st.resize(st.size()-k);busy++;}}
        if(loc.empty()){std::this_thread::yield();continue;}
        b=loc.back();loc.pop_back();double a=(b.a+b.b)/2,p=(b.p+b.q)/2;double smax=(b.a<=M_PI/2&&b.b>=M_PI/2)?1:mx(sin(b.a),sin(b.b))+1e-15;double ha=(b.b-b.a)/2+1e-14,hp=smax*(b.q-b.p)/2+1e-14;double de=sqrt(ha*ha+hp*hp)*(1+1e-12)+1e-13;Out o;double sh=0;D3 v;bool ev=false;for(int k=0;k<5&&!ev;k++){v={sin(a+sh)*cos(p+sh),sin(a+sh)*sin(p+sh),cos(a+sh)};ev=eval(v,r0,o,&t);if(!ev)sh+=1e-9;}cnt++;if(!ev){bad=true;why="evaluation";break;}de+=3*sh;
        double res=mag(o.W-R(r0)*VOL)+dW;if(!(res<dW+1e-11)){bad=true;why="water level";break;}double pd=std::min(a,M_PI-a)+3*sh+1e-15;double eD=std::min((o.tan_mB+c.KD*res)*res/(-(res-o.W.lo())),pd*c.KH*res)*(1+1e-9),h0=hnorm(o)+c.KH*res;R D2=dot(o.D,o.D);double Dn=dn_sqrt(D2.lo());double lhs=-(eD-Dn),rhs=de*(h0+c.L*de/2)*(1+1e-9);mam=mx(mam,up_sqrt(D2.hi()));
        if(lhs>rhs){ml=std::min(ml,Dn/sin(a));}else{if(b.d>14||lhs<=0){bad=true;std::lock_guard<std::mutex> g(mu);char bf[200];snprintf(bf,200,"theta %.5f phi %.5f: arm %.3e error %.1e h %.1e",a,p,Dn,eD,h0);why=bf;break;}if(ha>hp)loc.push_back({b.a,a,b.p,b.q,b.d+1}),loc.push_back({a,b.b,b.p,b.q,b.d+1});else loc.push_back({b.a,b.b,b.p,p,b.d+1}),loc.push_back({b.a,b.b,p,b.q,b.d+1});
          if(loc.size()>24){std::lock_guard<std::mutex> g(mu);st.insert(st.end(),loc.begin(),loc.begin()+12);loc.erase(loc.begin(),loc.begin()+12);}}
        if(loc.empty())busy--;}
      std::lock_guard<std::mutex> g(mu);sl=std::min(sl,ml);am=mx(am,mam);};
    std::vector<std::thread> T;for(int i=0;i<nt;i++)T.emplace_back(work);for(auto&x:T)x.join();if(bad)return false;tot+=cnt;done++;glo=std::min(glo,sl);amax=mx(amax,am);if(ns<=4){printf("     density %.7f +- %.1e: %ld orientations, smallest arm/sin(theta) %.2e R, largest arm %.2e R\n",r0,dr,(long)cnt,sl/Rb,am/Rb);fflush(stdout);}return true;};
  std::vector<std::array<double,3>> todo;for(int s=ns-1;s>=0;s--)todo.push_back({rl+(rh-rl)*s/ns,s==ns-1?rh:rl+(rh-rl)*(s+1)/ns,0});
  while(!todo.empty()){auto q=todo.back();todo.pop_back();if(slice(q[0],q[1]))continue;if(q[2]>=8){printf("FAIL density slice [%.7f, %.7f]: %s\n",q[0],q[1],why.c_str());return 1;}double m=(q[0]+q[1])/2;todo.push_back({m,q[1],q[2]+1});todo.push_back({q[0],m,q[2]+1});}
  printf("     %d density slices, smallest arm/sin(theta) %.2e R\n",done,glo/Rb);
  fesetround(FE_TONEAREST);rl=atof(av[2]);rh=atof(av[3]);printf("PASS for every density in [%.8f, %.8f] (and in [%.8f, %.8f]) the body has exactly two equilibria, one stable: %ld orientations, largest arm %.2e R\n",rl,rh,1-rh,1-rl,tot,amax/Rb);return 0;}
