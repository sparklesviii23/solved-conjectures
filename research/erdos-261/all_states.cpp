// Cover every strict remainder at n, using delta = min(r,k+2-r).
// For a new level k, delta becomes min(2 delta,k+2-2 delta).
// Enumerate all initial delta values in chunks, then unite their images.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <cassert>
using W=uint64_t;
using U=uint32_t;
using ull=unsigned long long;
template<typename T>
static inline T fold(T d, T k) {
    return std::min<T>(d+d,k+2-(d+d));
}
template<typename T>
void advance_all(std::vector<T> &states, T first, T last) {
    const size_t size=states.size(), chunk=8192;
    for(size_t a=0;a<size;a+=chunk){
        const size_t b=std::min(size,a+chunk);
        for(T k=first+1;k<=last;++k){
            for(size_t i=a;i<b;++i) states[i]=fold(states[i],k);
        }
    }
}
int main(int argc,char **argv){
    if(argc!=4)return 2;
    const W n=std::strtoull(argv[1],nullptr,10), checkpoint=std::strtoull(argv[2],nullptr,10);
    const W H=std::strtoull(argv[3],nullptr,10);
    if(n<2 || n>(W(1)<<31) || checkpoint<n+64 || H<=checkpoint+1 ||
       H>(W(1)<<60) || (H&1) || (checkpoint&1))return 2;
    U k=U(n+64);
    std::vector<W> mark((k+2)/128+1);
    std::vector<U> v;
    const U top=U((n+2)/2);
    for(U first=1;first<=top;first+=8192){
        v.resize(std::min<U>(8192,top-first+1));
        for(U i=0;i<v.size();++i)v[i]=first+i;
        advance_all(v,U(n),k);
        for(U d:v) mark[d>>6] |= W(1)<<(d&63);
    }
    v.clear();
    size_t cnt=0;
    for(W z:mark) cnt+=__builtin_popcountll(z);
    v.reserve(cnt);
    for(size_t i=0;i<mark.size();++i){
        W z=mark[i];
        while(z) {
            v.push_back(U(64*i+__builtin_ctzll(z)));
            z&=z-1;
        }
        mark[i]=0;
    }
    assert(v.size()==cnt && cnt>0);
    std::printf("%u\t%zu\n",k,v.size());
    std::fflush(stdout);
    const W switch_at=std::min(checkpoint,n+(W(1)<<21));
    if((switch_at+2)/128+1>mark.size())mark.resize((switch_at+2)/128+1);
    while(k<switch_at && v.size()>4096){
        U next=U(std::min<W>(switch_at,k+std::min<U>(2048,U(k-n))));
        advance_all(v,k,next);
        k=next;
        size_t kept=0;
        for(U d:v){
            W bit=W(1)<<(d&63);
            W &word=mark[d>>6];
            if(!(word&bit)){word|=bit;v[kept++]=d;}
        }
        v.resize(kept);
        for(U d:v)mark[d>>6]=0;
        if(!((k-n)&(k-n-1))) {
            std::printf("%u\t%zu\n",k,v.size());
            std::fflush(stdout);
        }
    }
    std::vector<W>().swap(mark);
    std::vector<W> live(v.begin(),v.end());
    std::vector<U>().swap(v);
    W j=k;
    while(j<checkpoint && live.size()>1){
        W next=std::min(checkpoint,j+8192);
        advance_all(live,j,next);
        j=next;
        std::sort(live.begin(),live.end());
        live.erase(std::unique(live.begin(),live.end()),live.end());
        if(live.size()==1 || j==checkpoint || !((j-n)&(j-n-1))) {
            std::printf("%llu\t%zu\t%llu\n",ull(j),live.size(),ull(live.front()));
            std::fflush(stdout);
        }
    }
    while(j<checkpoint){
        ++j;
        for(W &x:live) x=fold(x,j);
    }
    if(live.size()>1000){std::fprintf(stderr,"too many cases at checkpoint\n");return 1;}
    // Track whether every predecessor of this state has already split.
    // Once a path has split it has both orientations at every later level.
    struct Node {W d; bool both;};
    std::vector<Node> nodes;
    for(W x:live){
        nodes.push_back({x,2*x==j+2});
        std::printf("checkpoint %llu %llu\n",ull(j),ull(x));
    }
    while(j<H-1 && nodes.size()>1){
        W stop=std::min(H-1,j+65536);
        for(auto &node:nodes){
            W d=node.d;
            bool both=node.both;
            for(W k=j+1;k<=stop;++k){
                d=fold(d,k);
                both |= (2*d==k+2);
            }
            node={d,both};
        }
        j=stop;
        auto count=nodes.size();
        std::sort(nodes.begin(),nodes.end(),[](Node a, Node b){return a.d<b.d;});
        size_t used=0;
        for(auto node:nodes){
            if(used && nodes[used-1].d==node.d)nodes[used-1].both &= node.both;
            else nodes[used++]=node;
        }
        nodes.resize(used);
        if(used<count){
            std::printf("merge by %llu: %zu states\n",ull(j),used);
            std::fflush(stdout);
        }
    }
    if(nodes.size()!=1){std::fprintf(stderr,"unmerged at endpoint\n");return 1;}
    W d=nodes.front().d;
    bool both=nodes.front().both;
    while(j<H-1 && !both){
        d=fold(d,++j);
        both=(2*d==j+2);
    }
    if(!both){std::fprintf(stderr,"missing split\n");return 1;}
    std::printf("both orientations at %llu, delta %llu\n",ull(j),ull(d));
    while(j<H-1)d=fold(d,++j);
    if(2*d!=H){std::fprintf(stderr,"wrong endpoint\n");return 1;}
    std::printf("PASS all strict remainders at %llu, common endpoint %llu\n",ull(n),ull(H));
}
