#include <iostream>
#include <numeric>
using namespace std;

int n, pos[20], cop[19], evenMask;
long long tally(int i,int last,int unused) {
    if (!unused) return 1;
    // The complement of a prefix must have room for the remaining even letters.
    int e=__builtin_popcount(unused&evenMask);
    if (2*e>n-i+1+(last&1)) return 0;
    int avail=cop[last]&unused;
    long long t=0;
    while (avail) {
        int v=__builtin_ctz(avail);
        avail &= avail-1;
        if ((pos[v-1] && !(cop[i]>>pos[v-1]&1)) ||
            (pos[v+1] && !(cop[i]>>pos[v+1]&1))) continue;
        pos[v]=i;
        t+=tally(i+1,v,unused^(1<<v));
        pos[v]=0;
    }
    return t;
}
int main() {
    for (int i=1;i<=16;++i) {
        if (i%2==0) evenMask |= 1<<i;
        for (int j=1;j<=16;++j)
            if (gcd(i,j)==1) cop[i] |= 1<<j;
    }
    for (n=1;n<=16;++n) {
        long long total=0;
        for (int v=1;v<=n;++v) {
            pos[v]=1;
            long long x=tally(2,v,((2<<n)-2)^(1<<v));
            pos[v]=0;
            total+=x;
            cout<<x<<" ";
        }
        cout<<total<<endl;
    }
}
