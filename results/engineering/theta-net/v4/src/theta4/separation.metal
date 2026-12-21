// (c) 2026 Vlad-Andrei Pomirleanu
#include <metal_stdlib>
using namespace metal;
struct Extent{uint count,first;};
kernel void separation4(device const packed_float3* u [[buffer(0)]],device const packed_float3* v [[buffer(1)]],
    device float* out [[buffer(2)]],constant Extent& n [[buffer(3)]],
    uint group [[threadgroup_position_in_grid]],uint lane [[thread_index_in_simdgroup]],uint simd [[simdgroup_index_in_threadgroup]]){
    uint i=n.first+group*32+simd*8;
    if(i>=n.count)return;
    float3 a[8],b[8];float sum[8],carry[8];
    #pragma unroll
    for(uint k=0;k<8;k++){
        uint q=min(i+k,n.count-1);
        a[k]=float3(u[q]);b[k]=float3(v[q]);sum[k]=0.f;carry[k]=0.f;
    }
    for(uint j=i+1+lane;j<n.count;j+=32){
        float3 x=float3(u[j]),y=float3(v[j]);
        #pragma unroll
        for(uint k=0;k<8;k++){
            float3 r=x-a[k],s=y-b[k];
            float delta=sqrt(dot(r,r))-sqrt(dot(s,s));
            float z=(i+k<j?delta*delta:0.f)-carry[k];
            float p=sum[k]+z;
            carry[k]=(p-sum[k])-z;
            sum[k]=p;
        }
    }
    for(uint k=0;k<8;k++){
        float total=simd_sum(sum[k]);
        if(lane==0&&i+k<n.count)out[i+k]=total;
    }
}
