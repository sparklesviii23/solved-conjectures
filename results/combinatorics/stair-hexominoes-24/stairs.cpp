#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <unordered_map>
using namespace std;
using Row=uint32_t;
using Key=uint64_t;
struct Count {
    uint64_t limb[3]={};
    void add(const Count& b){
        unsigned __int128 z=0;
        for(int i=0;i<3;i++){
            z+=limb[i];z+=b.limb[i];
            limb[i]=uint64_t(z);z>>=64;
        }
        assert(z==0);
    }
    void print()const{
        for(int i=2;i>=0;i--)printf("%016llx",(unsigned long long)limb[i]);
    }
};
struct Scan {
    vector<Key> states;
    unordered_map<Key,Row> lookup;
    vector<Row> targets;
    vector<size_t> ends={0};
    Row index(Row a,Row b){
        Key key=(Key(b)<<32)|a;
        auto it=lookup.emplace(key,states.size());
        if(it.second){states.push_back(key);assert(states.size()<UINT32_MAX);}
        return it.first->second;
    }
    void place(Row possible,Row old,Row chosen){
        targets.push_back(index(old|chosen|(chosen<<1),chosen));
        while(possible){
            Row bit=possible&-possible;
            possible^=bit;
            place(possible&~(6*bit),old,chosen|bit);
        }
    }
    void run(int n){
        index(0,0);
        Row mask=(1u<<(n-2))-1;
        for(size_t j=0;j<states.size();j++){
            Row a=Row(states[j]),b=Row(states[j]>>32);
            place(mask&~(a|(a>>1)|(a>>2)),b,0);
            ends.push_back(targets.size());
        }
        lookup.clear();
        printf("width %d states %zu transitions %zu\n",n,states.size(),targets.size());
        vector<Count> v(states.size()),w;
        v[0].limb[0]=1;
        for(int h=3;h<=n;h++){
            w.assign(states.size(),{});
            for(size_t i=0;i<states.size();i++)
                for(size_t j=ends[i];j<ends[i+1];j++)w[targets[j]].add(v[i]);
            v.swap(w);
            if(h==n){
                Count bands[9];
                for(size_t j=0;j<v.size();j++)
                    bands[__builtin_popcount(Row(states[j]>>32))].add(v[j]);
                for(int j=0;j<=8;j++){printf("anchors %d ",j);bands[j].print();puts("");}
            }
            Count total;
            for(const auto& x:v)total.add(x);
            printf("height %d ",h);total.print();puts("");fflush(stdout);
        }
    }
};
int main(int argc,char**argv){
    int n=argc>1?atoi(argv[1]):24;
    assert(3<=n&&n<=24);
    Scan t;t.run(n);
}
