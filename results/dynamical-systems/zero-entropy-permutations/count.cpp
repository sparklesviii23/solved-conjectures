#include <algorithm>
#include <iostream>
using namespace std;

using Bits=unsigned;
struct Closure { Bits to[16]; };
Bits edge[16];
unsigned long long visit(int i,int last,Bits unused,const Closure &reach) {
    if (!unused) return 1;
    Bits pred=1u<<i;
    for (int j=0;j<i;++j) if (reach.to[j]>>i & 1u) pred |= 1u<<j;
    unsigned long long count=0;
    for (Bits rest=unused;rest;rest &= rest-1) {
        const int v=__builtin_ctz(rest);
        const Bits targets=(1u<<max(v,last))-(1u<<min(v,last));
        if (__builtin_popcount(targets&pred)>1) continue;
        edge[i]=targets;
        Bits forward=targets|(1u<<i);
        for (Bits k=targets & ((1u<<i)-1);k;k &= k-1)
            forward |= reach.to[__builtin_ctz(k)];
        Bits component=pred&forward;
        bool branch=false;
        for (Bits k=component^(1u<<i);k;k &= k-1) {
            Bits a=edge[__builtin_ctz(k)]&component;
            if (a&(a-1)) { branch=true; break; }
        }
        if (branch) continue;
        Closure after=reach;
        for (Bits k=pred;k;k &= k-1)
            after.to[__builtin_ctz(k)] |= forward;
        count += visit(i+1,v,unused^(1u<<v),after);
    }
    return count;
}
int main() {
    Closure init{};
    for (int i=0;i<16;++i) init.to[i]=1u<<i;
    for (int n=1;n<=16;++n) {
        unsigned long long total=0;
        for (int i=0;i<n;++i) {
            auto a=visit(0,i,((1u<<n)-1)^(1u<<i),init);
            cout<<a<<" ";
            total+=a;
        }
        cout<<total<<endl;
    }
}
