#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
#include <algorithm>
#include <cassert>
using namespace std;
using Z=uint32_t;
using Wide=unsigned __int128;
int f[34];
inline Z add(Z a,Z b,Z p){Z s=a+b;return min(s,s-p);}
inline void addto(Z* __restrict u,const Z* __restrict v,int n,Z p){
 for(int i=0;i<n;++i)u[i]=add(u[i],v[i],p);
}
template<bool transpose> void zeta(Z* a,int n,Z p){
 if(n==0)return;
 int t=f[n-1],len=f[max(n-2,0)];
 if(!transpose)addto(a+t,a,len,p);
 zeta<transpose>(a,n-1,p);
 if(n>1)zeta<transpose>(a+t,n-2,p);
 if(transpose)addto(a,a+t,len,p);
}
void masks(vector<uint64_t>& x,int n,uint64_t m){
 if(n<=0){x.push_back(m);return;}
 masks(x,n-1,m);
 masks(x,n-2,m|(1ULL<<(n-1)));
}
void wazir(int n,Z p,vector<Z>& a, const vector<unsigned char>& flags){
 zeta<true>(a.data(),n,p);
 for(int j=0;j<f[n];j++){
   Z v=a[j];
   if(flags[j]&1)a[j]=v?p-v:0;
 }
 zeta<false>(a.data(),n,p);
 for(int j=f[n-1];j<f[n];j++)if(flags[j]&2)a[j]=0;
}
int main(int argc,char **argv){
 assert(argc>=3);
 int n=atoi(argv[1]);assert(n>=2 && n<=33);
 f[0]=1;f[1]=2;for(int i=2;i<=n;++i)f[i]=f[i-1]+f[i-2];
 int N=f[n];
 vector<unsigned char> flags(N,0);
 {
  vector<uint64_t>x;masks(x,n,0);assert(x.size()==N);
  for(int j=0;j<N;j++) flags[j]=__builtin_parityll(x[j]) + 2*((x[j]&1)&&(x[j]>>(n-1)));
 }
 for(int k=2;k<argc;k++){
  Z p=strtoul(argv[k],nullptr,10);assert(p>1&&p<(1u<<31));
  vector<Z> a(N),left;
  for(int j=0;j<N;j++)a[j]=1-(flags[j]>>1);
  auto step=[&](){wazir(n,p,a,flags);};
  for(int i=0;i<(n-1)/2;i++)step();
  if(n%2==0){left=a;step();}
  const auto& c=n%2==0?left:a;
  Wide total=0;
  for(int j=0;j<N;j++)total+=uint64_t(a[j])*c[j];
  printf("%d %u %u\n",n,p,(Z)(total%p));fflush(stdout);
 }
}
