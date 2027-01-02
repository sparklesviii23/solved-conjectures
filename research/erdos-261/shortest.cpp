// Compute the maximum shortest terminal index and first start attaining it.
#include <cstdint>
#include <cstdio>
#include <algorithm>
#include <vector>
using U=uint32_t;
constexpr U N=10000000;
struct State {U r, both, first;};
int main(){
    std::vector<State> v;
    std::vector<U> slot(2*(N+1),UINT32_MAX);
    U last=0,start=0;
    for(U k=2;k<2000000000;++k){
        for(auto &s:v){
            U y=2*s.r;
            if(y==k || (s.both && y==k+2)){
                if(last!=k){last=k;start=s.first;}
                else start=std::min(start,s.first);
                s.r=0;
            }else{
                s.both |= (y==k+1);
                s.r=y>=k?y-k:y;
            }
        }
        if(k<=N) v.push_back({k,0,k});
        if(k%64==0 || k==N || v.size()<8){
            size_t j=0;
            for(auto s:v) if(s.r){
                if(k>N){v[j++]=s;continue;}
                auto &idx=slot[2*s.r+s.both];
                if(idx==UINT32_MAX){idx=j;v[j++]=s;}
                else v[idx].first=std::min(v[idx].first,s.first);
            }
            v.resize(j);
            if(k<=N) for(auto s:v)slot[2*s.r+s.both]=UINT32_MAX;
            else if(v.size()>=8){
                std::sort(v.begin(),v.end(),[](State a, State b){
                    if(a.r!=b.r)return a.r<b.r;
                    if(a.both!=b.both)return a.both<b.both;
                    return a.first<b.first;
                });
                v.erase(std::unique(v.begin(),v.end(),[](State a, State b){
                    return a.r==b.r && a.both==b.both;
                }),v.end());
            }
            if(k>=N && v.empty()){
                std::printf("maximum shortest end %u, first start %u\n",last,start);
                return 0;
            }
        }
    }
    return 1;
}
