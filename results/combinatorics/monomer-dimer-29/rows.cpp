// Independent computation by scanning rows in raster order.
#include <cstdint>
#include <cstdlib>
#include <cassert>
#include <cstdio>
#include <algorithm>
#include <thread>
#include <vector>
#include <string>
using namespace std;
typedef uint32_t U;
template<typename Fn>void chunk(size_t N,Fn f){
   if(N<4){for(size_t i=0;i<N;i++)f(i);return;}
   auto worker=[&](size_t k){for(size_t i=k*N/4;i<(k+1)*N/4;i++)f(i);};
   thread a(worker,0),b(worker,1),c(worker,2);
   worker(3); a.join(); b.join(); c.join();
}
inline U sum(U x,U y,U p) { U v=x+y; return v>=p?v-p:v; }
void horiz(U *__restrict z,U *__restrict l,U *__restrict r,U *__restrict b,size_t s,U p){
  for(size_t j=0;j<s;j++){
    U a=z[j],e=l[j],c=r[j],d=b[j];
    z[j]=sum(e,a,p); l[j]=a; r[j]=sum(sum(a,d,p),c,p); b[j]=c;
  }
}
void endrow(U *__restrict x,U *__restrict y,size_t n,U p){
   for(size_t j=0;j<n;j++){
      U a=x[j];x[j]=sum(a,y[j],p);y[j]=a;
   }
}
U check(int n,U p){
  size_t N=1ULL<<n,local=min<size_t>(N,65536),len=min<size_t>(local/2,16384);
  vector<U> f(N,0);
  f[0]=1;
  for(int row=0;row<n;row++){
    chunk(N/local,[&](size_t j){
      U* a=f.data()+local*j;
      for(size_t s=1;4*s<=local;s*=2){
        for(size_t i=0;i<local;i+=4*s)
          horiz(a+i,a+i+s,a+i+2*s,a+i+3*s,s,p);
      }
    });
    for(size_t s=local/2;4*s<=N;s*=2){
      chunk((N/4)/len,[&](size_t j){
        size_t k=j*len;
        U* a=f.data()+(k/s)*4*s+k%s;
        horiz(a,a+s,a+2*s,a+3*s,len,p);
      });
    }
    chunk((N/2)/len,[&](size_t j){U* a=f.data()+j*len;endrow(a,a+N/2,len,p);});
  }
  return f[0];
}
int main(int argc,char **argv){
  assert(argc>=3);
  int n=atoi(argv[1]);
  assert(1<=n&&n<=29);
  for(int i=2;i<argc;i++){
    U p=stoul(argv[i]);
    assert(1<p&&p<(1u<<31));
    printf("%d %u %u\n",n,p,check(n,p));fflush(stdout);
  }
}
