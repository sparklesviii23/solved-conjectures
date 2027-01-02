// Verify a common ending for all strict integer remainders at level n.
// At level k, h=|2r-(k+2)| is in [0,k] with the parity of k.
// Both strict continuations from a zero lead to the same next h.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <limits>
using U = uint32_t;
using Wide = uint64_t;
static inline U step(U h, U k) {
    U y=h+h;
    return y>=k ? y-k : k-y;
}
int main(int argc, char **argv) {
    if (argc!=4) return 2;
    Wide n0=std::strtoull(argv[1],nullptr,10);
    Wide split0=std::strtoull(argv[2],nullptr,10);
    Wide H=std::strtoull(argv[3],nullptr,10);
    if (n0<2 || split0<n0 || split0>2147483647 || H<=split0+1 ||
        H>std::numeric_limits<Wide>::max()/4) return 2;
    const U n=U(n0), split=U(split0);
    std::vector<U> v(n/2+1);
    for (U i=0;i<v.size();++i) v[i]=2*i+(n&1);
    std::vector<Wide> bits(split/128+1);
    U k=n;
    U stride=2;
    while (v.size()>1 && k<split) {
        const U p=std::min(k+stride,split);
        while(k<p) {
            ++k;
            for (auto &h:v) h=step(h,k);
        }
        size_t len=0;
        for (auto h:v) {
            const Wide bit=Wide(1)<<((h>>1)&63);
            auto &w=bits[h>>7];
            if (!(w&bit)) {w|=bit; v[len++]=h;}
        }
        v.resize(len);
        for (auto h:v) bits[h>>7]=0;
        if (stride<128) stride*=2;
        if (k==split || v.size()==1 || !((k-n+2)&(k-n+1))) {
            std::printf("%u\t%zu\t%u\n",k,v.size(),v.front());
            std::fflush(stdout);
        }
    }
    if(v.size()!=1) {std::fprintf(stderr,"multiple absolute states at target\n");return 1;}
    Wide h=v.front();
    while (k<split) {++k; h=step(U(h),k);}
    if (h!=0) {std::fprintf(stderr,"missing split\n");return 1;}
    std::printf("split %u\n",split);
    for (Wide i=split0+1;i<H;++i) {
        Wide y=h+h; h=(y>=i ? y-i : i-y);
    }
    if (h!=1) {std::fprintf(stderr,"no unit at the requested level\n");return 1;}
    std::printf("PASS all integer strict remainders at %u, common endpoint %llu\n",n,(unsigned long long)H);
}
