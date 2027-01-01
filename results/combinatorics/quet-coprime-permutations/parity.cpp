#include <algorithm>
#include <iostream>
#include <numeric>
using namespace std;
int p[18],where[18],legal[18];
bool rel[18][18];
long long first[17];

void insertOdd(int i,unsigned rem) {
    if (!rem) { ++first[p[1]]; return; }
    for (unsigned m=rem&legal[i];m;m&=m-1) {
        int x=__builtin_ctz(m);
        if (!rel[i][where[x-1]] || !rel[i][where[x+1]]) continue;
        p[i]=x;
        where[x]=i;
        insertOdd(i+2,rem^(1u<<x));
        where[x]=0;
    }
}
int main() {
    for (int i=0;i<=16;++i)
        for (int j=0;j<=16;++j)
            rel[i][j]=(i==0 || j==0 || gcd(i,j)==1);
    // Images of the eight even positions cannot be consecutive values.
    for (unsigned s=0;s<(1u<<16);++s) {
        if (__builtin_popcount(s)!=8 || (s&(s<<1))) continue;
        int even[8],len=0;
        for (int x=1;x<=16;++x) if (s>>(x-1)&1u) even[len++]=x;
        unsigned rest=((1u<<17)-2)^(s<<1);
        do {
            for (int k=0;k<8;++k)
                where[p[2*k+2]=even[k]]=2*k+2;
            bool ok=true;
            for (int i=1;i<=15;i+=2) {
                unsigned choices=0;
                for (unsigned r=rest;r;r&=r-1) {
                    int x=__builtin_ctz(r);
                    if (rel[x][p[i-1]] && rel[x][p[i+1]] &&
                        rel[i][where[x-1]] && rel[i][where[x+1]])
                        choices |= 1u<<x;
                }
                legal[i]=choices;
                if (!choices) { ok=false; break; }
            }
            if (ok) insertOdd(1,rest);
            for (int x:even) where[x]=0;
        } while (next_permutation(even,even+8));
    }
    long long t=0;
    for (int i=1;i<=16;++i) {
        cout<<first[i]<<" ";
        t+=first[i];
    }
    cout<<t<<endl;
}
