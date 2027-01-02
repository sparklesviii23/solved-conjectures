// Cover all strict integer remainders at level K using 22 low digits,
// then merge identical complementary distances until a common checkpoint.
// For an independent tail verification run orbit_probe.cpp from that checkpoint.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <cassert>
using W=uint64_t;
using List=std::vector<W>;
using LL=unsigned long long;
constexpr W t=22, N=W(1)<<t; constexpr size_t chunk=8192;

static List permitted(W k) {
    // All residues of sum_{i<t} (i-k) 2^i b_i (mod 2^t).
    List a(1,0);
    for(W i=0;i<t;++i){
        W offset=(((i+N-(k%N))%N)<<i)%N;
        size_t old=a.size();
        for(size_t j=0;j<old;++j) a.push_back((a[j]+offset)%N);
    }
    std::sort(a.begin(),a.end());
    a.erase(std::unique(a.begin(),a.end()),a.end());
    return a;
}
static inline W advance_one(W d,W k) {
    return std::min(d+d,k+2-(d+d));
}
static void advance(List &v,W k,W last) {
    for(size_t a=0;a<v.size();a+=chunk){
        const size_t b=std::min(v.size(),a+chunk);
        for(W j=k+1;j<=last;++j){
            for(size_t i=a;i<b;++i) v[i]=advance_one(v[i],j);
        }
    }
}
static inline void record(List &out,const List &v){
    // d is even because the level is even.
    for(W d:v) out[d>>7] |= W(1)<<((d>>1)&63);
}
template<class F> void visit(const List &packed,F add){
    for(size_t i=0;i<packed.size();++i){
        W word=packed[i];
        while(word){
            add(W(128)*i+2*__builtin_ctzll(word));
            word&=word-1;
        }
    }
}
static inline size_t size_at(W k){
    return (k+2)/256+1;
}
static void report(W k, W count){
    std::printf("%llu\t%llu\n",LL(k),LL(count));
    std::fflush(stdout);
}
static size_t pop(const List &v){
    size_t cnt=0;
    for(W w:v)cnt+=__builtin_popcountll(w);
    return cnt;
}
int main(int argc,char **argv){
    if(argc!=4)return 2;
    W K=std::strtoull(argv[1],nullptr,10);
    W target=std::strtoull(argv[2],nullptr,10);
    W expected=std::strtoull(argv[3],nullptr,10);
    if(K<2 || K>10000000000ULL || (K&1) || target<=K+4096 ||
       target>W(1)<<50 || (target&1))return 2;
    W k=K+t;
    List a=permitted(k);
    std::printf("permitted suffix residues %zu\n",a.size());
    List buf;
    buf.reserve(chunk);
    W stop=k+64;
    List packed(size_at(stop));
    auto flush=[&](List &w){
        advance(buf,k,stop);
        record(w,buf);
        buf.clear();
    };
    for(W off=0;off<=(k+2)/2;off+=N)for(W v:a){
        const W x=off+v;
        if(x==0||x>(k+2)/2)continue;
        buf.push_back(x);
        if(buf.size()==chunk)flush(packed);
    }
    flush(packed);
    List().swap(a);
    k=stop;
    size_t cnt=pop(packed);
    report(k,cnt);
    if(!cnt)return 1;
    W stride=128;
    while(cnt>20000000 && k+stride<=K+4096){
        stop=k+stride;
        List w(size_at(stop));
        visit(packed,[&](W x){
            buf.push_back(x);
            if(buf.size()==chunk)flush(w);
        });
        flush(w);
        packed.swap(w);
        k=stop;
        cnt=pop(packed);
        report(k,cnt);
        stride*=2;
    }
    if(cnt>30000000 || !cnt)return 1;
    List v;
    v.reserve(cnt);
    visit(packed,[&](W x){v.push_back(x);});
    if(v.size()!=cnt)return 1;
    // Keep a bit set only while there are many live values.
    while(v.size()>4096 && k<target && k<K+(W(1)<<24)){
        const W next=std::min(target,k+std::min<W>(k-K,4096));
        advance(v,k,next);
        k=next;
        packed.assign(size_at(k),0);
        size_t used=0;
        for(W d:v){
            W bit=W(1)<<((d>>1)&63);
            W &word=packed[d>>7];
            if(!(word&bit)){word|=bit; v[used++]=d;}
        }
        v.resize(used);
        if((k-K)%65536<4096 || k-K<65536)report(k,used);
    }
    List().swap(packed);
    W threshold=4096;
    while(v.size()>1 && k<target){
        W next=std::min(target,k+16384);
        advance(v,k,next);
        k=next;
        std::sort(v.begin(),v.end());
        v.erase(std::unique(v.begin(),v.end()),v.end());
        if(v.size()<=threshold || k==target){
            report(k,v.size());
            threshold=v.size()/2;
        }
    }
    if(v.size()>32)return 1;
    std::printf("at %llu\n",LL(k));
    for(W d:v) std::printf("delta %llu\n",LL(d));
    if(v.size()!=1)return 1;
    W d=v.front();
    while(k<target) d=advance_one(d,++k);
    const W h=target+2-2*d;
    std::printf("level %llu absolute state %llu\n",LL(target),LL(h));
    if(h!=expected)return 1;
    std::printf("PASS all at %llu reach the specified absolute state\n",LL(K));
}
