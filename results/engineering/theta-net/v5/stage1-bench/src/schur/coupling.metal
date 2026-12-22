// (c) 2026 Vlad-Andrei Pomirleanu
#include <metal_stdlib>
#include <metal_simdgroup_matrix>
using namespace metal;
constant uint P=4096*64;
// Input planes 0,1,2. Reversible words 3,4. Terminal states 5,6,7.
// Adjoint planes 8 through 15. Fourteen expansion fields and their derivatives.
struct Args{
    uint count,blocks,fast,op,source,dest,bank,groups,reduce,other;
    float scale;
};
#define BUFFERS device float* a [[buffer(0)]],device const float* w [[buffer(1)]],device half* slices [[buffer(2)]],device long* grid [[buffer(3)]],device float* grad [[buffer(4)]],constant Args& c [[buffer(5)]]
#define THREADS uint group [[threadgroup_position_in_grid]],uint tid [[thread_position_in_threadgroup]],uint simd [[simdgroup_index_in_threadgroup]]
inline float2 rotate(float2 z,ushort lane) {
    z=float2(z.x+z.y,z.x-z.y);
    #pragma unroll
    for(ushort d=1;d<32;d*=2){
        float2 t=simd_shuffle_xor(z,d);
        z=(lane&d)?t-z:z+t;
    }
    return .125f*z;
}
inline float decode(float x){return float(as_type<int>(x))*0x1p-24f;}
inline uint encode(float x){return as_type<uint>(int(rint(x*0x1p24f)));}
kernel void prepare(BUFFERS,uint id [[thread_position_in_grid]]){
    uint b=id/2048, col=id/32%64, row=id%32*2;
    uint off=b*4096+row*64+col;
    float2 v=rotate(float2(w[off],w[off+64]),ushort(id%32))*32.f;
    for(uint j=0;j<2;j++){
        half h=half(v[j]); slices[off+64*j]=h;
        if(!c.fast)slices[off+64*j+c.blocks*4096]=half(v[j]-float(h));
    }
}

// One threadgroup owns eight rows. A reduction over expansion blocks never
// reads a different row or writes an intermediate pair table.
kernel void multiply(BUFFERS,THREADS) {
    threadgroup half hi[512],lo[512];
    threadgroup float zeta[512];
    uint tiles=(c.count+7)/8,first=(group%tiles)*8,b=group/tiles;
    auto z0=make_filled_simdgroup_matrix<float,8,8>(0.f);
    auto z1=z0,t0=z0,t1=z0,u0=z0,u1=z0,total0=z0,total1=z0;
    for(uint e=0;e<c.reduce;e++){
        if(e){
            z0=make_filled_simdgroup_matrix<float,8,8>(0.f);
            z1=z0;
        }
        uint off=(c.bank+b+e)*4096;
        for(uint k=0;k<2;k++){
            uint i=first+4*k+simd,j=tid%32*2;
            uint p=(c.source+e)*P+i*64+j;
            float2 z=float2(a[p],a[p+1]);
            if(c.source==3 || c.source==4) {
                z=float2(decode(z.x),decode(z.y));
                if(c.op==2&&b==0){a[14*P+i*64+j]=z.x;a[14*P+i*64+j+1]=z.y;}
            }
            z=rotate(z,ushort(tid%32))*32.f;
            for(uint r=0;r<2;r++) {
                uint h=(4*k+simd)*64+j+r;
                half v=half(z[r]);hi[h]=v;
                if(!c.fast)lo[h]=half(z[r]-float(v));
            }
        }
        threadgroup_barrier(mem_flags::mem_threadgroup);
        #pragma unroll
        for(uint k=0;k<64;k+=8) {
            simdgroup_half8x8 l,r,m,n;
            simdgroup_load(l,hi+k,64);
            if(!c.fast)simdgroup_load(r,lo+k,64);
            uint p=off+64*k+simd*8;
            simdgroup_load(m,slices+p,64);
            simdgroup_multiply_accumulate(z0,l,m,z0);
            if(!c.fast){
                simdgroup_load(n,slices+p+c.blocks*4096,64);
                simdgroup_multiply_accumulate(t0,l,n,t0);
                simdgroup_multiply_accumulate(u0,r,m,u0);
            }
            simdgroup_load(m,slices+p+32,64);
            simdgroup_multiply_accumulate(z1,l,m,z1);
            if(!c.fast){
                simdgroup_load(n,slices+p+32+c.blocks*4096,64);
                simdgroup_multiply_accumulate(t1,l,n,t1);
                simdgroup_multiply_accumulate(u1,r,m,u1);
            }
        }
        for(uint k=0;k<2;k++){
            total0.thread_elements()[k]+=z0.thread_elements()[k];
            total1.thread_elements()[k]+=z1.thread_elements()[k];
        }
        threadgroup_barrier(mem_flags::mem_threadgroup);
    }
    if(!c.fast)for(uint k=0;k<2;k++){
        total0.thread_elements()[k]+=t0.thread_elements()[k]+u0.thread_elements()[k];
        total1.thread_elements()[k]+=t1.thread_elements()[k]+u1.thread_elements()[k];
    }
    simdgroup_store(total0,zeta+simd*8,64);
    simdgroup_store(total1,zeta+simd*8+32,64);
    threadgroup_barrier(mem_flags::mem_threadgroup);
    for(uint t=tid;t<512;t+=128){
        uint i=first*64+t,dst=(c.dest+b)*P+i;
        float z=zeta[t]*(1.f/1024.f);
        if(c.op==0)a[dst]=z;
        if(c.op==1)a[dst]=as_type<float>(encode(precise::tanh(z+a[15*P+i])));
        if(c.op==2)a[dst]=precise::tanh(z);
        if(c.op==3 || c.op==4){
            float h=precise::tanh(z*c.scale);
            float sign=c.other?.25f:-.25f;
            uint delta=encode(sign*h),old=as_type<uint>(a[dst]);
            if(c.op==3)a[dst]=as_type<float>(old+delta);
            if(c.op==4){
                a[dst]=as_type<float>(old-delta);
                a[13*P+i]=c.scale*sign*(1.f-h*h)*a[(c.dest+5)*P+i];
            }
        }
        if(c.op==5)a[dst]=a[5*P+i]+.375f*precise::tanh(z*c.scale);
    }
}

