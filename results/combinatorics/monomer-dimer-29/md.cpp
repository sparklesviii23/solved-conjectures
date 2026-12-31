// Half-square matching enumeration. Apple clang++ -O3 -std=c++17 -mcpu=native md.cpp -o md
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <cstdio>
#include <cstring>
#include <thread>
#include <string>
#include <vector>
#if defined(__ARM_NEON)
#include <arm_neon.h>
#endif
using U = uint32_t;
using Wide = unsigned __int128;
using namespace std;
static int workers;
template <class F> void parallel(size_t jobs,F fn) {
    if(jobs<2 || workers==1){for(size_t i=0;i<jobs;i++) fn(i);return;}
    auto job = [&](size_t t){
        for (size_t j=t;j<jobs;j+=workers) fn(j);
    };
    vector<thread> v;
    for(int i=1;i<workers;i++) v.emplace_back(job,i);
    job(0);
    for(auto &th:v) th.join();
}
inline U add(U a,U b,U p){U t=a+b;return min(t,t-p);}
inline void step(U *__restrict a,U *__restrict b,U *__restrict c,U *__restrict d,size_t n,U p) {
    for(size_t j=0;j<n;j++){
        U x=a[j],y=b[j],z=c[j],w=d[j];
        a[j]=add(x,y,p); b[j]=x; c[j]=add(x,add(z,w,p),p); d[j]=z;
    }
}
inline void zeta(U *__restrict a,U const *__restrict b,size_t n,U p) {
    for(size_t j=0;j<n;j++)a[j]=add(a[j],b[j],p);
}
#if defined(__ARM_NEON)
inline uint32x4_t add4(uint32x4_t x,uint32x4_t y,uint32x4_t p){
    auto t=vaddq_u32(x,y); return vminq_u32(t,vsubq_u32(t,p));
}
#endif
template<bool transform> void low(U *a,size_t n,int bits,U p) {
    for(int i=bits-(transform?1:2);i>=0;i--){
        size_t stride=1ULL<<i;
#if defined(__ARM_NEON)
        if(i==0 && n>=16) {
            auto m=vdupq_n_u32(p);
            if constexpr(transform){
                for(size_t j=0;j<n;j+=8){
                    auto v=vld2q_u32(a+j);
                    v.val[0]=add4(v.val[0],v.val[1],m);
                    vst2q_u32(a+j,v);
                }
            }else{
                for(size_t j=0;j<n;j+=16){
                    auto v=vld4q_u32(a+j);
                    uint32x4x4_t t;
                    t.val[0]=add4(v.val[0],v.val[1],m);
                    t.val[1]=v.val[0];
                    t.val[2]=add4(v.val[0],add4(v.val[2],v.val[3],m),m);
                    t.val[3]=v.val[2];
                    vst4q_u32(a+j,t);
                }
            }
            continue;
        }
#endif
        if constexpr(transform){
            for(size_t j=0;j<n;j+=2*stride)
                zeta(a+j,a+j+stride,stride,p);
        }else{
            for(size_t j=0;j<n;j+=4*stride)
                step(a+j,a+j+stride,a+j+2*stride,a+j+3*stride,stride,p);
        }
    }
}
template<bool transform> void sweep(U *a,int bits,U p){
    constexpr int arity=transform?1:2;
    int loBits=min(bits,14);
    size_t n=size_t(1)<<bits;
    int high=bits-arity;
    while(high>loBits-arity){
        int lowBit=max(loBits-arity+1,high-5);
        size_t run=1ULL<<min(lowBit,9);
        size_t chunks=(1ULL<<lowBit)/run;
        size_t interval=1ULL<<(high+arity);
        parallel(n/interval*chunks,[=](size_t block){
            U *r=a+(block/chunks)*interval+(block%chunks)*run;
            for(int bit=high;bit>=lowBit;bit--){
                size_t s=1ULL<<bit;
                for(size_t j=0;j<interval;j+=s<<arity)
                    for(size_t k=j;k<j+s;k+=1ULL<<lowBit){
                        if constexpr(transform) zeta(r+k,r+k+s,run,p);
                        else step(r+k,r+k+s,r+k+2*s,r+k+3*s,run,p);
                    }
            }
        });
        high=lowBit-1;
    }
    size_t len=1ULL<<loBits;
    parallel(n/len,[=](size_t i){low<transform>(a+i*len,len,loBits,p);});
}
U signed_squares(const U *a,int n,U p){
    size_t len=1ULL<<min(n,19),chunks=(1ULL<<n)/len;
    vector<U> parts(chunks);
    parallel(chunks,[&](size_t chunk){
        Wide pos=0,neg=0;
        size_t start=chunk*len;
        for(size_t i=start;i<start+len;i+=2){
            uint64_t x=a[i],y=a[i+1];
            if(__builtin_parityll(i))swap(x,y);
            pos+=x*x;neg+=y*y;
        }
        parts[chunk]=(pos%p+p-neg%p)%p;
    });
    U total=0; for(auto v:parts) total=add(total,v,p);return total;
}
int main(int argc,char **argv){
    if(argc<4){fprintf(stderr,"md n threads primes...\n");return 2;}
    int n=atoi(argv[1]); workers=atoi(argv[2]);
    assert(1<=n && n<=29 && workers>=1 && workers<=16);
    size_t count=1ULL<<n;
    U *a=(U*)aligned_alloc(64,max(size_t(64),count*sizeof(U)));
    assert(a);
    for(int k=3;k<argc;k++){
        U p=stoul(argv[k]);
        assert(2<=p && p<(1U<<31));
        auto tic=chrono::steady_clock::now();
        a[0]=1;a[1]=0;
        for(int bits=2;bits<=n;bits++){
            size_t half=1ULL<<(bits-1);
            memset(a+half,0,half*sizeof(U));
            sweep<false>(a,bits,p);
        }
        sweep<true>(a,n,p);
        U value=signed_squares(a,n,p);
        auto toc=chrono::steady_clock::now();
        printf("%d %u %u\n",n,p,value);fflush(stdout);
        fprintf(stderr,"%d %u %.3f s\n",n,p,chrono::duration<double>(toc-tic).count());
    }
    free(a);
}
