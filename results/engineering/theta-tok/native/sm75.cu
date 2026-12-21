// (c) 2026 Vlad-Andrei Pomirleanu
// Standalone conformance driver. The host path is buildable with a C++20 compiler.
#include "lifting.hpp"
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <string>
#include <vector>
#include <iostream>
#include <iomanip>
#include <cmath>

#ifdef __CUDACC__
#include <cuda_runtime.h>
#include <cuda_fp16.h>
#include <mma.h>
#endif

using namespace tok;
constexpr const char* credit="(c) 2026 Vlad-Andrei Pomirleanu";
static void insist(bool pass,const char* why) { if(!pass) throw std::runtime_error(why); }
template<class T> std::vector<T> take(std::istream& f,size_t n) {
    std::vector<T> out(n);
    f.read(reinterpret_cast<char*>(out.data()),std::streamsize(n*sizeof(T)));
    insist(bool(f),"Truncated reference");return out;
}
static double error(const std::vector<float>& x,const std::vector<float>& y) {
    double r=0,s=0;
    for(size_t i=0;i<x.size();i++) {
        double d=double(x[i])-y[i];
        r+=d*d;s+=double(y[i])*y[i];
    }
    return 1.e6*std::sqrt(r/std::max(s,1.e-30));
}

#ifdef __CUDACC__
using namespace nvcuda;
#define CUDA_CALL(x) do {cudaError_t status=(x);if(status!=cudaSuccess)throw std::runtime_error(cudaGetErrorString(status));} while(0)
template<class T> struct Device {
    T* p=nullptr; size_t n;
    explicit Device(size_t count):n(count){CUDA_CALL(cudaMalloc(&p,n*sizeof(T)));}
    explicit Device(const std::vector<T>& src):Device(src.size()){
        CUDA_CALL(cudaMemcpy(p,src.data(),n*sizeof(T),cudaMemcpyHostToDevice));
    }
    Device(const Device&)=delete;
    ~Device(){ if(p) cudaFree(p); }
    std::vector<T> read() const {
        std::vector<T> v(n);
        CUDA_CALL(cudaGetLastError());
        CUDA_CALL(cudaMemcpy(v.data(),p,n*sizeof(T),cudaMemcpyDeviceToHost));
        return v;
    }
};
__device__ unsigned hash_word(unsigned z) {
    z^=z>>16;z*=0x7feb352du;z^=z>>15;z*=0x846ca68bu;return z^(z>>16);
}
__device__ unsigned phi(const unsigned char* x,int i) {
    unsigned a=0,b=0;
    #pragma unroll
    for(int k=0;k<4;k++) {
        if(i-7+k>=0) a|=unsigned(x[i-7+k])<<(8*k);
        if(i-3+k>=0) b|=unsigned(x[i-3+k])<<(8*k);
    }
    return hash_word(a^((b<<13)|(b>>19))^0x54cdf665u);
}
__global__ void candidate(const u8* x,int n,u8* ok) {
    int t=blockIdx.x*blockDim.x+threadIdx.x;
    if(t>=n) return;
    unsigned q=phi(x,t);
    ok[t]=t==0 || (q<0x20000000u && q<phi(x,t-1));
}
__global__ void table(const u8* ok,int n,u32* state) {
    int b=blockIdx.x,k=threadIdx.x;
    unsigned age=k+1,count=0;
    for(int j=b*128;j<min(n,(b+1)*128);j++) {
        bool hit=age==16 || (age>=2 && ok[j]);
        age=hit?1:age+1;count+=hit;
    }
    state[16*b+k]=(count<<5)|age;
}
__global__ void prefix(const u32* in,u32* out,int n,int skip) {
    int i=blockDim.x*blockIdx.x+threadIdx.x;
    if(i>=n) return;
    if(i<skip) {out[i]=in[i];return;}
    u32 a=in[i-skip];
    out[i]=(a&~31u)+in[(i&~15)+(a&31u)-1];
}
__global__ void scatter_words(const u8* ok,const u32* s,int n,u32* starts) {
    int b=blockDim.x*blockIdx.x+threadIdx.x;
    if(b*128>=n) return;
    u32 left=b?s[16*b-1]:16;
    int age=left&31,count=left>>5;
    for(int j=b*128;j<min(n,(b+1)*128);j++) {
        bool cut=age==16 || (age>=2 && ok[j]);
        if(cut) starts[count++]=j;
        age=cut?1:age+1;
    }
    if((b+1)*128>=n) starts[count]=n;
}
__global__ void signed_bank(int* out) {
    int idx=blockDim.x*blockIdx.x+threadIdx.x;
    if(idx>=8192) return;
    int b=idx/32,t=idx%32;
    int z[64];
    for(int k=0;k<64;++k) z[k]=int(static_cast<signed char>((2*k+1)*b+17*k+31));
    for(int h=1;h<64;h*=2) for(int i=0;i<64;i+=2*h) for(int j=0;j<h;++j) {
        int a=z[i+j],c=z[i+j+h];z[i+j]=a+c;z[i+j+h]=a-c;
    }
    int val=0;
    for(int j=0;j<64;j+=4) {
        unsigned a=0,c=0;
        #pragma unroll
        for(int h=0;h<4;h++) {
            int k=j+h;
            int w=int(static_cast<signed char>(23*k+41*t+7*t*k+13))>>2;
            a|=(unsigned(min(127,max(-127,(z[k]+4)>>3)))&255u)<<(8*h);
            c|=(unsigned(w)&255u)<<(8*h);
        }
        val=__dp4a(int(a),int(c),val);
    }
    out[idx]=val;
}
__device__ int pred(const int* k,int b,int j) {return max(-8,min(8,(k[32*(b&255)+j]+4096)>>13));}
__device__ int upd(const int* k,int r) {return (r&255)?max(-31,min(31,(k[32*(r&255)]+1024)>>11)):0;}
__global__ void predict_lift(const u8* x,const u32* ix,int n,const int* k,u32* words) {
    int i=blockDim.x*blockIdx.x+threadIdx.x;
    if(i>=n) return;
    u32 a=ix[i],s=x[a];
    for(u32 j=1;j<ix[i+1]-a;j++) {
        u32 r=u32(x[a+j])-u32(x[a])-u32(pred(k,x[a],j));
        s+=u32(upd(k,int(r)));words[a+j]=r;
    }
    words[a]=s;
}
__global__ void reconstruct_lift(const u32* words,const u32* ix,int n,const int* k,u32* x) {
    int i=blockDim.x*blockIdx.x+threadIdx.x;
    if(i>=n) return;
    u32 a=ix[i],s=words[a];
    for(u32 j=1;j<ix[i+1]-a;j++) s-=u32(upd(k,int(words[a+j])));
    x[a]=s;
    for(u32 j=1;j<ix[i+1]-a;j++) x[a+j]=s+u32(pred(k,int(s),j))+words[a+j];
}
__global__ void residues12(const u8* digits,u8* out) {
    int i=threadIdx.x;
    const int p[8]={97,101,103,107,127,131,251,256};
    int a=0;
    for(int k=0;k<12;k++) a=(10*a+digits[k]-48)%p[i];
    out[i]=static_cast<u8>(a);
}
__global__ void split(const float* x,half* limbs) {
    int j=threadIdx.x+blockDim.x*blockIdx.x;
    half h=__float2half_rn(x[j]);
    limbs[j]=h;
    limbs[8192+j]=__float2half_rn(x[j]-__half2float(h));
}
__global__ void ozaki(const half* limbs,float* c) {
    using namespace nvcuda::wmma;
    int row=16*(int(blockIdx.x)/4),col=16*(int(blockIdx.x)%4);
    fragment<accumulator,16,16,16,float> z;
    fill_fragment(z,0.f);
    for(int pass=0;pass<4;pass++) {
        fragment<accumulator,16,16,16,float> part;
        fill_fragment(part,0.f);
        for(int k=0;k<64;k+=16) {
            fragment<matrix_a,16,16,16,half,row_major> a;
            fragment<matrix_b,16,16,16,half,row_major> b;
            load_matrix_sync(a,limbs+(pass%2)*8192+row*64+k,64);
            load_matrix_sync(b,limbs+4096+(pass/2)*8192+k*64+col,64);
            mma_sync(part,a,b,part);
        }
        for(int k=0;k<z.num_elements;k++) z.x[k]+=part.x[k];
    }
    store_matrix_sync(c+row*64+col,z,64,mem_row_major);
}

