// Second transfer implementation, using a postorder recurrence with addition
// only. Unsigned arithmetic is exact in Z/(2^64). Compute all n rows directly.
#include <cstdint>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
#include <thread>
#include <numeric>
using namespace std;
using Z=uint64_t;
struct Op{Z *a,*b; size_t len;};
vector<Op> merges[42];
vector<pair<Z*,int>> pieces;
size_t sz[42];
constexpr int leafsize=11;
constexpr size_t width(int n){return n<=0 ? 1:width(n-1)+width(n-2);}

// Given masks with leading 0 or 10, transform the two payloads separately.
// For x with leading 0, the transformed second payload v contributes
// v once for a leading 00 and its first part once more for 010.
// For x with leading 10, only y with leading 0 is allowed.
static inline void combine(Z *a,Z *b,size_t u,size_t v){
    // b starts at offset u + v in a's block. u and v are the sizes of
    // suffix classes at leading bits 00 and 010, respectively.
    for(size_t j=0;j<v;j++) a[u+j]+=b[j];
    for(size_t j=0;j<u;j++){Z x=a[j];a[j]+=b[j];b[j]=x;}
}
template<int bits> inline __attribute__((always_inline)) void base(Z *x){
    if constexpr(bits==1){Z y=x[0];x[0]+=x[1];x[1]=y;}
    if constexpr(bits>=2){
        Z *b=x+width(bits-1);
        base<bits-1>(x);
        base<bits-2>(b);
        combine(x,b,width(bits-2),width(bits-3));
    }
}
void solve(Z *x,int n){
    if(n==leafsize) return base<leafsize>(x);
    if(n==leafsize-1) return base<leafsize-1>(x);
    auto b=x+sz[n-1];
    solve(x,n-1);
    solve(b,n-2);
    combine(x,b,sz[n-2],sz[n-3]);
}
void split(Z *x,int n){
    if(n<=25){pieces.push_back({x,n});return;}
    auto b=x+sz[n-1];
    split(x,n-1);
    split(b,n-2);
    constexpr size_t block=32768;
    for(size_t i=0;i<sz[n-2];i+=block){
        merges[n].push_back({x+i,b+i,min(block,sz[n-2]-i)});
    }
}
int threads;
template<class Fn>void parallel(size_t jobs,Fn fn){
    if(threads==1 || jobs<4){for(size_t i=0;i<jobs;i++)fn(i);return;}
    auto job = [&](size_t k){for(size_t i=k*jobs/threads;i<(k+1)*jobs/threads;i++)fn(i);};
    vector<thread> v;
    for(int t=1;t<threads;t++)v.emplace_back(job,t);
    job(0);
    for(auto &th:v)th.join();
}
int main(int argc,char **argv){
    if(argc!=3){fprintf(stderr,"hs_wrap n threads\n");return 2;}
    int n=atoi(argv[1]);threads=atoi(argv[2]);
    assert(leafsize<=n&&n<=40&&threads>=1&&threads<=16);
    sz[0]=1;sz[1]=2;
    for(int i=2;i<=n;i++)sz[i]=sz[i-1]+sz[i-2];
    vector<Z> state(sz[n],1);
    split(state.data(),n);
    for(int row=1;row<n;row++){
        parallel(pieces.size(),[](size_t i){
            auto t=pieces[i]; solve(t.first,t.second);
        });
        for(int k=26;k<=n;k++){
            parallel(merges[k].size(),[=](size_t i){
                auto op=merges[k][i];
                size_t group=i%((sz[k-2]+32767)/32768);
                size_t v=group*32768>=sz[k-3]?0:min(size_t(32768),sz[k-3]-group*32768);
                for(size_t j=0;j<v;j++)op.a[sz[k-2]+j]+=op.b[j];
                for(size_t j=0;j<op.len;j++){
                    Z x=op.a[j];
                    op.a[j]+=op.b[j];
                    op.b[j]=x;
                }
            });
        }
    }
    printf("%d %llu\n",n,(unsigned long long)accumulate(state.begin(),state.end(),Z(0)));
}
