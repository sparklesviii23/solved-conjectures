// (c) 2026 Vlad-Andrei Pomirleanu
#include <metal_stdlib>
#include <metal_simdgroup_matrix>
using namespace metal;
#define BUFFERS device uchar* A [[buffer(0)]], device uchar* B [[buffer(1)]], constant uint4& args [[buffer(2)]]
constant uint Block = 64;
constant uint Begin = 524288;
constant uint Index = 1048576;
constant uint Offset = 2097152;
inline uint digest32(uint z) {
    z ^= z >> 16;
    z *= 0x7feb352du;
    z ^= z >> 15;
    z *= 0x846ca68bu;
    return z ^ (z >> 16);
}
inline uint word(device const uchar* p) {
    return uint(p[0]) | (uint(p[1])<<8) | (uint(p[2])<<16) | (uint(p[3])<<24);
}
inline uint potential(device const uchar* p) {
    uint a=word(p), b=word(p+4);
    return digest32(a ^ ((b<<13)|(b>>19)) ^ 0x54cdf665u);
}
// Two SIMD reductions and one butterfly across groups implement an H64 row.
kernel void contractions(BUFFERS, uint gid [[threadgroup_position_in_grid]],
        uint k [[thread_index_in_threadgroup]], uint lane [[thread_index_in_simdgroup]]) {
    threadgroup int stage[64];
    uint b=gid/32,t=gid%32;
    int x=int(as_type<char>(uchar((2*k+1)*b+17*k+31)));
    for(uint h=1;h<32;h*=2) {
        int y=simd_shuffle_xor(x,ushort(h));
        x=(k&h)?y-x:x+y;
    }
    stage[k]=x;
    threadgroup_barrier(mem_flags::mem_threadgroup);
    int q=stage[k^32];
    x=k>=32?q-x:x+q;
    int w=int(as_type<char>(uchar(23*k+41*t+7*t*k+13)))>>2;
    int part=simd_sum(clamp((x+4)>>3,-127,127)*w);
    threadgroup_barrier(mem_flags::mem_threadgroup);
    if(lane==0) stage[k/32]=part;
    threadgroup_barrier(mem_flags::mem_threadgroup);
    if(k==0) ((device int*)B)[gid]=stage[0]+stage[1];
}

// Each table entry is a state transition packed as (count << 5) | outgoing age.
kernel void transitions(BUFFERS, uint block [[threadgroup_position_in_grid]],
                        uint k [[thread_index_in_threadgroup]]) {
    threadgroup uchar ok[64];
    uint i=Block*block+k;
    if(i<args.x) {
        uint q=potential(A+i+1);
        ok[k]=uchar(q<0x20000000u && q<potential(A+i));
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    if(k>=16) return;
    uint age=k+1,n=0;
    for(uint j=0;j<min(Block,args.x-block*Block);j++) {
        bool hit=age==16 || (age>=2 && ok[j]);
        age=hit?1:age+1; n+=uint(hit);
    }
    ((device uint*)(A+Begin))[16*block+k]=(n<<5)|age;
}
// Inclusive scan in the noncommutative monoid of weighted endomorphisms.
kernel void scan(BUFFERS, uint i [[thread_position_in_grid]]) {
    if(i>=16*args.y) return;
    device uint* src=(device uint*)((args.w?B:A)+Begin);
    device uint* dst=(device uint*)((args.w?A:B)+Begin);
    uint step=16*args.z;
    if(i<step) { dst[i]=src[i]; return; }
    uint left=src[i-step];
    dst[i]=(left&~31u)+src[(i&~15u)+(left&31u)-1];
}
kernel void scatter(BUFFERS, uint block [[thread_position_in_grid]]) {
    if(block>=args.y) return;
    device uint* table=(device uint*)((args.w?B:A)+Begin);
    device uint* ix=(device uint*)(B+Index);
    uint state=block==0?args.z:table[16*(block-1)+args.z-1];
    uint age=state&31,n=state>>5;
    for(uint i=block*Block;i<min((block+1)*Block,args.x);i++) {
        uint q=potential(A+i+1);
        bool hit=age==16 || (age>=2 && q<0x20000000u && q<potential(A+i));
        if(hit) ix[n++]=i;
        age=hit?1:age+1;
    }
    if(block==args.y-1) ((device uint*)(B+Index-4))[0]=(n<<5)|age;
}

kernel void gather(BUFFERS, uint i [[thread_position_in_grid]]) {
    device uchar* g=B+Offset+64*i;
    for(int j=0;j<64;j++) g[j]=0;
    if(i>=args.x) return;
    device uint* ix=(device uint*)(A+Index);
    device int* bank=(device int*)B;
    uint a=ix[i],m=ix[i+1]-a;
    uint s=A[a];
    g[4]=uchar(m); g[5]=A[a]; g[6]=A[a+m-1]; g[7]=A[a+m/2];
    for(uint t=1;t<m;t++) {
        int p=clamp((bank[32*A[a]+t]+4096)>>13,-8,8);
        uint r=uint(A[a+t])-uint(A[a])-uint(p);
        if(uchar(r)!=0) s+=uint(clamp((bank[32*uchar(r)]+1024)>>11,-31,31));
        g[8+(t-1)%8]+=uchar(r);
        g[32+t]=uchar((r<<1)^(0u-(r>>31)));
    }
    ((device uint*)g)[0]=s;
    g[32]=uchar(s);
}

// Two FP16 limbs approximate each FP32 operand. Accumulate all four products.
kernel void split64(BUFFERS, uint i [[thread_position_in_grid]]) {
    device float* in=(device float*)A;
    device half* out=(device half*)(A+Begin);
    float v=in[i];
    half hi=half(v);
    out[i]=hi;
    out[8192+i]=half(v-float(hi));
}
kernel void product64(BUFFERS, uint g [[threadgroup_position_in_grid]]) {
    device half* h=(device half*)(A+Begin);
    uint row=8*(g/8), col=8*(g%8);
    simdgroup_float8x8 hh=make_filled_simdgroup_matrix<float,8,8>(0.f);
    simdgroup_float8x8 hl=hh,lh=hh,ll=hh;
    for(uint k=0;k<64;k+=8) {
        simdgroup_half8x8 x,dx,w,dw;
        simdgroup_load(x,h+row*64+k,64);
        simdgroup_load(dx,h+8192+row*64+k,64);
        simdgroup_load(w,h+4096+k*64+col,64);
        simdgroup_load(dw,h+12288+k*64+col,64);
        simdgroup_multiply_accumulate(hh,x,w,hh);
        simdgroup_multiply_accumulate(hl,x,dw,hl);
        simdgroup_multiply_accumulate(lh,dx,w,lh);
        simdgroup_multiply_accumulate(ll,dx,dw,ll);
    }
    hh.thread_elements() += hl.thread_elements()+lh.thread_elements()+ll.thread_elements();
    simdgroup_store(hh,((device float*)(B+Offset))+row*64+col,64);
}