static int gpu_integral(const std::vector<u8>& x,const std::vector<u32>& ix,const std::vector<int>& reference) {
    cudaDeviceProp prop{};
    CUDA_CALL(cudaGetDeviceProperties(&prop,0));
    int sm=10*prop.major+prop.minor;
    insist(sm==75,"SM75 device required");
    int n=int(x.size()),m=int(ix.size())-1,blocks=(n+127)/128;
    Device<u8> input(x),cand(n),crt(8);
    Device<u32> state(16*blocks),scratch(16*blocks),starts(n+1),tape(n),decoded(n);
    Device<int> bank(8192);
    signed_bank<<<64,128>>>(bank.p);
    insist(bank.read()==reference,"Integer contraction");
    candidate<<<blocks,128>>>(input.p,n,cand.p);
    table<<<blocks,16>>>(cand.p,n,state.p);
    for(int step=1;step<blocks;step*=2) {
        prefix<<<(blocks*16+127)/128,128>>>(state.p,scratch.p,16*blocks,16*step);
        std::swap(state.p,scratch.p);
    }
    scatter_words<<<(blocks+127)/128,128>>>(cand.p,state.p,n,starts.p);
    auto actual=starts.read();
    insist(std::equal(ix.begin(),ix.end(),actual.begin()),"Cut mismatch");
    predict_lift<<<(m+127)/128,128>>>(input.p,starts.p,m,bank.p,tape.p);
    reconstruct_lift<<<(m+127)/128,128>>>(tape.p,starts.p,m,bank.p,decoded.p);
    auto y=decoded.read();
    insist(std::equal(x.begin(),x.end(),y.begin()),"Inverse mismatch");
    auto z=tape.read();
    for(int i=0;i<m;i++) {
        u32 a=ix[i],s=x[a];
        for(u32 j=1;j<ix[i+1]-a;j++) {
            u32 r=u32(x[a+j])-u32(x[a])-u32(lifts.pred[x[a]][j]);
            insist(z[a+j]==r,"Syndrome mismatch");s+=u32(lifts.upd[u8(r)]);
        }
        insist(z[a]==s,"Anchor mismatch");
    }
    residues12<<<1,8>>>(input.p,crt.p);
    Decimal d;
    for(int j=0;j<12;j++) d.append(x[j]);
    auto residues=crt.read();
    insist(std::equal(residues.begin(),residues.end(),d.residue),"CRT mismatch");
    return sm;
}
static std::vector<float> gpu_product(const std::vector<float>& x) {
    Device<float> a(x),c(4096);
    Device<half> limbs(16384);
    split<<<64,128>>>(a.p,limbs.p);
    ozaki<<<16,32>>>(limbs.p,c.p);
    return c.read();
}
#endif

