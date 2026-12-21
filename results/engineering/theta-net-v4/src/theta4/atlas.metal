// (c) 2026 Vlad-Andrei Pomirleanu
#include <metal_stdlib>
#include <metal_simdgroup_matrix>
using namespace metal;

// Sixteen planes of 4096 x 64 words. Two copies overlap transport and reduction.
constant uint PITCH = 262144;
constant uint STRIDE = 4096;
constant uint DICT = 737472;
constant uint LIN = 737280;
constant uint TABLE = 15*262144;
struct Args {
    uint count, total, fit, op;
    uint start, banks, layer, src, dst, grad;
};
#define A device float* a [[buffer(0)]],device const float* w [[buffer(1)]],device half* slices [[buffer(2)]],device float* dw [[buffer(3)]],constant Args& c [[buffer(4)]]
#define GROUP uint group [[threadgroup_position_in_grid]],uint tid [[thread_position_in_threadgroup]],uint simd [[simdgroup_index_in_threadgroup]]
inline float2 rotate(float2 z,ushort lane) {
    z=float2(z.x+z.y,z.x-z.y);
    #pragma unroll
    for(ushort d=1;d<32;d*=2){
        float2 t=simd_shuffle_xor(z,d);
        z=(lane&d)?t-z:z+t;
    }
    return .125f*z;
}
inline float decode(float x) {return float(as_type<int>(x))*0x1p-24f;}
inline float encode(float x) {return as_type<float>(int(rint(x*0x1p24f)));}
inline uint bank(device float* a, constant Args& c, uint g){
    return c.start+((c.banks>1)?uint(((device ushort*)(a+TABLE+40960))[10*g+c.layer]):0);
}
kernel void frames(A,uint id [[thread_position_in_grid]]){
    uint b=id/2048, col=id/32%64, row=id%32*2;
    uint off=b*4096+row*64+col;
    float2 v=rotate(float2(w[off],w[off+64]),ushort(id%32))*32.f;
    for(uint j=0;j<2;j++){
        half h=half(v[j]); slices[off+64*j]=h; slices[off+64*j+LIN]=half(v[j]-float(h));
    }
}

