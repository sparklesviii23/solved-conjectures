// Independent meet-in-the-middle verifier for the 17-edge return candidate.
// clang++ -O3 -std=c++17 verify_candidate.cpp -o /tmp/c18-verify
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <set>
#include <tuple>
#include <utility>
#include <vector>

using Arc = std::pair<int,int>;
const int INF=10000, G=17, M=100;
using Pair=std::pair<int,int>;
using Labels=std::array<int,4>;
struct Opt { int value=-1,mask=-1; };
struct Tail {
    int mask,support;
    Pair transfer;
    std::vector<Labels> labels;
};
struct Witness { int value=-1,outer=-1,inner=-1,support=-1,bulk=-1; };

std::vector<int> bfs(const std::vector<std::vector<int>>& graph,int start) {
    std::vector<int> d(graph.size(),INF), q{start};
    d[start]=0;
    for (size_t i=0;i<q.size();++i) for (auto v:graph[q[i]]) if(d[v]==INF) {
        d[v]=d[q[i]]+1;
        q.push_back(v);
    }
    return d;
}
Arc oriented(Arc edge,int mask,int bit) {
    if ((mask>>bit)&1) std::swap(edge.first,edge.second);
    return edge;
}
std::vector<Tail> enumerate_tail() {
    // Local vertices 0=C, 1=S2, 2..5=S3..S6, 6..8=ears E3..E5.
    // The shared S2-C edge belongs to the outer half only.
    std::vector<Arc> edges;
    for (int i=2;i<=5;++i) {
        edges.emplace_back(i-1,i);
        edges.emplace_back(i,0);
        if(i<5) {
            edges.emplace_back(i-1,i+4);
            edges.emplace_back(i+4,i);
        }
    }
    std::vector<Tail> result;
    for(int mask=0;mask<(1<<edges.size());++mask) {
        for(int support=1;support<16;++support) {
            int n=9+__builtin_popcount(static_cast<unsigned>(support));
            std::vector<std::vector<int>> adj(n),rev(n);
            auto add=[&](Arc e){adj[e.first].push_back(e.second);rev[e.second].push_back(e.first);};
            for(size_t i=0;i<edges.size();++i) add(oriented(edges[i],mask,i));
            int page=9;
            for(int type=0;type<4;++type) if(support>>type&1) {
                add(oriented({4,page},type,0));
                add(oriented({page,5},type,1));
                ++page;
            }
            auto a=bfs(adj,0), b=bfs(adj,1), x=bfs(rev,0), y=bfs(rev,1);
            Tail tail{mask,support,{a[1],b[0]},{}};
            for(int v=2;v<n;++v) tail.labels.push_back({a[v],b[v],x[v],y[v]});
            result.push_back(std::move(tail));
        }
    }
    return result;
}
using OuterTable=std::map<Labels,std::array<Opt,2>>;
OuterTable enumerate_outer(Pair transfer) {
    // 0=w, 1=u, 2=A=S0, 3=B, 4=C, 5=S1, 6=S2, 7=E1, 8=E2.
    std::vector<Arc> edges={{0,2},{0,3},{1,2},{1,3},{2,3},{2,4},{4,3},
                            {2,5},{5,4},{2,7},{7,5},{5,6},{6,4},{5,8},{8,6}};
    OuterTable table;
    for(int mask=0;mask<(1<<edges.size());++mask) {
        int d[9][9];
        for(int i=0;i<9;++i) for(int j=0;j<9;++j) d[i][j]=i==j?0:INF;
        d[1][0]=1; d[0][1]=G;
        d[4][6]=transfer.first; d[6][4]=transfer.second;
        for(size_t i=0;i<edges.size();++i) {
            auto [a,b]=oriented(edges[i],mask,i);
            d[a][b]=1;
        }
        for(int k=0;k<9;++k) for(int i=0;i<9;++i) for(int j=0;j<9;++j)
            d[i][j]=std::min(d[i][j],d[i][k]+d[k][j]);
        if(d[0][1]!=G) continue;
        int score=0;
        bool missing=false;
        for(int v=2;v<9;++v) {
            for(int leg:{d[0][v],d[v][1]}) {
                if(leg<INF) score+=1+leg;
                else missing=true;
            }
        }
        Labels labels={d[0][4],d[0][6],d[4][1],d[6][1]};
        auto &best=table[labels][missing];
        if(score>best.value) best={score,mask};
    }
    return table;
}
int main() {
    auto tails=enumerate_tail();
    std::map<Pair,OuterTable> tables;
    for(const auto& t:tails) if(!tables.count(t.transfer))
        tables[t.transfer]=enumerate_outer(t.transfer);
    std::array<Witness,2> best;
    for(const auto& tail:tails) for(const auto& [labels,outer]:tables.at(tail.transfer)) {
        int total=0, maxPage=-1, bulkIndex=-1, pageIndex=0;
        bool deficient=false;
        for(size_t i=0;i<tail.labels.size();++i) {
            const auto &z=tail.labels[i];
            int enter=std::min(labels[0]+z[0],labels[1]+z[1]);
            int leave=std::min(z[2]+labels[2],z[3]+labels[3]);
            int value=(enter<INF?enter+1:0)+(leave<INF?leave+1:0);
            deficient=deficient || enter>=INF || leave>=INF;
            total+=value;
            if(i>=7) {
                if(value>maxPage) {maxPage=value;bulkIndex=pageIndex;}
                ++pageIndex;
            }
        }
        assert(maxPage>=0 && pageIndex==__builtin_popcount(static_cast<unsigned>(tail.support)));
        total+=(M-pageIndex)*maxPage;
        for(int bad=0;bad<=1;++bad) if(outer[bad].value>=0) {
            int value=total+outer[bad].value;
            auto &w=best[bad || deficient];
            if(value>w.value) w={value,outer[bad].mask,tail.mask,tail.support,bulkIndex};
        }
    }
    size_t contexts=0;
    for(const auto& [key,table]:tables) contexts+=table.size();
    std::cout<<"tail masks/supports "<<tails.size()<<" summaries "<<tables.size()
             <<" exterior contexts "<<contexts<<"\n";
    for(int i=0;i<2;++i) {
        const auto& w=best[i];
        std::cout<<(i?"deficient":"strong")<<" branch "<<w.value<<" outer "<<w.outer
                 <<" inner "<<w.inner<<" support "<<w.support<<" bulk index "<<w.bulk<<"\n";
    }
}
