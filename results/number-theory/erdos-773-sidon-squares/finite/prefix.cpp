// Upper bounds for Sidon subsets of the positive squares through 77^2.
// Compile: c++ -std=c++17 -O3 -pthread prefix.cpp -o prefix
#include <algorithm>
#include <array>
#include <cassert>
#include <string>
#include <stdexcept>
#include <cstdint>
#include <iostream>
#include <thread>
#include <vector>
#include <atomic>
using namespace std;

using Bits = unsigned __int128;
constexpr int N=77;
constexpr Bits bit(int v){return Bits(1)<<v;}
inline int top(Bits m) {
    auto h=uint64_t(m>>64);
    return h ? 127-__builtin_clzll(h) : 63-__builtin_clzll(uint64_t(m));
}
inline int size_of(Bits m){return __builtin_popcountll(uint64_t(m))+__builtin_popcountll(uint64_t(m>>64));}

// Candidate upper bounds, indexed by number of available roots. They are
// proof obligations: a plateau at n must be checked using smaller indices.
constexpr int B[]={
0, 1,2,3,4,5,6,6,7,8,9, 9,9,10,10,11,12,12,13,13,13,
14,14,14,15,16,17,17,17,17,18, 19,19,19,20,20,20,21,21,22,22,
22,22,23,24,24,24,24,25,25,26, 26,27,27,27,27,28,28,29,29,29,
30,30,30,31,31,31,32,32,32,33, 33,33,34,34,35,35,35};
static_assert(sizeof(B)/sizeof(*B)==N+1);

struct Rule{Bits trigger, low; int high;};
vector<Rule> rules[N];
void generate(){
    // index i represents (i+1)^2. Defer each forbidden set until
    // we have chosen all of it except its lowest two vertices.
    vector<vector<Bits>> buckets(2*N*N+1);
    int triples=0, quads=0;
    for(int x=1;x<=N;x++) for(int y=1;y<=x;y++){
        auto &bucket=buckets[x*x+y*y];
        Bits pairmask=bit(x-1)|bit(y-1);
        for(Bits other:bucket){
            Bits m=pairmask|other;
            int k=size_of(m);
            assert(k==3 || k==4);
            (k==3 ? triples : quads)++;
            int a=top(m); m^=bit(a);
            Bits trigger=0;
            if(k==4){trigger=bit(a); a=top(m); m^=bit(a);}
            int b=top(m); m^=bit(b);
            rules[a].push_back({trigger,m,b});
        }
        bucket.push_back(pairmask);
    }
    if(triples!=25 || quads!=905) throw std::logic_error("Unexpected conflict count");
    cout<<triples<<" triples, "<<quads<<" quadruples\n";
}

struct Search {
    // edges[v] lists lower vertices incompatible with v given our choices.
    Bits edges[N]={};
    uint64_t nodes=0;
    bool possible(Bits live, int need) const {
        if(size_of(live)<need) return false;
        // Strip cliques in descending order. After taking q cliques,
        // at most q picks can come from their union, and all other picks
        // fit in the prefix ending at the largest remaining live vertex.
        while(live){
            int v=top(live);
            if(B[v+1]<need) return false;
            if(--need==0) return true;
            live^=bit(v);
            Bits common=live & edges[v];
            while(common){
                int u=top(common);
                live^=bit(u);
                common &= edges[u];
            }
        }
        return false;
    }
    struct Change {int index; Bits previous;};
    int select_vertex(int v, Bits chosen, Change *undo){
        int count=0;
        for(auto &rule:rules[v]) if((chosen & rule.trigger)==rule.trigger){
            int b=rule.high;
            undo[count++]={b,edges[b]};
            edges[b]|=rule.low;
        }
        return count;
    }
    void restore(Change *undo,int count){
        while(count){const auto &c=undo[--count]; edges[c.index]=c.previous;}
    }
    bool search(Bits chosen, Bits live, int need){
        ++nodes;
        if(!need){
            cerr<<"Counterexample:";
            for(int i=0;i<N;i++) if(chosen & bit(i)) cerr<<" "<<i+1;
            cerr<<"\n";
            return true;
        }
        while(possible(live,need)){
            int v=top(live);
            live^=bit(v);
            Change undo[N];
            int count=select_vertex(v,chosen,undo);
            if(search(chosen|bit(v),live & ~edges[v],need-1)) return true;
            restore(undo,count);
        }
        return false;
    }
};

int main(int argc,char **argv){
    int lo=argc>1?stoi(argv[1]):1, hi=argc>2?stoi(argv[2]):N;
    int workers=argc>3?stoi(argv[3]):6;
    if(lo<1 || hi>N || lo>hi || workers<1 || workers>32) return 2;
    generate();
    for(auto &r:rules) if(r.size()>N) return 2;
    if(B[0]!=0 || B[N]!=35) return 2;
    for(int n=1;n<=N;n++) if(B[n]!=B[n-1] && B[n]!=B[n-1]+1) return 2;
    for(int n=lo;n<=hi;n++){
        if(B[n]>B[n-1]) continue;
        // Test a putative B[n]+1-set containing root n. Partition by
        // all choices on the next d largest roots, in disjoint tasks.
        int d=min(11,n-1), total=1<<d;
        atomic<int> next{0};
        atomic<uint64_t> nodes{0};
        atomic<bool> found{false};
        auto work=[&](){
            for(;;){
                int t=next++;
                if(t>=total || found) return;
                Search s;
                Bits chosen=0,live=bit(n)-1;
                Bits prefix=Bits(t+total)<<(n-1-d);
                bool feasible=true;
                for(int v=n-1;v>=n-1-d;v--){
                    if(prefix & bit(v)){
                        if(!(live & bit(v))){feasible=false; break;}
                        Search::Change scratch[N];
                        s.select_vertex(v,chosen,scratch);
                        chosen|=bit(v);
                        live &= ~s.edges[v];
                    }
                    live &= ~bit(v);
                }
                int need=B[n]+1-size_of(chosen);
                if(feasible && s.search(chosen,live,max(0,need))) found=true;
                nodes+=s.nodes;
            }
        };
        vector<thread> pool;
        for(int t=0;t<workers;t++) pool.emplace_back(work);
        for(auto &w:pool) w.join();
        cout<<"n="<<n<<" target="<<B[n]+1<<" "<<(found?"FOUND":"excluded")<<" nodes="<<nodes<<endl;
        if(found) return 1;
    }
    cout<<"Verified range "<<lo<<" to "<<hi;
    if(lo>1) cout<<" assuming earlier bounds";
    cout<<".\n";
}
