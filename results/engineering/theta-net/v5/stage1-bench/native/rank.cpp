// (c) 2026 Vlad-Andrei Pomirleanu
// Exact threshold grouping over the streamed, nonlocal contact scores.
#include <cstdint>
#include <bit>
#include <vector>
#include <cmath>
#include <algorithm>
#include <array>
struct Ranked {uint32_t key,positive;};
extern "C" int rank_scores(int pairs,int n,const float* logit,const uint8_t* label,double* result){
    if(n<16||pairs<=0)return 1;
    std::vector<Ranked> x;
    x.reserve(pairs);
    int positives=0;
    for(int j=0;j<pairs;j++){
        if(label[j]>1)continue;
        float z=logit[j];
        if(!std::isfinite(z))return 2;
        uint32_t key=z==0.f?0:std::bit_cast<uint32_t>(z);
        key=key&0x80000000u?key:~(key^0x80000000u);
        positives+=label[j];
        x.push_back({key,label[j]});
    }
    std::vector<Ranked> y(x.size());
    for(unsigned s=0;s<32;s+=8){
        std::array<uint32_t,256> histogram{};
        for(auto a:x)histogram[(a.key>>s)&255]++;
        uint32_t u=0;
        for(auto &k:histogram){auto t=k;k=u;u+=t;}
        for(auto a:x)y[histogram[(a.key>>s)&255]++]=a;
        x.swap(y);
    }
    int calls=0,hits=0,all=0,part=0;
    double ap=0.,area=0.,previous=1.;
    int len=int(x.size());
    while(calls<len){
        auto key=x[calls].key;int before=hits;
        do{
            hits+=x[calls].positive;
            calls++;
            if(calls<=n)all=hits;
            if(calls<=n/5)part=hits;
        }while(calls<len&&x[calls].key==key);
        double precision=double(hits)/calls;
        double dr=double(hits-before)/std::max(positives,1);
        ap+=precision*dr;area+=(precision+previous)*.5*dr;
        previous=precision;
    }
    result[0]=len;result[1]=positives;result[2]=ap;result[3]=area;
    result[4]=double(all)/std::max(1,std::min(len,n));
    result[5]=double(part)/std::max(1,std::min(len,n/5));
    return hits==positives?0:3;
}
extern "C" void triples(int blocks,uint32_t* ids){
    int h=0;
    for(int i=0;i<blocks;i++)for(int j=i;j<blocks;j++)for(int k=j;k<blocks;k++)
        ids[h++]=(i<<20)|(j<<10)|k;
}
