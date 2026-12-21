// (c) 2026 Vlad-Andrei Pomirleanu
#include "lifting.hpp"
#include <chrono>
#include <numeric>
#include <memory>

using namespace tok;
extern "C" size_t tk_bound(int n,int d) {
    return n>=0 && d>0 && d<=64 && n<=INT32_MAX/d ? bound(n,d) : 0;
}
extern "C" size_t tk_encode(const void* x,int n,int d,int mode,int bytes,u8* dest,size_t cap) {
    if(bytes==1) return encode((const u8*)x,n,d,mode,dest,cap);
    if(bytes==4) return encode((const u32*)x,n,d,mode,dest,cap);
    return 0;
}
extern "C" int tk_decode(const u8* stream,size_t z,void* x,int n,int d,int mode,int bytes) {
    if(bytes==1) return decode(stream,z,(u8*)x,n,d,mode);
    if(bytes==4) return decode(stream,z,(u32*)x,n,d,mode);
    return -8;
}
extern "C" int tk_starts(const void* x,int n,int d,int mode,int bytes,u32* positions) {
    if(n<0 || d<=0 || d>64 || n>INT32_MAX/d || mode<0 || mode>2) return -1;
    int count=0;
    auto emit=[&](int a,int){ positions[count++]=a; };
    if(bytes==1) partition((const u8*)x,n,d,mode,emit);
    else if(bytes==4) partition((const u32*)x,n,d,mode,emit);
    else return -1;
    positions[count]=n;
    return count;
}
extern "C" u32 tk_crc(const u8* x,size_t n) { return crc32c(x,n); }
extern "C" int tk_decimal(const u8* txt,int n,Germ* result) {
    Decimal z;
    for(int i=0;i<n;++i) {
        z.append(txt[i]);
        result[i]=Germ{};
        result[i].number(z);
    }
    return 0;
}
extern "C" int tk_germs(const u8* x,int n,Germ* out,u32* ix) {
    Decimal z;
    int total=0;
    partition(x,n,1,0,[&](int a,int m){
        for(int j=0;j<m;j++) z.append(x[a+j]);
        ix[total]=a;
        out[total++]=germ(x+a,m,z);
    });
    ix[total]=n;
    return total;
}
extern "C" void tk_contractions(i32* out) {
    for(int b=0;b<256;++b) for(int j=0;j<32;++j) out[b*32+j]=contraction(b,j);
}

extern "C" void tk_causal_state(const u8* x,int n,u32* out) {
    CausalCuts cuts;
    Decimal z;
    int anchor=0;
    for(int i=0;i<n;i++) {
        if(cuts.next(x[i])) anchor=i;
        z.append(x[i]);
        Germ g=germ(x+anchor,i+1-anchor,z);
        out[i*4]=u32(anchor);
        out[i*4+1]=load32(g.lane);
        out[i*4+2]=crc32c(g.lane,64);
        out[i*4+3]=cuts.last;
    }
}

using Clock=std::chrono::steady_clock;
inline double elapsed(Clock::time_point t) {
    return std::chrono::duration<double>(Clock::now()-t).count();
}
extern "C" int tk_run(const u8* corpus,int source,int n,int repeat,double* stats) {
    if(n<=0 || source<=0 || repeat<1) return -1;
    try {
        auto x=std::make_unique_for_overwrite<u8[]>(n);
        auto y=std::make_unique_for_overwrite<u8[]>(n);
        auto bits=std::make_unique_for_overwrite<u8[]>(bound(n,1));
        for(int i=0;i<n;) {
            int m=std::min(n-i,source);
            std::memcpy(x.get()+i,corpus,m); i+=m;
        }
        for(int r=0;r<repeat;r++) {
            auto t=Clock::now();
            size_t bytes=encode(x.get(),n,1,0,bits.get(),bound(n,1));
            double fwd=elapsed(t);
            t=Clock::now();
            int result=decode(bits.get(),bytes,y.get(),n,1,0);
            double bwd=elapsed(t);
            if(result || std::memcmp(x.get(),y.get(),n)) return -2;
            stats[r*4]=fwd; stats[r*4+1]=bwd;
            stats[r*4+2]=bytes; stats[r*4+3]=load32(bits.get()+16);
        }
        return 0;
    } catch(...) {return -3;}
}

