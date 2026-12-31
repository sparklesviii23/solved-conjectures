// Labeled Eulerian orientations of the square torus, OEIS A054759.
// C++17 with unsigned 128-bit integers. Run as ./ice [width [upper_width]].
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

using U = unsigned __int128;
using Word = unsigned;
template<class A> using Vec = std::vector<A>;

// An exact sum of products in unnormalized base 2^32, never reduced modulo
// any prime. The coefficient bounds in README.md apply to all orders <= 18.
struct Total {
    std::array<U,7> c{};
    void add(U x, U y, unsigned mult) {
        for (int i=0; i<4; i++) {
            U term = U(uint32_t(x >> (32*i))) * mult;
            if (!term) continue;
            for (int j=0; j<4; j++)
                c[i+j] += term * uint32_t(y >> (32*j));
        }
    }
    void include(const Total& other) {
        for (int i=0; i<7; ++i) c[i] += other.c[i];
    }
    std::string decimal() const {
        std::string s="0";
        for (int i=6; i>=0; --i) {
            U carry=c[i];
            for (auto it=s.rbegin(); it!=s.rend(); ++it) {
                carry += U(*it-'0') << 32;
                *it = '0'+int(carry%10);
                carry /= 10;
            }
            while (carry) {
                s.insert(s.begin(),char('0'+int(carry%10)));
                carry /= 10;
            }
        }
        return s;
    }
};

// Relative to the horizontal boundary bit b, x carries the same bit and
// y carries 1-b. Swapping the horizontal and vertical bits preserves their
// sum. Opposite bits permit both orderings, so both new entries equal x+y.
struct Pass {
    struct Link { unsigned i,j; };
    Vec<Vec<Link>> column;
    int side_size;
    Pass(int n, int k, int b, const Vec<Vec<Word>>& masks, const Vec<int>& rank) {
        int side=k+2*b-1;
        side_size = side<0 || side>n ? 0 : int(masks[side].size());
        column.resize(n);
        for (int q=0; q<n; q++) {
            for (Word z:masks[k]) if (int((z>>q)&1)!=b) {
                Word w=z^(1u<<q);
                int i=rank[z], j=rank[w];
                assert(j>=0 && j<side_size && masks[side][j]==w);
                column[q].push_back({unsigned(i), unsigned(j)});
            }
        }
    }
    void apply(Vec<U>& x,Vec<U>& y) const {
        y.assign(side_size,0);
        for (const Vec<Link>& pairs:column) {
            for (Link ij:pairs) {
                U a=x[ij.i]+y[ij.j];
                x[ij.i]=a;
                y[ij.j]=a;
            }
        }
    }
};

struct Row {
    Pass p,q;
    Vec<U> x,y;
    Row(int n,int k,const Vec<Vec<Word>>& masks,const Vec<int>& rank)
        :p(n,k,0,masks,rank),q(n,k,1,masks,rank){}
    void apply(Vec<U>& v) {
        x=v;
        p.apply(v,y);
        q.apply(x,y);
        for (size_t i=0; i<v.size(); ++i) v[i]+=x[i];
    }
};

Word reversed(Word z,int n) {
    Word r=0;
    for (int i=0;i<n;++i) {
        r=(r<<1)|(z&1);
        z>>=1;
    }
    return r;
}

void count(int n) {
    const auto start=std::chrono::steady_clock::now();
    const unsigned size=1u<<n, all=size-1;
    Vec<Vec<Word>> masks(n+1);
    Vec<int> rank(size);
    for (Word z=0; z<size; ++z) {
        int k=__builtin_popcount(z);
        rank[z]=int(masks[k].size());
        masks[k].push_back(z);
    }
    Total answer;
    Vec<unsigned char> used(size,0);
    int covered=0;
    for (int k=0;k*2<=n;k++) {
        Row row(n,k,masks,rank);
        Vec<U> v(masks[k].size()), left;
        int norbits=0, nstates=0;
        Total subtotal;
        for (Word z:masks[k]) {
            if (used[z]) continue;
            // Each distinct profile counts once, including shorter orbits.
            int mult=0;
            for (Word t:{z,reversed(z,n)}) {
                for (int i=0;i<n;++i) {
                    for (Word w:{t,t^all}) if (!used[w]) {
                        used[w]=1;
                        ++mult;
                    }
                    t=((t<<1)&all)|(t>>(n-1));
                }
            }
            norbits++; nstates+=mult;
            std::fill(v.begin(),v.end(),0);
            v[rank[z]]=1;
            for (int j=0;j<n/2;++j) row.apply(v);
            if (n&1) {
                left=v;
                row.apply(v);
            }
            for (size_t i=0;i<v.size();++i)
                subtotal.add(v[i],(n&1)?left[i]:v[i],mult);
        }
        assert(nstates==int(masks[k].size())*(2*k==n?1:2));
        covered+=nstates;
        answer.include(subtotal);
        std::cout<<"sector "<<n<<" "<<k<<" "<<norbits<<" "<<nstates<<" "<<subtotal.decimal()<<std::endl;
    }
    assert(covered==int(size));
    std::cout<<"count "<<n<<" "<<answer.decimal()<<std::endl;
    std::cerr<<n<<" in "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<" seconds\n";
}

int main(int argc,char** argv) {
    int a=argc>1?std::atoi(argv[1]):18;
    int b=argc>2?std::atoi(argv[2]):a;
    if (a<1 || b<a || b>18 || argc>3) return 2;
    for (int n=a;n<=b;n++) count(n);
}
