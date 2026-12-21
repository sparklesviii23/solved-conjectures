// (c) 2026 Vlad-Andrei Pomirleanu
#include <metal_stdlib>
#include <metal_simdgroup_matrix>
using namespace metal;
struct Shape{uint n,ld,ch,first,last;};
#define PARAMETERS device float* lhs [[buffer(0)]],device float* rhs [[buffer(1)]],device const float* info [[buffer(2)]],device float* edge [[buffer(3)]],device float* context [[buffer(4)]],constant Shape& z [[buffer(5)]]
kernel void pairs4(PARAMETERS,uint id [[thread_position_in_grid]]){
    uint i=id/z.ld,j=id%z.ld;
    uint stride=z.ld*z.ld;
    float r=0.f;
    if(i<z.n&&j<z.n){
        for(uint k=0;k<3;k++){
            float v=info[i*3+k]-info[j*3+k];r+=v*v;
        }
    }
    uint base=3*z.ld;
    for(uint k=0;k<z.ch;k++){
        float p=0.f;
        if(i<z.n&&j<z.n)p=precise::tanh(info[base+i*z.ch+k]+info[base+z.ld*z.ch+j*z.ch+k]+info[base+2*z.ld*z.ch+k]*r);
        lhs[k*stride+id]=p;
    }
}
// Each SIMD group owns one complete 8 by 8 block of the cubic update.
kernel void triangle4(PARAMETERS,uint id [[threadgroup_position_in_grid]],uint s [[simdgroup_index_in_threadgroup]]){
    uint grid=z.ld/8;
    uint block=id*4+s+z.first*grid*grid;
    if(block>=grid*grid*z.last)return;
    uint col=8*(block%grid),row=8*((block/grid)%grid),p=(block/(grid*grid))*z.ld*z.ld;
    simdgroup_float8x8 t=make_filled_simdgroup_matrix<float,8,8>(0.f);
    for(uint k=0;k<z.ld;k+=8){
        simdgroup_float8x8 a,b;
        simdgroup_load(a,lhs+p+row*z.ld+k,z.ld);
        simdgroup_load(b,lhs+p+k*z.ld+col,z.ld);
        simdgroup_multiply_accumulate(t,a,b,t);
    }
    for(uint k=0;k<2;k++)t.thread_elements()[k]*=rsqrt(float(z.n));
    simdgroup_store(t,rhs+p+row*z.ld+col,z.ld);
}
kernel void reduce4(PARAMETERS,uint id [[thread_position_in_grid]]){
    uint i=id%z.ld,k=id/z.ld,p=k*z.ld*z.ld;
    float u=0.f,v=0.f;
    for(uint j=0;j<z.n;j++){
        u+=lhs[p+i*z.ld+j];v+=lhs[p+j*z.ld+i];
    }
    edge[id]=u/float(z.n);edge[id+z.ld*z.ch]=v/float(z.n);
}
kernel void mixer4(PARAMETERS,uint id [[thread_position_in_grid]]){
    uint i=id/z.ld,j=id%z.ld;
    for(uint k=0;k<z.ch;k++){
        uint p=k*z.ld*z.ld;
        rhs[p+id]=.5f*lhs[p+j*z.ld+i]+edge[k*z.ld+i]*edge[(z.ch+k)*z.ld+j];
    }
}
kernel void scores4(PARAMETERS,uint id [[thread_position_in_grid]]){
    float out=0.f;
    for(uint k=0;k<z.ch;k++){
        uint p=k*z.ld*z.ld+id;
        out+=precise::tanh(lhs[p]+rhs[p]);
    }
    lhs[id]=precise::exp(out/float(z.ch));
}
kernel void read4(PARAMETERS,uint id [[thread_position_in_grid]]){
    uint i=id/64,k=id%64;
    float den=0.f,num=0.f;
    for(uint j=0;j<z.n;j++){
        float r=lhs[i*z.ld+j];den+=r;num+=r*info[3*z.ld+2*z.ld*z.ch+z.ch+64*j+k];
    }
    context[id]=num/den;
}
