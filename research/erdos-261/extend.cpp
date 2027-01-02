// Carry representatives from the dyadic boundary K to 2K.
// Equal states in this group keep the smallest starting index.
// Then check each survivor for exact termination.
#include <cstdlib>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <algorithm>
using U=uint32_t;
struct State {U r, both, first;};
void step(State &s, U k) {
    U y=2*s.r;
    if(y==k || (s.both && y==k+2)) s.r=0;
    else{
        s.both |= (y==k+1);
        s.r=y>=k?y-k:y;
    }
}
void finish(U K, std::vector<State> &v){
    if(!K)return;
    for(U k=K+1;k<=2*K && !v.empty();++k) {
        for(auto &s:v)if(s.r)step(s,k);
        if(k%128==0 || k==2*K) {
            std::sort(v.begin(),v.end(),[](State a,State b){
                if(a.r!=b.r)return a.r<b.r;
                if(a.both!=b.both)return a.both<b.both;
                return a.first<b.first;
            });
            size_t j=0;
            for(auto s:v)if(s.r && (!j || v[j-1].r!=s.r || v[j-1].both!=s.both))v[j++]=s;
            v.resize(j);
        }
    }
    fprintf(stderr,"%u: %zu\n",K,v.size());
    for(auto s:v){
        U k=2*K;
        printf("%u\t%u\t%u\t%u\t",k,s.first,s.r,s.both);
        while(s.r && k<2000000000)step(s,++k);
        if(s.r){fprintf(stderr,"unresolved\n");std::exit(1);}
        printf("%u\n",k);
    }
    v.clear();
}
int main(){
    std::vector<State> v;
    U K=0,k;
    State s;
    while(scanf("%u%u%u%u",&k,&s.first,&s.r,&s.both)==4){
        if(k!=K){finish(K,v);K=k;}
        v.push_back(s);
    }
    finish(K,v);
}
