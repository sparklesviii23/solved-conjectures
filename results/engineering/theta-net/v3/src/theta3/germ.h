// (c) 2026 Vlad-Andrei Pomirleanu
// Layout shared by the device languages and the read-only host witnesses.
#pragma once
#ifdef __METAL_VERSION__
#define TH_DEVICE device
#define TH_LOCAL thread
#define TH_FUNC inline
typedef uint u32;
typedef ushort u16;
typedef uchar u8;
typedef char i8;
#else
#include <cmath>
#include <cstdint>
#include <algorithm>
#ifdef __CUDACC__
#define TH_FUNC __host__ __device__ inline
#else
#define TH_FUNC inline
#endif
#define TH_DEVICE
#define TH_LOCAL
using u32=uint32_t;
using u16=uint16_t;
using u8=uint8_t;
using i8=int8_t;
#endif
struct Germ {
    float x[3];
    int parent;
    u16 d[8];
    int nbr[4];
    u8 reverse[4];
    u32 flags;
    u32 run;
    u16 scale;
    u8 state;
    u8 symbol;
};
struct Chart {
    int n,rank,tile,origin;
    int pivot[8];
    int leaf[4];
    int ribbon,fit,ultra,reference;
    int width,side,blocks,ane;
};
#ifndef __METAL_VERSION__
static_assert(sizeof(Germ)==64 && sizeof(Chart)==96);
#endif
TH_FUNC int minimum3(int a,int b){return a<b?a:b;}
TH_FUNC int gap3(int a,int b){return a>=b?a-b:b-a;}
TH_FUNC int column3(int i,int slot,TH_DEVICE const Germ* g,TH_DEVICE const Chart& m) {
    if(slot<8)return m.pivot[slot];
    if(slot>=12)return g[i].nbr[slot-12];
    const int first=(i/64)*64, j=first+m.leaf[slot-8];
    return j<m.n?j:-1;
}
TH_FUNC int kind3(TH_DEVICE const Germ& a,int slot){return int((a.flags>>(2*slot))&3u);}
TH_FUNC int hops3(int gap, int slot,TH_DEVICE const Germ& a,TH_DEVICE const Germ& b){
    if(slot<8)return int(a.d[slot]);
    for(int k=0;k<8;++k)gap=minimum3(gap,int(a.d[k])+int(b.d[k]));
    return gap;
}
#ifdef __METAL_VERSION__
#define TH_SQRT metal::precise::sqrt
#define TH_POW metal::precise::pow
#define TH_SIN metal::precise::sin
#define TH_LOG metal::precise::log
#define TH_TANH metal::precise::tanh
#define TH_FMA metal::fma
#else
#define TH_SQRT sqrtf
#define TH_POW powf
#define TH_SIN sinf
#define TH_LOG logf
#define TH_TANH tanhf
#define TH_FMA fmaf
#endif
TH_FUNC float th_log1p(float x){
#ifdef __METAL_VERSION__
    return TH_LOG(1.f+x);
#else
    return log1pf(x);
#endif
}
TH_FUNC float scale3(u16 h){
#ifdef __METAL_VERSION__
    return float(as_type<half>(h));
#else
    return ldexpf(1,int(h>>10)-15);
#endif
}
// Build an ordered 24-vector and its four injection coordinates in registers.
// Coefficients are signed by orientation except for the radial and incidence terms.
struct Edge3 {float f[28];float prior,local;};
TH_FUNC Edge3 pullback3(int i,int j,int slot,TH_DEVICE const Germ* g,TH_DEVICE const Chart& m) {
    Edge3 e={};
    TH_DEVICE const Germ& a=g[i];
    TH_DEVICE const Germ& b=g[j<0?0:j];
    const bool live=j>=0 && i!=j;
    j=j<0?0:j;
    int gap=gap3(i,j);
    int h=hops3(gap,slot,a,b);
    int kind=kind3(a,slot);
    bool link=kind==1, bridge=kind>=2, bond=gap==1;
    float dist=bridge?1.55f:(link?1.7f:float(h));
    bool same=a.run==b.run && a.state>0;
    bool near=same && gap<=4;
    float prior,local;
    if(m.ribbon) {
        float d=float(gap)-1.f;
        float arc=5.9f*gap/TH_SQRT((1.f+.092f*d)+d*d/39.0625f);
        float blend=(float(gap)-4.f)/13.f;
        blend=blend<0.f?0.f:(blend>.72f?.72f:blend);
        prior=bond?5.9f:link?15.15f:bridge?6.6f:arc+blend*(8.55f*TH_SQRT(dist+1.f)-arc);
        local=bond||link?1.f:bridge?.8f:0.f;
    } else {
        if(bond)prior=1.5f;
        else if(bridge)prior=2.55f;
        else if(link)prior=3.f;
        else if(near){
            float u=1.6f*TH_SIN(.872664626f*gap),v=.8647f*gap;
            prior=TH_SQRT(u*u+v*v);
        } else if(same)prior=.8f*gap+.58f;
        else{
            float curve=1.48f*TH_POW(dist,.681f),cap=12.5f+.2f*TH_SQRT(dist);
            prior=curve<cap?curve:cap;
        }
        local=bond?1.f:bridge?.72f:(link||near)?.24f:0.f;
    }
    e.prior=prior;e.local=local;
    if(!live)return e;
    float r=0;
    for(int k=0;k<3;k++){
        float t=a.x[k]-b.x[k];
        r=TH_FMA(t,t,r);
    }
    r=TH_SQRT(r);
    e.f[0]=1.f;e.f[1]=i<j?-1.f:1.f;e.f[2]=float(i-j)/m.n;
    e.f[3]=th_log1p(float(gap))*.2f;e.f[4]=1.f/(1.f+gap);
    e.f[5]=.25f*th_log1p(dist);e.f[6]=1.f/(1.f+dist);
    e.f[7]=TH_TANH(prior*.1f);e.f[8]=TH_TANH(r*.1f);
    e.f[9]=bond;e.f[10]=local;e.f[11]=link;e.f[12]=bridge;
    e.f[13]=a.parent==j||b.parent==i;e.f[14]=float(gap3(a.parent,b.parent))/m.n;
    e.f[15]=gap<=4;e.f[16]=gap>=12;e.f[17]=TH_TANH(.25f*(r-prior));
    if(m.ribbon) {
        e.f[2]=TH_TANH(float(i-j)/6.f);e.f[3]=TH_TANH(float(gap)/12.f);
        e.f[5]=TH_TANH(dist/6.f);e.f[7]=1.f/(1.f+prior/5.9f);
        e.f[8]=TH_TANH((r-prior)/(prior+5.9f));
        e.f[13]=bridge;e.f[14]=link;
        e.f[17]=TH_TANH((r-prior)/(prior+1.f));
        e.f[18]=link;e.f[19]=a.state/255.f;e.f[20]=b.state/255.f;
        e.f[21]=bridge;e.f[22]=float(gap>=12);e.f[23]=e.f[4];
    }
    e.f[24]=e.f[11];e.f[25]=e.f[12];e.f[26]=local;e.f[27]=e.f[17];
    return e;
}
// A signed contact character supplies exact integer triangle traces bounded by 8*3*3.
TH_FUNC int chi3(TH_DEVICE const Germ& a,TH_DEVICE const Germ& b,int c){
    int u=int(a.d[c])+int(a.symbol)+2*int(b.symbol)-int(b.d[(c+3)%8]);
    return int(u32(u+65536)%7u)-3;
}
TH_FUNC int wedge3(int i,int j,int c,TH_DEVICE const Germ* g){
    if(j<0||j==i)return 0;
    int p=0,q=0,v=0;
    while(p<4 && q<4){
        int a=g[i].nbr[p],b=g[j].nbr[q];
        if(a<0||b<0)break;
        if(a==b)v+=chi3(g[i],g[a],c)*chi3(g[a],g[j],c);
        p+=a<=b;q+=b<=a;
    }
    return v;
}
