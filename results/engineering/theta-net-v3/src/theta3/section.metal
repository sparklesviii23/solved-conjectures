// (c) 2026 Vlad-Andrei Pomirleanu
#include <metal_stdlib>
#include <metal_simdgroup_matrix>
using namespace metal;
#include "germ.h"
#include "fiber.h"
#include "reference.h"

// A single threadgroup owns a site and its 16 by 48 input panel.
struct Scratch3 {
    float x[16*48];
    float z[16*32];
    int target[16],source[16],slot[16];
};
inline int dotbytes(device const char* a,device const char* b,int rank) {
    device const char4 *u=reinterpret_cast<device const char4*>(a);
    device const char4 *v=reinterpret_cast<device const char4*>(b);
    int4 acc=0;
    for(int k=0;k<rank/4;k++)acc+=int4(u[k])*int4(v[k]);
    return acc.x+acc.y+acc.z+acc.w;
}
inline void panel3(int i,int pass,uint lid,device const Germ* g,device const char* codes,
                   device const Chart& m,device const float* cross,device char* tri,threadgroup Scratch3& a) {
    // pass 0 writes the halo. pass 1 regenerates anchors. pass 2 is the transposed pullback.
    if(lid<16){
        int slot=lid,src=i,j=column3(i,slot,g,m);
        if(pass==2 && slot>=12 && j>=0){
            slot=12+int(g[i].reverse[slot-12]);
            src=j;
            j=i;
        }
        for(int h=0;h<48;h++)a.x[lid*48+h]=0.f;
        a.source[lid]=src;a.target[lid]=j;a.slot[lid]=slot;
        bool need=(pass==2 || pass==3 || (pass==0?lid>=12:lid<12));
        if(need){
            Edge3 e=pullback3(src,j,slot,g,m);
            for(ushort c=0;c<28;c++) a.x[lid*48+c]=e.f[c];
            for(ushort c=0;c<4;c++){
                int u,v;
                if(pass==2 && lid>=12 && j>=0) {
                    int off=src*32+(slot-12)*8+c;
                    u=int(tri[off]);v=int(tri[off+4]);
                }else{
                    u=trace3(src,j,slot,c,g,m,cross);
                    v=trace3(src,j,slot,c+4,g,m,cross);
                    if((pass==0||pass==3)&&lid>=12) {
                        int off=src*32+(slot-12)*8+c;
                        tri[off]=char(u);tri[off+4]=char(v);
                    }
                }
                a.x[lid*48+44+c]=float(u+v)*(1.f/64.f);
            }
        }
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    // Eight lanes per logical slot, two exact signed accumulators per lane.
    int s=lid/8,p=lid%8;
    if(pass==2||pass==3||(pass==0?s>=12:s<12)){
        int j=a.target[s],r=a.source[s];
        for(int k=p;k<16;k+=8){
            float v=0.f;
            if(j>=0 && j!=r) {
                int rank=m.rank;
                int q=dotbytes(codes+(r*4+k/4)*rank,codes+(j*4+k%4)*rank,rank);
                v=float(q)*(scale3(g[r].scale)*scale3(g[j].scale));
            }
            a.x[s*48+28+k]=v;
        }
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
}
inline void input3(uint simd,device const float* w,threadgroup Scratch3& a,int pass) {
    for(int row=0;row<16;row+=8){
        if(pass==0 && row==0)continue;
        simdgroup_float8x8 sum=make_filled_simdgroup_matrix<float,8,8>(0.f);
        for(int k=0;k<48;k+=8) {
            simdgroup_float8x8 u,v;
            simdgroup_load(u,a.x+row*48+k,48);
            simdgroup_load(v,w+k*32+simd*8,32);
            simdgroup_multiply_accumulate(sum,u,v,sum);
        }
        simdgroup_store(sum,a.z+row*32+simd*8,32);
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
}
inline Pair3 advance3(Pair3 z,int k,device const float* w){
    return step3(z,w[k],w[k+16],w[k+32],w[k+48]);
}
inline Pair3 seed3(threadgroup Scratch3& a,int s,int k,device const float* w){
    int r=s*32+k;
    Pair3 z={int(precise::tanh(a.z[r])*S3),int(precise::tanh(a.z[r+16])*S3)};
    return advance3(z,k,w+DRIVE3);
}

#define SECTION_ARGS device const Germ* g [[buffer(0)]],device const char* codes [[buffer(1)]],device const Chart& m [[buffer(2)]],device const float* cross [[buffer(3)]],device const float* w [[buffer(4)]],device int* halo [[buffer(5)]],device char* tri [[buffer(6)]],device int* last [[buffer(7)]],device float* pool [[buffer(8)]]
#define POSITION_ARGS uint index [[threadgroup_position_in_grid]],uint lid [[thread_position_in_threadgroup]],uint simd [[simdgroup_index_in_threadgroup]]
kernel void boundary3(SECTION_ARGS,POSITION_ARGS) {
    threadgroup Scratch3 a;
    int i=m.origin+index;
    if(i>=m.n)return;
    panel3(i,m.reference?3:0,lid,g,codes,m,cross,tri,a);
    input3(simd,w,a,m.reference?3:0);
    for(int r=lid;r<256;r+=128) {
        int s=r/16,k=r%16;
        if(!m.reference && s<12)continue;
        Pair3 z={0,0};
        if(a.target[s]>=0&&a.target[s]!=i)z=seed3(a,s,k,w);
        if(m.reference){
            int d=index*512+s*32+k;
            last[d]=z.q;last[d+16]=z.p;
        }
        if(s<12)continue;
        int offset=i*128+(s-12)*32+k;
        if(!m.ultra){
            halo[offset]=z.q;halo[offset+16]=z.p;
        }else{
            // The common exponent is -13, with headroom through |z| < 4.
            device short* narrow=reinterpret_cast<device short*>(halo);
            narrow[offset]=short(rint(float(z.q)/2048.f));
            narrow[offset+16]=short(rint(float(z.p)/2048.f));
            if(k==0 && (s&1)==0)
                reinterpret_cast<device char*>(halo)[uint(m.n)*256u+i*2+(s-12)/2]=-13;
        }
    }
}
kernel void section3(SECTION_ARGS,device const float* context [[buffer(9)]],
                     device const float* hints [[buffer(10)]],POSITION_ARGS) {
    threadgroup Scratch3 a;
    int i=m.origin+index;
    if(i>=m.n)return;
    if(!m.reference){
        panel3(i,1,lid,g,codes,m,cross,tri,a);
        input3(simd,w,a,1);
    }
    Pair3 y[2];
    for(int part=0;part<2;part++){
        int r=lid+part*128,s=r/16,k=r%16;
        int j=column3(i,s,g,m);
        Pair3 z={0,0};
        if(j>=0 && j!=i){
            if(s<12){
                if(m.reference){
                    int off=index*512+s*32+k;
                    z.q=last[off+16];z.p=last[off];
                }else{
                    Pair3 raw=seed3(a,s,k,w);
                    z.q=raw.p;z.p=raw.q;
                }
            }else{
                int rev=int(g[i].reverse[s-12]);
                int off=j*128+rev*32+k;
                if(m.ultra) {
                    device const short* word=reinterpret_cast<device const short*>(halo);
                    int exp=int(reinterpret_cast<device const char*>(halo)[uint(m.n)*256u+2*j+rev/2]);
                    int factor=1<<(24+exp);
                    z.q=int(word[off])*factor;z.p=int(word[off+16])*factor;
                }else{
                    z.q=halo[off];z.p=halo[off+16];
                }
            }
            z=advance3(z,k,w+DRIVE3+64);
        }
        y[part]=z;
        if(m.fit){
            int off=index*512+s*32+k;
            last[off]=z.q;last[off+16]=z.p;
        }
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    for(int b=0;b<2;b++) {
        int k=(lid/16+8*b)*32+lid%16;
        a.z[k]=float(y[b].q)*U3;
        a.z[k+16]=float(y[b].p)*U3;
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    if(lid<64) {
        float t=0.;
        int begin=lid<32?0:12,end=lid<32?12:16;
        for(int j=begin;j<end;j++)t+=a.z[32*j+lid%32];
        float v=t/(end-begin)+context[(index/64)*64+lid];
        if(m.ane)v+=.015625f*hints[(lid%16)*m.tile+index];
        pool[index*64+lid]=v;
    }
}

inline float2 rotate3(float2 z,ushort lane) {
    z=float2(z.x+z.y,z.x-z.y);
    #pragma unroll
    for(ushort d=1;d<32;d*=2){
        float2 t=simd_shuffle_xor(z,d);
        z=(lane&d)?t-z:z+t;
    }
    return .125f*z;
}
kernel void weights3(device const float* w [[buffer(0)]],device half* slices [[buffer(1)]],uint id [[thread_position_in_grid]]) {
    int b=id/2048, col=id/32%64, row=id%32*2;
    int off=b*4096+row*64+col;
    float2 v=rotate3(float2(w[METRIC3+off],w[METRIC3+off+64]),ushort(id%32))*32.f;
    for(int j=0;j<2;j++){
        half h=half(v[j]); slices[off+64*j]=h; slices[off+64*j+8192]=half(v[j]-float(h));
    }
}
kernel void isometry3(device const float* x [[buffer(0)]],device const half* slices [[buffer(1)]],
                      device float* y [[buffer(2)]],device const Chart& m [[buffer(3)]],
                      uint group [[threadgroup_position_in_grid]],uint tid [[thread_position_in_threadgroup]],
                      uint simd [[simdgroup_index_in_threadgroup]]) {
    // Four groups rotate eight rows. The butterfly requires no shared storage.
    threadgroup half hi[512],lo[512];
    uint first=group*8;
    for(int k=0;k<2;k++){
        uint i=first+4*k+simd,j=tid%32*2;
        float2 z=0.;
        if(i+m.origin<uint(m.n))z=float2(x[i*64+j],x[i*64+j+1]);
        z=rotate3(z,ushort(tid%32))*32.f;
        for(int p=0;p<2;p++) {
            uint a=(4*k+simd)*64+j+p;
            hi[a]=half(z[p]);lo[a]=half(z[p]-float(hi[a]));
        }
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    for(int p=0;p<2;p++) {
        int col=simd*8+32*p;
        simdgroup_float8x8 z=make_filled_simdgroup_matrix<float,8,8>(0.f);
        simdgroup_float8x8 t=z,u=z;
        #pragma unroll
        for(int k=0;k<64;k+=8) {
            simdgroup_half8x8 a,b,c,d;
            simdgroup_load(a,hi+k,64);simdgroup_load(b,lo+k,64);
            simdgroup_load(c,slices+64*k+col,64);simdgroup_load(d,slices+8192+64*k+col,64);
            simdgroup_multiply_accumulate(z,a,c,z);
            simdgroup_multiply_accumulate(t,a,d,t);
            simdgroup_multiply_accumulate(u,b,c,u);
        }
        for(int k=0;k<2;k++){
            float v=z.thread_elements()[k]+(t.thread_elements()[k]+u.thread_elements()[k]);
            z.thread_elements()[k]=precise::tanh(v*(1.f/1024.f));
        }
        simdgroup_store(z,y+first*64+col,64);
    }
}
kernel void end3(device const float* a [[buffer(0)]],device const float* b [[buffer(1)]],
                 device const float* w [[buffer(2)]],device const Germ* g [[buffer(3)]],
                 device float* xyz [[buffer(4)]],device const Chart& m [[buffer(5)]],
                 device float* z [[buffer(6)]],device float* dy [[buffer(7)]],device float* db [[buffer(8)]],
                 device float* loss [[buffer(9)]],device const float* target [[buffer(10)]],
                 uint id [[thread_position_in_grid]]) {
    int i=m.origin+id/32,lane=id%32,j=id/32*64+lane;
    if(i>=m.n)return;
    float r=a[j]+.16f*b[j],s=a[j+32]+.16f*b[j+32];
    float v=0.,u=0.,energy=0.;
    for(int k=0;k<3;k++){
        float p=w[OUT3+3*lane+k],q=w[OUT3+3*(lane+32)+k];
        float value=g[i].x[k]+2.5f*simd_sum(r*p+s*q);
        if(!lane)xyz[i*3+k]=value;
        if(m.fit) {
            float e=value-target[i*3+k];
            float delta=5.f*e/(3.f*float(m.n));
            if(!lane)dy[(id/32)*4+k]=delta;
            v+=delta*p;u+=delta*q;energy+=e*e;
        }
    }
    if(m.fit){
        if(!lane){loss[i]=energy/(3.f*float(m.n));dy[(id/32)*4+3]=0.;}
        z[j]=r;z[j+32]=s;
        db[j]=.16f*v*(1.f-b[j]*b[j]);db[j+32]=.16f*u*(1.f-b[j+32]*b[j+32]);
    }
}

// Two matrix pullbacks per group. Propagate through the real contraction.
kernel void head_pull3(device const float* db [[buffer(0)]],device const float* dy [[buffer(1)]],
                       device const float* w [[buffer(2)]],device const float* a [[buffer(3)]],
                       device float* da [[buffer(4)]],device float* dh [[buffer(5)]],
                       device const Chart& m [[buffer(6)]],POSITION_ARGS) {
    threadgroup float adj[512];
    int first=index*8;
    for(int col=simd*8;col<64;col+=32){
        simdgroup_float8x8 sum=make_filled_simdgroup_matrix<float,8,8>(0.f);
        for(int k=0;k<64;k+=8) {
            simdgroup_float8x8 r,u;
            simdgroup_load(r,db+first*64+k,64);
            simdgroup_load(u,w+CONTACT3+col*64+k,64,ulong2(0),true);
            simdgroup_multiply_accumulate(sum,r,u,sum);
        }
        simdgroup_store(sum,adj+col,64);
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    for(int j=lid;j<512;j+=128){
        int i=first+j/64,h=i*64+j%64;
        float z=0.f;
        if(m.origin+i<m.n) {
            z=adj[j];
            for(int k=0;k<3;k++) z+=dy[i*4+k]*w[OUT3+(j%64)*3+k];
            z*=1.f-a[h]*a[h];
        }
        da[h]=adj[j]=z;
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    for(int col=simd*8;col<64;col+=32){
        simdgroup_float8x8 sum=make_filled_simdgroup_matrix<float,8,8>(0.f);
        for(int k=0;k<64;k+=8){
            simdgroup_float8x8 r,u;
            simdgroup_load(r,adj+k,64);
            simdgroup_load(u,w+METRIC3+col*64+k,64,ulong2(0),true);
            simdgroup_multiply_accumulate(sum,r,u,sum);
        }
        simdgroup_store(sum,dh+first*64+col,64);
    }
}
inline void compensated3(device float* grad,int j,float x){
    float s=grad[j], y=x-grad[TOTAL3+j],v=s+y;
    grad[j]=v;
    grad[TOTAL3+j]=(v-s)-y;
}
kernel void head_weights3(device const float* h [[buffer(0)]],device const float* a [[buffer(1)]],
                           device const float* z [[buffer(2)]],device const float* da [[buffer(3)]],
                           device const float* db [[buffer(4)]],device const float* dy [[buffer(5)]],
                           device float* grad [[buffer(6)]],device const Chart& m [[buffer(7)]],
                           uint id [[thread_position_in_grid]]) {
    int lane=id%32,block=id/32;
    int rows=min(m.tile,m.n-m.origin);
    if(block>=128) {
        int col=block-128;
        if(col>=192)return;
        for(int t=0;t<rows;t+=64) {
            int i=t+lane;
            float acc=i<rows?z[i*64+col/3]*dy[i*4+col%3]:0.f;
            if(i+32<rows)acc+=z[(i+32)*64+col/3]*dy[(i+32)*4+col%3];
            float total=simd_sum(acc);
            if(lane==0)compensated3(grad,OUT3+col,total);
        }
        return;
    }
    bool contact=block>=64;
    int r=(block%64)/8*8,c=block%8*8;
    device const float* u=contact?a:h;
    device const float* v=contact?db:da;
    int col=c+((lane/8)%2)*4+(lane%2)*2,row=r+(lane/16)*4+(lane%8)/2;
    int index=(contact?CONTACT3:METRIC3)+row*64+col;
    for(int t=0;t<rows;t+=64){
        simdgroup_float8x8 sum=make_filled_simdgroup_matrix<float,8,8>(0.f);
        for(int i=t;i<min(rows,t+64);i+=8){
            simdgroup_float8x8 l,b;
            simdgroup_load(l,u+i*64+r,64,ulong2(0),true);
            simdgroup_load(b,v+i*64+c,64);
            simdgroup_multiply_accumulate(sum,l,b,sum);
        }
        for(int j=0;j<2;j++)compensated3(grad,index+j,sum.thread_elements()[j]);
    }
}

// The reference records the four local slopes in forward order. No inverse is
// used in its pullback. It is confined to the two finite-order witnesses.
struct Tape3 { float t[4]; };
inline Tape3 record3(thread Pair3& z,int k,device const float* p){
    Tape3 a;
    for(int l=0;l<4;l++){
        if(l%2==0){
            a.t[l]=precise::tanh(float(z.q)*(.5f*U3)+p[k+16*l]);
            z.p+=int(.45f*a.t[l]*S3);
        }else{
            a.t[l]=precise::tanh(float(z.p)*(.75f*U3)+p[k+16*l]);
            z.q-=int(.68f*a.t[l]*S3);
        }
    }
    return a;
}
inline Back3 taped_back3(Tape3 a,float dq,float dp) {
    Back3 g;
    for(int l=3;l>=0;l--){
        g.d[l]=(l%2?-.68f*dq:.45f*dp)*(1.f-a.t[l]*a.t[l]);
        if(l%2)dp+=.75f*g.d[l];else dq+=.5f*g.d[l];
    }
    g.q=dq;g.p=dp;
    return g;
}
kernel void inverse_vjp3(SECTION_ARGS,device const float* dh [[buffer(9)]],
                       device float* partial [[buffer(10)]],POSITION_ARGS) {
    threadgroup Scratch3 a;
    threadgroup float drives[16*128], sumdrive[128];
    sumdrive[lid]=0.f;
    simdgroup_float8x8 accum[6];
    for(int u=0;u<6;u++)accum[u]=make_filled_simdgroup_matrix<float,8,8>(0.f);
    for(int row=index*8;row<int(index+1)*8 && row+m.origin<m.n;row++){
        int i=m.origin+row;
        panel3(i,2,lid,g,codes,m,cross,tri,a);
        if(m.reference)input3(simd,w,a,3);
        for(int r=lid;r<256;r+=128){
            int s=r/16,k=r%16;
            bool anchor=s<12,live=a.target[s]>=0 && a.target[s]!=a.source[s];
            int pos=row*512+32*s+k;
            int at=row*64+(anchor?0:32)+k;
            float dq=dh[at]/(anchor?12.f:4.f),dp=dh[at+16]/(anchor?12.f:4.f);
            Pair3 start={last[pos],last[pos+16]};
            Back3 u,v;
            if(m.reference){
                int j=32*s+k;
                start.q=int(precise::tanh(a.z[j])*S3);
                start.p=int(precise::tanh(a.z[j+16])*S3);
                Pair3 base=start;
                Tape3 t0=record3(base,k,w+DRIVE3);
                if(anchor)base=Pair3{base.p,base.q};
                Tape3 t1=record3(base,k,w+DRIVE3+64);
                v=taped_back3(t1,dq,dp);
                u=taped_back3(t0,anchor?v.p:v.q,anchor?v.q:v.p);
            }else{
                device const float* p=w+DRIVE3+k;
                v=inverse3(start,dq,dp,p[64],p[80],p[96],p[112]);
                if(anchor)start=Pair3{start.p,start.q};
                u=inverse3(start,anchor?v.p:v.q,anchor?v.q:v.p,p[0],p[16],p[32],p[48]);
            }
            float q=float(start.q)*U3, p=float(start.p)*U3;
            a.z[s*32+k]=live?u.q*(1.f-q*q):0.f;
            a.z[s*32+k+16]=live?u.p*(1.f-p*p):0.f;
            for(int j=0;j<4;j++) {
                drives[s*128+j*16+k]=live?u.d[j]:0.f;
                drives[s*128+64+j*16+k]=live?v.d[j]:0.f;
            }
        }
        threadgroup_barrier(mem_flags::mem_threadgroup);
        for(int j=0;j<16;j++)sumdrive[lid]+=drives[j*128+lid];
        for(int k=0;k<16;k+=8){
            simdgroup_float8x8 b;
            simdgroup_load(b,a.z+k*32+simd*8,32);
            for(int j=0;j<6;j++){
                simdgroup_float8x8 l;
                simdgroup_load(l,a.x+k*48+j*8,48,ulong2(0),true);
                simdgroup_multiply_accumulate(accum[j],l,b,accum[j]);
            }
        }
        threadgroup_barrier(mem_flags::mem_threadgroup);
    }
    for(int j=0;j<6;j++)simdgroup_store(accum[j],partial+index*METRIC3+j*8*32+simd*8,32);
    partial[index*METRIC3+DRIVE3+lid]=sumdrive[lid];
}
kernel void combine3(device const float* partial [[buffer(0)]],device float* grad [[buffer(1)]],
                     device const Chart& m [[buffer(2)]],uint id [[thread_position_in_grid]]){
    if(id>=METRIC3)return;
    const int blocks=(min(m.tile,m.n-m.origin)+7)/8;
    for(int t=0;t<blocks;t++)compensated3(grad,id,partial[t*METRIC3+id]);
}
// Direct audit of every slot. The caller supplies only one slab.
kernel void fields3(device const Germ* g [[buffer(0)]],device const char* codes [[buffer(1)]],
                    device const Chart& m [[buffer(2)]],device float* witness [[buffer(3)]],
                    uint id [[thread_position_in_grid]]){
    int i=m.origin+id/16,s=id%16;
    if(i>=m.n)return;
    int j=column3(i,s,g,m);
    Edge3 e=pullback3(i,j,s,g,m);
    Edge3 direct=original3(i,s,g,m);
    for(int k=0;k<28;k++)witness[id*46+k]=as_type<uint>(e.f[k])==as_type<uint>(direct.f[k])?e.f[k]:as_type<float>(0x7FC00000u);
    witness[id*46+28]=as_type<uint>(e.prior)==as_type<uint>(direct.prior)?e.prior:as_type<float>(0x7FC00000u);
    witness[id*46+29]=as_type<uint>(e.local)==as_type<uint>(direct.local)?e.local:as_type<float>(0x7FC00000u);
    for(int k=0;k<16;k++){
        int r=m.rank;
        int v=j<0?0:dotbytes(codes+(i*4+k/4)*r,codes+(j*4+k%4)*r,r);
        witness[id*46+30+k]=float(v);
    }
}
