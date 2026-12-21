// (c) 2026 Vlad-Andrei Pomirleanu
#include "subwords.hpp"
#include <chrono>
#include <fstream>
#include <memory>

namespace tok {
namespace {
using Clock=std::chrono::steady_clock;
constexpr int Slots=12;
constexpr int History=32;

struct History4 {
    u16 id[4]{};
    void add(u32 v) {
        id[3]=id[2];id[2]=id[1];id[1]=id[0];id[0]=u16(v&32767);
    }
};
inline u16 fold(u32 x) { return u16(mix(x)&32767); }

// The row for target x[t] is constructed before the input byte is consumed.
// The subword models re-segment only the observed suffix, including at a split.
void contexts(const Lexicon& model,const u8* x,int n,u16* out,bool last_only) {
    int a=0;
    CausalCuts cuts;
    Decimal z;
    History4 closed;
    for(int t=0;t<=n;++t) {
        if(t && (!last_only || t==n)) {
            auto* p=out+(last_only?0:Slots*t);
            for(int j=0;j<4;++j) p[j]=u16(t>j?x[t-1-j]+1:0);
            History4 history=closed;
            int len=t-a;
            if(model.kind==Lexicon::BPE || model.kind==Lexicon::Unigram) {
                int w=std::min(t,History);
                model.encode(x+t-w,w,[&](int,int m,int k){history.add(k);len=m;});
            } else if(model.kind==Lexicon::Theta) {
                auto g=germ(x+a,len,z);
                history.add(crc32c(g.lane,64));
            } else if(model.kind==Lexicon::Entropy) {
                history.add(fold(Lexicon::pool(x+a,len)));
            } else {
                history.add(crc32c(x+a,len));
            }
            for(int j=0;j<4;++j) p[4+j]=history.id[j];
            p[8]=fold(p[0]+257u*p[1]);
            p[9]=fold(len*257u+p[0]);
            if(model.kind==Lexicon::Theta && z.size) {
                p[10]=fold(load32(z.residue));
                p[11]=fold(load32(z.residue+4));
            } else {
                p[10]=fold(history.id[0]+32768u*history.id[1]);
                p[11]=fold(load32(reinterpret_cast<const u8*>(p+2)));
            }
        }
        if(!t && (!last_only || t==n)) std::fill_n(out,Slots,u16(0));
        if(t==n) break;
        bool cut=false;
        if(model.kind==Lexicon::Theta) cut=cuts.next(x[t]);
        if(model.kind==Lexicon::Fixed) cut=t-a>=model.patch;
        if(model.kind==Lexicon::Entropy && t) cut=model.entropy_cut(x,t,a);
        if(cut && t) {
            if(model.kind==Lexicon::Theta) {
                auto g=germ(x+a,t-a,z);
                closed.add(crc32c(g.lane,64));
            } else if(model.kind==Lexicon::Entropy) {
                closed.add(fold(Lexicon::pool(x+a,t-a)));
            } else closed.add(crc32c(x+a,t-a));
            a=t;
        }
        z.append(x[t]);
    }
}

struct Row { u16 id; u8 m,avg; };
void baseline(const Lexicon& model,const u8* source,int available,int n,double* metrics) {
    constexpr int limit=65536;
    std::vector<u8> x(limit),y(limit);
    std::vector<Row> rows(limit);
    std::vector<u8> packed(limit);
    double fwd=0,bwd=0;
    u64 tokens=0,bytes=0,different=0,checks=0;
    int a=0;
    double threshold=model.threshold;
    for(int p=0;p<n;p+=limit) {
        int size=std::min(limit,n-p);
        for(int i=0;i<size;) {
            int m=std::min(size-i,available-a);
            std::memcpy(x.data()+i,source+a,m);
            i+=m;a+=m;if(a==available) a=0;
        }
        int count=0;
        auto t=Clock::now();
        if(model.kind==Lexicon::Fixed) {
            for(int i=0;i<size;i+=model.patch) {
                std::memcpy(packed.data()+i,x.data()+i,std::min(model.patch,size-i));
                ++count;
            }
            bytes+=size;
        } else if(model.kind==Lexicon::FSQ) {
            for(int i=0;i<size;i+=2)
                packed[i/2]=(x[i]>>4) | (i+1<size ? (x[i+1]&240):0);
            count=(size+model.patch-1)/model.patch;
            bytes+=(size+1)/2;
        } else {
            model.encode(x.data(),size,[&](int,int m,int id){
                rows[count++]={u16(id),u8(m),u8(id)};
            });
            bytes+=count*(model.kind==Lexicon::Entropy?4:2);
        }
        auto u=Clock::now();
        if(model.kind==Lexicon::Fixed) {
            for(int i=0;i<size;i+=model.patch)
                std::memcpy(y.data()+i,packed.data()+i,std::min(model.patch,size-i));
        } else if(model.kind==Lexicon::FSQ) {
            for(int i=0;i<size;i++) y[i]=u8(((packed[i/2]>>((i&1)*4))&15)*16+8);
        } else {
            int pos=0;
            for(int j=0;j<count;j++) {
                auto row=rows[j];
                if(model.kind==Lexicon::Entropy) {
                    std::memset(y.data()+pos,row.avg,row.m);pos+=row.m;
                } else {
                    const auto& sym=model.raw[row.id];
                    std::memcpy(y.data()+pos,sym.data(),sym.size());pos+=int(sym.size());
                }
            }
            if(pos!=size) throw std::runtime_error("Coverage");
        }
        auto v=Clock::now();
        fwd+=std::chrono::duration<double>(u-t).count();
        bwd+=std::chrono::duration<double>(v-u).count();
        tokens+=count;
        for(int i=0;i<size;i++) different+=std::popcount(u32(y[i]^x[i]));
        checks+=crc32c(y.data(),size);
    }
    metrics[0]=fwd; metrics[1]=bwd; metrics[2]=double(tokens);
    metrics[3]=double(bytes); metrics[4]=double(different);metrics[5]=double(checks);metrics[6]=threshold;
}
template<class T> void scalar(std::fstream& f,T& x,bool load) {
    if(load) f.read((char*)&x,sizeof(T));else f.write((char*)&x,sizeof(T));
}
void serialize(std::fstream& f,Lexicon& model,bool load) {
    std::array<char,64> signature{};
    const char* owner="(c) 2026 Vlad-Andrei Pomirleanu";
    std::memcpy(signature.data(),owner,std::strlen(owner));
    auto header=signature;scalar(f,header,load);
    if(header!=signature) throw std::runtime_error("Vocabulary attribution");
    u32 tag=0x31534b54u,type=model.kind,sz=u32(model.raw.size()),nr=u32(model.ranks.size());
    scalar(f,tag,load); scalar(f,type,load); scalar(f,sz,load); scalar(f,nr,load);
    if(tag!=0x31534b54 || type!=u32(model.kind) || sz>32768 || sz<256 || nr>32768)
        throw std::runtime_error("Vocabulary header");
    scalar(f,model.patch,load);scalar(f,model.threshold,load);
    if(model.patch<2 || model.patch>32) throw std::runtime_error("Patch");
    if(model.kind==Lexicon::Entropy) scalar(f,model.surprise,load);
    if(load) model.raw.resize(sz);
    for(auto& sym:model.raw) {
        u8 len=u8(sym.size());scalar(f,len,load);
        if(!len || len>32) throw std::runtime_error("Piece extent");
        if(load) { sym.resize(len);f.read(sym.data(),len); }
        else f.write(sym.data(),len);
    }
    if(model.kind==Lexicon::Unigram) {
        model.cost.resize(sz);
        for(auto& c:model.cost) scalar(f,c,load);
        if(load) model.build_trie();
    }
    if(load) {
        for(u32 j=0;j<nr;j++) {
            u64 key=0;int id=0;
            scalar(f,key,true); scalar(f,id,true);
            if(id<256 || id>=int(sz) || u32(key)>=u32(id) || key>>32>=u32(id))
                throw std::runtime_error("Invalid rank");
            model.ranks[key]=id;
        }
    } else {
        std::map<u64,int> sorted(model.ranks.begin(),model.ranks.end());
        for(auto& [key,id]:sorted) {
            u64 k=key;scalar(f,k,false);scalar(f,id,false);
        }
    }
    if(!f || (load && f.peek()!=EOF)) throw std::runtime_error("Vocabulary size");
}
} // namespace
} // namespace tok
using namespace tok;

