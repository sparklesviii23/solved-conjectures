// Second evaluation for n=18. Nine 2-vertex blocks per row, flux masks
// including the horizontal bit, unequal-height half cylinders, decimal limbs.
#include <cstdint>
#include <array>
#include <set>
#include <vector>
#include <cassert>
#include <algorithm>
#include <iostream>

using Big = unsigned __int128;
using Array = std::vector<Big>;
constexpr int n=18, edge=1<<n, mask=edge-1;

int pop(int x) {return __builtin_popcount(x);}

// For every bottom/top pair, sum over both possible internal arrows.
// x and y encode horizontal direction at positions 2, and the two
// vertical directions in positions 0 and 1. Check indegrees directly.
int block(int x,int y) {
    int ways=0;
    for (int internal=0;internal<2;++internal) {
        int left=(x&1)+(1-(y&1))+(x>>2)+(1-internal);
        int right=((x>>1)&1)+(1-((y>>1)&1))+internal+(1-(y>>2));
        if (left==2 && right==2) ++ways;
    }
    return ways;
}

void check_blocks() {
    // At local weight one the three configurations are 1,2,4.
    // At local weight two the order is their complements 6,5,3.
    for (int x=0;x<8;x++) for (int y=0;y<8;y++) {
        int a=x,b=y;
        if (pop(a)>=2) a^=7,b^=7;
        int expected=pop(a)==pop(b) && !(a==2 && b==1);
        assert(block(x,y)==expected);
    }
}

struct Trio {int a,b,c;};
struct Step {
    std::vector<Trio> groups;
    void apply(Big* v) const {
        for (auto [x,y,z]:groups) {
            Big s=v[x]+v[z];
            Big t=s+v[y];
            v[x]=s;
            v[y]=v[z]=t;
        }
    }
};

struct Sweep {
    std::array<Step,n/2> step;
    std::vector<int> start;
    Array work;
    Sweep(int f,int h) {
        std::vector<int> where(2*edge,-1);
        std::vector<int> states;
        for (int x=0;x<2*edge;x++) if (pop(x)==f+h) {
            where[x]=int(states.size());
            states.push_back(x);
            if ((x>>n)==h) start.push_back(where[x]);
        }
        work.resize(states.size());
        for (int k=0;k<n;k+=2) {
            int a=1<<k,b=2<<k,p=a|b|edge;
            for (int x:states) {
                int local=x&p;
                if (local!=a && local!=(p^a)) continue;
                Trio t={where[x],where[x^a^b],where[x^a^edge]};
                assert(t.a>=0 && t.b>=0 && t.c>=0);
                step[k/2].groups.push_back(t);
            }
        }
    }
    void add(const Array& x, Array& result) {
        assert(x.size()==start.size());
        std::fill(work.begin(),work.end(),0);
        for (size_t i=0;i<start.size();i++) work[start[i]]=x[i];
        for (const Step& s:step) s.apply(work.data());
        for (size_t i=0;i<start.size();i++) result[i]+=work[start[i]];
    }
};

// At a fixed vertical output, count choices of vertical inputs and
// horizontal edges via a two-state automaton. Each pair of horizontal
// directions forces the input; the input must be 0 or 1.
unsigned max_degree() {
    unsigned best=0;
    for (int t=0;t<edge;t++) {
        unsigned count=0;
        for (int initial=0;initial<2;initial++) {
            int d[2]={1-initial,initial};
            for (int i=0;i<n;i++) {
                int e[2]={};
                for(int l=0;l<2;l++) for(int r=0;r<2;r++) {
                    int input=((t>>i)&1)+r-l;
                    if (input==0||input==1) e[r]+=d[l];
                }
                std::copy(e,e+2,d);
            }
            count+=d[initial];
        }
        best=std::max(best,count);
    }
    return best;
}

constexpr uint64_t base=10000000000000000000ULL;
struct Sum {
    // Two decimal limbs for each input. A limb product is below 10^38
    // and hence fits in 128 bits. Accumulate in four normalized limbs.
    uint64_t d[4]{};
    void add_at(int i,Big x) {
        while(x) {
            assert(i<4);
            x+=d[i];
            d[i++]=x%base;
            x/=base;
        }
    }
    void product(Big a,Big b) {
        uint64_t x=a%base,y=b%base;
        Big h=a/base,k=b/base;
        add_at(0,Big(x)*y);
        add_at(1,h*y);
        add_at(1,x*k);
        add_at(2,h*k);
    }
    void include(const Sum& s,unsigned w) {
        for (int i=0;i<4;i++) add_at(i,Big(w)*s.d[i]);
    }
    void print() const {
        int i=3;
        while(i>0 && !d[i]) i--;
        std::cout<<d[i];
        while(i>0) {
            std::string t=std::to_string(d[--i]);
            std::cout<<std::string(19-t.size(),'0')<<t;
        }
        std::cout<<std::endl;
    }
};

std::set<int> images(int x) {
    std::set<int> words;
    for(int delta : {-1,1}) for(int offset=0;offset<n;offset++) {
        int t=0;
        for(int i=0;i<n;i++) {
            int j=(n+offset+i*delta)%n;
            t=t*2+((x>>j)&1);
        }
        words.insert(t);
        words.insert(t^mask);
    }
    return words;
}

int main() {
    check_blocks();
    unsigned bound=max_degree();
    std::cout<<"max_degree "<<bound<<std::endl;
    assert(bound==5778);
    Sum total;
    // One representative of each dihedral/complement orbit, chosen
    // as the lexicographically least full word of either weight.
    for(int f=0;f<=n;f++) {
        std::vector<int> labels;
        for(int x=0;x<edge;x++) if(pop(x)==f)labels.push_back(x);
        Sweep a(f,0),b(f,1);
        Array state(labels.size()),next(labels.size()),before;
        Sum part;
        int examined=0;
        for(size_t pos=0;pos<labels.size();pos++) {
            auto orbit=images(labels[pos]);
            if (labels[pos]!=*orbit.begin()) continue;
            examined+=int(orbit.size());
            std::fill(state.begin(),state.end(),0);
            state[pos]=1;
            for(int j=1;j<=10;j++) {
                std::fill(next.begin(),next.end(),0);
                a.add(state,next);
                b.add(state,next);
                state.swap(next);
                if(j==8)before=state;
            }
            Sum entry;
            for(size_t i=0;i<state.size();i++) entry.product(before[i],state[i]);
            part.include(entry,unsigned(orbit.size()));
        }
        total.include(part,1);
        std::cout<<"group "<<f<<" "<<examined<<" ";
        part.print();
    }
    std::cout<<"total ";
    total.print();
}
