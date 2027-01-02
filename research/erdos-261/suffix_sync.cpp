// Cover all possible remainders at level 2^m using their last m bits,
// then propagate the ordinary positive representative until the split.
// No absolute-state recurrence or signed arithmetic is used.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <limits>
#include <cassert>
using W=uint64_t;
using V=std::vector<W>;
constexpr W lim=W(1)<<60;

V seed(unsigned m) {
    W N=W(1)<<m, len=N>>6, mask=len-1;
    V old(len), next(len);
    old[0]=1;
    for (unsigned j=1;j<m;++j) {
        W jump=(W(j)<<j) & (N-1);
        W a=jump>>6, b=jump&63;
        if(!jump)continue;
        if (b) {
            for(W i=0;i<len;++i) {
                W u=old[(i-a)&mask]<<b, v=old[(i-a-1)&mask]>>(64-b);
                next[i]=old[i]|u|v;
            }
        } else {
            for(W i=0;i<len;++i)next[i]=old[i]|old[(i-a)&mask];
        }
        old.swap(next);
    }
    V().swap(next);
    size_t cnt=0;
    for(W x:old) cnt+=__builtin_popcountll(x);
    V v;
    v.reserve(cnt);
    for(W i=0;i<len;++i){
        W x=old[i];
        while(x){
            W r=64*i+__builtin_ctzll(x);
            v.push_back(r?r:N);
            x &= x-1;
        }
    }
    assert(v.size()==cnt);
    return v;
}

int main(int argc,char **argv){
    if(argc!=4)return 2;
    W m=std::strtoull(argv[1],nullptr,10), split=std::strtoull(argv[2],nullptr,10);
    W H=std::strtoull(argv[3],nullptr,10);
    if(m<6 || m>31 || (W(1)<<m)>split || H<=split+1 || H>lim || (split&1) || (H&1))return 2;
    const W N=W(1)<<m;
    V v=seed(unsigned(m));
    W k=N;
    std::printf("seed at %llu: %zu\n",(unsigned long long)N,v.size());
    std::fflush(stdout);
    W stride=32;
    V mark((N>>6)+1);
    // Each positive representative gives a strict prefix. If two agree
    // at this level, use the same future up to the split.
    while(k<split && v.size()>1){
        W end=std::min(k+stride,split);
        while(k<end){
            ++k;
            for(W &r:v){
                W y=r+r;
                r=y>k?y-k:y;
            }
        }
        if(v.size()>4096 && k<2*N) {
            if(mark.size()<=k/64)mark.resize(k/64+1);
            size_t len=0;
            for(W r:v) {
                W &z=mark[r>>6];
                W b=W(1)<<(r&63);
                if(!(z&b)){z|=b;v[len++]=r;}
            }
            v.resize(len);
            for(W r:v)mark[r>>6]=0;
        }else{
            V().swap(mark);
            std::sort(v.begin(),v.end());
            v.erase(std::unique(v.begin(),v.end()),v.end());
        }
        if(v.size()==1 || k==split || ((k-N)&(k-N-1))==0){
            std::printf("%llu\t%zu\t%llu\n",(unsigned long long)k,v.size(),(unsigned long long)v.front());
            std::fflush(stdout);
        }
        if(k-N>=stride*4 && stride<4096)stride*=2;
    }
    if(v.size()!=1) {std::fprintf(stderr,"unmerged at split\n");return 1;}
    W r=v.front();
    while(k<split){
        ++k;
        r+=r;
        if(r>k)r-=k;
    }
    if(2*r!=split+2){std::fprintf(stderr,"missed split\n");return 1;}
    std::printf("split %llu\n",(unsigned long long)split);
    // The two orientations attainable at split+1 are 1 and split+2.
    // Follow one until H-1. The complement follows by flipping each bit.
    r=1;
    for(k=split+2;k<H;++k){
        r+=r;
        if(r>k)r-=k;
    }
    if(2*r!=H && 2*r!=H+2){std::fprintf(stderr,"no common end\n");return 1;}
    std::printf("PASS n <= %llu, r at H-1 = %llu, H = %llu\n",
               (unsigned long long)(N-m),(unsigned long long)r,(unsigned long long)H);
}
