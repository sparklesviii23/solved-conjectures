// List starts in each dyadic block [N,2N) still needing a proof after
// matching live exact states at time 2N. Keep earliest start of each class.
#include <cstdint>
#include <cstdio>
#include <vector>
#include <algorithm>
using U=uint32_t;
struct State {U r, both, first;};
int main(){
    constexpr U limit=1u<<24;
    std::vector<State> v;
    std::vector<U> slot(2*(limit+1),UINT32_MAX);
    for(U k=2;k<=limit;++k){
        for(auto &s:v) if(s.r){
            U y=2*s.r;
            if(y==k || (s.both && y==k+2)) s.r=0;
            else{
                s.both |= (y==k+1);
                s.r=y>=k?y-k:y;
            }
        }
        bool boundary=(k&(k-1))==0;
        if(k%64==0 || boundary){
            size_t j=0;
            for(auto s:v) if(s.r){
                auto &idx=slot[2*s.r+s.both];
                if(idx==UINT32_MAX){idx=j;v[j++]=s;}
                else v[idx].first=std::min(v[idx].first,s.first);
            }
            v.resize(j);
            for(auto s:v)slot[2*s.r+s.both]=UINT32_MAX;
            if(boundary && k>=4){
                unsigned count=0;
                for(auto s:v)if(s.first>=k/2){
                    printf("%u\t%u\t%u\t%u\n",k,s.first,s.r,s.both);
                    ++count;
                }
                fprintf(stderr,"%u..%u %u\n",k/2,k-1,count);
            }
        }
        v.push_back({k,0,k});
    }
}
