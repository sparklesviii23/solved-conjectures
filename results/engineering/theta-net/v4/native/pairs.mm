// (c) 2026 Vlad-Andrei Pomirleanu
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#include <atomic>
#include <cmath>
#include <cstdint>
#include <algorithm>
#include <string>
#include <stdexcept>
#include <mutex>
extern std::atomic<uint64_t> charged;
namespace {
constexpr uint64_t BUDGET=8000000000ULL/16384*16384;
struct Shape{unsigned n,ld,ch,first,last;};
using Buf=id<MTLBuffer>;
using Pipeline=id<MTLComputePipelineState>;
struct Reservation{
    uint64_t bytes;
    Reservation(uint64_t size):bytes(size){charged+=bytes;}
    ~Reservation(){charged-=bytes;}
};
struct PairDevice{
    id<MTLDevice> dev;
    id<MTLCommandQueue> queue;
    id<MTLLibrary> library;
    Pipeline pairs,triangle,reduce,mix,scores,read;
    Pipeline compile(NSString* key){
        NSError* error=nil;
        id<MTLFunction> f=[library newFunctionWithName:key];
        auto p=[dev newComputePipelineStateWithFunction:f error:&error];
        if(!p)throw std::runtime_error(error.localizedDescription.UTF8String);
        return p;
    }
    PairDevice(){
        dev=MTLCreateSystemDefaultDevice();
        queue=[dev newCommandQueue];
        NSError* error=nil;
        NSString* code=[NSString stringWithContentsOfFile:@"src/theta4/pairs.metal" encoding:NSUTF8StringEncoding error:&error];
        if(!code)throw std::runtime_error("Pair source");
        MTLCompileOptions* options=[MTLCompileOptions new];
        options.languageVersion=MTLLanguageVersion3_1;
        options.mathMode=MTLMathModeSafe;
        options.mathFloatingPointFunctions=MTLMathFloatingPointFunctionsPrecise;
        library=[dev newLibraryWithSource:code options:options error:&error];
        if(!library)throw std::runtime_error(error.localizedDescription.UTF8String);
        pairs=compile(@"pairs4");triangle=compile(@"triangle4");
        reduce=compile(@"reduce4");mix=compile(@"mixer4");scores=compile(@"scores4");read=compile(@"read4");
    }
    int execute(unsigned n,bool dense,const float* xyz,const float* a,const float* b,const float* r,
                const float* v,float* out,uint64_t* stats){
        unsigned ld=(n+7)/8*8,ch=dense?16:8;
        uint64_t panel=uint64_t(ld)*ld*ch*4;
        MTLHeapDescriptor* desc=[MTLHeapDescriptor new];
        desc.storageMode=MTLStorageModePrivate;
        desc.size=std::min(BUDGET,(2*panel+65535)/16384*16384);
        Reservation reserve(desc.size+(3+4*ch+128)*ld*4+65536);
        id<MTLHeap> heap=[dev newHeapWithDescriptor:desc];
        if(!heap)throw std::runtime_error("Bounded heap unavailable");
        stats[0]=desc.size;stats[1]=panel;stats[2]=dev.maxBufferLength;
        Buf lhs=[heap newBufferWithLength:panel options:MTLResourceStorageModePrivate];
        Buf rhs=[heap newBufferWithLength:panel options:MTLResourceStorageModePrivate];
        stats[3]=heap.usedSize;stats[4]=lhs!=nil;stats[5]=rhs!=nil;
        if(!lhs||!rhs)return 2;
        if(!out)return 0;
        Buf info=[dev newBufferWithLength:(ld*(3+ch*2+64)+ch)*4 options:MTLResourceStorageModeShared];
        Buf edge=[dev newBufferWithLength:ld*ch*8 options:MTLResourceStorageModeShared];
        Buf ctx=[dev newBufferWithLength:ld*64*4 options:MTLResourceStorageModeShared];
        if(!info||!edge||!ctx)throw std::runtime_error("Pair descriptor memory");
        auto x=(float*)info.contents;
        memcpy(x,xyz,n*3*4);memcpy(x+3*ld,a,n*ch*4);
        memcpy(x+3*ld+ld*ch,b,n*ch*4);
        memcpy(x+3*ld+2*ld*ch,r,ch*4);
        memcpy(x+3*ld+2*ld*ch+ch,v,n*64*4);
        // Split a long cubic contraction by channels. Both complete arrays
        // remain resident until the reduction. Small orders use one encoder.
        unsigned group=(dense&&ld>4096)?2:ch;
        uint64_t duration=0;
        for(unsigned start=0;start<ch;start+=group)@autoreleasepool{
            auto cmd=[queue commandBuffer];
            auto e=[cmd computeCommandEncoder];
            Shape shape{n,ld,ch,start,start+group};
            [e setBuffer:lhs offset:0 atIndex:0];[e setBuffer:rhs offset:0 atIndex:1];
            [e setBuffer:info offset:0 atIndex:2];[e setBuffer:edge offset:0 atIndex:3];
            [e setBuffer:ctx offset:0 atIndex:4];[e setBytes:&shape length:sizeof(shape) atIndex:5];
            auto call=[&](Pipeline p,unsigned grid){
                [e setComputePipelineState:p];
                [e dispatchThreads:MTLSizeMake(grid,1,1) threadsPerThreadgroup:MTLSizeMake(128,1,1)];
            };
            if(!start)call(pairs,ld*ld);
            if(dense){
                [e setComputePipelineState:triangle];
                [e dispatchThreadgroups:MTLSizeMake(((ld/8)*(ld/8)*group+3)/4,1,1) threadsPerThreadgroup:MTLSizeMake(128,1,1)];
            }else{call(reduce,ld*ch);call(mix,ld*ld);}
            if(shape.last==ch){call(scores,ld*ld);call(read,n*64);}
            [e endEncoding];[cmd commit];[cmd waitUntilCompleted];
            if(cmd.status!=MTLCommandBufferStatusCompleted)
                throw std::runtime_error(cmd.error?cmd.error.localizedDescription.UTF8String:"Pair computation");
            duration+=uint64_t((cmd.GPUEndTime-cmd.GPUStartTime)*1.e9);
        }
        memcpy(out,ctx.contents,n*64*4);
        stats[6]=duration;
        return 0;
    }
};
static std::mutex guard;
static thread_local std::string err;
}
extern "C" const char* pair_error4(){return err.c_str();}
extern "C" int pair4(int n,int dense,const float* xyz,const float* a,const float* b,const float* r,
                     const float* v,float* out,uint64_t* stats){
    std::lock_guard<std::mutex> g(guard);
    @autoreleasepool{
        try{
            static PairDevice dev;
            return dev.execute(n,dense,xyz,a,b,r,v,out,stats);
        }catch(std::exception& e){err=e.what();return 1;}
    }
}

