// Count sets of nonattacking kings on the n x n board modulo given primes.
// Each transfer returns the output and, on demand, the output of its left child.
#include <cstdint>
#include <cstdlib>
#include <algorithm>
#include <array>
#include <cassert>
#include <thread>
#include <vector>
#include <cstdio>
#include <string>
using namespace std;
using Z=uint32_t;
using Wide=unsigned __int128;
size_t f[44];
int nt;
inline Z add(Z x,Z y,Z p){Z v=x+y;return min(v,v-p);}
template<class Fn>void chunk(size_t N,Fn fn){
    if(nt==1 || N<4){for(size_t i=0;i<N;i++)fn(i);return;}
    auto job = [&](size_t k){for(size_t i=k*N/nt;i<(k+1)*N/nt;i++)fn(i);};
    vector<thread> v;
    for(int t=1;t<nt;t++)v.emplace_back(job,t);
    job(0);
    for(auto &th:v)th.join();
}
// Children hold T_{n-1} a, T_{n-2} b. The first child's saved prefix
// equals T_{n-2} a0, which is exactly the bottom part of the output.
template<bool save> inline void merge_rows(Z *__restrict a,Z *__restrict b,Z *__restrict s,size_t m,Z p) {
    for(size_t i=0;i<m;i++) {
        Z u=a[i],v=b[i];
        b[i]=s[i];
        if constexpr(save) s[i]=u;
        a[i]=add(u,v,p);
    }
}
constexpr int cutoff=8;
constexpr int fib(int n){return n<=0?1:fib(n-1)+fib(n-2);}
template<int width,bool save> inline __attribute__((always_inline)) void body(Z *x,Z *s,Z p){
    if constexpr(width==1) {
        Z u=x[0]; if constexpr(save)s[0]=u;
        x[0]=add(u,x[1],p); x[1]=u;
    }
    if constexpr(width>=2) {
        constexpr size_t d=fib(width-1),m=fib(width-2);
        body<width-1,true>(x,s,p);
        body<width-2,false>(x+d,s+d,p);
        merge_rows<save>(x,x+d,s,m,p);
        if constexpr(save)copy(x+m,x+d,s+m);
    }
}
template<bool save> void rec(Z*x,Z*s,int n,Z p){
    if(n==cutoff){body<cutoff,save>(x,s,p);return;}
    if(n==cutoff-1){body<cutoff-1,save>(x,s,p);return;}
    int d=f[n-1],m=f[n-2];
    rec<true>(x,s,n-1,p);
    rec<false>(x+d,s+d,n-2,p);
    merge_rows<save>(x,x+d,s,m,p);
    if constexpr(save)copy(x+m,x+d,s+m);
}
struct Pair{Z *a,*b,*s;size_t len;bool save;};
struct Leaf{Z*x,*s;int n;bool save;};
constexpr size_t step=32768;
struct Work{
    vector<vector<Pair>> levels;
    vector<Leaf> leaf;
    Work(Z*x,Z*s,int n){levels.resize(max(0,n-24));prepare(x,s,n,false,0);}
    void prepare(Z*x,Z*s,int n,bool save,int k){
        if(n<=24){leaf.push_back({x,s,n,save});return;}
        size_t d=f[n-1],m=f[n-2];
        for(size_t j=0;j<m;j+=step)levels[k].push_back({x+j,x+d+j,s+j,min(step,m-j),save});
        if(save)for(size_t j=m;j<d;j+=step)levels[k].push_back({x+j,nullptr,s+j,min(step,d-j),true});
        prepare(x,s,n-1,true,k+1);
        prepare(x+d,s+d,n-2,false,k+1);
    }
    void apply(Z p){
        chunk(leaf.size(),[&](size_t k){auto t=leaf[k];
            if(t.save)rec<true>(t.x,t.s,t.n,p);else rec<false>(t.x,t.s,t.n,p);
        });
        for(auto it=levels.rbegin();it!=levels.rend();++it)chunk(it->size(),[&](size_t k){
            auto t=(*it)[k];
            if(!t.b)copy(t.a,t.a+t.len,t.s);
            else if(t.save)merge_rows<true>(t.a,t.b,t.s,t.len,p);
            else merge_rows<false>(t.a,t.b,t.s,t.len,p);
        });
    }
};
Z dot(const Z *x,const Z *y,size_t n,Z p){
    vector<Z> parts((n+step-1)/step);
    chunk(parts.size(),[&](size_t k){
        Wide s=0;
        for(size_t i=k*step;i<min(n,(k+1)*step);i++)s+=uint64_t(x[i])*y[i];
        parts[k]=s%p;
    });
    Z total=0; for(auto v:parts) total=add(total,v,p);return total;
}
int main(int argc,char **argv){
    if(argc<4){fprintf(stderr,"kings n threads primes...\n");return 2;}
    int n=atoi(argv[1]);nt=atoi(argv[2]);
    assert(cutoff<=n && n<=40 && nt>=1 && nt<=16);
    f[0]=1;f[1]=2;for(int i=2;i<=n;i++)f[i]=f[i-1]+f[i-2];
    size_t N=f[n];
    vector<Z> x(N),s(N),b(n%2?0:N);
    Work plan(x.data(),s.data(),n);
    for(int k=3;k<argc;k++){
        Z p=stoul(argv[k]);assert(2<=p && p<(1U<<31));
        fill(x.begin(),x.end(),1);
        for(int i=0;i<(n-1)/2;i++)plan.apply(p);
        if(n%2==0){
            copy(x.begin(),x.end(),b.begin());
            plan.apply(p);
        }
        Z ans=dot(x.data(),n%2?x.data():b.data(),N,p);
        printf("%d %u %u\n",n,p,ans);fflush(stdout);
    }
}
