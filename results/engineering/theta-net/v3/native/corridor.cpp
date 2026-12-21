// (c) 2026 Vlad-Andrei Pomirleanu
// Complementary seven-symbol corridors with a conditional noncrossing partition.
#include "partition.cpp"
#include <array>
#include <map>
#include <type_traits>
#include <numeric>
#include <utility>
#include <cstring>

namespace {
constexpr int kmer=7, alphabet=1<<(2*kmer), cap=12;
struct Stem {int i,j,length;};
struct Candidate {int j,length;};

// Each row retains all rare matches. Dense buckets retain order statistics,
// both boundaries, the antiparallel continuation and the central reflection.
template<bool linear> std::vector<Stem> seeds(const uint8_t *x,int n,int width) {
    std::vector<std::vector<int>> bucket(alphabet);
    std::vector<int> code(n),remaining(n),stamp(n,-1);
    int f=0,r=0;
    for(int j=0;j<n;j++){
        f=((f<<2)|x[j])&(alphabet-1);
        r=(r>>2)|((3-x[j])<<(2*kmer-2));
        if(j>=kmer-1) {
            bucket[r].push_back(j);
            code[j-kmer+1]=f;
        }
    }
    std::vector<Stem> result;
    std::vector<int> floor(alphabet),center(alphabet);
    if constexpr(linear) {
        for(int k=0;k<alphabet;k++) floor[k]=int(bucket[k].size());
    }
    std::array<Candidate,cap> row;
    for(int i=n-kmer;i>=0;i--) {
        auto &hits=bucket[code[i]];
        auto low=hits.begin();
        if constexpr(linear){
            int &cut=floor[code[i]];
            while(cut>0 && hits[cut-1]>=i+width) --cut;
            low+=cut;
        } else low=std::lower_bound(hits.begin(),hits.end(),i+width);
        const size_t start=result.size();
        int size=int(hits.end()-low);
        if(!size) continue;
        int count=0;
        auto push=[&](int j) {
            if(j-i<width || count==cap) return;
            for(int t=0;t<count;t++) if(row[t].j==j)return;
            int len=kmer;
            if(stamp[j-1]==i+1) len=1+remaining[j-1];
            else {
                // A short final band, or the end of a pruned frequent word.
                const int bound=std::min((j-i-loop)/2+1,width);
                while(len<bound && x[i+len]+x[j-len]==3) len++;
            }
            row[count++]={j,len};
            if(!i || j+1==n || x[i-1]+x[j+1]!=3) result.push_back({i,j,len});
        };
        if(size<=cap) for(auto p=low;p!=hits.end();++p) push(*p);
        else {
            auto mid=low;
            if constexpr(linear){
                int &cut=center[code[i]];
                while(cut<int(hits.size()) && hits[cut]<n-1-i) ++cut;
                mid=hits.begin()+std::max(cut,floor[code[i]]);
            } else mid=std::lower_bound(low,hits.end(),n-1-i);
            if(mid!=hits.end()) push(*mid);
            if(mid!=low) push(mid[-1]);
            for(int b=0;b<10;b++) push(low[(size-1)*b/9]);
        }
        // At most twelve keys per row. The subsequent pass reverses this order.
        if constexpr(linear)
            std::sort(result.begin()+start,result.end(),[](Stem a,Stem b){return a.j<b.j;});
        for(int t=0;t<count;t++) {
            int j=row[t].j;
            stamp[j]=i;remaining[j]=row[t].length;
        }
    }
    if constexpr(linear) {
        // Stable counting sort preserves the two endpoint tie breaks.
        std::vector<int> ptr(n+1);
        for(auto s:result)++ptr[s.length];
        int pos=0;
        for(int k=n;k>=0;k--) {int m=ptr[k];ptr[k]=pos;pos+=m;}
        std::vector<Stem> ordered(result.size());
        for(auto it=result.rbegin();it!=result.rend();++it)ordered[ptr[it->length]++]=*it;
        return ordered;
    }
    std::sort(result.begin(),result.end(),[](auto a,auto b){
        if(a.length!=b.length) return a.length>b.length;
        if(a.i!=b.i) return a.i<b.i;
        return a.j>b.j;
    });
    return result;
}

inline double logadd(double a,double b) {
    if(a<b) std::swap(a,b);
    return a+std::log1p(std::exp(b-a));
}
}