kernel void combine(BUFFERS,uint i [[thread_position_in_grid]]){
    if(c.op==0)a[5*P+i]=.5f*(decode(a[3*P+i])+decode(a[4*P+i]));
    if(c.op==1){
        float h=(a[6*P+i]-a[5*P+i])*(1.f/.375f);
        a[13*P+i]=c.scale*.375f*(1.f-h*h)*a[11*P+i];
    }
    if(c.op==2)a[8*P+i]=a[9*P+i]=.5f*a[11*P+i];
    if(c.op==3){
        float h=decode(a[c.source*P+i]);
        a[13*P+i]=(1.f-h*h)*a[c.dest*P+i];
    }
}

// The reverse multiplication contracts the unsliced FP32 coefficients.
kernel void adjoint(BUFFERS,THREADS){
    uint tiles=(c.count+7)/8,b=group/tiles,first=group%tiles*512;
    for(uint j=0;j<2;j++){
        uint col=8*simd+j*32;
        auto z=make_filled_simdgroup_matrix<float,8,8>(0.f);
        if(c.op==1)simdgroup_load(z,a+c.dest*P+first+col,64);
        for(uint l=0;l<c.reduce;l++){
            uint offset=(c.bank+l+b)*4096;
            auto partial=make_filled_simdgroup_matrix<float,8,8>(0.f);
            for(uint k=0;k<64;k+=8){
                simdgroup_float8x8 x,y;
                simdgroup_load(x,a+(c.source+l)*P+first+k,64);
                simdgroup_load(y,w+offset+col*64+k,64,ulong2(0),true);
                simdgroup_multiply_accumulate(partial,x,y,partial);
            }
            for(uint t=0;t<2;t++)z.thread_elements()[t]+=partial.thread_elements()[t];
        }
        simdgroup_store(z,a+(c.dest+b)*P+first+col,64);
    }
    threadgroup_barrier(mem_flags::mem_device);
    if(c.op==2)for(uint i=tid;i<512;i+=128){
        float h=a[(16+b)*P+first+i];
        a[(c.dest+b)*P+first+i]*=1.f-h*h;
    }
}

// Every 32-row partial is rounded onto a 30-bit fractional grid after
// power-of-two loss scaling. Integer tile totals have a single writer.
kernel void moment(BUFFERS,THREADS){
    uint r=group%16*4+simd,b=group/16;
    uint col=(r%8)*8,row=(r/8)*8;
    uint p=(b+c.bank)*4096+row*64+col;
    uint offx=(c.source+(c.op==1?b:0))*P+row;
    uint offy=(c.dest+(c.op==2?b:0))*P+col;
    auto z=make_filled_simdgroup_matrix<float,8,8>(0.f);
    threadgroup float temp[256];
    long2 sum=long2(0);
    uint count=(c.count+7)/8;
    for(uint t=0;t<count;t++){
        simdgroup_float8x8 x,y;
        simdgroup_load(x,a+offx+t*512,64,ulong2(0),true);
        simdgroup_load(y,a+offy+t*512,64);
        simdgroup_multiply_accumulate(z,x,y,z);
        if(!c.fast&&((t&3)==3||t+1==count)){
            for(uint k=0;k<2;k++)sum[k]+=long(rint(z.thread_elements()[k]*0x1p44f));
            z=make_filled_simdgroup_matrix<float,8,8>(0.f);
        }
    }
    if(c.fast){
        simdgroup_float8x8 old;
        simdgroup_load(old,grad+p,64);
        for(uint k=0;k<2;k++)z.thread_elements()[k]+=old.thread_elements()[k];
        simdgroup_store(z,grad+p,64);
    }else{
        // Scatter with the public SIMD matrix layout via two integer word planes.
        for(uint halfword=0;halfword<2;halfword++){
            for(uint k=0;k<2;k++){
                ulong bits=as_type<ulong>(sum[k]);
                z.thread_elements()[k]=as_type<float>(uint(bits>>(32*halfword)));
            }
            simdgroup_store(z,temp+simd*64,8);
            simdgroup_barrier(mem_flags::mem_threadgroup);
            uint lane=tid%32;
            for(uint k=0;k<2;k++){
                uint t=lane+32*k;uint base=p+(t/8)*64+(t%8);
                uint v=as_type<uint>(temp[simd*64+t]);
                if(!halfword)grad[base]=as_type<float>(v);
                else grid[base]+=as_type<long>((ulong(v)<<32)|ulong(as_type<uint>(grad[base])));
            }
            simdgroup_barrier(mem_flags::mem_threadgroup);
        }
    }
}
kernel void convert_grid(BUFFERS,uint i [[thread_position_in_grid]]){
    grad[i]=float(grid[i])*0x1p-44f;
}
