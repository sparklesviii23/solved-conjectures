// Independent moving-frontier computation for the two lattice models.
// The default is Z/(2^64). Compile with -DMODULAR to check independent primes.
#include <cstdint>
#include <cstdlib>
#include <cassert>
#include <cstdio>
#include <algorithm>
#include <vector>
#include <thread>
#include <numeric>
#include <string>
using namespace std;
#ifdef MODULAR
using Z=uint32_t;
Z prime;
inline Z plusmod(Z x,Z y) {Z z=x+y;return min(z,z-prime);}
#else
using Z=uint64_t;
inline Z plusmod(Z x,Z y){return x+y;}
#endif
inline Z sum(const Z*x,size_t n){
#ifdef MODULAR
    return accumulate(x,x+n,uint64_t(0))%prime;
#else
    return accumulate(x,x+n,Z(0));
#endif
}
struct Op{Z *a,*b; size_t len; bool keep;};
struct Tile{Z *a;int w;};
struct Final{Z *a,*b;int w;};
size_t sz[44];
int nt;
template<class Fn>void parallel(size_t jobs,Fn fn){
    if(nt==1 || jobs<4){for(size_t i=0;i<jobs;i++) fn(i);return;}
    auto job = [&](size_t k){for(size_t i=k*jobs/nt;i<(k+1)*jobs/nt;i++)fn(i);};
    vector<thread> v;
    for(int t=1;t<nt;t++)v.emplace_back(job,t);
    job(0);
    for(auto &th:v)th.join();
}
// Replace the leftmost unprocessed frontier bit by a new occupancy bit.
// The two neighbors must be zero for this bit to have both values.
// In the kings case, the next old cell two positions away must also be
// empty to allow the new occupancy to be one.
inline void toggle(Z *__restrict a,Z *__restrict b,size_t count) {
   for(size_t j=0;j<count;j++){Z x=a[j];a[j]=plusmod(a[j],b[j]);b[j]=x;}
}
inline void clear1(Z *__restrict a,Z *__restrict b,size_t count) {
   for(size_t j=0;j<count;j++){a[j]=plusmod(a[j],b[j]);b[j]=0;}
}
constexpr int cutoff=10, tile=25;
constexpr size_t fib(int n){return n<=0 ? 1:fib(n-1)+fib(n-2);}
template<bool king,int w> inline __attribute__((always_inline)) void base(Z*x){
   if constexpr(w==1&&!king)toggle(x,x+1,1);
   if constexpr(w>=2) {
     constexpr size_t d=fib(w-1), m=fib(w-2),t=king?fib(w-3):m;
     toggle(x,x+d,t);
     if constexpr(m>t)clear1(x+t,x+d+t,m-t);
     base<king,w-1>(x);
     base<king,w-2>(x+d);
   }
}
template<bool king>void solve(Z*x,int w) {
   if(w==cutoff)return base<king,cutoff>(x);
   if(w==cutoff-1)return base<king,cutoff-1>(x);
   size_t d=sz[w-1],m=sz[w-2],t=king?sz[w-3]:m;
   toggle(x,x+d,t);
   if(king)clear1(x+t,x+d+t,m-t);
   solve<king>(x,w-1);
   solve<king>(x+d,w-2);
}
template<int w> inline __attribute__((always_inline)) void finalblock(const Z*x,Z*y) {
   if constexpr(w==0)y[0]=plusmod(x[0],x[1]);
   if constexpr(w==1){y[0]=plusmod(x[0],x[1]);y[1]=x[2];}
   if constexpr(w>=2) {
     finalblock<w-1>(x,y);
     finalblock<w-2>(x+fib(w),y+fib(w-1));
   }
}
void collapse(const Z*x,Z*y,int w){
   if(w==cutoff)return finalblock<cutoff>(x,y);
   if(w==cutoff-1)return finalblock<cutoff-1>(x,y);
   collapse(x,y,w-1);
   collapse(x+sz[w],y+sz[w-1],w-2);
}
template<bool king>struct Scan{
    vector<Op> operations[44];
    vector<Tile> tiles;
    vector<Final> ends;
    static constexpr size_t block=32768;
    void split(Z*x,int w){
        if(w<=tile){tiles.push_back({x,w});return;}
        size_t d=sz[w-1],m=sz[w-2],t=king?sz[w-3]:m;
        for(size_t j=0;j<t;j+=block)operations[w].push_back({x+j,x+d+j,min(block,t-j),true});
        for(size_t j=t;j<m;j+=block)operations[w].push_back({x+j,x+d+j,min(block,m-j),false});
        split(x,w-1);
        split(x+d,w-2);
    }
    void endsplit(Z*x,Z*y,int w) {
        if(w<=tile){ends.push_back({x,y,w});return;}
        endsplit(x,y,w-1);
        endsplit(x+sz[w],y+sz[w-1],w-2);
    }
    void execute(int w){
        for(int i=w;i>tile;i--)parallel(operations[i].size(),[&](size_t k){
           Op u=operations[i][k];
           if(u.keep)toggle(u.a,u.b,u.len);else clear1(u.a,u.b,u.len);
        });
        parallel(tiles.size(),[&](size_t k){auto t=tiles[k];solve<king>(t.a,t.w);});
        if(king)parallel(ends.size(),[&](size_t k){auto t=ends[k];collapse(t.a,t.b,t.w);});
    }
};
Z run_kings(int n){
    vector<Z> x(sz[n+1]),y(sz[n],1);
    Scan<true> scan;
    scan.split(x.data(),n+1);scan.endsplit(x.data(),y.data(),n);
    #ifdef MODULAR
    // Reflection in the central seam permits an inner product after n/2 transfers.
    // The wraparound check instead performs every transfer.
    int end=n/2+1;
    vector<Z> previous;
#else
    int end=n;
#endif
    for(int r=1;r<end;r++){
#ifdef MODULAR
        if(n%2==0 && r==n/2)previous=y;
#endif
        parallel(scan.ends.size(),[&](size_t k){
           auto t=scan.ends[k];
           copy_n(t.b,sz[t.w],x.data()+(t.b-y.data()));
        });
        fill(x.data()+sz[n],x.data()+sz[n+1],Z(0));
        scan.execute(n+1);
    }
#ifdef MODULAR
    if(n%2)previous=y;
    unsigned __int128 z=0;
    for(size_t j=0;j<y.size();++j) z+=uint64_t(y[j])*previous[j];
    return z%prime;
#else
    return sum(y.data(),y.size());
#endif
}
Z run_triangle(int n){
    vector<Z> x(sz[n]);x[0]=1;
    for(int r=1;r<=n;r++){
        if(r<cutoff){
            switch(r){
                case 1:base<false,1>(x.data());break;case 2:base<false,2>(x.data());break;
                case 3:base<false,3>(x.data());break;case 4:base<false,4>(x.data());break;
                case 5:base<false,5>(x.data());break;case 6:base<false,6>(x.data());break;
                case 7:base<false,7>(x.data());break;case 8:base<false,8>(x.data());break;
                case 9:base<false,9>(x.data());break;
            }
        }else{
            Scan<false> scan;scan.split(x.data(),r);scan.execute(r);
        }
    }
    return sum(x.data(),x.size());
}
int main(int argc,char**argv){
    if(argc<4){fprintf(stderr,"scan {triangle|kings} n threads [primes...]\n");return 2;}
    int n=atoi(argv[2]);nt=atoi(argv[3]);
    assert(nt>=1&&nt<=16);
    sz[0]=1;sz[1]=2;for(int i=2;i<=41;i++)sz[i]=sz[i-1]+sz[i-2];
    bool king=string(argv[1])=="kings";
    if(king){assert(n>=10&&n<=40);}
    else if(string(argv[1])=="triangle"){assert(1<=n&&n<=41);}
    else return 2;
#ifdef MODULAR
    assert(argc>=5);
    for(int k=4;k<argc;k++){
        prime=stoul(argv[k]);assert(prime>2&&prime<(1U<<31));
        Z result=king?run_kings(n):run_triangle(n);
        printf("%d %u %u\n",n,prime,result);fflush(stdout);
    }
#else
    assert(argc==4);
    Z result=king?run_kings(n):run_triangle(n);
    printf("%s %d %llu\n",argv[1],n,(unsigned long long)result);
#endif
}
