// Finite consistency checks, independent of the quantifiers in PROOF.md.
// Build with g++ -O3 -std=c++17 check.cpp -o /tmp/wl-check && /tmp/wl-check
#include <algorithm>
#include <array>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <stdexcept>
#include <vector>
using namespace std;

constexpr int M = 8;
using Row = array<int,M>;
int n;
Row graph;
array<Row,M> col;
long long near_pairs, prime_width_one, module_roots;
int bit(int x) { return 1 << x; }
int full() { return bit(n)-1; }
int count_bits(int x) { return __builtin_popcount(x); }
int first(int x) { return __builtin_ctz(x); }
void require(bool ok, const char* msg) {
    if (ok) return;
    cerr << "Failure " << msg << " at adjacency masks";
    for (int i=0;i<n;++i) cerr << " " << graph[i];
    cerr << endl;
    throw runtime_error(msg);
}
void add_edge(int x,int y) { graph[x]|=bit(y); graph[y]|=bit(x); }

void stable() {
    for(int i=0;i<n;++i) for(int j=0;j<n;++j)
        col[i][j]=(i==j ? 2 : !!(graph[i]&bit(j)));
    int prior=0;
    for(;;) {
        map<array<int,M+1>, int> index;
        auto next=col;
        for(int i=0;i<n;++i) for(int j=0;j<n;++j) {
            array<int,M+1> sig{};
            for(int z=0;z<n;++z) sig[z]=M*M*col[i][z]+col[z][j];
            sort(sig.begin(),sig.begin()+n);
            sig[M]=col[i][j];
            next[i][j]=index.emplace(sig, int(index.size())).first->second;
        }
        col=next;
        if(int(index.size())==prior) return;
        prior=int(index.size());
    }
}

bool connected(bool complement) {
    int a=1,b=0;
    while(a!=b) {
        b=a;
        for(int x=b;x;x&=x-1)
            a|=graph[first(x)]^(complement?full():0);
    }
    return a==full();
}

// Enumerate arbitrary width-one contractions. Multiple disjoint red edges
// are permitted in this check. Input graph is never contracted in place.
set<vector<int>> dead;
bool can_contract(const vector<int>& P) {
    if(P.size()<=2) return true;
    if(dead.count(P)) return false;
    int seen=0;
    for(int a:P) for(int b:P) if(a<b) {
        bool edge=false, nonedge=false;
        for(int t=a;t;t&=t-1) {
            int mask=graph[first(t)]&b;
            edge|=(mask!=0);
            nonedge|=(mask!=b);
        }
        if(edge && nonedge) {
            if(seen&(a|b)) return false;
            seen|=a|b;
        }
    }
    for(int a:P) for(int b:P) if(a<b) {
        vector<int> Q{a|b};
        for(int x:P) if(x!=a&&x!=b) Q.push_back(x);
        sort(Q.begin(),Q.end());
        if(can_contract(Q)) return true;
    }
    dead.insert(P);
    return false;
}
void check(bool permutation) {
    bool no_twins=true;
    vector<pair<int,int>> near;
    for(int i=0;i<n;++i) for(int j=0;j<i;++j) {
        int d=count_bits((graph[i]^graph[j])&~(bit(i)|bit(j)));
        if(!d) no_twins=false;
        if(d==1) near.emplace_back(i,j);
    }
    bool both=connected(false)&&connected(true);
    if(!both && (!permutation||!no_twins)) return;
    stable();
    if(permutation&&no_twins) for(auto [x,y]:near) {
        int a=count(col[x].begin(),col[x].begin()+n,col[x][y]);
        int b=count(col[y].begin(),col[y].begin()+n,col[y][x]);
        require(a==1||b==1,"near pair");
        ++near_pairs;
    }
    if(!both) return;
    Row module{};
    for(int s=1;s<full();++s) {
        bool ok=true;
        for(int t=full()^s;t;t&=t-1) {
            int a=graph[first(t)]&s;
            if(a && a!=s) { ok=false; break; }
        }
        if(ok) for(int t=s;t;t&=t-1) module[first(t)]|=s;
    }
    bool discrete=false, prime=true;
    for(int r=0;r<n;++r) {
        ++module_roots;
        prime &= module[r]==bit(r);
        map<int,int> cell;
        for(int x=0;x<n;++x) if(r!=x) cell[col[r][x]]|=bit(x);
        discrete|=(int(cell.size())==n-1);
        // Compute reachability on cells using just one representative.
        int inferred=bit(r);
        for(auto [k,d]:cell) {
            int reached=d,before=0;
            while(before!=reached) {
                before=reached;
                for(auto [k1,u]:cell) if(u&before) {
                    int arcs=(graph[first(u)]^graph[r])&~bit(first(u));
                    for(auto [k2,v]:cell) if(arcs&v) reached|=v;
                }
            }
            if(reached!=(full()^bit(r))) inferred|=d;
        }
        require(inferred==module[r],"source SCC versus maximal module");
    }
    if(prime) {
        vector<int> P;
        for(int i=0;i<n;++i) P.push_back(bit(i));
        dead.clear();
        if(can_contract(P)) {
            ++prime_width_one;
            require(discrete,"discrete root");
        }
    }
}
int main() {
    for(bool permutation:{false,true}) {
        near_pairs=prime_width_one=module_roots=0;
        int inputs=0;
        for(n=4;n<=(permutation?M:6);++n) {
            if(permutation) {
                Row p{};
                iota(p.begin(),p.end(),0);
                do {
                    graph={};
                    for(int i=0;i<n;++i) for(int j=0;j<i;++j)
                        if(p[j]>p[i]) add_edge(i,j);
                    check(true); ++inputs;
                } while(next_permutation(p.begin(),p.begin()+n));
            } else {
                for(int g=0;g<bit(n*(n-1)/2);++g) {
                    graph={};
                    int k=0;
                    for(int i=0;i<n;++i) for(int j=0;j<i;++j)
                        if(g&bit(k++)) add_edge(i,j);
                    check(false); ++inputs;
                }
            }
        }
        cout << (permutation?"Permutation diagrams 4..8":"Labeled graphs 4..6")
             << "\n  Inputs " << inputs << "\n  Module roots " << module_roots
             << "\n  Prime width-one inputs " << prime_width_one << '\n';
        if(permutation) cout << "  Near pairs in twin-free inputs " << near_pairs << '\n';
        cout << "  PASS" << endl;
    }
}
