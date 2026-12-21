// (c) 2026 Vlad-Andrei Pomirleanu
// Turing SM75. Compile with --fmad=false to preserve the shear evaluation order.
#include <cuda_runtime.h>
#include <cuda_fp16.h>
#include <mma.h>
#include <cublas_v2.h>
#include <array>
#include <cstdio>
#include <stdexcept>
#include <string>
#include <vector>
#include <cstring>
#include "synthetic.h"
#include "fiber.h"
namespace wmma=nvcuda::wmma;

namespace {
thread_local std::string message;
void gpu(cudaError_t s){if(s!=cudaSuccess)throw std::runtime_error(cudaGetErrorString(s));}
void blas(cublasStatus_t s){if(s!=CUBLAS_STATUS_SUCCESS)throw std::runtime_error("BLAS contraction");}
__device__ float2 walsh3(float2 z) {
    unsigned lane=threadIdx.x&31;
    z=make_float2(z.x+z.y,z.x-z.y);
    #pragma unroll
    for(int k=1;k<32;k<<=1){
        float x=__shfl_xor_sync(0xffffffffu,z.x,k);
        float y=__shfl_xor_sync(0xffffffffu,z.y,k);
        z=lane&k?make_float2(x-z.x,y-z.y):make_float2(x+z.x,y+z.y);
    }
    return make_float2(z.x*.125f,z.y*.125f);
}
__device__ int dot3(const i8* a,const i8* b,int rank) {
    int t=0;
    for(int j=0;j<rank/4;j++)t=__dp4a(reinterpret_cast<const int*>(a)[j],reinterpret_cast<const int*>(b)[j],t);
    return t;
}
__global__ void generate3(Germ* g,i8* codes,Chart m,word64 seed){
    int i=blockDim.x*blockIdx.x+threadIdx.x;
    if(i>=m.n)return;
    germ3(i,g,m,seed);modes3(i,g,codes,m,seed);
}
__global__ void crossing3(const Germ* g,float* table,Chart m){
    int i=threadIdx.x;
    if(i>=1024)return;
    table[i]=float(chi3(g[m.pivot[i/128]],g[m.pivot[i/16%8]],i%8));
}
__global__ void descriptors3(const Germ* g,const i8* codes,float* f,Chart m) {
    int k=threadIdx.x;
    int i=int((2LL*k+1)*m.n/128),j=m.pivot[k%8],r=m.rank;
    auto e=pullback3(i,j,k%8,g,m);
    float* site=f+48*k;
    for(int t=0;t<28;t++)site[t]=e.f[t];
    for(int s=0;s<16;s++)
        site[28+s]=dot3(codes+(4*i+s/4)*r,codes+(4*j+s%4)*r,r)*(scale3(g[i].scale)*scale3(g[j].scale));
    site[44]=g[i].x[0]*.125f;site[45]=g[i].x[1]*.125f;site[46]=g[i].x[2]*.125f;
    site[47]=float(g[i].symbol)*.25f;
}
__device__ int expanded(float v){
    int i=max(0,min(3,int(v*.25f+2.f)));
    return (i&1)|((i&2)<<2);
}
__global__ void buckets3(const Germ* g,float* context,const float* radial,Chart m){
    int j=threadIdx.x,i=blockIdx.x*64+j;
    __shared__ int hist[64];
    hist[j]=0;__syncthreads();
    if(i<m.n){
        int k=expanded(g[i].x[0])|(expanded(g[i].x[1])<<1)|(expanded(g[i].x[2])<<2);
        atomicAdd(hist+k,1);
    }
    __syncthreads();
    context[i]=radial[j]+hist[j]*(1.f/256.f)+(i<m.n?(g[i].symbol-1.5f)*(1.f/1024.f):0.f);
}
// One thread block owns a site and never stores global anchor rows.
struct Inputs3 {float f[16*48];int src[16],dst[16],slot[16];};
__device__ void inputs3(int i,int pass,const Germ* g,const i8* q,const float* cross,i8* tri,
                        Chart m,Inputs3& a) {
    int id=threadIdx.x;
    if(id<16){
        int src=i,s=id,j=column3(i,s,g,m);
        if(s>=12&&pass==2&&j>=0){src=j;j=i;s=12+int(g[i].reverse[id-12]);}
        a.src[id]=src;a.dst[id]=j;a.slot[id]=s;
        if(pass==2||(pass==0?id>=12:id<12)){
            Edge3 e=pullback3(src,j,s,g,m);
            for(int k=0;k<28;k++)a.f[id*48+k]=e.f[k];
            for(int k=0;k<4;k++){
                int u,v;
                if(pass==2&&id>=12&&j>=0) {
                    int off=src*32+(s-12)*8+k;u=int(tri[off]);v=int(tri[off+4]);
                }else{
                    u=trace3(src,j,s,k,g,m,cross);
                    v=trace3(src,j,s,k+4,g,m,cross);
                    if(!pass&&id>=12){
                        int off=src*32+(s-12)*8+k;
                        tri[off]=i8(u);tri[off+4]=i8(v);
                    }
                }
                a.f[id*48+44+k]=float(u+v)/64.f;
            }
        }
    }
    __syncthreads();
    int slot=id/16,k=id%16;
    if(pass==2||(pass==0?slot>=12:slot<12)){
        int left=a.src[slot],right=a.dst[slot],r=m.rank;
        float value=0.f;
        if(right>=0&&right!=left)value=dot3(q+(4*left+k/4)*r,q+(4*right+k%4)*r,r)*
            (scale3(g[left].scale)*scale3(g[right].scale));
        a.f[slot*48+28+k]=value;
    }
    __syncthreads();
}
__device__ Pair3 drive3(Pair3 z,const float* w,int k){
    return step3(z,w[k],w[k+16],w[k+32],w[k+48]);
}
__global__ void section3(const Germ* g,const i8* codes,Chart m,const float* cross,const float* w,
                         int* halo,i8* tri,int* terminal,float* pool,const float* context,int pass) {
    __shared__ Inputs3 a;
    __shared__ float field[512];
    int i=m.origin+blockIdx.x;
    if(i>=m.n)return;
    inputs3(i,pass,g,codes,cross,tri,m,a);
    int id=threadIdx.x,s=id/16,k=id%16,j=a.dst[s];
    bool live=j>=0 && j!=i;
    Pair3 z={0,0};
    if(live && (!pass?s>=12:s<12)){
        float p=0,q=0;
        for(int l=0;l<48;l++){
            float v=a.f[s*48+l];
            p=__fmaf_rn(v,w[l*32+k],p);q=__fmaf_rn(v,w[l*32+k+16],q);
        }
        z=drive3({int(tanhf(p)*S3),int(tanhf(q)*S3)},w+DRIVE3,k);
    }
    if(!pass) {
        if(s>=12){
            int pos=i*128+(s-12)*32+k;
            if(m.ultra){
                auto ptr=reinterpret_cast<short*>(halo);
                ptr[pos]=short(__float2int_rn(float(z.q)/2048.f));ptr[pos+16]=short(__float2int_rn(float(z.p)/2048.f));
                if(k==0&&!(s&1))reinterpret_cast<i8*>(halo)[size_t(m.n)*256+2*i+(s-12)/2]=-13;
            }else{halo[pos]=z.q;halo[pos+16]=z.p;}
        }
        return;
    }
    if(live){
        if(s<12)z={z.p,z.q};
        else {
            int rev=int(g[i].reverse[s-12]),pos=j*128+rev*32+k;
            if(m.ultra){
                const auto narrow=reinterpret_cast<const short*>(halo);
                int power=int(reinterpret_cast<i8*>(halo)[size_t(m.n)*256+2*j+rev/2]);
                int factor=1<<(24+power);
                z={narrow[pos]*factor,narrow[pos+16]*factor};
            }else z={halo[pos],halo[pos+16]};
        }
        z=drive3(z,w+DRIVE3+64,k);
    }
    int at=s*32+k;
    if(m.fit){terminal[blockIdx.x*512+at]=z.q;terminal[blockIdx.x*512+at+16]=z.p;}
    field[at]=z.q*U3;field[at+16]=z.p*U3;
    __syncthreads();
    if(id<64) {
        int begin=id<32?0:12,end=id<32?12:16;
        float value=0;
        for(int t=begin;t<end;t++)value+=field[t*32+id%32];
        pool[blockIdx.x*64+id]=value/(end-begin)+context[(i/64)*64+id];
    }
}
__global__ void rotate_w3(const float* w,half* weight){
    int id=blockDim.x*blockIdx.x+threadIdx.x;
    int pos=id/2048*4096+(id%32)*128+(id/32%64);
    auto v=walsh3(make_float2(w[pos],w[pos+64]));
    for(int k=0;k<2;k++){
        float f=(k?v.y:v.x)*32.f;
        half a=__float2half_rn(f);
        weight[pos+64*k]=a;weight[pos+64*k+8192]=__float2half_rn(f-__half2float(a));
    }
}
__global__ void ozaki3(const float* x,const half* w,float* out,int rows){
    __shared__ __align__(32) half hi[1024],lo[1024];
    __shared__ __align__(32) float scratch[1024];
    const int base=blockIdx.x*16,lane=threadIdx.x&31,warp=threadIdx.x>>5;
    for(int i=warp;i<16;i+=4){
        int off=(base+i)*64+2*lane;
        float2 v=walsh3(base+i<rows?make_float2(x[off],x[off+1]):make_float2(0,0));
        for(int j=0;j<2;j++){
            float f=(j?v.y:v.x)*32.f;
            half p=__float2half_rn(f);
            hi[i*64+2*lane+j]=p;lo[i*64+2*lane+j]=__float2half_rn(f-__half2float(p));
        }
    }
    __syncthreads();
    wmma::fragment<wmma::matrix_a,16,16,16,half,wmma::row_major> a,b;
    wmma::fragment<wmma::matrix_b,16,16,16,half,wmma::row_major> c,d;
    wmma::fragment<wmma::accumulator,16,16,16,float> p,q,r;
    wmma::fill_fragment(p,0.f);wmma::fill_fragment(q,0.f);wmma::fill_fragment(r,0.f);
    for(int k=0;k<64;k+=16) {
        wmma::load_matrix_sync(a,hi+k,64);wmma::load_matrix_sync(b,lo+k,64);
        wmma::load_matrix_sync(c,w+k*64+16*warp,64);wmma::load_matrix_sync(d,w+8192+k*64+16*warp,64);
        wmma::mma_sync(p,a,c,p);wmma::mma_sync(q,a,d,q);wmma::mma_sync(r,b,c,r);
    }
    for(int j=0;j<p.num_elements;j++)p.x[j]=tanhf((p.x[j]+(q.x[j]+r.x[j]))/1024.f);
    wmma::store_matrix_sync(scratch+warp*16,p,64,wmma::mem_row_major);
    __syncthreads();
    for(int i=threadIdx.x;i<1024;i+=128)if(base+i/64<rows)out[base*64+i]=scratch[i];
}
__global__ void point3(const float* a,const float* b,float* c,const Germ* g,float* xyz,const float* w,
                       const float* target,float* loss,float* dy,float* dc,float* db,Chart m){
    int i=m.origin+blockIdx.x,k=threadIdx.x,pos=blockIdx.x*64+k;
    float z=a[pos]+.16f*b[pos];c[pos]=z;
    float d=0.f,val=0.f;
    __shared__ float column[64];
    for(int t=0;t<3;t++){
        float beta=w[OUT3+k*3+t];
        column[k]=beta*z;__syncthreads();
        for(int b0=32;b0;b0/=2){if(k<b0)column[k]+=column[k+b0];__syncthreads();}
        float x=g[i].x[t]+2.5f*column[0];__syncthreads();
        if(!k)xyz[i*3+t]=x;
        if(m.fit) {
            float e=x-target[3*i+t],grad=5.f*e/(3.f*float(m.n));
            if(!k)dy[blockIdx.x*3+t]=grad;
            val+=e*e;
            d+=grad*beta;
        }
    }
    if(m.fit){
        if(!k)loss[i]=val/(3.f*float(m.n));
        dc[pos]=d;
        db[pos]=.16f*d*(1.f-b[pos]*b[pos]);
    }
}
__global__ void gate3(float* delta,const float* z,int size){
    int i=blockDim.x*blockIdx.x+threadIdx.x;
    if(i<size)delta[i]*=1.f-z[i]*z[i];
}
__global__ void inverse_vjp3(const Germ* g,const i8* codes,Chart m,const float* cross,const float* w,
                            i8* tri,const int* words,const float* dh,float* data,float* delta,float* drive){
    __shared__ Inputs3 a;
    __shared__ float impulses[2048];
    int id=threadIdx.x,i=m.origin+blockIdx.x,s=id/16,k=id%16;
    inputs3(i,2,g,codes,cross,tri,m,a);
    for(int j=id;j<768;j+=256)data[blockIdx.x*768+j]=a.f[j];
    int off=blockIdx.x*512+s*32+k;
    Pair3 z={words[off],words[off+16]};
    int p=blockIdx.x*64+(s<12?0:32)+k;
    float div=s<12?12.f:4.f;
    const float* u=w+DRIVE3+k;
    Back3 v=inverse3(z,dh[p]/div,dh[p+16]/div,u[64],u[80],u[96],u[112]);
    if(s<12)z={z.p,z.q};
    Back3 r=inverse3(z,s<12?v.p:v.q,s<12?v.q:v.p,u[0],u[16],u[32],u[48]);
    bool live=a.dst[s]>=0 && a.dst[s]!=a.src[s];
    float q=z.q*U3,y=z.p*U3;
    delta[off]=live?r.q*(1.f-q*q):0.f;
    delta[off+16]=live?r.p*(1.f-y*y):0.f;
    for(int j=0;j<4;j++) {
        impulses[s*128+j*16+k]=live?r.d[j]:0.f;
        impulses[s*128+64+j*16+k]=live?v.d[j]:0.f;
    }
    __syncthreads();
    if(id<128){
        float sum=0;
        for(int r0=0;r0<16;r0++)sum+=impulses[r0*128+id];
        drive[blockIdx.x*128+id]=sum;
    }
}
__global__ void drive3_sum(float* grad,const float* drive,int rows){
    int i=threadIdx.x;
    float a=0;
    for(int j=0;j<rows;j++)a+=drive[j*128+i];
    grad[DRIVE3+i]+=a;
}

// Row-major X^T dY and dY W^T via the column-major BLAS interface.
struct Runtime {
    static constexpr int tile=4096;
    Chart m;
    Germ* g=nullptr;
    i8 *q=nullptr,*tri=nullptr;
    int *halo=nullptr;
    float *cross=nullptr,*w=nullptr,*grad=nullptr,*xyz=nullptr,*loss=nullptr,*target=nullptr;
    float *arena[2]={},*context=nullptr,*radial=nullptr,*f=nullptr;
    half* sliced=nullptr;
    cublasHandle_t handle=nullptr;
    std::vector<void*> resources;
    size_t bytes=0;
    template<class T> void take(T*& ptr,size_t count) {
        size_t size=count*sizeof(T);
        gpu(cudaMalloc((void**)&ptr,size));resources.push_back(ptr);bytes+=size;
    }
    void close(){
        if(handle){cublasDestroy(handle);handle=nullptr;}
        for(void* p:resources)cudaFree(p);
        resources.clear();
    }
    Runtime(int n,int rank,int fit) {
        if(n<256||n>10485760||(rank!=16&&rank!=64)||(fit&&rank!=64)||(n>1048576&&(fit||rank!=16)))
            throw std::invalid_argument("Chart extent");
        int device;gpu(cudaGetDevice(&device));
        cudaDeviceProp info;gpu(cudaGetDeviceProperties(&info,device));
        if(info.major!=7||info.minor!=5)throw std::runtime_error("SM75 required");
        size_t free,total;gpu(cudaMemGetInfo(&free,&total));
        size_t need=size_t(n)*(rank==16?434:900)+2*size_t(tile)*4096+(1<<24);
        if(need+128*1024*1024>free)throw std::runtime_error("Insufficient bounded workspace");
        chart3(m,n,tile,rank,fit);
        try{
            resources.reserve(18);
            blas(cublasCreate(&handle));
            blas(cublasSetMathMode(handle,CUBLAS_DEFAULT_MATH));
            blas(cublasSetAtomicsMode(handle,CUBLAS_ATOMICS_NOT_ALLOWED));
            take(g,n);take(q,size_t(n)*4*rank);take(tri,size_t(n)*32);
            take(halo,(size_t(n)*(rank==16?258:512)+3)/4);
            take(cross,1024);take(w,TOTAL3);take(grad,TOTAL3);take(xyz,n*3);
            take(target,fit?n*3:4);take(loss,fit?n:4);take(sliced,16384);
            take(arena[0],tile*1024);take(arena[1],tile*1024);
            take(context,((n+63)/64)*64);take(radial,64);take(f,48*64);
        }catch(...){close();throw;}
    }
    ~Runtime(){close();}
    void prepare(word64 seed,const int* piv,const float* phi,const float* y,float* section,
                 const float* ctx,const Germ* germs,const i8* codes){
        for(int i=0;i<8;i++){
            if(piv[i]<0||piv[i]>=m.n)throw std::invalid_argument("Pivot range");
            m.pivot[i]=piv[i];
        }
        if(germs&&codes){
            if(m.n>4096)throw std::invalid_argument("Fixture size");
            gpu(cudaMemcpy(g,germs,sizeof(Germ)*m.n,cudaMemcpyHostToDevice));
            gpu(cudaMemcpy(q,codes,size_t(m.n)*4*m.rank,cudaMemcpyHostToDevice));
        }else generate3<<<(m.n+127)/128,128>>>(g,q,m,seed);
        if(ctx){
            if(m.n>4096)throw std::invalid_argument("Context range");
            gpu(cudaMemcpy(context,ctx,size_t((m.n+63)/64)*256,cudaMemcpyHostToDevice));
        }else{
            gpu(cudaMemcpy(radial,phi,256,cudaMemcpyHostToDevice));
            buckets3<<<(m.n+63)/64,64>>>(g,context,radial,m);
        }
        crossing3<<<1,1024>>>(g,cross,m);
        descriptors3<<<1,64>>>(g,q,f,m);
        if(m.fit)gpu(cudaMemcpy(target,y,m.n*12,cudaMemcpyHostToDevice));
        gpu(cudaMemcpy(section,f,64*48*4,cudaMemcpyDeviceToHost));
        gpu(cudaGetLastError());gpu(cudaDeviceSynchronize());
    }
    void outer(float* left,float* right,int rows,int dim,int out,int pos){
        float one=1.;
        blas(cublasSgemm(handle,CUBLAS_OP_N,CUBLAS_OP_T,out,dim,rows,&one,right,out,left,dim,&one,grad+pos,out));
    }
    void product(float* delta,float* result,int rows,int offset,float beta){
        float one=1.;
        blas(cublasSgemm(handle,CUBLAS_OP_T,CUBLAS_OP_N,64,rows,64,&one,w+offset,64,delta,64,&beta,result,64));
    }
    void sweep(const float* weight,float* output,float* derivative,float* errors){
        gpu(cudaMemcpy(w,weight,TOTAL3*4,cudaMemcpyHostToDevice));
        gpu(cudaMemset(grad,0,TOTAL3*4));
        rotate_w3<<<32,128>>>(w+METRIC3,sliced);
        for(int pass=0;pass<2;pass++)for(int t=0;t<m.n;t+=tile){
            m.origin=t;
            int rows=std::min(tile,m.n-t);
            float* buf=arena[(t/tile)&1];
            auto state=reinterpret_cast<int*>(buf);
            int k=tile*64;
            float *h=buf+8*k,*a=h+k,*b=a+k,*z=b+k,*dc=z+k,*db=dc+k,*dh=db+k,*dy=dh+k;
            section3<<<rows,256>>>(g,q,m,cross,w,halo,tri,state,h,context,pass);
            if(!pass)continue;
            ozaki3<<<(rows+15)/16,128>>>(h,sliced,a,rows);
            ozaki3<<<(rows+15)/16,128>>>(a,sliced+4096,b,rows);
            point3<<<rows,64>>>(a,b,z,g,xyz,w,target,loss,dy,dc,db,m);
            if(!m.fit)continue;
            outer(z,dy,rows,64,3,OUT3);
            product(db,dc,rows,CONTACT3,1.f);
            gate3<<<(rows*64+255)/256,256>>>(dc,a,rows*64);
            outer(a,db,rows,64,64,CONTACT3);
            outer(h,dc,rows,64,64,METRIC3);
            product(dc,dh,rows,METRIC3,0.f);
            // Reuse the dead pools. The local backward scratch ends before dh.
            float* x=h,*dz=x+1024*768,*drive=dz+1024*512;
            for(int j=0;j<rows;j+=1024) {
                int r=std::min(1024,rows-j);
                Chart q0=m;q0.origin+=j;
                inverse_vjp3<<<r,256>>>(g,q,q0,cross,w,tri,state+j*512,dh+j*64,x,dz,drive);
                outer(x,dz,r*16,48,32,IN3);
                drive3_sum<<<1,128>>>(grad,drive,r);
            }
        }
        gpu(cudaGetLastError());gpu(cudaDeviceSynchronize());
        gpu(cudaMemcpy(output,xyz,m.n*12,cudaMemcpyDeviceToHost));
        if(m.fit){
            gpu(cudaMemcpy(derivative,grad,TOTAL3*4,cudaMemcpyDeviceToHost));
            gpu(cudaMemcpy(errors,loss,m.n*4,cudaMemcpyDeviceToHost));
        }
    }
};
}
extern "C" const char* sm75_owner(){return "(c) 2026 Vlad-Andrei Pomirleanu";}
extern "C" const char* sm75_error(){return message.c_str();}
extern "C" void* sm75_open(int n,int rank,int fit){
    try{return new Runtime(n,rank,fit);}catch(const std::exception& e){message=e.what();return nullptr;}
}
extern "C" size_t sm75_bytes(void* handle){return ((Runtime*)handle)->bytes;}
extern "C" void sm75_close(void* handle){delete (Runtime*)handle;}
extern "C" int sm75_prepare(void* handle,word64 seed,const int* piv,const float* phi,const float* target,
                            float* desc,const float* ctx,const Germ* germs,const i8* q) {
    try{((Runtime*)handle)->prepare(seed,piv,phi,target,desc,ctx,germs,q);return 0;}
    catch(const std::exception& e){message=e.what();return 1;}
}
extern "C" int sm75_sweep(void* handle,const float* w,float* result,float* dx,float* cost) {
    try{((Runtime*)handle)->sweep(w,result,dx,cost);return 0;}
    catch(const std::exception& e){message=e.what();return 1;}
}

