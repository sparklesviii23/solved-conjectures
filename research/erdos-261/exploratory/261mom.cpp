#include <cmath>
#include <cstdio>
#include <cstdint>
#include <algorithm>
#include <vector>
int main(int argc,char**argv){
for (int t=2;t<=std::atoi(argv[1]);t++){
 int n=1<<t;
 std::vector<int> d(n), f(n), g(n);
 for(int i=1;i<n;i++) d[i]=d[i-1]+(2*(i&-i))-2;
 double prob=0,s2=0,e2=0,m3=0,hs2=0,hmax=0,s2min=1e20,s2max=0,pmax=0;
 int r=std::min(n,4096);
 for(int k=0;k<r;k++){
  int c=(int)((uint64_t(k)*2654435761)&(n-1));std::fill(f.begin(),f.end(),0);std::fill(g.begin(),g.end(),0);
  for(unsigned i=0;i<n;++i) (i&1?g:f)[(d[i]-c*i)&(n-1)]++;
  double a=0,b=0,h=0,p=0;
  for(int j=0;j<n;j++){double x=f[j]+g[j];p+=(x>0);a+=x*x;b+=x*x*x;h+=2*f[j]*g[j];}
  a/=n;b/=n;h/=n;p/=n;
  s2+=a; e2+=a*a; m3+=b; hs2+=h*h;prob+=p;
  s2min=std::min(s2min,a);s2max=std::max(s2max,a);pmax=std::max(pmax,p);hmax=std::max(hmax,h);
 }
 printf("%2d P%.4f:%.4f E2 %.3f [%.2f %.2f] dev %.3f E3 %.2f H2 %.3f max %.3f\n", t,prob/r,pmax,s2/r,s2min,s2max,std::sqrt(e2/r-pow(s2/r,2)),m3/r,hs2/r,hmax);
 fflush(stdout);
}
}
