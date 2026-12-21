// (c) 2026 Vlad-Andrei Pomirleanu
#include <metal_stdlib>
#include <metal_simdgroup_matrix>
using namespace metal;
typedef half HalfCell;
// LAYOUT
struct Bounds {uint valid, padded, first, reverse;};
#define ARGS device DenseIn& a [[buffer(0)]], device DenseWork& b [[buffer(1)]], constant Bounds& u [[buffer(2)]]
#define LINEAR uint tid [[thread_position_in_grid]]
#define BLOCK uint group [[threadgroup_position_in_grid]]

// All operands remain row-major in memory. Transposition is part of the tile load.
template<bool leftT,bool rightT>
inline simdgroup_float8x8 mm8(device const half* x,device const half* dx,uint pitchX,
                             device const half* w,device const half* dw,uint pitchW,uint inner) {
    simdgroup_float8x8 a00=make_filled_simdgroup_matrix<float,8,8>(0.f);
    simdgroup_float8x8 a01=a00,a10=a00,a11=a00;
    for(uint k=0;k<inner;k+=8) {
        uint offsetX=leftT?k*pitchX:k, offsetW=rightT?k:k*pitchW;
        simdgroup_half8x8 v,dv,q,dq;
        simdgroup_load(v,x+offsetX,pitchX,ulong2(0),leftT);
        simdgroup_load(dv,dx+offsetX,pitchX,ulong2(0),leftT);
        simdgroup_load(q,w+offsetW,pitchW,ulong2(0),rightT);
        simdgroup_load(dq,dw+offsetW,pitchW,ulong2(0),rightT);
        simdgroup_multiply_accumulate(a00,v,q,a00);
        simdgroup_multiply_accumulate(a01,v,dq,a01);
        simdgroup_multiply_accumulate(a10,dv,q,a10);
        simdgroup_multiply_accumulate(a11,dv,dq,a11);
    }
    a00.thread_elements()+=a01.thread_elements()+a10.thread_elements()+a11.thread_elements();
    return a00;
}
kernel void operands(ARGS, LINEAR) {
    if(tid<u.padded*64) {
        float v=tid<u.valid*64?a.x[tid]:0.f;
        half h=half(v);
        a.xh[tid]=h; a.xl[tid]=half(v-float(h));
    }
    if(u.first && tid<MATRIX_D) {
        float v=a.weight[tid];
        half h=half(v);
        a.wh[tid]=h; a.wl[tid]=half(v-float(h));
    }
}
kernel void input_affine(ARGS, BLOCK) {
    uint i=(group/8)*8,j=(group%8)*8;
    simdgroup_float8x8 z=mm8<false,false>(a.xh+i*64,a.xl+i*64,64,a.wh+j,a.wl+j,64,64);
    simdgroup_store(z,b.hidden+i*64+j,64);
}
kernel void activate_hidden(ARGS, LINEAR) {
    float v=tanh(b.hidden[tid]);
    half h=half(v);
    b.hidden[tid]=v; b.hh[tid]=h; b.hl[tid]=half(v-float(h));
}

// Each group handles one categorical head and eight complete distributions.
// A single 8 by 256 threadgroup tile holds the only logits. The device never
// receives a global matrix of logits, even for one complete slab.
kernel void head_likelihood(ARGS, BLOCK, ushort lane [[thread_index_in_simdgroup]],
                            ushort warp [[simdgroup_index_in_threadgroup]]) {
    threadgroup float z[8*256];
    uint first=(group/8)*8, head=group%8;
    for(uint tile=0;tile<4;++tile) {
        uint col=8*(uint(warp)+8*tile), w=4096+head*64*256+col;
        simdgroup_float8x8 logits=mm8<false,false>(b.hh+first*64,b.hl+first*64,64,
                                                    a.wh+w,a.wl+w,256,64);
        simdgroup_store(logits,z+col,256);
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    uint index=first+uint(warp);
    uint classIndex=index<u.valid?a.labels[index*8+head]:0u;
    float v[8];
    float maxValue=-INFINITY;
    for(uint j=0;j<8;++j) {
        uint id=32*j+lane;
        v[j]=z[warp*256+id]+a.weight[MATRIX_D+head*256+id];
        maxValue=max(maxValue,v[j]);
    }
    maxValue=simd_max(maxValue);
    float total=0.f;
    float chosen=0.f;
    for(uint j=0;j<8;++j) {
        if(32*j+lane==classIndex) chosen=v[j];
        v[j]=exp(v[j]-maxValue);
        total+=v[j];
    }
    chosen=simd_sum(chosen);
    total=simd_sum(total);
    if(u.reverse) {
        for(uint j=0;j<8;++j) {
            uint id=32*j+lane;
            uint t=(head*ROWS_D+index)*256+id;
            float error=index<u.valid ? v[j]/total-float(id==classIndex):0.f;
            half high=half(error);
            b.eh[t]=high; b.el[t]=half(error-float(high));
        }
    } else if(lane==0 && index<u.valid) {
        a.loss[index*8+head]=log(total)+(maxValue-chosen);
    }
}

// Pull each head back to hidden coordinates before applying the nonlinearity.
kernel void hidden_parts(ARGS, BLOCK) {
    uint j=(group%8)*8,i=((group/8)% (u.padded/8))*8,head=group/u.padded;
    uint d=(head*ROWS_D+i)*256, w=4096+head*64*256+j*256;
    simdgroup_float8x8 g=mm8<false,true>(b.eh+d,b.el+d,256,a.wh+w,a.wl+w,256,256);
    simdgroup_store(g,b.part+(head*ROWS_D+i)*64+j,64);
}
kernel void hidden_error(ARGS, LINEAR) {
    float sum=0.f;
    for(uint h=0;h<8;++h) sum+=b.part[h*ROWS_D*64+tid];
    float v=b.hidden[tid];
    float dv=(1.f-v*v)*sum;
    half hi=half(dv);
    b.dh[tid]=hi; b.dl[tid]=half(dv-float(hi));
}
kernel void matrix_gradients(ARGS, BLOCK) {
    if(group<64) {
        uint i=(group/8)*8,j=(group%8)*8;
        simdgroup_float8x8 g=mm8<true,false>(a.xh+i,a.xl+i,64,b.dh+j,b.dl+j,64,u.padded);
        simdgroup_store(g,a.gradient+i*64+j,64);
    } else {
        uint block=group-64,head=block/256,i=(block/32%8)*8,j=(block%32)*8;
        uint d=head*ROWS_D*256+j;
        simdgroup_float8x8 g=mm8<true,false>(b.hh+i,b.hl+i,64,b.eh+d,b.el+d,256,u.padded);
        simdgroup_store(g,a.gradient+4096+(head*64+i)*256+j,256);
    }
}
kernel void bias_gradient(ARGS,BLOCK,ushort lane [[thread_index_in_simdgroup]]) {
    uint head=group/256,col=group%256;
    float sum=0.f;
    for(uint i=lane;i<u.padded;i+=32) {
        uint t=(head*ROWS_D+i)*256+col;
        sum+=float(b.eh[t])+float(b.el[t]);
    }
    sum=simd_sum(sum);
    if(lane==0) a.gradient[MATRIX_D+group]=sum;
}
