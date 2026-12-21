// (c) 2026 Vlad-Andrei Pomirleanu
#pragma once
#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <cstring>
#include <limits>
#include <stdexcept>
#include <vector>
#if defined(__ARM_FEATURE_CRC32)
#include <arm_acle.h>
#endif

namespace tok {
using u8 = std::uint8_t;
using i8 = std::int8_t;
using u16 = std::uint16_t;
using u32 = std::uint32_t;
using i32 = std::int32_t;
using u64 = std::uint64_t;
using i64 = std::int64_t;
static_assert(std::endian::native == std::endian::little);
constexpr u32 Magic = 0x31544b54u;
constexpr int Width = 64, MinGap = 2, MaxGap = 16, Horizon = 8 + 2 * MaxGap;
constexpr int primes[8] = {97,101,103,107,127,131,251,256};
constexpr u64 Product = 115425778890936064ull;

inline u32 load32(const u8* a) { u32 q; std::memcpy(&q,a,4); return q; }
inline u64 load64(const u8* a) { u64 q; std::memcpy(&q,a,8); return q; }
inline void store32(u8* a,u32 q) { std::memcpy(a,&q,4); }
inline void store64(u8* a,u64 q) { std::memcpy(a,&q,8); }
inline u32 zig(u32 x) { return (x<<1) ^ (0u-(x>>31)); }
inline u32 unzig(u32 x) { return (x>>1) ^ (0u-(x&1)); }
inline i32 signed32(u32 x) { return std::bit_cast<i32>(x); }
inline i8 as8(u32 x) { return std::bit_cast<i8>(u8(x)); }

inline u32 crc32c(const u8* p, size_t n) {
    u32 q = ~0u;
#if defined(__ARM_FEATURE_CRC32)
    for (;n>=8;n-=8,p+=8) q=__crc32cd(q,load64(p));
    for (;n;--n) q=__crc32cb(q,*p++);
#else
    for (;n;--n) {
        q^=*p++;
        for(int i=0;i<8;i++) q=(q>>1)^((0u-(q&1))&0x82f63b78u);
    }
#endif
    return ~q;
}
inline u32 mix(u32 z) {
    z ^= z >> 16;
    z *= 0x7feb352du;
    z ^= z >> 15;
    z *= 0x846ca68bu;
    return z ^ (z >> 16);
}
inline u32 signature(u32 lo, u32 hi) {
    return mix(lo ^ std::rotl(hi,13) ^ 0x54cdf665u);
}

struct CausalCuts {
    u32 last=~0u, age=MaxGap;
    u64 window=0;
    bool select(u32 value, int gap=MaxGap, u32 limit=0x20000000u) {
        bool hit=(age>=u32(gap)) || (age>=MinGap && value<last && value<limit);
        last=value;
        age=hit ? 1:age+1;
        return hit;
    }
    bool next(u8 x) {
        window=(window>>8) | (u64(x)<<56);
        return select(signature(u32(window),u32(window>>32)));
    }
};

// Signed 8-bit feature expansion followed by H64 and a saturating bottleneck.
// Each of the 32 phase readouts is folded into a lookup after exact evaluation.
inline void walsh(i32* v) {
    for(int h=1;h<64;h*=2)
        for(int i=0;i<64;i+=2*h)
            for(int j=0;j<h;++j) {
                i32 a=v[i+j],b=v[i+j+h];
                v[i+j]=a+b; v[i+j+h]=a-b;
            }
}
inline i32 feature(int b,int k) {
    return as8(u32(b)*(2*k+1) + u32(17*k+31));
}
inline i32 weight(int t,int j) {
    return as8(u32(23*j+41*t+7*t*j+13)) >> 2;
}
inline i32 contraction(int b,int t) {
    i32 v[64];
    for(int i=0;i<64;++i) v[i]=feature(b,i);
    walsh(v);
    i32 a=0;
    for(int j=0;j<64;++j) a+=std::clamp((v[j]+4)>>3,-127,127)*weight(t,j);
    return a;
}
struct Lifts {
    alignas(64) i8 pred[256][32]{};
    alignas(64) i8 upd[256]{};
    Lifts() {
        for(int i=0;i<256;++i) {
            for(int t=1;t<32;++t)
                pred[i][t]=i8(std::clamp((contraction(i,t)+4096)>>13,-8,8));
            upd[i]=i8(i==0 ? 0 : std::clamp((contraction(i,0)+1024)>>11,-31,31));
        }
    }
};
inline const Lifts lifts;

struct Decimal {
    u8 residue[8]{};
    u32 size=0, significant=0, leading=0;
    void append(u8 x) {
        if(x<'0' || x>'9') { *this={}; return; }
        u32 v=x-'0';
        if(significant || v) {
            if(significant<8) leading=leading*10+v;
            if(significant<UINT32_MAX) ++significant;
        }
        if(size<UINT32_MAX) ++size;
        for(int j=0;j<8;++j) residue[j]=u8((10u*residue[j]+v)%primes[j]);
    }
    double magnitude() const {
        return leading ? std::log10(double(leading))+std::max<i64>(0,i64(significant)-8) : 0.;
    }
};
struct Germ {
    u8 lane[64]{};
    void number(const Decimal& z) {
        std::memcpy(lane+16,z.residue,8);
        store32(lane+24,z.size);
        float log=float(z.magnitude());
        std::memcpy(lane+28,&log,4);
    }
};
static_assert(sizeof(Germ)==64);
inline Germ germ(const u8* x,int span,const Decimal& z) {
    Germ g;
    u32 s=x[0];
    g.lane[4]=u8(span);
    g.lane[5]=*x;
    g.lane[6]=x[span-1];
    g.lane[7]=x[span/2];
    for(int k=1;k<span;++k) {
        u32 r=u32(x[k])-u32(x[0])-u32(lifts.pred[*x][k]);
        s+=u32(lifts.upd[u8(r)]);
        g.lane[8+(k-1)%8]+=u8(r);
        g.lane[32+k]=u8(zig(r));
    }
    store32(g.lane,s);
    g.lane[32]=u8(s);
    g.number(z);
    return g;
}

template<class T>
inline u32 point(const T* x,int d) {
    if(d==1) return u8(x[0]);
    u32 h=0;
    for(int k=0;k<d;++k) h=std::rotl(h,5)^mix(u32(x[k])+k);
    return u8(h);
}
// Intrinsic energy of unordered opposite bonds. All calculations are in the ring.
template<class T>
inline u32 energy(const T* x,int n,int d,int i) {
    u32 h=0;
    for(int r=1;r<=2;++r) {
        int l=std::max(0,i-r), b=std::min(n-1,i+r);
        u32 a=0,c=0,s=0;
        for(int k=0;k<d;k++) {
            u32 u=u32(x[l*d+k])-u32(x[i*d+k]);
            u32 v=u32(x[b*d+k])-u32(x[i*d+k]);
            a+=u*u; c+=v*v; s+=u*v;
        }
        h=std::rotl(h,9)^mix(a+c)^std::rotl(mix(a*c),7)^mix(s);
    }
    return mix(h);
}

template<class T,class Emit>
inline void partition(const T* x,int n,int d,int mode,Emit emit) {
    CausalCuts cut;
    int a=0;
    u32 before=~0u,cur=0;
    if(n && mode) cur=energy(x,n,d,0);
    for(int i=0;i<n;++i) {
        bool take;
        if(!mode) {
            if constexpr (sizeof(T)==1) {
                if(d==1 && i>=7)
                    take=cut.select(signature(load32(x+i-7),load32(x+i-3)));
                else take=cut.next(u8(point(x+i*d,d)));
            } else take=cut.next(u8(point(x+i*d,d)));
        } else {
            u32 after=i+1<n?energy(x,n,d,i+1):~0u;
            int gap=mode==1?32:16;
            u32 limit=mode==1?0x0e000000:0x24000000;
            take=i==0 || i-a>=gap || (i-a>=MinGap && cur<before && cur<after && cur<limit);
            before=cur; cur=after;
        }
        if(take && i) { emit(a,i-a); a=i; }
    }
    if(n) emit(a,n-a);
}

struct BitOut {
    u8* base;
    u8* p;
    u64 word=0;
    int fill=0;
    explicit BitOut(u8* x):base(x),p(x){}
    void put(u64 x,int n) {
        word |= (x<<fill);
        fill+=n;
        if(fill>=64) {
            store64(p,word); p+=8;
            fill-=64;
            word=fill ? (x>>(n-fill)) : 0;
        }
    }
    u64 flush() {
        store64(p,word);
        return (p-base)*8+fill;
    }
};
struct BitIn {
    const u8* base;
    u64 end, pos=0;
    u64 peek() const { return load64(base+(pos>>3))>>(pos&7); }
    u32 get(int n) {
        if(pos+u32(n)>end) throw std::invalid_argument("short word");
        u32 x=u32(peek() & ((u64(1)<<n)-1));
        pos+=n; return x;
    }
    u32 rice(int k) {
        if(k==31) return get(32);
        if(pos>=end) throw std::invalid_argument("short rice");
        u64 w=peek();
        int q=std::countr_zero(w);
        if(q>=31) {
            if(q>31) throw std::invalid_argument("bad escape");
            pos+=32;
            u32 x=get(32);
            if((x>>k)<31) throw std::invalid_argument("overlong escape");
            return x;
        }
        pos+=q+1;
        if(u32(q)>(UINT32_MAX>>k)) throw std::invalid_argument("overflow");
        return (u32(q)<<k)|get(k);
    }
};
constexpr size_t Header=32, Tail=12;
inline size_t bound(size_t n,int d) {
    return Header+Tail+16+n*(size_t(8)*d+2);
}
inline int rice_order(u64 sum,int count) {
    if(!count || !sum) return 0;
    return std::min(31,int(std::bit_width(sum/u32(count))));
}

template<class T,int D>
inline void encode_block(BitOut& bits,const T* x,int d,int span) {
    if constexpr(D) d=D;
    u32 s[D?D:64], r[D?D*31:64*31];
    u64 sum=0;
    for(int k=0;k<d;k++) s[k]=x[k];
    int count=0;
    for(int t=1;t<span;t++) for(int k=0;k<d;k++) {
        u32 a=x[k], q=u32(x[t*d+k])-a-u32(lifts.pred[u8(a)][t]);
        s[k]+=u32(lifts.upd[u8(q)]);
        sum+=(r[count++]=zig(q));
    }
    int order=rice_order(sum,count);
    bits.put(u32(span-1)|(u32(order)<<5),10);
    for(int k=0;k<d;k++) bits.put(s[k],32);
    if(order==31) {
        for(int i=0;i<count;++i) bits.put(r[i],32);
    } else {
        u32 mask=(1u<<order)-1;
        for(int i=0;i<count;++i) {
            u32 z=r[i], q=z>>order;
            if(q<31) bits.put((u64(1)|(u64(z&mask)<<1))<<q,int(q)+order+1);
            else {bits.put(u32(1)<<31,32); bits.put(z,32);}
        }
    }
}

template<class T>
size_t encode(const T* x,int n,int d,int mode,u8* dest,size_t cap) {
    if(n<0 || d<1 || d>64 || n>INT32_MAX/d || mode<0 || mode>2 ||
       cap<bound(n,d) || (n && !x) || !dest) return 0;
    BitOut bits(dest+Header);
    u32 count=0;
    partition(x,n,d,mode,[&](int a,int m) {
        if(d==1) encode_block<T,1>(bits,x+a,1,m);
        else if(d==3) encode_block<T,3>(bits,x+3*a,3,m);
        else encode_block<T,0>(bits,x+a*d,d,m);
        ++count;
    });
    u64 used=bits.flush();
    store32(dest,Magic); store32(dest+4,n); store32(dest+8,d);
    store32(dest+12,mode); store32(dest+16,count); store32(dest+20,0);
    store64(dest+24,used);
    size_t off=Header+(used+7)/8;
    store64(dest+off,0);
    store32(dest+off+8,crc32c(dest,off+8));
    return off+Tail;
}

template<class T,int D>
inline void decode_block(BitIn& bits,T* x,int d,int span,int k) {
    if constexpr(D) d=D;
    u32 s[D?D:64],r[D?D*31:64*31];
    for(int j=0;j<d;j++) s[j]=bits.get(32);
    u64 sum=0;
    for(int t=1,i=0;t<span;t++) for(int j=0;j<d;j++,i++) {
        u32 z=bits.rice(k);
        sum+=z;
        r[i]=unzig(z);
        s[j]-=u32(lifts.upd[u8(r[i])]);
    }
    if(rice_order(sum,(span-1)*d)!=k) throw std::invalid_argument("order");
    for(int j=0;j<d;++j) {
        if(s[j]>std::numeric_limits<T>::max()) throw std::invalid_argument("anchor range");
        x[j]=T(s[j]);
    }
    for(int t=1,i=0;t<span;++t) for(int j=0;j<d;++j,++i) {
        u32 v=s[j]+u32(lifts.pred[u8(s[j])][t])+r[i];
        if(v>std::numeric_limits<T>::max()) throw std::invalid_argument("sample range");
        x[t*d+j]=T(v);
    }
}
template<class T>
int decode(const u8* src,size_t size,T* x,int n,int d,int mode) {
    if(!src || size<Header+Tail || n<0 || d<1 || d>64 || n>INT32_MAX/d ||
       (n && !x) || mode<0 || mode>2 || size>bound(n,d)) return -1;
    if(load32(src)!=Magic || load32(src+4)!=u32(n) || load32(src+8)!=u32(d) ||
       load32(src+12)!=u32(mode) || load32(src+20)) return -2;
    u32 tokens=load32(src+16);
    u64 length=load64(src+24);
    if(tokens>u32(n) || length>8*size || (length+7)/8+Header+Tail!=size ||
       load64(src+size-Tail)!=0 || load32(src+size-4)!=crc32c(src,size-4)) return -3;
    if((length%8) && src[size-Tail-1]>>(length%8)) return -4;
    BitIn bits{src+Header,length};
    int a=0;
    try {
        for(u32 j=0;j<tokens;j++) {
            u32 tag=bits.get(10);
            int span=1+(tag&31), k=tag>>5;
            if(span>n-a || (span<2 && j+1!=tokens) || span>(mode==1?32:16)) return -5;
            if(d==1) decode_block<T,1>(bits,x+a,d,span,k);
            else if(d==3) decode_block<T,3>(bits,x+3*a,3,span,k);
            else decode_block<T,0>(bits,x+d*a,d,span,k);
            a+=span;
        }
    } catch (const std::invalid_argument&) { return -6; }
    return a==n && bits.pos==length ? 0:-7;
}
} // namespace tok