extern "C" int separation4(unsigned n,const float* a,const float* b,float* out){
    std::lock_guard<std::mutex> g(guard);
    @autoreleasepool{
        try{
            static id<MTLDevice> dev=MTLCreateSystemDefaultDevice();
            static id<MTLCommandQueue> queue=[dev newCommandQueue];
            static Pipeline kernel=nil;
            if(!kernel){
                NSError* error=nil;
                NSString* code=[NSString stringWithContentsOfFile:@"src/theta4/separation.metal" encoding:NSUTF8StringEncoding error:&error];
                if(!code)throw std::runtime_error("Separation source");
                MTLCompileOptions* options=[MTLCompileOptions new];
                options.languageVersion=MTLLanguageVersion3_1;
                options.mathMode=MTLMathModeSafe;
                options.mathFloatingPointFunctions=MTLMathFloatingPointFunctionsPrecise;
                auto lib=[dev newLibraryWithSource:code options:options error:&error];
                if(!lib)throw std::runtime_error(error.localizedDescription.UTF8String);
                kernel=[dev newComputePipelineStateWithFunction:[lib newFunctionWithName:@"separation4"] error:&error];
                if(!kernel)throw std::runtime_error(error.localizedDescription.UTF8String);
            }
            Reservation reservation(28*n+65536);
            Buf x=[dev newBufferWithBytes:a length:12*n options:MTLResourceStorageModeShared];
            Buf y=[dev newBufferWithBytes:b length:12*n options:MTLResourceStorageModeShared];
            Buf z=[dev newBufferWithLength:4*n options:MTLResourceStorageModeShared];
            if(!x||!y||!z)throw std::runtime_error("Distance rows");
            constexpr unsigned chunk=8192;
            for(unsigned h=0;h<n;h+=chunk)@autoreleasepool{
                auto command=[queue commandBuffer];
                auto e=[command computeCommandEncoder];
                unsigned args[2]={n,h};
                [e setComputePipelineState:kernel];
                [e setBuffer:x offset:0 atIndex:0];[e setBuffer:y offset:0 atIndex:1];[e setBuffer:z offset:0 atIndex:2];
                [e setBytes:args length:sizeof(args) atIndex:3];
                [e dispatchThreadgroups:MTLSizeMake((std::min(n-h,chunk)+31)/32,1,1) threadsPerThreadgroup:MTLSizeMake(128,1,1)];
                [e endEncoding];[command commit];[command waitUntilCompleted];
                if(command.status!=MTLCommandBufferStatusCompleted)
                    throw std::runtime_error(command.error?command.error.localizedDescription.UTF8String:"Distance contraction");
            }
            memcpy(out,z.contents,4*n);
            return 0;
        }catch(std::exception& e){err=e.what();return 1;}
    }
}
