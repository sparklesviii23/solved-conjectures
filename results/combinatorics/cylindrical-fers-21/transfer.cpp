#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
#include <algorithm>
#include <cassert>
using namespace std;
using Z=uint32_t;
using Wide=unsigned __int128;

inline Z add(Z a,Z b,Z p){Z s=a+b;return min(s,s-p);}
inline void addto(Z* __restrict u,const Z* __restrict v,int n,Z p){
 for(int i=0;i<n;++i)u[i]=add(u[i],v[i],p);
}
void fers(int n,Z p,vector<Z>& a,const vector<int>& index,vector<Z>& b){
 for(int k=1;k<(int)a.size();k*=2){
  for(int j=0;j<(int)a.size();j+=2*k)addto(a.data()+j+k,a.data()+j,k,p);
 }
 for(int j=0;j<(int)a.size();j++)b[j]=a[index[j]];
 a.swap(b);
}
int main(int argc,char **argv){
 assert(argc>=3);
 int n=atoi(argv[1]);assert(n>=2 && n<=21);
 int N=1<<n;
 vector<int> idx;
 for(int i=0;i<N;i++)
   idx.push_back((N-1)&~((i<<1)|(i>>1)|((i&1)<<(n-1))|(i>>(n-1))));
 for(int k=2;k<argc;k++){
  Z p=strtoul(argv[k],nullptr,10);assert(p>1&&p<(1u<<31));
  vector<Z> a(N,1),b(N),left;
  auto step=[&](){fers(n,p,a,idx,b);};
  for(int i=0;i<(n-1)/2;i++)step();
  if(n%2==0){left=a;step();}
  const auto& c=n%2==0?left:a;
  Wide total=0;
  for(int j=0;j<N;j++)total+=uint64_t(a[j])*c[j];
  printf("%d %u %u\n",n,p,(Z)(total%p));fflush(stdout);
 }
}
