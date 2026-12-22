// (c) 2026 Vlad-Andrei Pomirleanu
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#include <atomic>
#include <string>
#include <algorithm>
#include <cmath>
#include <cstring>
#include <stdexcept>
#include <mutex>
#include <cstdint>

namespace {
using Buffer=id<MTLBuffer>;
using Encoder=id<MTLComputeCommandEncoder>;
using Command=id<MTLCommandBuffer>;
using Pipeline=id<MTLComputePipelineState>;
std::atomic<uint64_t> charged{0};
static thread_local std::string last;
constexpr unsigned P=262144,MAX_BLOCKS=183,MAX_WORDS=4096*MAX_BLOCKS;
struct Args{
    unsigned count,blocks,fast,op,source,dest,bank,groups,reduce,other;
    float scale;
};
void expect(bool ok,const char* why){if(!ok)throw std::runtime_error(why);}
struct Device {
    id<MTLDevice> dev;
    id<MTLCommandQueue> queue;
    id<MTLLibrary> library;
    Pipeline prepare,multiply,combine,adjoint,moment,convert;
    Buffer w,delta,slices,buf[2],grid;
    Pipeline pipeline(NSString* name){
        id<MTLFunction> fn=[library newFunctionWithName:name];
        expect(fn!=nil,name.UTF8String);
        NSError* err=nil;
        Pipeline out=[dev newComputePipelineStateWithFunction:fn error:&err];
        if(!out)throw std::runtime_error(err.localizedDescription.UTF8String);
        expect(out.threadExecutionWidth==32&&out.maxTotalThreadsPerThreadgroup>=128,"SIMD extent");
        return out;
    }
    Buffer make(size_t count){
        Buffer b=[dev newBufferWithLength:count options:MTLResourceStorageModeShared];
        expect(b!=nil,"Metal allocation");
        charged+=b.allocatedSize;
        return b;
    }
    Device(){
        dev=MTLCreateSystemDefaultDevice();
        expect(dev&&dev.hasUnifiedMemory,"A unified device is required");
        queue=[dev newCommandQueue];
        NSError* err=nil;
        NSString* source=[NSString stringWithContentsOfFile:@"src/schur/coupling.metal" encoding:NSUTF8StringEncoding error:&err];
        if(!source)throw std::runtime_error(err.localizedDescription.UTF8String);
        MTLCompileOptions* options=[MTLCompileOptions new];
        options.languageVersion=MTLLanguageVersion3_1;
        options.mathMode=MTLMathModeSafe;
        options.mathFloatingPointFunctions=MTLMathFloatingPointFunctionsPrecise;
        library=[dev newLibraryWithSource:source options:options error:&err];
        if(!library)throw std::runtime_error(err.localizedDescription.UTF8String);
        prepare=pipeline(@"prepare");multiply=pipeline(@"multiply");combine=pipeline(@"combine");
        adjoint=pipeline(@"adjoint");moment=pipeline(@"moment");convert=pipeline(@"convert_grid");
        for(unsigned j=0;j<2;j++)buf[j]=make(44*P*4);
        w=make(MAX_WORDS*4);delta=make(MAX_WORDS*4);slices=make(MAX_WORDS*4);grid=make(MAX_WORDS*8);
    }