namespace {
struct TreeGaps {
    std::map<int,int> ranges;
    TreeGaps(int n):ranges{{0,n}}{}
    std::pair<int,int> find(int i) const {
        auto it=ranges.upper_bound(i);
        if(it==ranges.begin())return {-1,-1};
        return *--it;
    }
    void remove(int i){ranges.erase(i);}
    void add(int i,int j){ranges.emplace(i,j);}
    template<class F> void visit(F f) const {for(auto [i,j]:ranges)f(i,j);}
};

// The supported range has at most one million indices. Four levels suffice.
struct WordGaps {
    std::array<std::vector<uint64_t>,4> masks;
    std::vector<int> end;
    WordGaps(int n):end(n) {
        int length=n;
        for(auto &v:masks) {length=(length+63)/64; v.resize(length);}
        add(0,n);
    }
    void add(int i,int j){
        end[i]=j;
        for(auto &level:masks){
            auto &word=level[i>>6];
            bool empty=!word;
            word |= uint64_t(1)<<(i&63);
            if(!empty)break;
            i >>= 6;
        }
    }
    void remove(int i){
        end[i]=0;
        for(auto &level:masks){
            auto &word=level[i>>6];
            word &= ~(uint64_t(1)<<(i&63));
            if(word)break;
            i >>= 6;
        }
    }
    int previous(int level,int i) const {
        int u=i>>6;
        uint64_t bits=masks[level][u] & (~uint64_t(0)>>(63-(i&63)));
        if(!bits){
            if(!u || level==3)return -1;
            u=previous(level+1,u-1);
            if(u<0)return -1;
            bits=masks[level][u];
        }
        return (u<<6)+63-__builtin_clzll(bits);
    }
    std::pair<int,int> find(int i) const {
        const int lo=previous(0,i);
        return {lo,lo<0?-1:end[lo]};
    }
    template<class F> void visit(F f) const{
        for(int i=0;i<int(end.size());i++) if(end[i])f(i,end[i]);
    }
};

template<bool linear> int partition_cuts(int n,int width,const uint8_t *x,const double *w,
          double init,double stack,float *upper,int *pair,double *logs,int *far,
          float *mass,int *stats,const double *h=nullptr) {
    if(n<=300 || width!=96 || n>1000000 || stack<=0 || init<=0) return 1;
    for(int i=0;i<n;++i) if(x[i]>3)return 1;
    std::fill_n(pair,n,-1);
    std::fill_n(far,n,-1);
    std::fill_n(mass,n,0.f);
    std::fill_n(upper,n*width,0.f);
    logs[0]=logs[1]=0;
    auto candidates=seeds<linear>(x,n,width);
    if(h) {
        // Boundary corridors of at least ten antiparallel steps. No offsets are supplied.
        // Query at most 48 starts on each end, hence at most 96n inspections.
        for(int edge=0;edge<2;edge++)for(int k=0;k<std::min(n,48);k++){
            for(int p=k+24;p<n;p++){
                int i=edge?n-1-p:k,j=edge?n-1-k:p;
                if(i && j+1<n && x[i-1]+x[j+1]==3)continue;
                int steps=0;
                while(steps<96 && i+steps+loop<=j-steps && x[i+steps]+x[j-steps]==3)steps++;
                if(steps>=10)candidates.push_back({i,j,steps});
            }
        }
        // The global convolution resolves equal-length ties without a dense span table.
        auto score=[&](Stem a){
            int s=a.i+a.j;
            int ways=std::min(s+1,2*n-1-s);
            return h[s]/std::max(1,ways);
        };
        std::sort(candidates.begin(),candidates.end(),[&](Stem a,Stem b){
            if(a.length!=b.length)return a.length>b.length;
            double u=score(a),v=score(b);
            if(u!=v)return u>v;
            if(a.i!=b.i)return a.i<b.i;
            return a.j>b.j;
        });
        candidates.erase(std::unique(candidates.begin(),candidates.end(),[](Stem a,Stem b){
            return a.i==b.i && a.j==b.j && a.length==b.length;
        }),candidates.end());
    }
    stats[0]=int(candidates.size());stats[1]=stats[2]=0;
    // Open intervals form a disjoint set. A new stem must lie wholly inside one.
    std::conditional_t<linear,WordGaps,TreeGaps> gaps(n);
    for(auto s:candidates) {
        auto [lo,hi]=gaps.find(s.i);
        if(s.j>=hi) continue;
        std::vector<double> weights(s.length);
        double value=std::log(init)-std::log(stack), z=0., best=0.;
        int length=0;
        for(int h=0;h<s.length;h++){
            double a=w[4*x[s.i+h]+x[s.j-h]];
            if(a<=0) break;
            value+=std::log(stack*a);
            weights[h]=value;
            if(h==0)continue;
            z=logadd(z,value);
            if(value>best) {best=value;length=h+1;}
        }
        if(length!=s.length)continue;
        stats[1]++;
        stats[2]+=length;
        gaps.remove(lo);
        if(lo<s.i)gaps.add(lo,s.i);
        if(s.i+length<s.j-length+1)gaps.add(s.i+length,s.j-length+1);
        if(s.j+1<hi)gaps.add(s.j+1,hi);
        logs[0]+=z;
        logs[1]+=best;
        double acc=0;
        for(int t=length-1;t>=0;t--) {
            int a=s.i+t,b=s.j-t;
            if(t) acc+=std::exp(weights[t]-z);
            pair[a]=far[a]=b;pair[b]=far[b]=a;
            mass[a]=mass[b]=float(std::min(1.,acc));
        }
    }
    gaps.visit([&](int lo,int hi){
        if(hi-lo<loop+3)return;
        double mode=0;
        logs[0]+=banded(hi-lo,width,x+lo,w,init,stack,upper+lo*width,pair+lo,&mode);
        logs[1]+=mode;
        for(int i=lo;i<hi;i++) if(pair[i]>=0)pair[i]+=lo;
    });
    std::vector<int> opened;
    for(int i=0;i<n;++i) {
        int j=pair[i];
        if(j<0)continue;
        if(j>=n || pair[j]!=i || i==j)return 2;
        if(j>i)opened.push_back(j);
        else {
            if(opened.empty() || opened.back()!=i) return 3;
            opened.pop_back();
        }
    }
    return opened.empty()?0:4;
}
}

