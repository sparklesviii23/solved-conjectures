// (c) 2026 Vlad-Andrei Pomirleanu
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#include "lifting.hpp"
#include <mutex>
#include <string>
#include <Accelerate/Accelerate.h>

using namespace tok;
namespace {
constexpr int arena=16<<20, ixOff=1<<20,outOff=2<<20,chunk=1<<18;
struct Params {u32 n,b,s,p;};
using Pipeline=id<MTLComputePipelineState>;
struct Engine {
    id<MTLDevice> device;
    id<MTLCommandQueue> queue;
    id<MTLLibrary> library;
    id<MTLBuffer> a,b;
    Pipeline bank,transition,scan,scatter,gather,split,product;
    u8 *x,*y;
    size_t high=0;
    Pipeline get(NSString* key) {
        NSError* err=nil;
        auto f=[library newFunctionWithName:key];
        if(!f) throw std::runtime_error(key.UTF8String);
        auto p=[device newComputePipelineStateWithFunction:f error:&err];
        if(!p) throw std::runtime_error(err.localizedDescription.UTF8String);
        return p;
    }
    template<class F> void launch(F f) {
        @autoreleasepool {
            id<MTLCommandBuffer> cb=[queue commandBuffer];
            id<MTLComputeCommandEncoder> e=[cb computeCommandEncoder];
            [e setBuffer:a offset:0 atIndex:0]; [e setBuffer:b offset:0 atIndex:1];
            auto run=[&](Pipeline p,u32 groups,u32 threads,Params args=Params{}) {
                [e setComputePipelineState:p];
                [e setBytes:&args length:sizeof(args) atIndex:2];
                [e dispatchThreadgroups:MTLSizeMake(groups,1,1) threadsPerThreadgroup:MTLSizeMake(threads,1,1)];
            };
            f(run);
            [e endEncoding]; [cb commit]; [cb waitUntilCompleted];
            high=std::max(high,size_t(device.currentAllocatedSize));
            if(cb.status!=MTLCommandBufferStatusCompleted)
                throw std::runtime_error(cb.error.localizedDescription.UTF8String);
        }
    }
    Engine() {
        device=MTLCreateSystemDefaultDevice();
        if(!device || !device.hasUnifiedMemory) throw std::runtime_error("Missing unified device");
        queue=[device newCommandQueue];
        NSError* err=nil;
        auto source=[NSString stringWithContentsOfFile:@"native/engine.metal" encoding:NSUTF8StringEncoding error:&err];
        if(!source) throw std::runtime_error(err.localizedDescription.UTF8String);
        MTLCompileOptions* options=[MTLCompileOptions new];
        options.languageVersion=MTLLanguageVersion3_1;
        options.mathMode=MTLMathModeSafe;
        options.mathFloatingPointFunctions=MTLMathFloatingPointFunctionsPrecise;
        library=[device newLibraryWithSource:source options:options error:&err];
        if(!library) throw std::runtime_error(err.localizedDescription.UTF8String);
        bank=get(@"contractions"); transition=get(@"transitions"); scan=get(@"scan");
        scatter=get(@"scatter"); gather=get(@"gather"); split=get(@"split64");product=get(@"product64");
        a=[device newBufferWithLength:arena options:MTLResourceStorageModeShared];
        b=[device newBufferWithLength:arena options:MTLResourceStorageModeShared];
        if(!a || !b) throw std::runtime_error("Allocation");
        x=(u8*)a.contents; y=(u8*)b.contents;
        launch([&](auto run){run(bank,8192,64);});
    }
    int starts(const u8* stream,int n,u32* positions,Germ* germs) {
        u32 age=16,total=0;
        for(int base=0;base<n;) {
            u32 take=std::min(n-base,chunk), blocks=(take+63)/64;
            if(base) std::memcpy(x,stream+base-8,8);
            else std::memset(x,0,8);
            std::memcpy(x+8,stream+base,take);
            launch([&](auto run) {
                run(transition,blocks,64,{take,blocks,0,0});
                u32 flip=0;
                for(u32 step=1;step<blocks;step*=2) {
                    run(scan,(blocks*16+127)/128,128,{take,blocks,step,flip});
                    flip^=1;
                }
                run(scatter,(blocks+63)/64,64,{take,blocks,age,flip});
            });
            u32 state=load32(y+ixOff-4),count=state>>5;
            if(total+count>u32((base+take+1)/2)) throw std::runtime_error("Scan count");
            age=state&31;
            for(u32 j=0;j<count;j++) positions[total+j]=base+load32(y+ixOff+4*j);
            base+=take;total+=count;
        }
        positions[total]=n;
        if(!germs) return int(total);
        Decimal z;
        for(u32 i=0;i<total;) {
            u32 m=std::min(8192u,total-i),begin=positions[i],bytes=positions[i+m]-begin;
            if(bytes>8192*16) throw std::runtime_error("Gather extent");
            std::memcpy(x,stream+begin,bytes);
            for(u32 k=0;k<=m;k++) store32(x+ixOff+4*k,positions[i+k]-begin);
            launch([&](auto run){run(gather,(m+63)/64,64,{m,0,0,0});});
            std::memcpy(germs+i,y+outOff,((m+63)/64)*64*sizeof(Germ));
            for(u32 k=0;k<m;k++) {
                for(u32 j=positions[i+k];j<positions[i+k+1];j++) z.append(stream[j]);
                germs[i+k].number(z);
            }
            i+=m;
        }
        return int(total);
    }
    void mm(const float* l,const float* r,float* c) {
        std::memcpy(x,l,16384); std::memcpy(x+16384,r,16384);
        launch([&](auto run){run(split,64,128);run(product,64,32);});
        std::memcpy(c,y+outOff,16384);
    }
};
std::mutex gate;
std::string info;
Engine* engine=nullptr;
template<class F> int protect(F f) {
    std::lock_guard lock(gate);
    @autoreleasepool {
        try {
            if(!engine) engine=new Engine();
            return f(*engine);
        } catch(const std::exception& e){ info=e.what();return -1; }
    }
}
}
extern "C" const char* tk_error(){return info.c_str();}
extern "C" size_t tk_active(){return engine ? engine->high : 0;}
extern "C" int tk_metal_starts(const u8* x,int n,u32* ix,Germ* germ) {
    if(n<0 || n>100000000) return -1;
    return protect([&](Engine& e){return e.starts(x,n,ix,germ);});
}
extern "C" int tk_metal_bank(i32* out) {
    return protect([&](Engine& e){std::memcpy(out,e.y,8192*4);return 0;});
}
extern "C" int tk_mm(const float* x,const float* w,float* z,int gpu) {
    if(gpu) return protect([&](Engine& e){e.mm(x,w,z);return 0;});
    cblas_sgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,64,64,64,1.f,x,64,w,64,0.f,z,64);
    return 0;
}