// Independent sixteen-sample lifting cells for the constant-rate acoustic index.
extern "C" int tk_wave(const i32* x,i32* z,int rows,int inverse) {
    if(rows<0 || rows>INT32_MAX/16) return -1;
    for(int i=0;i<rows;i++,x+=16,z+=16) {
        u32 a=u32(x[0]);
        if(inverse) {
            for(int j=1;j<16;j++) a-=u32(lifts.upd[u8(x[j])]);
            for(int j=1;j<16;j++) z[j]=signed32(a+u32(x[j])+u32(lifts.pred[u8(a)][j]));
        } else {
            for(int j=1;j<16;j++) {
                u32 r=u32(x[j])-u32(x[0])-u32(lifts.pred[u8(x[0])][j]);
                z[j]=signed32(r);
                a+=u32(lifts.upd[u8(r)]);
            }
        }
        z[0]=signed32(a);
    }
    return 0;
}

// Round intrinsic scalar products, never the rotated Cartesian sites.
// The certified domain consists of exactly representable integral products.
extern "C" int tk_intrinsic(const double* x,int n,u32* positions,double* max_error) {
    if(n<0 || n>100000000) return -1;
    double worst=0.;
    bool valid=true;
    auto integral=[&](double v){
        double q=std::nearbyint(v);
        if(!std::isfinite(q) || std::abs(q)>4503599627370495.) {
            valid=false;return u32(0);
        }
        worst=std::max(worst,std::abs(v-q));
        return u32(i64(q));
    };
    auto potential=[&](int i) {
        u32 h=0;
        for(int r=1;r<=2;r++) {
            double a=0,c=0,s=0;
            int lo=std::max(0,i-r),hi=std::min(n-1,i+r);
            for(int j=0;j<3;j++) {
                double left=x[3*lo+j]-x[3*i+j],right=x[3*hi+j]-x[3*i+j];
                a+=left*left;c+=right*right;s+=left*right;
            }
            u32 u=integral(a),v=integral(c),w=integral(s);
            h=std::rotl(h,9)^mix(u+v)^std::rotl(mix(u*v),7)^mix(w);
        }
        return mix(h);
    };
    int count=0,last=0;
    u32 prev=~0u,cur=n?potential(0):0;
    for(int i=0;i<n;++i) {
        u32 next=i+1<n?potential(i+1):~0u;
        if(!i || i-last>=16 || (i-last>=2 && cur<prev && cur<next && cur<0x24000000u)) {
            positions[count++]=i;last=i;
        }
        prev=cur;cur=next;
    }
    positions[count]=n;
    *max_error=worst;
    return valid ? count:-2;
}

// Linear merge of two sorted cut streams in a common interior coordinate chart.
extern "C" int tk_overlap(const u32* a,int m,const u32* b,int k,int delta,int n,int h,u64* stats) {
    if(m<0 || k<0 || n<0 || delta<0 || h<0) return -1;
    int i=0,j=0;
    for(int t=0;t<6;t++) stats[t]=0;
    while(i<m && i32(a[i])<h) ++i;
    while(j<k && i32(b[j])-delta<h) ++j;
    while(i<m || j<k) {
        i32 x=i<m?i32(a[i]):INT32_MAX;
        i32 y=j<k?i32(b[j])-delta:INT32_MAX;
        if(std::min(x,y)>=n-h) break;
        bool v=i<m && i32(a[i+1])<=n-h;
        bool w=j<k && i32(b[j+1])-delta<=n-h;
        if(x==y) {
            stats[3]++;
            if(v && w && i32(a[i+1])==i32(b[j+1])-delta) stats[2]++;
        }
        if(x<=y) {stats[0]+=v;stats[4]++;i++;}
        if(y<=x) {stats[1]+=w;stats[5]++;j++;}
    }
    return 0;
}