    Command tile(unsigned slot,unsigned n,unsigned blocks,bool fast,bool fit,bool first,bool final,bool probe,bool cached){
        Command b=[queue commandBuffer];
        Encoder e=[b computeCommandEncoder];
        [e setBuffer:buf[slot] offset:0 atIndex:0];[e setBuffer:w offset:0 atIndex:1];
        [e setBuffer:slices offset:0 atIndex:2];[e setBuffer:grid offset:0 atIndex:3];[e setBuffer:delta offset:0 atIndex:4];
        unsigned rows=(n+7)/8;
        auto send=[&](Pipeline p,unsigned g,unsigned op=0,unsigned src=0,unsigned dst=0,
                      unsigned start=0,unsigned count=1,unsigned reduce=1,unsigned other=0,float scale=1.f){
            Args args={n,blocks,unsigned(fast),op,src,dst,start,count,reduce,other,scale};
            [e setComputePipelineState:p];[e setBytes:&args length:sizeof(args) atIndex:5];
            [e dispatchThreadgroups:MTLSizeMake(g,1,1) threadsPerThreadgroup:MTLSizeMake(128,1,1)];
        };
        auto mul=[&](unsigned op,unsigned src,unsigned dst,unsigned base,unsigned copies=1,unsigned reduce=1,unsigned other=0){
            send(multiply,rows*copies,op,src,dst,base,copies,reduce,other,1.f/std::sqrt(float(reduce)));
        };
        auto mom=[&](unsigned op,unsigned x,unsigned y,unsigned base,unsigned copies=1){
            send(moment,16*copies,op,x,y,base,copies);
        };
        auto pull=[&](unsigned op,unsigned src,unsigned dst,unsigned base,unsigned copies=1,unsigned reduce=1){
            send(adjoint,rows*copies,op,src,dst,base,copies,reduce);
        };
        auto join=[&](unsigned op,unsigned src=0,unsigned dst=0,float scale=1.f){
            send(combine,4*rows,op,src,dst,0,1,1,0,scale);
        };
        unsigned head=(blocks-173)/2,last_block=blocks-1;
        if(first&&!cached)send(prepare,blocks*16);
        for(unsigned j=0;j<2;j++){
            mul(0,0,15,2*j);mul(1,1+j,3+j,2*j+1);
        }
        if(!probe){
            for(unsigned k=0;k<6;k++){
                mul(2,3+k%2,16,4+28*k,14);mul(3,16,4-k%2,18+28*k,1,14,1-k%2);
            }
            join(0);
            mul(2,5,16,172,head);mul(5,16,6,172+head,1,head);mul(0,6,7,last_block);
            if(fit){
                mom(0,6,10,last_block);
                pull(0,10,11,last_block);
                join(1,0,0,1.f/std::sqrt(float(head)));
                mom(1,16,13,172+head,head);
                pull(2,13,30,172+head,head);
                mom(2,5,30,172,head);
                pull(1,30,11,172,1,head);
                join(2);
                for(int k=5;k>=0;k--){
                    mul(2,3+k%2,16,4+28*k,14);
                    mul(4,16,4-k%2,18+28*k,1,14,1-k%2);
                    mom(1,16,13,18+28*k,14);
                    pull(2,13,30,18+28*k,14);
                    mom(2,14,30,4+28*k,14);
                    pull(1,30,8+k%2,4+28*k,1,14);
                }
                for(unsigned j=0;j<2;j++){
                    join(3,3+j,8+j);
                    mom(0,0,13,2*j);mom(0,1+j,13,2*j+1);
                }
                if(final&&!fast)send(convert,blocks*32);
            }
        }
        [e endEncoding];[b commit];
        return b;
    }
    bool ready=false,last_fast=false;
    unsigned previous_blocks=0;
    void run(unsigned n,unsigned width,unsigned blocks,bool fast,const float* x,const float* m,
             const float* t,const float* coeff,const float* dy,float* y,float* dw,int32_t* words,
             double* clock,bool probe){
        expect(n>=16&&width>=8&&width%8==0&&width<=4096,"Invalid tile");
        expect(blocks==181||blocks==183,"Invalid projection size");
        unsigned count=blocks*4096;size_t bytes=count*4;
        bool fit=dy!=nullptr;
        bool cached=ready&&last_fast==fast&&previous_blocks==blocks&&!memcmp(w.contents,coeff,bytes);
        if(!cached)memcpy(w.contents,coeff,bytes);
        ready=false;
        if(fit)memset(fast?delta.contents:grid.contents,0,fast?bytes:bytes*2);
        Command pending[2]={nil,nil};unsigned start[2]={},extent[2]={};
        double sec=0;
        auto retire=[&](unsigned j){
            Command c=pending[j];if(!c)return;
            [c waitUntilCompleted];
            if(c.status!=MTLCommandBufferStatusCompleted)
                throw std::runtime_error(c.error?c.error.localizedDescription.UTF8String:"Command incomplete");
            sec+=c.GPUEndTime-c.GPUStartTime;
            unsigned h=start[j],l=extent[j];auto a=(float*)buf[j].contents;
            if(y&&!probe)memcpy(y+64*h,a+7*P,l*64*4);
            if(words)for(int col=0;col<2;col++)memcpy(words+(col*n+h)*64,a+(3+col)*P,l*64*4);
            pending[j]=nil;
        };
        unsigned slot=0;
        for(unsigned h=0;h<n;h+=width,slot=1-slot)@autoreleasepool{
            retire(slot);
            unsigned l=std::min(n-h,width),ng=(l+7)/8;
            start[slot]=h;extent[slot]=l;
            auto a=(float*)buf[slot].contents;
            auto put=[&](unsigned j,const float* src){
                memcpy(a+j*P,src+h*64,l*64*4);
                memset(a+j*P+l*64,0,(ng*8-l)*64*4);
            };
            put(0,x);put(1,m);put(2,t);if(fit)put(10,dy);
            pending[slot]=tile(slot,l,blocks,fast,fit,h==0,h+l==n,probe,cached);
        }
        retire(slot);retire(1-slot);
        if(fit)memcpy(dw,delta.contents,bytes);
        ready=true;previous_blocks=blocks;last_fast=fast;*clock=sec;
    }
};
std::mutex serial;
}
extern "C" uint64_t reserved_bytes(){return charged.load();}
extern "C" const char* message(){return last.c_str();}
extern "C" int coupled(int n,int width,int blocks,int fast,const float* x,const float* a,const float* t,
         const float* w,const float* dy,float* y,float* grad,int32_t* words,double* seconds){
    std::lock_guard<std::mutex> g(serial);
    @autoreleasepool{
        try{
            static Device device;
            device.run(n,std::abs(width),blocks,bool(fast),x,a,t,w,dy,y,grad,words,seconds,width<0);
            return 0;
        }catch(std::exception& e){last=e.what();return 1;}
    }
}

