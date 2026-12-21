// (c) 2026 Vlad-Andrei Pomirleanu
#include "lifting.hpp"
#include <Accelerate/Accelerate.h>
#include <chrono>
#include <array>
#include <memory>
#include <cstdio>

namespace tok {
namespace {
using Clock=std::chrono::steady_clock;
constexpr int B=512,H=64,V=256,K=8;
constexpr int W1=H*H,Wout=K*H*V,Params=W1+Wout+K*V;
using Quad=std::array<u32,4*H>;
using Leaf=std::array<i8,4*H>;

struct Pyramid {
    int m;
    std::vector<Leaf> leaf;
    std::vector<Quad> bit;
    std::vector<Decimal> decimal;
    double inversions=0;
    Pyramid(const u8* x,const u32* ix,int tokens):m((tokens+63)/64),leaf(m),bit(m+1),decimal(m) {
        Decimal z;
        for(int p=0;p<m;p++) {
            decimal[p]=z;
            i32 sums[4][H]{};
            for(int j=p*H;j<std::min(tokens,(p+1)*H);j++) {
                for(u32 t=ix[j];t<ix[j+1];++t) z.append(x[t]);
                auto g=germ(x+ix[j],int(ix[j+1]-ix[j]),z);
                for(int k=0;k<H;++k) sums[j%4][k]+=as8(g.lane[k]);
            }
            // Eliminate the unit-stiffness fine variables, then rotate the mean.
            for(int r=0;r<4;++r) {
                walsh(sums[r]);
                for(int k=0;k<H;++k) {
                    int j=r*H+k;
                    leaf[p][j]=i8(std::clamp((sums[r][k]+64)>>7,-127,127));
                    bit[p+1][j]=u32(i32(leaf[p][j]));
                }
            }
        }
        for(int p=1;p<=m;++p) {
            int parent=p+(p&-p);
            if(parent<=m)
                for(int k=0;k<256;k++) bit[parent][k]+=bit[p][k];
        }
    }
    void query(int p,i32* out) const {
        // Canonical dyadic partition of [0,p). Equal mass per occupied scale.
        std::fill_n(out,256,0);
        int pieces=0;
        while(p>0) {
            unsigned h=std::countr_zero(u32(p));
            for(int k=0;k<256;++k) out[k]+=signed32(bit[p][k])>>h;
            p-=p&-p;
            ++pieces;
        }
        if(pieces) for(int k=0;k<256;++k) out[k]/=pieces;
    }
    void undo() {
        for(int p=m;p>0;--p) {
            int father=p+(p&-p);
            if(father<=m) {
                for(int k=0;k<256;k++) bit[father][k]-=bit[p][k];
                ++inversions;
            }
        }
        for(int p=0;p<m;p++) for(int k=0;k<256;++k)
            if(bit[p+1][k]!=u32(i32(leaf[p][k]))) throw std::runtime_error("Fenwick inverse");
    }
};

inline void features(const Germ& g,const i32* ctx,int row,float* f) {
    // Cascaded integer coupling with a fixed, prefix-only displacement.
    for(int k=0;k<32;++k) {
        u32 a=u32(i32(as8(g.lane[k]))),b=u32(i32(as8(g.lane[k+32])));
        u32 u=a+u32(ctx[64*(row%4)+k])+b*3;
        u32 v=b+u32(ctx[64*(row%4)+32+k])+u*5;
        f[k]=float(signed32(u))*(1.f/256.f);
        f[k+32]=float(signed32(v))*(1.f/1024.f);
    }
}
inline void target(const Germ& g,u8* y) {
    y[0]=g.lane[0]; y[1]=g.lane[4];
    for(int k=0;k<6;k++) y[k+2]=g.lane[8+k]+g.lane[14+k%2];
}

struct Workspace {
    alignas(64) float x[B*H],h[B*H],dh[B*H],tile[B*V];
    u8 y[B*K];
    u64 observations=0;
    double loss=0.,correct=0.;
    void prepare(const Pyramid& pyr,const u8* src,const u32* ix,int from,int n) {
        int begin=std::max(0,from-2);
        int prior=begin/64;
        Decimal z=pyr.decimal[prior];
        for(u32 i=ix[prior*64];i<ix[begin];i++) z.append(src[i]);
        Germ queue[2]{};
        i32 context[256]={};
        for(int t=begin;t<from+n;t++) {
            if(t>=from) {
                // A span is closed by the next observed cut. Predict two spans ahead.
                int delayed=std::max(0,t-1)/64;
                if(t==from || (t>1 && (t-1)%64==0)) pyr.query(delayed,context);
                features(queue[t%2],context,t,x+(t-from)*H);
            }
            for(u32 p=ix[t];p<ix[t+1];p++) z.append(src[p]);
            auto g=germ(src+ix[t],int(ix[t+1]-ix[t]),z);
            queue[t%2]=g;
            if(t>=from) target(g,y+K*(t-from));
        }
    }
    void compute(const float* w,float* g,int n,bool backward,double scale) {
        int padded=(n+63)&~63;
        std::fill(x+n*H,x+padded*H,0.f);
        cblas_sgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,padded,H,H,1,x,H,w,H,0,h,H);
        int units=padded*H;
        vvtanhf(h,h,&units);
        if(backward) std::fill_n(dh,padded*H,0.f);
        for(int j=0;j<K;j++) {
            const float* w2=w+W1+j*H*V;
            const float* bias=w+W1+Wout+j*V;
            cblas_sgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,padded,V,H,1,h,H,w2,V,0,tile,V);
            float offsets[B],correct_logit[B];
            for(int r=0;r<n;r++) {
                float* a=tile+r*V;
                for(int i=0;i<V;i++) a[i]+=bias[i];
                float top;
                vDSP_maxv(a,1,&top,V);
                offsets[r]=top;
                correct_logit[r]=a[y[r*K+j]];
                for(int i=0;i<V;i++) a[i]-=top;
            }
            int q=n*V;
            vvexpf(tile,tile,&q);
            double grad_bias[V]{};
            for(int r=0;r<n;r++) {
                float* a=tile+r*V;
                float sum;
                vDSP_sve(a,1,&sum,V);
                if(!backward) {
                    loss+=std::log(double(sum))+double(offsets[r])-double(correct_logit[r]);
                    correct+=double(correct_logit[r]==offsets[r]);
                    ++observations;
                } else {
                    float f=float(scale/double(sum));
                    for(int i=0;i<V;i++) a[i]*=f;
                    a[y[r*K+j]]-=float(scale);
                    for(int i=0;i<V;i++) grad_bias[i]+=a[i];
                }
            }
            if(backward) {
                std::fill(tile+n*V,tile+padded*V,0.f);
                cblas_sgemm(CblasRowMajor,CblasNoTrans,CblasTrans,padded,H,V,1,tile,V,w2,V,1,dh,H);
                cblas_sgemm(CblasRowMajor,CblasTrans,CblasNoTrans,H,V,padded,1,h,H,tile,V,1,g+W1+j*H*V,V);
                for(int i=0;i<V;i++) g[W1+Wout+j*V+i]+=float(grad_bias[i]);
            }
        }
        if(backward) {
            for(int k=0;k<padded*H;k++) dh[k]*=1.f-h[k]*h[k];
            cblas_sgemm(CblasRowMajor,CblasTrans,CblasNoTrans,H,H,padded,1,x,H,dh,H,1,g,H);
        }
    }
};

} // namespace
} // namespace tok
using namespace tok;
extern "C" int tk_step(const u8* x,int n,const u32* ix,int count,float* w,float* grad,
                        float* first,float* second,double* stats,float* trace,u8* labels) {
    if(n<=0 || n>100000000 || count<1 || count>n || ix[0]!=0 || ix[count]!=u32(n)) return -1;
    for(int j=0;j<count;++j) if(ix[j+1]-ix[j]<1 || ix[j+1]-ix[j]>16) return -2;
    try {
        auto begun=Clock::now();
        Pyramid tree(x,ix,count);
        auto prepared=Clock::now();
        auto ws=std::make_unique<Workspace>();
        int blocks=(count+B-1)/B;
        std::fill_n(grad,Params,0.f);
        const double scale=1./(count*double(K));
        for(int r=0;r<blocks;r++) {
            int size=std::min(B,count-r*B);
            ws->prepare(tree,x,ix,r*B,size);
            if(trace) std::memcpy(trace+r*B*H,ws->x,size*H*4);
            if(labels) std::memcpy(labels+r*B*K,ws->y,size*K);
            ws->compute(w,grad,size,false,scale);
        }
        auto endf=Clock::now();
        // Full chronological pass completed. Regenerate and differentiate in reverse order.
        std::vector<double> accum(Params);
        for(int r=blocks-1;r>=0;--r) {
            int size=std::min(B,count-r*B);
            ws->prepare(tree,x,ix,r*B,size);
            ws->compute(w,grad,size,true,scale);
            if(r%32==0) for(int k=0;k<Params;++k) { accum[k]+=grad[k];grad[k]=0.f; }
        }
        tree.undo();
        auto endb=Clock::now();
        double norm=0.,moved=0.;
        for(int i=0;i<Params;i++) {
            float g=float(accum[i]);
            if(!std::isfinite(g)) return -3;
            grad[i]=g;
            first[i]=.9f*first[i]+.1f*g;
            second[i]=.999f*second[i]+.001f*g*g;
            float change=1.e-3f*(first[i]/.1f)/(std::sqrt(second[i]/.001f)+1.e-8f);
            w[i]-=change;
            norm+=double(g)*g; moved+=double(change)*change;
        }
        auto enda=Clock::now();
        auto dt=[](auto t,auto u){ return std::chrono::duration<double>(u-t).count(); };
        stats[0]=dt(begun,prepared); stats[1]=dt(prepared,endf); stats[2]=dt(endf,endb);
        stats[3]=dt(endb,enda); stats[4]=ws->loss*scale;stats[5]=ws->correct*scale;
        stats[6]=std::sqrt(norm); stats[7]=std::sqrt(moved);stats[8]=tree.m;
        stats[9]=ws->observations;stats[10]=tree.inversions;stats[11]=sizeof(Workspace);
        stats[12]=tree.m*sizeof(Leaf)+(tree.m+1)*sizeof(Quad)+tree.m*sizeof(Decimal);
        return (ws->observations==u64(count)*K && std::isfinite(ws->loss))?0:-4;
    } catch(...) {return -5;}
}