extern "C" size_t sm75_used(){
    size_t available,total;
    if(cudaMemGetInfo(&available,&total)!=cudaSuccess)return 9500000000ULL;
    return total-available;
}
__global__ void audit_dot3(const i8* codes,int* values,int n) {
    int id=blockDim.x*blockIdx.x+threadIdx.x;
    if(id<n*16){
        int i=id/16,j=(i+17)%n,p=id%16;
        values[id]=dot3(codes+(i*4+p/4)*64,codes+(j*4+p%4)*64,64);
    }
}
extern "C" int sm75_dot(void* handle,int* output) {
    try{
        Runtime* a=(Runtime*)handle;
        if(a->m.rank!=64 || a->m.n>4096)throw std::invalid_argument("Dot audit");
        auto ptr=reinterpret_cast<int*>(a->arena[0]);
        audit_dot3<<<(a->m.n*16+127)/128,128>>>(a->q,ptr,a->m.n);
        gpu(cudaMemcpy(output,ptr,a->m.n*16*4,cudaMemcpyDeviceToHost));return 0;
    }catch(const std::exception& e){message=e.what();return 1;}
}

extern "C" const char* sm75_device(){
    static thread_local cudaDeviceProp property{};
    int device=0;
    if(cudaGetDevice(&device)!=cudaSuccess || cudaGetDeviceProperties(&property,device)!=cudaSuccess)
        return "Unavailable";
    return property.name;
}
extern "C" int sm75_inputs(void* handle,void* raw,void* modes){
    try{
        Runtime* a=(Runtime*)handle;
        if(!raw||!modes||a->m.n>4096)throw std::invalid_argument("Finite input check");
        gpu(cudaMemcpy(raw,a->g,sizeof(Germ)*a->m.n,cudaMemcpyDeviceToHost));
        gpu(cudaMemcpy(modes,a->q,size_t(a->m.n)*4*a->m.rank,cudaMemcpyDeviceToHost));
        return 0;
    }catch(const std::exception& e){message=e.what();return 1;}
}
