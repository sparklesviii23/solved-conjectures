// Unit-activity independent-set partition function of a free n x n grid.
// Compile with clang++ -O3 -mcpu=native -std=c++17 hs.cpp -o hs.
#include <cstdint>
#include <cstdlib>
#include <cstdio>
#include <cassert>
#include <algorithm>
#include <chrono>
#include <string>
#include <thread>
#include <vector>
using namespace std;
using U=uint32_t;
using Wide=unsigned __int128;
size_t f[42];
int threads;
static inline U add(U x,U y,U p){U v=x+y;return min(v,v-p);}
static inline U sub(U x,U y,U p){U v=x-y;return min(v,v+p);}
template<typename Fn>void chunk(size_t N,Fn fn){
    if(threads==1 || N<4){for(size_t i=0;i<N;i++)fn(i);return;}
    auto job = [&](size_t k){for(size_t i=k*N/threads;i<(k+1)*N/threads;i++)fn(i);};
    vector<thread> v;
    for(int t=1;t<threads;t++)v.emplace_back(job,t);
    job(0);
    for(auto &th:v)th.join();
}
// Fibonacci ordering. Split legal masks by their leading bits (0 versus 10).
// If T_n[x,y]=[x&y=0] restricted to the legal masks, then
//   T_n(a,b) = (d, head(d) - T_{n-2}(b)), d=T_{n-1}(a+pad(b)).
// pad(b) appends zeros, head selects the first F_n coordinates.
static inline void combine(U *__restrict x,U *__restrict y,size_t n,U p){
   for(size_t j=0;j<n;j++)x[j]=add(x[j],y[j],p);
}
static inline void unpack(U *__restrict x,U *__restrict y,size_t n,U p){
   for(size_t j=0;j<n;j++)y[j]=sub(x[j],y[j],p);
}
constexpr int cutoff=9;
constexpr int fib(int n){return n<=0?1:fib(n-1)+fib(n-2);}
template<int width> inline __attribute__((always_inline)) void small(U *x,U p){
   if constexpr(width==1){U a=x[0];x[0]=add(a,x[1],p);x[1]=a;}
   if constexpr(width>=2){
      U* y=x+fib(width-1);
      combine(x,y,fib(width-2),p);
      small<width-1>(x,p);
      small<width-2>(y,p);
      unpack(x,y,fib(width-2),p);
   }
}
void recurse(U *x,int n,U p){
   if(n==cutoff){small<cutoff>(x,p);return;}
   if(n==cutoff-1){small<cutoff-1>(x,p);return;}
   U *y=x+f[n-1];
   combine(x,y,f[n-2],p);
   recurse(x,n-1,p);
   recurse(y,n-2,p);
   unpack(x,y,f[n-2],p);
}
struct Pair{U *x,*y;size_t len;};
struct Leaf{U *x;int n;};
struct Work{
   vector<vector<Pair>> levels;
   vector<Leaf> leaf;
   Work(U*x,int n){levels.resize(max(0,n-26)); prepare(x,n,0);}
   void prepare(U*x,int n,int level){
      if(n<=26){leaf.push_back({x,n});return;}
      constexpr size_t step=32768;
      U *y=x+f[n-1];
      for(size_t j=0;j<f[n-2];j+=step)
        levels[level].push_back({x+j,y+j,min(step,f[n-2]-j)});
      prepare(x,n-1,level+1);
      prepare(y,n-2,level+1);
   }
   void apply(U p){
     for(auto &v:levels)chunk(v.size(),[&](size_t k){auto t=v[k];combine(t.x,t.y,t.len,p);});
     chunk(leaf.size(),[&](size_t k){auto t=leaf[k];recurse(t.x,t.n,p);});
     for(auto it=levels.rbegin();it!=levels.rend();++it)chunk(it->size(),[&](size_t k){
        auto t=(*it)[k];unpack(t.x,t.y,t.len,p);
     });
   }
};
U dot(const U *x,const U *y,size_t n,U p){
    constexpr size_t step=32768;
    vector<U> parts((n+step-1)/step);
    chunk(parts.size(),[&](size_t k){
        Wide s=0;
        for(size_t i=k*step;i<min(n,(k+1)*step);i++)s+=uint64_t(x[i])*y[i];
        parts[k]=s%p;
    });
    U total=0; for(auto v:parts) total=add(total,v,p);return total;
}
int main(int argc,char **argv){
    if(argc<4){fprintf(stderr,"hs n threads primes...\n");return 2;}
    int n=atoi(argv[1]);threads=atoi(argv[2]);
    assert(cutoff<=n && n<=40 && threads>=1 && threads<=16);
    f[0]=1;f[1]=2;for(int i=2;i<=n;i++)f[i]=f[i-1]+f[i-2];
    size_t N=f[n];
    vector<U> a(N),b(n%2?0:N);
    Work plan(a.data(),n);
    for(int k=3;k<argc;k++){
        U p=stoul(argv[k]);assert(2<=p && p<(1U<<31));
        auto tic=chrono::steady_clock::now();
        fill(a.begin(),a.end(),1);
        for(int i=0;i<(n-1)/2;i++)plan.apply(p);
        if(n%2==0){
            copy(a.begin(),a.end(),b.begin());
            plan.apply(p);
        }
        U ans=dot(a.data(),n%2?a.data():b.data(),N,p);
        auto toc=chrono::steady_clock::now();
        printf("%d %u %u\n",n,p,ans);fflush(stdout);
        fprintf(stderr,"%d %u %.3f s\n",n,p,chrono::duration<double>(toc-tic).count());
    }
}
