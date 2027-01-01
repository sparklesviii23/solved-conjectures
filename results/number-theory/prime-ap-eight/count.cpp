#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using Word = std::uint64_t;
using namespace std;

static inline Word window(const Word *w, int start) {
    w += start >> 6;
    int b = start & 63;
    return b ? ((*w >> b) | (w[1] << (64-b))) : *w;
}

int main() {
    constexpr int N = 100000000;
    vector<bool> prime(N,true);
    prime[0] = prime[1] = false;
    for (int p=2;p*p<N;++p) if (prime[p])
        for (int x=p*p;x<N;x+=p) prime[x] = false;
    long long total=0;
    for (int r=1;r<210;++r) if (gcd(r,210)==1) {
        const int n=(N-1-r)/210+1;
        vector<Word> v((n+63)/64 + 2);
        for (int i=0;i<n;++i)
            if (prime[r+210*i]) v[i/64] |= Word(1) << (i%64);
        const Word *a=v.data();
        long long matches=0;
        for (int d=1;7*d<n;++d) {
            for (int j=0;j+7*d<n;j+=64) {
                Word w=a[j/64] & window(a,j+d) & window(a,j+2*d);
                if (!w) continue;
                w &= window(a,j+3*d) & window(a,j+4*d);
                if (!w) continue;
                w &= window(a,j+5*d) & window(a,j+6*d) & window(a,j+7*d);
                matches+=__builtin_popcountll(w);
            }
        }
        cout << r << " " << matches << endl;
        total+=matches;
    }
    cout << "total " << total << endl;
}