extern "C" Lexicon* tk_fit(int kind,int patch,const u8* x,int n,const char* file,int restore) {
    if(kind<0 || kind>5 || patch<2 || patch>32 || (!restore && n<2)) return nullptr;
    try {
        auto model=std::make_unique<Lexicon>(kind,patch);
        if(!restore) model->fit(x,n);
        if(file) {
            std::fstream f(file,std::ios::binary|(restore?std::ios::in:std::ios::out|std::ios::trunc));
            serialize(f,*model,restore);
        }
        return model.release();
    } catch(const std::exception& e){ std::fprintf(stderr,"%s\n",e.what());return nullptr; }
}
extern "C" void tk_destroy(Lexicon* model) { delete model; }
extern "C" int tk_measure(Lexicon* model,const u8* x,int source,int n,double* result) {
    if(source<1 || n<1 || n>100000000 || model->kind==Lexicon::Theta) return -1;
    try { baseline(*model,x,source,n,result);return 0; }catch(...){return -2;}
}
extern "C" int tk_segment(Lexicon* model,const u8* x,int n,u32* ix,u32* ids) {
    int count=0;
    try{
        model->encode(x,n,[&](int a,int,int id){ ix[count]=a;ids[count++]=u32(id); });
        ix[count]=n;
        return count;
    } catch(...){ return -1; }
}
extern "C" int tk_context(Lexicon* model,const u8* x,int n,u16* matrix,int last_only) {
    try {contexts(*model,x,n,matrix,last_only);return 0;} catch(...){return -1;}
}
extern "C" int tk_batch_last(Lexicon* model,const u8* x,int n,int rows,u16* matrix) {
    try {
        for(int j=0;j<rows;j++) contexts(*model,x+j*n,n,matrix+Slots*j,true);
        return 0;
    } catch(...){return -1;}
}
