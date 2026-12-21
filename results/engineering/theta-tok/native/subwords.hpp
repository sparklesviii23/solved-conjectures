// (c) 2026 Vlad-Andrei Pomirleanu
#pragma once
#include "lifting.hpp"
#include <queue>
#include <unordered_map>
#include <string>
#include <tuple>
#include <numeric>
#include <functional>
#include <map>

namespace tok {
struct Lexicon {
    enum Type { BPE, Unigram, Fixed, Entropy, Theta, FSQ };
    static constexpr int V=32768, MaxPiece=32;
    Type kind;
    int patch=8;
    struct Node { int id,next,prev; };
    struct Trie { std::vector<std::pair<u8,int>> next; int term=-1; };
    std::vector<std::string> raw;
    std::vector<double> cost;
    std::vector<Trie> trie;
    std::unordered_map<u64,int> ranks;
    std::array<float,65536> surprise{};
    float threshold=4;
    explicit Lexicon(int type,int span):kind(Type(type)),patch(span) {
        for(int i=0;i<256;++i) raw.emplace_back(1,char(i));
    }
    static u64 pairkey(int a,int b) { return (u64(a)<<32) | u32(b); }
    // Lazy upper bounds are exact after stale positions are discarded. New
    // adjacent pairs always contain the newly allocated rank.
    void train_bpe(const u8* x,int n) {
        std::vector<Node> list(n);
        using Item=std::pair<int,u64>;
        std::priority_queue<Item> heap;
        std::unordered_map<u64,std::vector<int>> where;
        for(int i=0;i<n;++i) {
            list[i]={x[i],i+1,i-1};
            if(i+1<n) where[pairkey(x[i],x[i+1])].push_back(i);
        }
        for(const auto& [key,v]:where) heap.emplace(v.size(),key);
        while(int(raw.size())<V && !heap.empty()) {
            auto [upper,key]=heap.top(); heap.pop();
            auto at=where.find(key);
            if(at==where.end()) continue;
            auto& site=at->second;
            auto valid=[&](int i){
                int j=list[i].next;
                return j<n && list[i].id>=0 && pairkey(list[i].id,list[j].id)==key;
            };
            std::erase_if(site,[&](int i){return !valid(i);});
            if(site.empty()) { where.erase(at); continue; }
            if(int(site.size())!=upper) {heap.emplace(site.size(),key);continue;}
            int a=int(key>>32), b=int(u32(key)), id=int(raw.size());
            if(raw[a].size()+raw[b].size()>MaxPiece) {where.erase(at);continue;}
            auto chosen=std::move(site); where.erase(at);
            raw.push_back(raw[a]+raw[b]); ranks[key]=id;
            std::sort(chosen.begin(),chosen.end());
            std::vector<u64> fresh;
            auto insert=[&](int i){
                if(i<0 || list[i].next==n) return;
                u64 q=pairkey(list[i].id,list[list[i].next].id);
                auto& v=where[q];
                if(v.empty()) fresh.push_back(q);
                v.push_back(i);
            };
            for(int i:chosen) {
                if(!valid(i)) continue;
                int j=list[i].next,k=list[j].next;
                list[i].id=id; list[i].next=k;
                list[j].id=-1; list[j].next=n;
                if(k<n) list[k].prev=i;
                insert(list[i].prev);
                insert(i);
            }
            for(u64 q:fresh) heap.emplace(where.at(q).size(),q);
        }
        if(raw.size()!=V) throw std::runtime_error("Insufficient merge types");
    }
    void build_trie() {
        trie.clear(); trie.emplace_back();
        for(int id=0;id<int(raw.size());++id) {
            int p=0;
            for(u8 b:raw[id]) {
                int c=-1;
                for(auto [k,d]:trie[p].next) if(k==b) {c=d;break;}
                if(c<0) {
                    c=int(trie.size());
                    trie[p].next.emplace_back(b,c);
                    trie.emplace_back();
                }
                p=c;
            }
            trie[p].term=id;
        }
    }
    template<class Emit> void matches(const u8* x,int i,int n,Emit emit) const {
        int p=1+int(x[i]);
        emit(i+1,int(x[i]));
        for(int j=i+1;j<n && j<i+MaxPiece;++j) {
            int child=-1;
            for(auto [c,k]:trie[p].next) if(c==x[j]) {child=k;break;}
            if(child<0) break;
            p=child;
            if(trie[p].term>=0) emit(j+1,trie[p].term);
        }
    }
    static double lse(double a,double b) {
        if(a<b) std::swap(a,b);
        return (b-a < -40.) ? a : a+std::log1p(std::exp(b-a));
    }
    void train_unigram(const u8* x,int n) {
        std::array<int,256> singles{};
        std::unordered_map<std::string,int> freq;
        for(int i=0;i<n;++i) {
            ++singles[x[i]];
            std::string part(1,char(x[i]));
            for(int j=i+1;j<std::min(n,i+10);j++) {
                part+=char(x[j]); ++freq[part];
            }
        }
        using Candidate=std::pair<int,std::string>;
        std::vector<Candidate> pool;
        for(auto& q:freq) if(q.second>=2)
            pool.emplace_back(q.second*(int(q.first.size())-1),q.first);
        size_t keep=std::min(pool.size(),size_t(2*V-256));
        if(keep<size_t(V-256)) throw std::runtime_error("Small candidate set");
        std::partial_sort(pool.begin(),pool.begin()+keep,pool.end(),std::greater<Candidate>());
        for(int i:singles) cost.push_back(i+.5);
        for(size_t i=0;i<keep;++i) {
            raw.push_back(pool[i].second);
            cost.push_back(pool[i].first+.5);
        }
        freq.clear(); freq.rehash(0);
        auto normalize=[&](){
            double total=std::accumulate(cost.begin(),cost.end(),0.);
            for(double& f:cost) f=-std::log(f/total);
        };
        normalize();
        build_trie();
        std::vector<double> a(n+1),b(n+1);
        for(int epoch=0;epoch<5;++epoch) {
            std::fill(a.begin(),a.end(),-1.e30);
            std::fill(b.begin(),b.end(),-1.e30);
            a[0]=0.;b[n]=0.;
            for(int i=0;i<n;++i) matches(x,i,n,[&](int j,int t){
                a[j]=lse(a[j],a[i]-cost[t]);
            });
            std::vector<double> counts(cost.size(),.1);
            for(int i=n-1;i>=0;--i) matches(x,i,n,[&](int j,int t){
                b[i]=lse(b[i],b[j]-cost[t]);
                double logp=a[i]-cost[t]+b[j]-a[n];
                if(logp>-50.) counts[t]+=std::exp(logp);
            });
            if(std::abs(a[n]-b[0])>1.e-3) throw std::runtime_error("Partition disagreement");
            cost.swap(counts);
            if(epoch==1 || epoch==2) {
                std::vector<int> idx(raw.size());
                std::iota(idx.begin(),idx.end(),0);
                std::sort(idx.begin()+256,idx.end(),[&](int i,int j){
                    double x=cost[i]*(raw[i].size()-1),y=cost[j]*(raw[j].size()-1);
                    return x==y ? i<j : x>y;
                });
                idx.resize(std::min<size_t>(idx.size(),epoch==1 ? V+8192:V));
                std::vector<std::string> units;
                std::vector<double> weights;
                for(int i:idx) {units.push_back(raw[i]);weights.push_back(cost[i]);}
                raw.swap(units); cost.swap(weights); build_trie();
            }
            normalize();
        }
        if(raw.size()!=V) throw std::runtime_error("Vocabulary size");
    }
    void fit(const u8* x,int n) {
        if(kind==BPE) train_bpe(x,n);
        if(kind==Unigram) train_unigram(x,n);
        if(kind==Entropy) {
            std::vector<int> c(65536,1);
            int total[256];
            std::fill_n(total,256,256);
            for(int i=1;i<n;i++) { ++c[x[i-1]*256+x[i]];++total[x[i-1]]; }
            for(int i=0;i<65536;i++) surprise[i]=-std::log2(float(c[i])/total[i/256]);
            std::vector<float> q;
            for(int i=1;i<n;i++) q.push_back(surprise[x[i-1]*256+x[i]]);
            size_t k=q.size()*(patch-1)/patch;
            std::nth_element(q.begin(),q.begin()+k,q.end());
            threshold=q[k];
        }
    }
    int rank(int a,int b) const {
        auto it=ranks.find(pairkey(a,b));
        return it==ranks.end()?INT32_MAX:it->second;
    }
    template<class Emit> void bpe(const u8* x,int n,Emit emit) const {
        using Event=std::pair<int,int>;
        std::priority_queue<Event,std::vector<Event>,std::greater<Event>> heap;
        std::vector<Node> list(n);
        auto push=[&](int i) {
            if(i>=0 && list[i].next<n) {
                int r=rank(list[i].id,list[list[i].next].id);
                if(r<INT32_MAX) heap.emplace(r,i);
            }
        };
        for(int i=n-1;i>=0;i--) {
            list[i]={x[i],i+1,i-1};
            push(i);
        }
        while(!heap.empty()) {
            auto [r,i]=heap.top();heap.pop();
            int j=list[i].next;
            if(j>=n || list[i].id<0 || rank(list[i].id,list[j].id)!=r) continue;
            int k=list[j].next;
            list[i].id=r; list[i].next=k;
            list[j].id=-1;list[j].next=n;
            if(k<n) list[k].prev=i;
            push(list[i].prev);push(i);
        }
        for(int i=0;i<n;i=list[i].next) emit(i,list[i].next-i,list[i].id);
    }
    template<class Emit> void viterbi(const u8* x,int n,Emit emit) const {
        std::vector<double> best(n+1,1.e30);
        std::vector<int> ids(n+1),path;
        best[0]=0.;
        for(int i=0;i<n;i++) matches(x,i,n,[&](int j,int k) {
            double score=best[i]+cost[k];
            if(score<best[j]) { best[j]=score;ids[j]=k; }
        });
        for(int i=n;i>0;) {
            path.push_back(ids[i]); i-=int(raw[ids[i]].size());
        }
        int i=0;
        for(auto it=path.rbegin();it!=path.rend();++it) {
            int size=int(raw[*it].size());emit(i,size,*it);i+=size;
        }
    }
    bool entropy_cut(const u8* x,int i,int start) const {
        return i-start>=16 || (i-start>=2 && surprise[x[i-1]*256+x[i]]>=threshold);
    }
    static u32 pool(const u8* x,int len) {
        int sum=0,sq=0;
        for(int j=0;j<len;j++) { sum+=x[j];sq+=x[j]*x[j]; }
        return (sum/len)|((sq/len)<<8)|(len<<24);
    }
    template<class Emit> void encode(const u8* x,int n,Emit emit) const {
        if(kind==Theta) {
            partition(x,n,1,0,[&](int a,int m){emit(a,m,int(crc32c(x+a,m)));});
        } else if(kind==Fixed || kind==FSQ) {
            for(int i=0;i<n;i+=patch) {
                int m=std::min(n-i,patch);
                emit(i,m,kind==Fixed?int(crc32c(x+i,m)):int(pool(x+i,m)));
            }
        } else if(kind==Entropy) {
            int a=0;
            for(int i=1;i<n;++i) if(entropy_cut(x,i,a)) {
                emit(a,i-a,int(pool(x+a,i-a)));a=i;
            }
            if(n) emit(a,n-a,int(pool(x+a,n-a)));
        } else {
            // Fixed memory ceiling for unbounded external streams.
            for(int base=0;base<n;base+=65536) {
                int m=std::min(n-base,65536);
                auto fn=[&](int i,int length,int id){emit(base+i,length,id);};
                if(kind==BPE) bpe(x+base,m,fn);else viterbi(x+base,m,fn);
            }
        }
    }
};
} // namespace tok
