// (c) 2026 Vlad-Andrei Pomirleanu
#define ACCELERATE_NEW_LAPACK
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#include <Accelerate/Accelerate.h>
#include <atomic>
#include <chrono>
#include <mutex>
#include <string>
#include <cmath>
#include <cstdio>
#include <stdexcept>
#include <algorithm>
#include <cstdint>
#include <cstring>

using Buffer=id<MTLBuffer>;
using Encoder=id<MTLComputeCommandEncoder>;
using Command=id<MTLCommandBuffer>;
using Pipeline=id<MTLComputePipelineState>;
std::atomic<uint64_t> charged{0};
static thread_local std::string last;
constexpr unsigned PITCH=262144,T=15*PITCH,LIN=737280,DICT=737472,NW=749760;
struct Args {
    unsigned count,total,fit,op;
    unsigned start,banks,layer,src,dst,grad;
};
static void check(bool ok,const char* why){if(!ok)throw std::runtime_error(why);}
static void complete(Command b){
    [b waitUntilCompleted];
    if(b.status!=MTLCommandBufferStatusCompleted)
        throw std::runtime_error(b.error?b.error.localizedDescription.UTF8String:"Command incomplete");
}
struct Device {
    id<MTLDevice> dev;
    id<MTLCommandQueue> queue;
    id<MTLLibrary> library;
    Pipeline frames,lift,exchange,terminal,pull,moment;
    Buffer w,delta,slices,buf[2];
    Pipeline compile(NSString* name) {
        id<MTLFunction> kernel=[library newFunctionWithName:name];
        check(kernel!=nil,name.UTF8String);
        NSError* err=nil;
        Pipeline out=[dev newComputePipelineStateWithFunction:kernel error:&err];
        if(!out)throw std::runtime_error(err.localizedDescription.UTF8String);
        check(out.threadExecutionWidth==32&&out.maxTotalThreadsPerThreadgroup>=128,"SIMD extent");
        return out;
    }
    Buffer make(size_t count){
        Buffer b=[dev newBufferWithLength:count options:MTLResourceStorageModeShared];
        check(b!=nil,"Metal allocation");
        return b;
    }
    Device(){
        dev=MTLCreateSystemDefaultDevice();
        check(dev&&dev.hasUnifiedMemory,"A unified device is required");
        queue=[dev newCommandQueue];
        NSError* err=nil;
        NSString* source=[NSString stringWithContentsOfFile:@"src/theta4/atlas.metal" encoding:NSUTF8StringEncoding error:&err];
        if(!source)throw std::runtime_error(err.localizedDescription.UTF8String);
        MTLCompileOptions* options=[MTLCompileOptions new];
        options.languageVersion=MTLLanguageVersion3_1;
        options.mathMode=MTLMathModeSafe;
        options.mathFloatingPointFunctions=MTLMathFloatingPointFunctionsPrecise;
        library=[dev newLibraryWithSource:source options:options error:&err];
        if(!library)throw std::runtime_error(err.localizedDescription.UTF8String);
        frames=compile(@"frames");lift=compile(@"lift");exchange=compile(@"exchange");
        terminal=compile(@"terminal");pull=compile(@"pull");moment=compile(@"moment");
        for(unsigned j=0;j<2;j++)buf[j]=make(16*PITCH*sizeof(float));
        w=make(NW*sizeof(float));delta=make(NW*sizeof(float));slices=make(LIN*sizeof(float));
        charged=buf[0].allocatedSize+buf[1].allocatedSize+w.allocatedSize+delta.allocatedSize+slices.allocatedSize;
    }
    Command tile(unsigned slot,unsigned n,unsigned total,bool fit,bool first,bool probe){
        Command b=[queue commandBuffer];
        Encoder e=[b computeCommandEncoder];
        [e setBuffer:buf[slot] offset:0 atIndex:0];[e setBuffer:w offset:0 atIndex:1];
        [e setBuffer:slices offset:0 atIndex:2];[e setBuffer:delta offset:0 atIndex:3];
        unsigned groups=(n+7)/8;
        auto step=[&](Pipeline p,unsigned g,unsigned op=0,unsigned start=0,unsigned banks=1,
                      unsigned layer=0,unsigned src=0,unsigned dst=0,unsigned grad=0,unsigned width=128){
            Args args={n,total,unsigned(fit),op,start,banks,layer,src,dst,grad};
            [e setComputePipelineState:p];
            [e setBytes:&args length:sizeof(args) atIndex:4];
            [e dispatchThreadgroups:MTLSizeMake(g,1,1) threadsPerThreadgroup:MTLSizeMake(width,1,1)];
        };
        if(first)step(frames,LIN/256);
        for(unsigned j=0;j<2;j++){
            step(lift,groups,0,2*j,1,0,0,4);
            step(lift,groups,1,2*j+1,1,0,1,2+j);
        }
        if(probe){[e endEncoding];[b commit];return b;}
        for(unsigned k=0;k<6;k++)step(lift,groups,2,4+16*k,16,k,2+k%2,3-k%2);
        step(exchange,4*groups);
        for(unsigned k=0;k<4;k++)step(lift,groups,4,100+20*k,20,6+k,8+k,9+k);
        step(terminal,groups,0,0,1,0,0,0,0,8);
        if(fit){
            for(int k=3;k>=0;k--){
                step(exchange,4*groups,3,0,1,6+k,8+k);
                step(moment,16*20,0,100+20*k,20,6+k,8+k);
                step(pull,groups,0,100+20*k,20,6+k,0,0,13);
            }
            step(exchange,4*groups,1);
            for(int k=5;k>=0;k--){
                step(lift,groups,3,4+16*k,16,k,2+k%2,3-k%2,7-k%2);
                step(moment,16*16,0,4+16*k,16,k,5);
                step(pull,groups,0,4+16*k,16,k,0,0,6+k%2);
            }
            for(unsigned j=0;j<2;j++){
                step(exchange,4*groups,2,0,1,0,2+j,0,6+j);
                step(moment,16,0,j*2,1,0,0);
                step(moment,16,0,j*2+1,1,0,1);
            }
        }
        [e endEncoding];[b commit];
        return b;
    }
    void run(unsigned n,unsigned width,const float* x,const float* m,const uint16_t* routes,
             const uint16_t* code,const float* weights,const float* target,float* y,float* grad,
             float* hidden,int32_t* recovered,double* times,bool probe){
        check(n>0&&width%8==0&&width>=8&&width<=4096,"Invalid tile");
        bool fit=target!=nullptr;
        memcpy(w.contents,weights,NW*sizeof(float));
        if(fit)memset(delta.contents,0,NW*sizeof(float));
        Command pending[2]={nil,nil};
        unsigned start[2]={},count[2]={};
        double sec=0;
        auto retire=[&](unsigned slot){
            Command b=pending[slot];if(!b)return;
            complete(b);sec+=b.GPUEndTime-b.GPUStartTime;
            unsigned h=start[slot],l=count[slot];
            auto a=(float*)buf[slot].contents;
            if(!probe)memcpy(y+3*h,a+T+12288,l*3*sizeof(float));
            if(hidden)for(unsigned j=0;j<2;j++)memcpy(hidden+64*(h+j*n),a+(12-j)*PITCH,l*64*sizeof(float));
            if(recovered)for(unsigned j=0;j<2;j++)memcpy(recovered+(h+j*n)*64,a+(2+j)*PITCH,l*64*sizeof(int32_t));
            if(fit){
                float* dy=a+T+24576;
                cblas_sgemm(CblasRowMajor,CblasTrans,CblasNoTrans,64,3,l,1.f,a+12*PITCH,64,dy,3,1.f,grad+LIN,3);
                for(unsigned i=0;i<l;i++){
                    float* p=grad+DICT+3*code[h+i];
                    for(unsigned k=0;k<3;k++)p[k]+=.125f*dy[3*i+k];
                }
            }
            pending[slot]=nil;
        };
        if(fit)memset(grad+LIN,0,(NW-LIN)*sizeof(float));
        unsigned slot=0;
        for(unsigned h=0;h<n;h+=width,slot=1-slot)@autoreleasepool{
            retire(slot);
            unsigned l=std::min(n-h,width),ng=(l+7)/8;
            start[slot]=h;count[slot]=l;
            auto a=(float*)buf[slot].contents;
            for(unsigned j=0;j<2;j++){
                memcpy(a+j*PITCH,(j?m:x)+h*64,l*64*sizeof(float));
                memset(a+j*PITCH+l*64,0,(ng*8-l)*64*sizeof(float));
            }
            if(fit)memcpy(a+T,target+3*h,3*l*sizeof(float));
            else memset(a+T,0,3*l*sizeof(float));
            auto c=(uint16_t*)(a+T+36864);
            memcpy(c,code+h,l*sizeof(uint16_t));memset(c+l,0,(ng*8-l)*sizeof(uint16_t));
            auto r=(uint16_t*)(a+T+40960);
            memcpy(r,routes+h/8*10,ng*10*sizeof(uint16_t));
            if(fit){
                auto p=(uint16_t*)(a+T+45056);
                for(unsigned k=0;k<200;k++)p[k*513]=0;
                for(unsigned g=0;g<ng;g++)for(unsigned k=0;k<10;k++){
                    auto q=p+(k*20+r[10*g+k])*513;
                    q[++q[0]]=g;
                }
            }
            pending[slot]=tile(slot,l,n,fit,h==0,probe);
        }
        retire(slot);retire(1-slot);
        if(fit)memcpy(grad,delta.contents,LIN*sizeof(float));
        *times=sec;
    }
};
static std::mutex serial;
extern "C" uint64_t active4(){return charged.load();}
extern "C" const char* message4(){return last.c_str();}
extern "C" int atlas4(int n,int width,const float* x,const float* m,const uint16_t* routes,
                       const uint16_t* code,const float* w,const float* target,float* y,
                       float* grad,float* hidden,int32_t* recovered,double* times){
    std::lock_guard<std::mutex> g(serial);
    @autoreleasepool{
        try{
            static Device device;
            device.run(n,std::abs(width),x,m,routes,code,w,target,y,grad,hidden,recovered,times,width<0);
            return 0;
        }catch(std::exception& e){last=e.what();return 1;}
    }
}
