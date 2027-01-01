#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;
using U=uint32_t;
constexpr int n=15;
constexpr U low=(1u<<n)-1, high=low<<n;
constexpr U ones(int j){return (1u<<j)-1;}
int main(){
    vector<uint8_t> v(1u<<(2*n));
    unsigned count=0;
    for(U x=low;;){
        ++count;
        uint64_t used[4]={};
        for(U left=x;left;left&=left-1){
            int j=__builtin_ctz(left);
            U lower=ones(j+1), prefix=x&~lower;
            for(U right=(~x)&lower;right;right&=right-1){
                int i=__builtin_ctz(right);
                U tail=x&ones(i);
                int k=__builtin_popcount(x&lower)-__builtin_popcount(tail);
                U y=prefix|(ones(k)<<i)|tail;
                if(y==low)continue;
                assert(y<x);
                int h=v[y];
                used[h/64]|=1ULL<<(h%64);
            }
        }
        int g=0;
        while(used[g/64]==~0ULL)g+=64;
        g+=__builtin_ctzll(~used[g/64]);
        assert(g<225);
        v[x]=g;
        if(x==high)break;
        U bit=x&-x, y=x+bit;
        x=y|((y^x)>>(__builtin_ctz(bit)+2));
    }
    printf("states %u\n",count);
    for(int k=1;k<=n;k++)
        printf("square %d %d\n",k,v[(ones(k)<<n)|ones(n-k)]);
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++){
            if(i==1&&j==1){printf("-"); continue;}
            U child=(ones(i-1)<<(2*n-i+1))|(ones(n-i+1)<<(j-1));
            printf(" %d",v[child]);
        }
        puts("");
    }
}
