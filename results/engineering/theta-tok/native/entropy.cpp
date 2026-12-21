// (c) 2026 Vlad-Andrei Pomirleanu
#include "lifting.hpp"
#include <numeric>
#include <memory>

namespace tok {
namespace {
constexpr int Ctx=66;
constexpr u32 Bits=12, Scale=1<<Bits, Floor=1<<23, Tag=0x31414b54;
struct Symbol { u8 context,byte; };
struct Book {
    u32 count[256]{},sum=0;
    u16 freq[256]{},begin[256]{};
    u8 inverse[Scale]{};
    void fit() {
        int used=0;
        for(auto n:count) used+=n!=0;
        if(!used) return;
        std::array<std::pair<u32,int>,256> rest{};
        int r=Scale;
        for(int i=0;i<256;++i) if(count[i]) {
            u64 a=u64(Scale-used)*count[i];
            freq[i]=u16(1+a/sum);
            r-=freq[i];
            rest[i]={u32(a%sum),i};
        }
        std::sort(rest.begin(),rest.end(),std::greater<>());
        for(int i=0;i<r;++i) ++freq[rest[i].second];
    }
    void prepare() {
        u32 t=0;
        for(int j=0;j<256;j++) {
            if(t+freq[j]>Scale) throw std::invalid_argument("distribution");
            begin[j]=u16(t);
            std::memset(inverse+t,j,freq[j]);
            t+=freq[j];
        }
        if(t!=0 && t!=Scale) throw std::invalid_argument("normalization");
        sum=t;
    }
};
constexpr size_t overhead=65536;
inline size_t needed(int n) {return size_t(n)*4+overhead;}
inline u8 next_context(u8 b) {return 2+((unsigned(b)+2)%256)/4;}
size_t pack(const u8* x,int n,u8* dest,size_t cap) {
    if(n<0 || n>100000000 || cap<needed(n)) return 0;
    auto model=std::make_unique<Book[]>(Ctx);
    std::vector<Symbol> symbols;
    symbols.reserve(n+(n+1)/2);
    auto emit=[&](u8 ctx,u8 value) {
        ++model[ctx].sum; ++model[ctx].count[value];
        symbols.push_back({ctx,value});
    };
    partition(x,n,1,0,[&](int a,int m) {
        u8 v=x[a],r[16]{};
        for(int j=1;j<m;j++) {
            r[j]=u8(x[a+j]-x[a]-lifts.pred[x[a]][j]);
            v+=u8(lifts.upd[r[j]]);
        }
        emit(0,u8(m));emit(1,v);
        for(int j=1;j<m;j++) emit(next_context(r[j-1]),r[j]);
    });
    u8* head=dest+16;
    for(int k=0;k<Ctx;k++) {
        auto& table=model[k];table.fit();table.prepare();
        u16 used=0;
        u8* p=head;head+=2;
        for(int j=0;j<256;j++) if(table.freq[j]) {
            *head++=u8(j);std::memcpy(head,&table.freq[j],2);
            head+=2;++used;
        }
        std::memcpy(p,&used,2);
    }
    u8* stop=dest+cap-4;
    u8* back=stop;
    u32 state=Floor;
    for(auto at=symbols.rbegin();at!=symbols.rend();++at) {
        const auto& t=model[at->context];
        u32 f=t.freq[at->byte],b=t.begin[at->byte];
        u32 lim=((Floor>>Bits)<<8)*f;
        while(state>=lim) {*--back=u8(state);state>>=8;}
        state=(state/f)*Scale+state%f+b;
    }
    if(head>back) return 0;
    std::memmove(head,back,size_t(stop-back));
    store32(dest,Tag);store32(dest+4,n);store32(dest+8,state);store32(dest+12,u32(symbols.size())-n);
    head+=stop-back;
    store32(head,crc32c(dest,head-dest));
    return (head-dest)+4;
}
int unpack(const u8* src,size_t size,u8* x,int n) {
    if(n<0 || n>100000000 || size<20+2*Ctx || size>needed(n) ||
       load32(src)!=Tag || load32(src+4)!=u32(n) || load32(src+size-4)!=crc32c(src,size-4))
        return -1;
    auto model=std::make_unique<Book[]>(Ctx);
    const u8* p=src+16;
    const u8* end=src+size-4;
    for(int k=0;k<Ctx;k++) {
        auto& table=model[k];
        if(end-p<2) return -2;
        u16 count;
        std::memcpy(&count,p,2);p+=2;
        if(count>256 || end-p<3*count) return -3;
        int previous=-1;
        for(int j=0;j<count;j++) {
            int b=*p++;
            if(b<=previous) return -4;
            std::memcpy(&table.freq[b],p,2);p+=2;
            if(!table.freq[b]) return -5;
            previous=b;
        }
        table.prepare();
    }
    u32 state=load32(src+8),tokens=load32(src+12);
    if(state<Floor || state>=Floor*256u || tokens>u32(n+1)/2) return -6;
    auto pop=[&](u8 ctx) {
        const auto& t=model[ctx];
        if(!t.sum) throw std::invalid_argument("empty context");
        u32 offset=state&(Scale-1);
        u8 v=t.inverse[offset];
        state=t.freq[v]*(state>>Bits)+(offset-t.begin[v]);
        while(state<Floor) {
            if(p==end) throw std::invalid_argument("short payload");
            state=(state<<8)|*p++;
        }
        return v;
    };
    int pos=0;
    for(u32 j=0;j<tokens;j++) {
        int m=pop(0);
        if(m>16 || !m || (m==1 && j+1<tokens) || pos+m>n) return -7;
        u8 a=pop(1),r[16]{};
        for(int i=1;i<m;++i) {
            r[i]=pop(next_context(r[i-1]));
            a-=u8(lifts.upd[r[i]]);
        }
        x[pos]=a;
        for(int i=1;i<m;++i) x[pos+i]=u8(a+r[i]+lifts.pred[a][i]);
        pos+=m;
    }
    return pos==n && state==Floor && p==end ? 0:-8;
}
} // namespace
} // namespace tok
extern "C" size_t tk_ans_encode(const tok::u8* x,int n,tok::u8* dest,size_t cap){
    try{return tok::pack(x,n,dest,cap);}catch(...){return 0;}
}
extern "C" int tk_ans_decode(const tok::u8* src,size_t size,tok::u8* x,int n){
    try{return tok::unpack(src,size,x,n);}catch(...){return -9;}
}
