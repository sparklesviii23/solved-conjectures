#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using Word=uint64_t;
inline int image(Word p,int i) { return p>>(4*i)&15; }

void inflate(vector<Word> &out,Word p,int n,int target) {
    unsigned used=0;
    for (int i=0;i<n;++i) {
        if (used>>i & 1u) continue;
        unsigned cyc=0;
        int j=i;
        do { cyc |= 1u<<j; j=image(p,j); } while (j!=i);
        used |= cyc;
        int c=__builtin_popcount(cyc);
        if (target!=n+c && target!=n+2*c) continue;
        int width=1+(target-n)/c, base[17]={};
        for (int h=0;h<n;++h)
            base[h+1]=base[h]+((cyc>>h&1u)?width:1);
        for (unsigned flip=cyc;;flip=(flip-1)&cyc) {
            Word q=0;
            for (int k=0;k<n;++k) {
                int w=base[k+1]-base[k], y=base[image(p,k)];
                for (int h=0;h<w;++h) {
                    int t=(flip>>k&1u)?w-1-h:h;
                    q |= Word(y+t)<<(4*(base[k]+h));
                }
            }
            out.push_back(q);
            if (!flip) break;
        }
    }
}
int main() {
    vector<Word> pool[17];
    pool[1]={0};
    for (int m=1;m<=16;++m) {
        auto &out=pool[m];
        for (int n=(m+2)/3;n<m;++n)
            for (Word p:pool[n]) inflate(out,p,n,m);
        sort(out.begin(),out.end());
        out.erase(unique(out.begin(),out.end()),out.end());
        vector<int> counts(m);
        for (Word p:out) ++counts[image(p,0)];
        for (auto c:counts) cout<<c<<" ";
        cout<<out.size()<<endl;
    }
}
