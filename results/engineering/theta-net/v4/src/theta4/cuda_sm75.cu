// (c) 2026 Vlad-Andrei Pomirleanu
// Turing finite-dimensional cross-check. The observed frames are identical to the Apple path.
#include <cuda_runtime.h>
#include <cuda_fp16.h>
#include <mma.h>
#include <stdint.h>
#include <cstdio>
#include <string>
#include <vector>
#include <stdexcept>
#include <algorithm>
#include <cmath>

using namespace nvcuda;
namespace {
constexpr int T=4096, P=64*T, L=180*4096, D=L+192, NW=D+12288;
static thread_local std::string why;
void check(cudaError_t v){if(v!=cudaSuccess)throw std::runtime_error(cudaGetErrorString(v));}
template<class V>struct Buffer{
    V* p=nullptr;
    explicit Buffer(size_t n){check(cudaMalloc((void**)&p,sizeof(V)*n));}
    Buffer(const Buffer&)=delete;
    ~Buffer(){if(p)cudaFree(p);}
    void load(const V* h,size_t n){check(cudaMemcpy(p,h,n*sizeof(V),cudaMemcpyHostToDevice));}
    void save(V* h,size_t n){check(cudaMemcpy(h,p,n*sizeof(V),cudaMemcpyDeviceToHost));}
};
__device__ float2 walsh(float a,float b){
    int lane=threadIdx.x&31;
    float x=a+b,y=a-b;
    #pragma unroll
    for(int j=1;j<32;j*=2){
        float u=__shfl_xor_sync(0xffffffffu,x,j),v=__shfl_xor_sync(0xffffffffu,y,j);
        x=(lane&j)?u-x:x+u;y=(lane&j)?v-y:y+v;
    }
    return make_float2(x*.125f,y*.125f);
}
__device__ void split(float x,half& hi,half& lo){
    x*=32.f;hi=__float2half_rn(x);lo=__float2half_rn(x-__half2float(hi));
}
__device__ float unpack(float raw){return float(__float_as_int(raw))*0x1p-24f;}
__device__ float encode(float x){return __int_as_float(__float2int_rn(x*0x1p24f));}
__global__ void rotate_w(const float* w,half* pair){
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    int pos=i/2048*4096+i/32%64+(i%32)*128;
    float2 z=walsh(w[pos],w[pos+64]);
    split(z.x,pair[pos],pair[pos+L]);
    split(z.y,pair[pos+64],pair[pos+64+L]);
}
__global__ void modes(const int* a,const int* b,int* out,int n){
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=n*16)return;
    const int* left=a+64*(i/16)+16*((i/4)%4);
    const int* right=b+64*(i/16)+16*(i%4);
    int sum=0;
    for(int j=0;j<16;j++)sum=__dp4a(left[j],right[j],sum);
    out[i]=sum;
}
__device__ int group_bank(const uint16_t* route,int g,int start,int k){
    return start+(k<0?0:route[10*g+k]);
}
__global__ void project(float* a,const half* slices,const uint16_t* route,int start,int k,
                         int src,int dst,int op,int grad){
    __shared__ __align__(32) half hi[1024],lo[1024];
    __shared__ __align__(32) float y[1024];
    int group=blockIdx.x,t=threadIdx.x,warp=t/32,lane=t%32;
    int bank=group_bank(route,group,start,k);
    bool ring=op==2||op==3;
    for(int row=warp;row<16;row+=4){
        int u=row*64+lane*2,idx=512*group+u;
        float x0=0.f,x1=0.f;
        if(row<8){
            x0=a[P*src+idx];x1=a[P*src+idx+1];
            if(ring){x0=unpack(x0);x1=unpack(x1);}
            if(op==3){a[5*P+idx]=x0;a[5*P+idx+1]=x1;}
        }
        float2 h=walsh(x0,x1);
        split(h.x,hi[u],lo[u]);split(h.y,hi[u+1],lo[u+1]);
    }
    __syncthreads();
    wmma::fragment<wmma::matrix_a,16,16,16,half,wmma::row_major> ah,al;
    wmma::fragment<wmma::matrix_b,16,16,16,half,wmma::row_major> bh,bl;
    wmma::fragment<wmma::accumulator,16,16,16,float> z,q,r;
    wmma::fill_fragment(z,0.f);wmma::fill_fragment(q,0.f);wmma::fill_fragment(r,0.f);
    #pragma unroll
    for(int j=0;j<64;j+=16){
        int p=4096*bank+j*64+warp*16;
        wmma::load_matrix_sync(ah,hi+j,64);wmma::load_matrix_sync(al,lo+j,64);
        wmma::load_matrix_sync(bh,slices+p,64);wmma::load_matrix_sync(bl,slices+p+L,64);
        wmma::mma_sync(z,ah,bh,z);wmma::mma_sync(q,ah,bl,q);wmma::mma_sync(r,al,bh,r);
    }
    for(int j=0;j<z.num_elements;j++)z.x[j]=(z.x[j]+(q.x[j]+r.x[j]))/1024.f;
    wmma::store_matrix_sync(y+warp*16,z,64,wmma::mem_row_major);
    __syncthreads();
    for(int j=t;j<512;j+=128){
        int i=group*512+j,v=dst*P+i;
        if(op==0)a[v]=y[j];
        else if(op==1)a[v]=encode(tanhf(y[j]+a[4*P+i]));
        else if(ring){
            float sign=k%2?-.25f:.25f;
            float m=tanhf(y[j]+.125f*a[P+i]);
            unsigned delta=__float_as_uint(encode(sign*m)),old=__float_as_uint(a[v]);
            a[v]=__uint_as_float(op==2?old+delta:old-delta);
            if(op==3)a[14*P+i]=sign*(1.f-m*m)*a[grad*P+i];
        }else a[v]=a[P*src+i]+.375f*tanhf(y[j]+.125f*a[i]);
    }
}
__global__ void merge(float* a,int op,int h){
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(op==0)a[8*P+i]=.5f*(unpack(a[2*P+i])+unpack(a[3*P+i]));
    if(op==1)a[6*P+i]=a[7*P+i]=.5f*a[13*P+i];
    if(op==2){
        float t=unpack(a[(2+h)*P+i]);
        a[14*P+i]=(1.f-t*t)*a[(6+h)*P+i];
    }
    if(op==3){
        float t=(a[(h+1)*P+i]-a[h*P+i])/.375f;
        a[14*P+i]=.375f*(1.f-t*t)*a[13*P+i];
    }
}
__global__ void last_map(float* a,const float* w,const uint16_t* codes,const float* target,
                         float* y,float* dy,int n,int total){
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=(n+7)/8*8)return;
    for(int k=0;k<3;k++){
        float f=0.;
        for(int j=0;j<64;j++)f+=a[12*P+64*i+j]*w[L+3*j+k];
        y[3*i+k]=f+.125f*w[D+3*codes[i]+k];
        dy[3*i+k]=i<n?(y[3*i+k]-target[3*i+k])/(3.f*float(total)):0.f;
    }
    for(int j=0;j<64;j++){
        float f=0.;
        for(int k=0;k<3;k++)f+=dy[3*i+k]*w[L+3*j+k];
        a[13*P+64*i+j]=f;
    }
}
__global__ void reverse_map(float* a,const float* w,const uint16_t* gate,int start,int k,int grad){
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    int offset=4096*group_bank(gate,i/512,start,k)+(i%64)*64;
    float v=a[grad*P+i];
    for(int j=0;j<64;j++)v+=a[14*P+i/64*64+j]*w[offset+j];
    a[grad*P+i]=v;
}
__global__ void moment(float* a,float* g,const uint16_t* route,int groups,int start,int k,int src){
    int p=blockIdx.x*blockDim.x+threadIdx.x;
    int bank=p/4096,offset=p%4096;
    float acc=0.;
    for(int b=0;b<groups;b++){
        if(k>=0&&bank!=route[b*10+k])continue;
        for(int r=b*8;r<b*8+8;r++)acc+=a[src*P+r*64+offset/64]*a[14*P+r*64+offset%64];
    }
    g[start*4096+p]+=acc;
}
}
extern "C" const char* message75(){return why.c_str();}
extern "C" int int75(int n,int* a,int* b,int* out){
    try{
        Buffer<int> left(n*64),right(n*64),z(n*16);
        left.load(a,n*64);right.load(b,n*64);
        modes<<<(n*16+127)/128,128>>>(left.p,right.p,z.p,n);
        z.save(out,n*16);return 0;
    }catch(std::exception& e){why=e.what();return 1;}
}
extern "C" int section75(int n,int width,const float* x,const float* m,const uint16_t* routes,
                         const uint16_t* codes,const float* w,const float* target,float* y,float* grad){
    try{
        if(n<1||width<8||width>T||width%8)throw std::invalid_argument("Extent");
        cudaDeviceProp property;check(cudaGetDeviceProperties(&property,0));
        if(property.major*10+property.minor<75)throw std::runtime_error("SM75 or later");
        Buffer<float> one(16*P),two(16*P),W(NW),G(L),truth(3*T),result(3*T),dy(3*T);
        Buffer<half> slices(2*L);
        Buffer<uint16_t> gate(10*T/8),code(T);
        std::vector<float> h(P),dh(T*3);
        W.load(w,NW);check(cudaMemset(G.p,0,4*L));std::fill_n(grad,NW,0.f);
        rotate_w<<<L/256,128>>>(W.p,slices.p);
        for(int first=0;first<n;first+=width){
            float* a=(first/width)%2?two.p:one.p;
            int count=std::min(n-first,width),groups=(count+7)/8;
            check(cudaMemset(a,0,2*P*4));check(cudaMemset(code.p,0,2*T));
            check(cudaMemcpy(a,x+first*64,count*64*4,cudaMemcpyHostToDevice));
            check(cudaMemcpy(a+P,m+first*64,count*64*4,cudaMemcpyHostToDevice));
            gate.load(routes+first/8*10,groups*10);code.load(codes+first,count);
            truth.load(target+first*3,count*3);
            for(int j=0;j<2;j++){
                project<<<groups,128>>>(a,slices.p,gate.p,j*2,-1,0,4,0,0);
                project<<<groups,128>>>(a,slices.p,gate.p,j*2+1,-1,1,2+j,1,0);
            }
            for(int k=0;k<6;k++)project<<<groups,128>>>(a,slices.p,gate.p,4+16*k,k,2+k%2,3-k%2,2,0);
            merge<<<groups*4,128>>>(a,0,0);
            for(int k=0;k<4;k++)project<<<groups,128>>>(a,slices.p,gate.p,100+k*20,k+6,8+k,9+k,4,0);
            last_map<<<(count+127)/128,128>>>(a,W.p,code.p,truth.p,result.p,dy.p,count,n);
            for(int k=3;k>=0;k--){
                merge<<<groups*4,128>>>(a,3,8+k);
                moment<<<20*32,128>>>(a,G.p,gate.p,groups,100+20*k,k+6,8+k);
                reverse_map<<<groups*4,128>>>(a,W.p,gate.p,100+20*k,k+6,13);
            }
            merge<<<groups*4,128>>>(a,1,0);
            for(int k=5;k>=0;k--){
                project<<<groups,128>>>(a,slices.p,gate.p,4+16*k,k,2+k%2,3-k%2,3,7-k%2);
                moment<<<16*32,128>>>(a,G.p,gate.p,groups,4+16*k,k,5);
                reverse_map<<<groups*4,128>>>(a,W.p,gate.p,4+16*k,k,6+k%2);
            }
            for(int j=0;j<2;j++){
                merge<<<groups*4,128>>>(a,2,j);
                for(int u=0;u<2;u++)moment<<<32,128>>>(a,G.p,gate.p,groups,2*j+u,-1,u);
            }
            check(cudaGetLastError());
            result.save(y+first*3,count*3);dy.save(dh.data(),count*3);
            check(cudaMemcpy(h.data(),a+12*P,count*64*4,cudaMemcpyDeviceToHost));
            for(int i=0;i<count;i++)for(int k=0;k<3;k++){
                float value=dh[i*3+k];
                grad[D+3*codes[first+i]+k]+=.125f*value;
                for(int r=0;r<64;r++)grad[L+3*r+k]+=h[64*i+r]*value;
            }
        }
        G.save(grad,L);return 0;
    }catch(std::exception& e){why=e.what();return 1;}
}