extern "C" int corridor_v2(int n,int width,const uint8_t *x,const double *w,
          double init,double stack,float *upper,int *pair,double *logs,int *far,
          float *mass,int *stats) {
    return partition_cuts<true>(n,width,x,w,init,stack,upper,pair,logs,far,mass,stats);
}
extern "C" int corridor_reference(int n,int width,const uint8_t *x,const double *w,
          double init,double stack,float *upper,int *pair,double *logs,int *far,
          float *mass,int *stats) {
    return partition_cuts<false>(n,width,x,w,init,stack,upper,pair,logs,far,mass,stats);
}


extern "C" int landmark_v2(int n,const int *pair,const int *links,int nlinks,
                            const int *ids,int p,float *dist) {
    if(n<=0 || p<1 || p>64)return 1;
    std::vector<std::array<int,4>> edges(n);
    std::vector<int> sizes(n);
    auto add=[&](int i,int j) {
        if(i<0 || j<0 || i>=n || j>=n || sizes[i]>=4)return false;
        edges[i][sizes[i]++]=j;
        return true;
    };
    for(int i=0;i<n;i++) {
        if(i && !add(i,i-1))return 2;
        if(i+1<n && !add(i,i+1))return 2;
        if(pair[i]>=0 && !add(i,pair[i]))return 2;
    }
    for(int e=0;e<nlinks;e++) {
        int i=links[2*e],j=links[2*e+1];
        if(!add(i,j)||!add(j,i))return 2;
    }
    std::vector<int> q(n);
    for(int k=0;k<p;k++){
        if(ids[k]<0 || ids[k]>=n)return 3;
        float *d=dist+k*n;
        std::fill_n(d,n,-1.f);
        q[0]=ids[k]; d[q[0]]=0;
        int tail=1;
        for(int h=0;h<tail;h++){
            int i=q[h];
            for(int c=0;c<sizes[i];c++){
                int j=edges[i][c];
                if(d[j]<0) { d[j]=d[i]+1; q[tail++]=j; }
            }
        }
        if(tail!=n)return 4;
    }
    return 0;
}

extern "C" int corridor3(int n,int width,const uint8_t *x,const double *w,
          double init,double stack,float *upper,int *pair,double *logs,int *far,
          float *mass,int *stats,const double* h) {
    return partition_cuts<true>(n,width,x,w,init,stack,upper,pair,logs,far,mass,stats,h);
}