int main(int argc,char** argv) {
    try {
        insist(argc==2,"Reference packet required");
        std::ifstream f(argv[1],std::ios::binary);
        auto h=take<char>(f,64);
        insist(h.back()==0 && std::string(h.data())==credit,"Attribution header");
        auto header=take<u32>(f,4);
        int n=int(header[0]),m=int(header[1]),pairs=int(header[2]);
        insist(n==65537 && m>1 && m<=n && pairs>=8 && pairs<=64 && header[3]==8192,"Packet shape");
        auto x=take<u8>(f,n);
        auto ix=take<u32>(f,m+1);
        auto bank=take<int>(f,8192);
        for(int i=0;i<8192;i++) insist(bank[i]==contraction(i/32,i%32),"Host contraction");
        std::vector<u32> local;
        partition(x.data(),n,1,0,[&](int a,int){local.push_back(a);});
        local.push_back(n);
        insist(ix==local,"Host scan");
        std::vector<u8> tape(bound(n,1)),y(n);
        auto size=encode(x.data(),n,1,0,tape.data(),tape.size());
        insist(decode(tape.data(),size,y.data(),n,1,0)==0 && x==y,"Host inverse");
        int sm=0;
#ifdef __CUDACC__
        sm=gpu_integral(x,ix,bank);
#endif
        double worst=0.;
        for(int i=0;i<pairs;++i) {
            auto a=take<float>(f,8192),target=take<float>(f,4096);
#ifdef __CUDACC__
            auto c=gpu_product(a);
#else
            std::vector<float> c(4096);
            for(int p=0;p<64;p++) for(int q=0;q<64;q++) {
                double z=0.;
                for(int k=0;k<64;k++) z+=double(a[p*64+k])*a[4096+k*64+q];
                c[p*64+q]=float(z);
            }
#endif
            double ppm=error(c,target);
            insist(std::isfinite(ppm) && ppm<10.,"Gradient or forward tolerance");
            worst=std::max(worst,ppm);
        }
        insist(f.peek()==EOF,"Trailing bytes");
        std::cout<<"{\"author\":\""<<credit<<"\",\"sm\":"<<sm<<",\"cases\":"<<pairs
                 <<",\"raw\":"<<n<<",\"tokens\":"<<m<<",\"changed_bits\":0,\"changed_cuts\":0,"
                 <<"\"max_ppm\":"<<std::setprecision(10)<<worst<<"}\n";
        return 0;
    } catch(const std::exception& e){std::cerr<<e.what()<<"\n";return 1;}
}