extern "C" int reserve_pair(int n,int depth,int bytes,uint64_t* stats){
    using U=uint64_t;
    constexpr U ceiling=8000000000ULL/16384*16384;
    if(n<=0||n>16384||depth<2||depth>4||(bytes!=2&&bytes!=4))return -1;
    std::lock_guard<std::mutex> g(serial);
    @autoreleasepool{
        auto dev=MTLCreateSystemDefaultDevice();
        MTLHeapDescriptor* shape=[MTLHeapDescriptor new];
        shape.storageMode=MTLStorageModePrivate;shape.size=ceiling;
        charged+=ceiling;
        id<MTLHeap> arena=[dev newHeapWithDescriptor:shape];
        if(!arena){charged-=ceiling;return -2;}
        U ld=((n+7)/8)*8;
        U plane=ld*ld*32*bytes,rows=ld*128*32*8*bytes;
        Buffer buffers[5]={nil,nil,nil,nil,nil};
        int ok=0;
        for(int j=0;j<=depth;j++){
            buffers[j]=[arena newBufferWithLength:j==0?rows:plane options:MTLResourceStorageModePrivate];
            if(!buffers[j])break;
            ok++;
        }
        stats[0]=ceiling;stats[1]=plane;stats[2]=rows;stats[3]=ok;
        stats[4]=arena.usedSize;stats[5]=dev.maxBufferLength;
        for(int j=0;j<=depth;j++)buffers[j]=nil;
        arena=nil;
        charged-=ceiling;
        return ok==depth+1?0:1;
    }
}
