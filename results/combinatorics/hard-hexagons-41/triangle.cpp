// Unit-activity hard hexagons on triangular boards of sides 1 through n.
// Inputs and outputs are legal rows in lexicographic order.
#include <cstdint>
#include <cstdlib>
#include <algorithm>
#include <cassert>
#include <thread>
#include <vector>
#include <cstdio>
#include <string>
using namespace std;
using Z=uint32_t;
size_t f[44]; int nt;
inline Z add(Z x,Z y,Z p){Z v=x+y;return min(v,v-p);}
template<class Fn>void chunk(size_t N,Fn fn){
    if(nt==1 || N<4){for(size_t i=0;i<N;i++)fn(i);return;}
    auto job = [&](size_t k){for(size_t i=k*N/nt;i<(k+1)*N/nt;i++)fn(i);};
    vector<thread> v;
    for(int t=1;t<nt;t++)v.emplace_back(job,t);
    job(0);
    for(auto &th:v)th.join();
}
// T_n(a,b)=(u+pad(v),head(u)), for u=T_{n-1}a, v=T_{n-2}b.
inline void merge_rows(Z *__restrict x,Z *__restrict y,size_t n,Z p){
    for(size_t j=0;j<n;j++){Z u=x[j];x[j]=add(u,y[j],p);y[j]=u;}
}
constexpr int cutoff=8;
constexpr int fib(int n){return n<=0?1:fib(n-1)+fib(n-2);}
template<int width> inline __attribute__((always_inline)) void body(const Z *x,Z *y,Z p){
   if constexpr(width==0)y[0]=x[0];
   if constexpr(width==1)y[0]=y[1]=x[0];
   if constexpr(width>=2){
       body<width-1>(x,y,p);
       body<width-2>(x+fib(width-2),y+fib(width-1),p);
       merge_rows(y,y+fib(width-1),fib(width-2),p);
   }
}
void rec(const Z *x,Z *y,int n,Z p){
    if(n==cutoff){body<cutoff>(x,y,p);return;}
    if(n==cutoff-1){body<cutoff-1>(x,y,p);return;}
    rec(x,y,n-1,p);
    rec(x+f[n-2],y+f[n-1],n-2,p);
    merge_rows(y,y+f[n-1],f[n-2],p);
}
struct Pair{Z *a,*b;size_t len;};
struct Leaf{const Z*x;Z*y;int n;};
constexpr size_t step=32768;
struct Work{
    vector<vector<Pair>> levels;
    vector<Leaf> leaf;
    Work(const Z*x,Z*y,int n){levels.resize(max(0,n-24));prepare(x,y,n,0);}
    void prepare(const Z*x,Z*y,int n,int k){
        if(n<=24){leaf.push_back({x,y,n});return;}
        size_t d=f[n-1],m=f[n-2];
        for(size_t j=0;j<m;j+=step)levels[k].push_back({y+j,y+d+j,min(step,m-j)});
        prepare(x,y,n-1,k+1);
        prepare(x+m,y+d,n-2,k+1);
    }
    void apply(Z p){
        chunk(leaf.size(),[&](size_t k){auto t=leaf[k]; rec(t.x,t.y,t.n,p);});
        for(auto it=levels.rbegin();it!=levels.rend();++it)chunk(it->size(),[&](size_t k){
            auto t=(*it)[k];merge_rows(t.a,t.b,t.len,p);
        });
    }
};
Z sum_row(const Z *x,size_t n,Z p){
    vector<Z> parts((n+step-1)/step);
    chunk(parts.size(),[&](size_t k){
        uint64_t s=0;
        for(size_t i=k*step;i<min(n,(k+1)*step);i++)s+=x[i];
        parts[k]=s%p;
    });
    Z total=0; for(auto v:parts) total=add(total,v,p);return total;
}
int main(int argc,char **argv){
    if(argc<4){fprintf(stderr,"triangle n threads primes...\n");return 2;}
    int n=atoi(argv[1]);nt=atoi(argv[2]);
    assert(cutoff<=n && n<=41 && nt>=1 && nt<=16);
    f[0]=1;f[1]=2;for(int i=2;i<=n;i++)f[i]=f[i-1]+f[i-2];
    vector<Z> x(f[n]),y(f[n-1]);
    vector<Work> plans;
    for(int i=cutoff+1;i<=n;i++){
        bool end=(n-i)%2==0;
        plans.emplace_back(end?y.data():x.data(),end?x.data():y.data(),i);
    }
    for(int k=3;k<argc;k++){
        Z p=stoul(argv[k]);assert(2<=p && p<(1U<<31));
        Z* a=n%2==0?x.data():y.data(),*b=n%2==0?y.data():x.data();
        a[0]=1;
        printf("0 %u 1\n",p);
        for(int i=1;i<=n;i++){
            // Alternate buffers. a carries the preceding row, b is the output.
            if(i<=cutoff){
              switch(i){
               case 1:body<1>(a,b,p);break;case 2:body<2>(a,b,p);break;
               case 3:body<3>(a,b,p);break;case 4:body<4>(a,b,p);break;
               case 5:body<5>(a,b,p);break;case 6:body<6>(a,b,p);break;
               case 7:body<7>(a,b,p);break;case 8:body<8>(a,b,p);break;
              }
            }else plans[i-cutoff-1].apply(p);
            printf("%d %u %u\n",i,p,sum_row(b,f[i],p));swap(a,b);
        }
        fflush(stdout);
    }
}