// One routed geometric block on eight observed sites. The six shears have no tape.
kernel void lift(A,GROUP) {
    threadgroup half hi[512],lo[512];
    threadgroup float zeta[512];
    uint first=group*8;
    uint off=bank(a,c,group)*4096;
    bool ring=c.op==2 || c.op==3;
    for(uint k=0;k<2;k++){
        uint i=first+4*k+simd,j=tid%32*2;
        uint p=c.src*PITCH+i*64+j;
        float2 z=float2(a[p],a[p+1]);
        if(ring){
            z=float2(decode(z.x),decode(z.y));
            if(c.op==3){
                a[5*PITCH+i*64+j]=z.x;
                a[5*PITCH+i*64+j+1]=z.y;
            }
        }
        z=rotate(z,ushort(tid%32))*32.f;
        for(uint r=0;r<2;r++) {
            uint t=(4*k+simd)*64+j+r;
            hi[t]=half(z[r]);lo[t]=half(z[r]-float(hi[t]));
        }
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    for(uint p=0;p<2;p++) {
        uint col=simd*8+32*p;
        simdgroup_float8x8 z=make_filled_simdgroup_matrix<float,8,8>(0.f);
        simdgroup_float8x8 t=z,u=z;
        #pragma unroll
        for(uint k=0;k<64;k+=8) {
            simdgroup_half8x8 l,r,m,n;
            simdgroup_load(l,hi+k,64);simdgroup_load(r,lo+k,64);
            simdgroup_load(m,slices+off+64*k+col,64);simdgroup_load(n,slices+off+LIN+64*k+col,64);
            simdgroup_multiply_accumulate(z,l,m,z);
            simdgroup_multiply_accumulate(t,l,n,t);
            simdgroup_multiply_accumulate(u,r,m,u);
        }
        for(uint k=0;k<2;k++){
            float v=z.thread_elements()[k]+(t.thread_elements()[k]+u.thread_elements()[k]);
            z.thread_elements()[k]=v*(1.f/1024.f);
        }
        simdgroup_store(z,zeta+col,64);
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    for(uint t=tid;t<512;t+=128){
        uint i=first*64+t,dst=c.dst*PITCH+i;
        float z=zeta[t];
        if(c.op==0)a[dst]=z;
        else if(c.op==1)a[dst]=encode(precise::tanh(z+a[4*PITCH+i]));
        else if(ring) {
            float h=precise::tanh(z+.125f*a[PITCH+i]);
            float sign=(c.layer&1)?-.25f:.25f;
            uint delta=as_type<uint>(encode(sign*h));
            uint old=as_type<uint>(a[dst]);
            if(c.op==3){
                a[dst]=as_type<float>(old-delta);
                a[14*PITCH+i]=sign*(1.f-h*h)*a[c.grad*PITCH+i];
            }else a[dst]=as_type<float>(old+delta);
        }else a[dst]=a[c.src*PITCH+i]+.375f*precise::tanh(z+.125f*a[i]);
    }
}
kernel void exchange(A,uint i [[thread_position_in_grid]]){
    if(c.op==0) a[8*PITCH+i]=.5f*(decode(a[2*PITCH+i])+decode(a[3*PITCH+i]));
    if(c.op==1) a[6*PITCH+i]=a[7*PITCH+i]=.5f*a[13*PITCH+i];
    if(c.op==2){
        float t=decode(a[c.src*PITCH+i]);
        a[14*PITCH+i]=(1.f-t*t)*a[c.grad*PITCH+i];
    }
    if(c.op==3){
        float t=(a[(c.src+1)*PITCH+i]-a[c.src*PITCH+i])*(1.f/.375f);
        a[14*PITCH+i]=.375f*(1.f-t*t)*a[13*PITCH+i];
    }
}
kernel void terminal(A,uint i [[thread_position_in_grid]]){
    uint code=((device ushort*)(a+TABLE+36864))[i];
    float3 y=0.f;
    for(uint j=0;j<64;j++){
        uint p=LIN+j*3;
        y+=a[12*PITCH+64*i+j]*float3(w[p],w[p+1],w[p+2]);
    }
    uint d=DICT+code*3;
    y+=.125f*float3(w[d],w[d+1],w[d+2]);
    uint pos=TABLE+3*i;
    float3 dy=i<c.count?(y-float3(a[pos],a[pos+1],a[pos+2]))/(3.f*float(c.total)):float3(0.f);
    for(uint k=0;k<3;k++){
        a[pos+12288+k]=y[k];
        a[pos+24576+k]=dy[k];
    }
    if(c.fit)for(uint j=0;j<64;j++){
        uint p=LIN+j*3;
        a[13*PITCH+64*i+j]=dot(dy,float3(w[p],w[p+1],w[p+2]));
    }
}
// The pullback contracts the unsliced FP32 coefficients. The grid differential
// is the identity on the tangent representation, as in the two CPU witnesses.
kernel void pull(A,GROUP){
    uint off=bank(a,c,group)*4096,first=group*8;
    for(uint p=0;p<2;p++){
        uint col=simd*8+p*32;
        simdgroup_float8x8 z;
        simdgroup_load(z,a+c.grad*PITCH+first*64+col,64);
        #pragma unroll
        for(uint k=0;k<64;k+=8){
            simdgroup_float8x8 x,y;
            simdgroup_load(x,a+14*PITCH+first*64+k,64);
            simdgroup_load(y,w+off+col*64+k,64,ulong2(0),true);
            simdgroup_multiply_accumulate(z,x,y,z);
        }
        simdgroup_store(z,a+c.grad*PITCH+first*64+col,64);
    }
}
// Sorted, disjoint lists of eight-site groups make the reductions repeatable.
kernel void moment(A,GROUP){
    uint r=group%16*4+simd,b=group/16;
    uint col=(r%8)*8,row=(r/8)*8;
    device ushort* list=(device ushort*)(a+TABLE+45056)+(c.layer*20+b)*513;
    uint count=c.banks==1?((c.count+7)/8):list[0];
    if(!count)return;
    device float* g=dw+(b+c.start)*4096+row*64+col;
    simdgroup_float8x8 z=make_filled_simdgroup_matrix<float,8,8>(0.f);
    for(uint t=0;t<count;t++){
        uint h=(c.banks==1?t:uint(list[1+t]))*512;
        simdgroup_float8x8 x,y;
        simdgroup_load(x,a+c.src*PITCH+h+row,64,ulong2(0),true);
        simdgroup_load(y,a+14*PITCH+h+col,64);
        simdgroup_multiply_accumulate(z,x,y,z);
    }
    simdgroup_float8x8 old;
    simdgroup_load(old,g,64);
    for(uint k=0;k<2;k++)z.thread_elements()[k]+=old.thread_elements()[k];
    simdgroup_store(z,g,64);
}
