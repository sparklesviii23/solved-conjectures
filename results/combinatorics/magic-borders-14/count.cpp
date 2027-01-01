#include <algorithm>
#include <array>
#include <iostream>
#include <map>
#include <vector>
using namespace std;

using Counts=array<int,6>; // top lows, top highs, left lows, left highs, NW, NE
using Number=unsigned long long;
constexpr int dx[6]={1,-1,0,0,1,1}, dy[6]={0,0,1,-1,1,-1};
int low(int k,int a) { return k*(2*a+k-1)/2; }
int high(int k,int b) { return k*(2*b-k-1)/2; }
struct Band { int lo,hi; };
Band band(int a,int b,int x,int y,int i,int m) {
    return {max(low(a,0)-high(b,i),low(y,i)-high(x,m)),
            min(high(a,i)-low(b,0),high(y,m)-low(x,i))};
}
struct Box {
    Band u,v;
    vector<Number> f;
    Box(int i,int m,Counts a,int h) {
        int p=a[0]+a[4]+a[5],q=a[1],s=a[2]+a[4],t=a[3]+a[5];
        u=band(p,q,h-p,h-q,i,m);
        v=band(s,t,h-s,h-t,i,m);
        f.resize(max(0,u.hi-u.lo+1)*max(0,v.hi-v.lo+1));
    }
    Number *row(int x) { return f.data()+(x-u.lo)*(v.hi-v.lo+1); }
    void add(Box &b,int a,int c) {
        int lo=max(b.v.lo,v.lo-c),hi=min(b.v.hi,v.hi-c);
        if (hi<lo) return;
        for (int x=max(b.u.lo,u.lo-a);x<=min(b.u.hi,u.hi-a);++x) {
            Number *src=b.row(x)+(lo-b.v.lo),*dst=row(x+a)+(lo+c-v.lo);
            for (int j=0;j<=hi-lo;++j) dst[j]+=src[j];
        }
    }
};
Number ordered(int n) {
    int m=2*n-2,h=n/2;
    Counts end={h-2,h,h-1,h-1,1,1};
    map<Counts,Box> layer,after;
    layer.try_emplace(Counts{},0,m,Counts{},h).first->second.f[0]=1;
    for (int i=0;i<m;++i) {
        for (auto &[key,b]:layer) if (!b.f.empty()) {
            for (int j=0;j<6;++j) if (key[j]<end[j]) {
                Counts dest=key;
                ++dest[j];
                auto &out=after.try_emplace(dest,i+1,m,dest,h).first->second;
                out.add(b,dx[j]*i,dy[j]*i);
            }
        }
        layer.swap(after);
        after.clear();
    }
    return layer.at(end).f[0];
}
int main() {
    for (int n=4;n<=14;n+=2) {
        auto x=ordered(n);
        cout<<n<<" "<<x<<" "<<x/2<<endl;
    }
}
