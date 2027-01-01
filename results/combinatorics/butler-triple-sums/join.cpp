#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using Bits=uint64_t;
struct Path { Bits sums; int near,far; };

vector<Path> paths(unsigned subset,int end) {
    array<int,9> a{};
    a[0]=1;
    int m=1;
    for (int x=2;x<=15;++x) if (subset>>x&1u) a[m++]=x;
    a[m]=end;
    vector<Path> list;
    do {
        Bits mask=0;
        for (int j=0;j<m-1;++j) mask|=Bits(1)<<(a[j]+a[j+1]+a[j+2]);
        if (__builtin_popcountll(mask)==m-1) list.push_back({mask,a[1],a[m-1]});
    } while (next_permutation(a.begin()+1,a.begin()+m));
    return list;
}
void join(int n) {
    long long byNeighbor[16]={};
    for (int end=2;end<=n;++end) {
        unsigned rest=((2u<<n)-4)^(1u<<end);
        for (unsigned a=rest;a;a=(a-1)&rest) {
            unsigned b=rest^a;
            if ((n==14 && a>b) || __builtin_popcount(a)!=6) continue;
            auto left=paths(a,end),right=paths(b,end);
            for (auto x:left) for (auto y:right) {
                if (n==15 && x.near>y.near) continue;
                if (x.sums&y.sums) continue;
                Bits p=Bits(1)<<(1+x.near+y.near);
                Bits q=Bits(1)<<(end+x.far+y.far);
                if (p!=q && ((p|q)&(x.sums|y.sums))==0)
                    ++byNeighbor[min(x.near,y.near)];
            }
        }
    }
    long long total=0;
    for (int k=2;k<n;++k) {
        total+=byNeighbor[k];
        cout<<byNeighbor[k]<<" ";
    }
    cout<<total<<endl;
}
int main() { join(14); join(15); }
