// (c) 2026 Vlad-Andrei Pomirleanu
// Each application owns exactly two reusable arenas. Only the finite witness spools words.
#define ACCELERATE_NEW_LAPACK
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#include "../src/theta3/synthetic.h"
#include "../src/theta3/fiber.h"
#include "../src/theta3/reference.h"
#include "ane.h"
#include "spectrum.h"
#include <sys/resource.h>
#include <mach/mach_time.h>
#include <chrono>
#include <array>
#include <vector>
#include <atomic>
#include <string>
#include <iostream>
#include <stdexcept>
#include <mutex>
#include <memory>
#include <cstdio>
#include <cerrno>
#include <unistd.h>
extern "C" int pivots(int,int,int,const float*,int*,float*);
extern "C" int schoenberg(int,double*,double*);
extern "C" const char* section_owner(){return "(c) 2026 Vlad-Andrei Pomirleanu";}

using Buffer=id<MTLBuffer>;
using Encoder=id<MTLComputeCommandEncoder>;
using Command=id<MTLCommandBuffer>;
using Pipeline=id<MTLComputePipelineState>;
static std::atomic<uint64_t> charged{0};
static thread_local std::string last;
static double now3(){
    static const double f=[](){mach_timebase_info_data_t t;mach_timebase_info(&t);return 1.e-9*t.numer/t.denom;}();
    return mach_absolute_time()*f;
}
static void check3(bool ok,const char* why){if(!ok)throw std::runtime_error(why);}
static void status3(Command b){
    [b waitUntilCompleted];
    if(b.status!=MTLCommandBufferStatusCompleted)
        throw std::runtime_error(b.error?b.error.localizedDescription.UTF8String:"Command incomplete");
}
static NSString* text3(NSString* file) {
    NSError* err=nil;
    NSString* s=[NSString stringWithContentsOfFile:file encoding:NSUTF8StringEncoding error:&err];
    if(!s)throw std::runtime_error(err.localizedDescription.UTF8String);
    return s;
}
static unsigned morton3(float x,float y,float z) {
    auto expand=[](float v){
        int k=std::min(3,std::max(0,int(v*.25f+2.f)));
        return (k&1)|((k&2)<<2);
    };
    return expand(x)|(expand(y)<<1)|(expand(z)<<2);
}
struct Runtime3 {
    id<MTLDevice> dev;
    id<MTLCommandQueue> queue;
    id<MTLLibrary> library;
    Pipeline boundary,section,weights,isometry,end,headpull,headweights,adjoint,combine,fields;
    Pipeline compile(NSString* name) {
        id<MTLFunction> kernel=[library newFunctionWithName:name];
        check3(kernel!=nil,name.UTF8String);
        NSError* err=nil;
        Pipeline out=[dev newComputePipelineStateWithFunction:kernel error:&err];
        if(!out)throw std::runtime_error(err.localizedDescription.UTF8String);
        check3(out.threadExecutionWidth==32&&out.maxTotalThreadsPerThreadgroup>=128,"SIMD extent");
        return out;
    }
    Runtime3(){
        dev=MTLCreateSystemDefaultDevice();
        check3(dev&&dev.hasUnifiedMemory,"A unified device is required");
        queue=[dev newCommandQueue];
        NSString* root=@"src/theta3";
        NSString* source=text3([root stringByAppendingPathComponent:@"section.metal"]);
        for(NSString* path in @[@"germ.h",@"fiber.h",@"reference.h"]){
            NSString* code=[text3([root stringByAppendingPathComponent:path]) stringByReplacingOccurrencesOfString:@"#pragma once" withString:@""];
            source=[source stringByReplacingOccurrencesOfString:[NSString stringWithFormat:@"#include \"%@\"",path] withString:code];
        }
        MTLCompileOptions* options=[MTLCompileOptions new];
        options.languageVersion=MTLLanguageVersion3_1;
        options.mathMode=MTLMathModeSafe;
        options.mathFloatingPointFunctions=MTLMathFloatingPointFunctionsPrecise;
        NSError* err=nil;
        library=[dev newLibraryWithSource:source options:options error:&err];
        if(!library)throw std::runtime_error(err.localizedDescription.UTF8String);
        boundary=compile(@"boundary3");section=compile(@"section3");weights=compile(@"weights3");
        isometry=compile(@"isometry3");end=compile(@"end3");headpull=compile(@"head_pull3");
        headweights=compile(@"head_weights3");adjoint=compile(@"inverse_vjp3");
        combine=compile(@"combine3");fields=compile(@"fields3");
    }
};
static Runtime3& runtime3(){static Runtime3 rt;return rt;}
struct Stats3 {
    double elapsed,gpu,cpu,overlap,ane,ane_overlap,prepare,device,resource,arena,passes,preferred,allocations,planned,triple,spectra,trace_loss,below;
};
struct Timeline3 {
    double start=0,end=0;
    void append(Command c){
        if(!start)start=c.GPUStartTime;
        end=c.GPUEndTime;
    }
};
class Sweep3 {
    Runtime3& rt;
    Chart base;
    int n,tile,count;
    bool fit,reference,ribbon,ready=false;
    Buffer germ,codes,chart,cross,weight,halo,tri,xyz,loss,target,grad,slices,context,audit,arena[2],lift[2];
    size_t units=0,bytes=0,allocated=0,initial_gpu=0,arena_bytes=0;
    Pointwise point;
    Spectrum3 diagnostic;
    double prep=0;
    float radial[64]={};
    FILE* tape=nullptr;
    char name[96]=".work/tmp/sections.XXXXXX";
    std::vector<std::array<double,2>> intervals;
    std::vector<std::array<double,2>> graphics;
    Buffer reserve(size_t length,bool visible=true){
        const auto size=(length+16383)&~size_t(16383);
        struct rusage usage;getrusage(RUSAGE_SELF,&usage);
        check3(charged.load()+size+uint64_t(usage.ru_maxrss)<8950000000ULL,"Bounded allocation would exceed limit");
        Buffer b=[rt.dev newBufferWithLength:std::max(size_t(16),length)
             options:visible?MTLResourceStorageModeShared:MTLResourceStorageModePrivate];
        check3(b!=nil,"Metal allocation");
        bytes+=b.length;allocated+=b.allocatedSize;
        charged+=b.allocatedSize;units++;
        return b;
    }
    void run(Encoder enc,Pipeline kernel,int groups,int size=128){
        [enc setComputePipelineState:kernel];
        [enc dispatchThreadgroups:MTLSizeMake(groups,1,1) threadsPerThreadgroup:MTLSizeMake(size,1,1)];
    }
    void bind(Encoder e,int p,Buffer x,size_t offset=0){
        [e setBuffer:x offset:offset atIndex:p];
    }
    void params(Encoder e,int pos,int t){
        bind(e,pos,chart,size_t(t)*256);
    }
    void common(Encoder e,int t){
        bind(e,0,germ);bind(e,1,codes);params(e,2,t);
        bind(e,3,cross);bind(e,4,weight);bind(e,5,halo);bind(e,6,tri);
        bind(e,7,arena[t&1]);bind(e,8,arena[t&1],size_t(tile)*512*4);
    }
    int rows(int t){return std::min(tile,n-t*tile);}
    void panel(Encoder e,int t,int side){
        Buffer store=arena[t&1];
        size_t pitch=tile*64*4;
        auto at=[&](int arg,int part){bind(e,arg,store,(8+part)*pitch);};
        common(e,t);
        int r=rows(t),u=(r+7)/8;
        if(!side) {
            run(e,rt.boundary,r);
            return;
        }
        bind(e,9,context,size_t(t)*tile*4);
        bind(e,10,lift[t&1]);
        run(e,rt.section,r);
        for(int p=0;p<2;p++) {
            at(0,p);bind(e,1,slices,8192*p);at(2,p+1);params(e,3,t);
            run(e,rt.isometry,u);
        }
        at(0,1);at(1,2);bind(e,2,weight);bind(e,3,germ);bind(e,4,xyz);params(e,5,t);
        at(6,3);at(7,7);at(8,5);bind(e,9,loss);bind(e,10,target);
        run(e,rt.end,r,32);
        if(!fit)return;
        at(0,5);at(1,7);bind(e,2,weight);at(3,1);at(4,4);at(5,6);params(e,6,t);
        run(e,rt.headpull,u);
        at(0,0);at(1,1);at(2,3);at(3,4);at(4,5);at(5,7);bind(e,6,grad);params(e,7,t);
        run(e,rt.headweights,320,32);
        common(e,t);at(9,6);at(10,0);
        run(e,rt.adjoint,u);
        at(0,0);bind(e,1,grad);params(e,2,t);
        run(e,rt.combine,(METRIC3+127)/128);
    }
    // Per-leaf summaries depend only on absolute indices, independent of arena width.
    void morton(int begin,int end){
        const Germ* g=(const Germ*)germ.contents;
        float* v=(float*)context.contents;
        const int stop=(end+63)/64;
        const int blocks=(stop-begin/64+15)/16;
        dispatch_apply(blocks,dispatch_get_global_queue(QOS_CLASS_USER_INITIATED,0),^(size_t p) {
            int k=begin/64+16*p;
            for(int j=k;j<std::min(stop,k+16);j++){
                float* x=v+64*j;
                for(int l=0;l<64;l++) x[l]=radial[l];
                for(int i=64*j;i<std::min(64*j+64,n);i++){
                    unsigned b=morton3(g[i].x[0],g[i].x[1],g[i].x[2]);
                    x[b]+=.00390625f;
                    x[(i&63)]+=(g[i].symbol-1.5f)*.0009765625f;
                }
            }
        });
    }
    bool observe(int begin,int end){
        morton(begin,end);
        for(int p=begin;p<end;p+=tile)
            if(!diagnostic.apply((Germ*)germ.contents,p,std::min(p+tile,end)))return false;
        return true;
    }
    void markers(unsigned long long seed){
        // Pivoted Schur complement on sampled descriptors, followed by a small signed spectrum.
        float x[128*16],f[128*8];
        int ids[8];
        for(int i=0;i<128;i++)for(int j=0;j<16;j++)
            x[16*i+j]=float(int(key3(seed+j,i)&1023)-512)*(1.f/512.f);
        check3(pivots(128,16,8,x,ids,f)==0,"Pivot selection");
        for(int j=0;j<8;j++)base.pivot[j]=int((2LL*ids[j]+1)*n/256);
        double matrix[64],eig[8];
        for(int i=0;i<8;i++)for(int j=0;j<8;j++){
            double d=0;
            for(int p=0;p<16;p++){
                double v=x[16*ids[i]+p]-x[16*ids[j]+p];d+=v*v;
            }
            matrix[i*8+j]=std::sqrt(d);
        }
        check3(schoenberg(8,matrix,eig)==0,"Cross spectrum");
        for(int k=0;k<64;k++)radial[k]=float(matrix[k]*matrix[k]*eig[k/8]/128.);
    }
public:
    Sweep3(int size,int rank,int width,int train,bool ref,bool chain):
        rt(runtime3()),n(size),tile(width),fit(train),reference(ref),ribbon(chain) {
        check3(n>=256 && n<=10485760 && (rank==64||rank==16),"Invalid chart");
        check3(tile>=64&&tile<=4096&&tile%64==0,"Leaf cut");
        check3(!ref||n<=8255,"Reference bound");
        check3(n<=1048576||(!train&&rank==16),"Large order envelope");
        check3(!train||rank==64,"Training lattice");
        check3(!chain||n<=131072,"Ribbon order");
        check3(charged==0,"Only one arena pair may be live");
        count=(n+tile-1)/tile;
        intervals.resize(count);graphics.resize(count);
        initial_gpu=rt.dev.currentAllocatedSize;
        chart3(base,n,tile,rank,train);base.reference=ref;base.ribbon=chain;
        try {
            germ=reserve(size_t(n)*sizeof(Germ));
            codes=reserve(size_t(n)*4*rank);
            chart=reserve(size_t(count)*256);
            cross=reserve(4096);
            weight=reserve(TOTAL3*sizeof(float));
            slices=reserve(16384*sizeof(uint16_t),false);
            halo=reserve(size_t(n)*(rank==16?258:512),false);
            tri=reserve(size_t(n)*32,false);
            xyz=reserve(size_t(n)*3*4);
            loss=reserve(train?n*4:16);
            target=reserve(train?n*12:16);
            grad=reserve(2*TOTAL3*4);
            context=reserve(size_t((n+63)/64)*256);
            for(int k=0;k<2;k++){
                // 16 MiB per full tile, including the terminal, readout and all derivative workspaces.
                arena[k]=reserve(size_t(tile)*1024*4);
                lift[k]=reserve(size_t(tile)*16*4);
                arena_bytes+=arena[k].length;
                memset(arena[k].contents,0,arena[k].length);
            }
            if(ref){
                int fd=mkstemp(name);
                check3(fd>=0,"Slab spool");
                unlink(name);tape=fdopen(fd,"w+b");
                check3(tape!=nullptr,"Slab stream");
                const char credit[64]="(c) 2026 Vlad-Andrei Pomirleanu";
                check3(fwrite(credit,1,64,tape)==64,"Slab heading");
                audit=reserve(size_t(tile)*16*46*4);
            }
            check3(allocated<4950000000ULL,"Device budget");
        }catch(...){charged-=allocated;throw;}
    }
    ~Sweep3(){if(tape)fclose(tape);charged-=allocated;}
    void init_ane(){
        check3(!fit && !reference && tile==4096,"Inference lift only");
        point.open(@"native/section.mlmodel",(float*)lift[0].contents,(float*)lift[1].contents,tile);
    }
    void prepare(unsigned long long seed,const float* pos,const uint8_t* symbol,const int* mate) {
        double begin=now3();
        markers(seed);
        auto g=(Germ*)germ.contents;
        auto q=(i8*)codes.contents;
        const Chart m=base;
        check3(!ribbon || (pos&&symbol&&mate),"Ribbon fields");
        dispatch_apply((n+255)/256,dispatch_get_global_queue(QOS_CLASS_USER_INITIATED,0),^(size_t b){
            for(int i=256*b;i<std::min(int(b+1)*256,n);i++){
                germ3(i,g,m,seed);
                modes3(i,g,q,m,seed);
                if(ribbon) {
                    for(int j=0;j<3;j++)g[i].x[j]=pos[i*3+j];
                    g[i].symbol=symbol[i];g[i].state=mate[i]>=0?0:255;
                    int ids[4]={i-1,i+1,mate[i],-1};
                    if(mate[i]>=0 && i+1<n && mate[i+1]>=0 && mate[mate[i+1]]==i+1)ids[3]=mate[i+1];
                    std::sort(ids,ids+4);
                    int p=0;
                    for(int j=0;j<4;j++)if(ids[j]>=0&&ids[j]<n&&ids[j]!=i&&(!j||ids[j]!=ids[j-1]))g[i].nbr[p++]=ids[j];
                    while(p<4)g[i].nbr[p++]=-1;
                }
            }
        });
        if(ribbon) {
            // Complete the involution with the two contour edges and the chosen chord only.
            for(int i=0;i<n;i++){
                int p=0;
                for(int j:g[i].nbr)if(j>=0 && (gap3(i,j)==1 || mate[i]==j))g[i].nbr[p++]=j;
                while(p<4)g[i].nbr[p++]=-1;
            }
            for(int i=0;i<n;i++) {
                g[i].flags=0;
                for(int r=0;r<4;r++){
                    int j=g[i].nbr[r];g[i].reverse[r]=255;
                    if(j>=0)for(int k=0;k<4;k++)if(g[j].nbr[k]==i)g[i].reverse[r]=k;
                    check3(j<0||g[i].reverse[r]<4,"Broken ribbon involution");
                }
                for(int s=0;s<16;s++)if(mate[i]>=0&&column3(i,s,g,m)==mate[i])g[i].flags|=1u<<(2*s);
            }
        }
        auto p=(float*)cross.contents;
        for(int i=0;i<8;i++)for(int j=0;j<8;j++)for(int k=0;k<16;k++)
            p[(i*8+j)*16+k]=float(chi3(g[m.pivot[i]],g[m.pivot[j]],k%8));
        for(int i=0;i<count;i++){
            Chart a=base;a.origin=i*tile;a.side=i%2;a.blocks=(rows(i)+7)/8;
            memcpy((char*)chart.contents+i*256,&a,sizeof(a));
        }
        prep=now3()-begin;ready=true;
    }
    void run_one(const float* w,const float* y,float* pred,float* derivative,double* value,bool ane,Stats3& st) {
        check3(ready && w&&pred,"Missing stream data");
        check3(!ane||(!fit&&point.model),"Pointwise mode");
        check3(!fit||(y&&derivative&&value),"Missing supervised endpoints");
        const double start=now3();
        st={};st.prepare=prep;diagnostic.clear();
        const size_t snapshot=units;
        memcpy(weight.contents,w,TOTAL3*sizeof(float));
        if(fit)memcpy(target.contents,y,n*12);
        memset(grad.contents,0,grad.length);
        for(int i=0;i<count;i++)((Chart*)((char*)chart.contents+i*256))->ane=ane;
        double firstcpu=0,lastcpu=0;
        auto account=[&](Command cmd){
            status3(cmd);
            double a=cmd.GPUStartTime,b=cmd.GPUEndTime;
            st.gpu+=std::max(0.,b-a);
            st.overlap+=std::max(0.,std::min(b,lastcpu)-std::max(a,firstcpu));
        };
        // One command buffer per bounded batch, one set of typed resources for the whole sweep.
        int batch=reference?1:32;
        for(int t=0;t<count;t+=batch)@autoreleasepool {
            Command cmd=[rt.queue commandBuffer];
            Encoder e=[cmd computeCommandEncoder];
            if(t==0) {
                bind(e,0,weight);bind(e,1,slices);run(e,rt.weights,32);
            }
            int stop=std::min(count,t+batch);
            for(int j=t;j<stop;j++)panel(e,j,0);
            [e endEncoding];[cmd commit];
            if(!ane) {
                firstcpu=now3();
                check3(observe(t*tile,std::min(n,stop*tile)),"Local metric spectrum");
                lastcpu=now3();
                st.cpu+=lastcpu-firstcpu;
            }
            account(cmd);
            if(reference){
                size_t size=rows(t)*512*4;
                check3(!fseeko(tape,64+off_t(t)*tile*512*4,SEEK_SET),"Seek slab");
                check3(fwrite(arena[t%2].contents,1,size,tape)==size,"Write slab");
            }
        }
        // A generator for the next leaf can execute concurrently with the current GPU chart.
        if(ane) {
            Command prev=nil;
            dispatch_group_t work=dispatch_group_create();
            dispatch_queue_t pool=dispatch_get_global_queue(QOS_CLASS_USER_INITIATED,0);
            struct CPUJob { Sweep3* stream;int start,end;double a,b;bool success; };
            CPUJob job{this,0,0,0,0,false};
            auto body=[](void* data){
                auto& v=*static_cast<CPUJob*>(data);
                v.a=now3();
                v.success=v.stream->observe(v.start,v.end);
                v.b=now3();
            };
            for(int t=0;t<count;t++)@autoreleasepool{
                job.start=t*tile;job.end=std::min(n,(t+1)*tile);
                dispatch_group_async_f(work,pool,&job,body);
                double a=now3();
                try{point.apply(t%2,(Germ*)germ.contents+size_t(t)*tile,rows(t),tile);}
                catch(...){dispatch_group_wait(work,DISPATCH_TIME_FOREVER);throw;}
                double b=now3();
                dispatch_group_wait(work,DISPATCH_TIME_FOREVER);
                check3(job.success,"Pointwise metric spectrum");
                firstcpu=job.a;lastcpu=job.b;st.cpu+=lastcpu-firstcpu;
                st.ane+=b-a;
                if(prev){
                    account(prev);graphics[t-1]={prev.GPUStartTime,prev.GPUEndTime};
                    st.ane_overlap+=std::max(0.,std::min(b,prev.GPUEndTime)-std::max(a,prev.GPUStartTime));
                    st.triple+=std::max(0.,std::min({b,lastcpu,prev.GPUEndTime})-std::max({a,firstcpu,prev.GPUStartTime}));
                }
                Command cmd=[rt.queue commandBuffer];
                Encoder e=[cmd computeCommandEncoder];
                panel(e,t,1);[e endEncoding];[cmd commit];prev=cmd;
            }
            if(prev){firstcpu=lastcpu=0;account(prev);}
        }else{
            for(int t=0;t<count;t+=batch)@autoreleasepool{
                if(reference){
                    size_t size=rows(t)*512*4;
                    check3(!fseeko(tape,64+off_t(t)*tile*512*4,SEEK_SET),"Seek stored slab");
                    check3(fread(arena[t%2].contents,1,size,tape)==size,"Load stored slab");
                }
                Command cmd=[rt.queue commandBuffer];
                Encoder e=[cmd computeCommandEncoder];
                int stop=std::min(count,t+batch);
                for(int j=t;j<stop;j++){
                    // The single partial leaf is zero-padded only inside this allocation.
                    if(fit && (rows(j)&7)){
                        [e endEncoding];
                        id<MTLBlitCommandEncoder> blit=[cmd blitCommandEncoder];
                        for(int part:{0,5}){
                            size_t offset=((8+part)*tile+rows(j))*64*4;
                            [blit fillBuffer:arena[j&1] range:NSMakeRange(offset,(8-(rows(j)&7))*64*4) value:0];
                        }
                        [blit endEncoding];e=[cmd computeCommandEncoder];
                    }
                    panel(e,j,1);
                }
                [e endEncoding];[cmd commit];account(cmd);
            }
        }
        memcpy(pred,xyz.contents,n*12);
        if(fit){
            memcpy(derivative,grad.contents,TOTAL3*4);
            const float* p=(const float*)loss.contents;
            double v=0.;for(int i=0;i<n;++i)v+=p[i];*value=v;
        }
        st.elapsed=now3()-start;
        st.device=allocated;st.resource=rt.dev.currentAllocatedSize;
        st.arena=arena_bytes;st.passes=2*count;st.preferred=ane?int(point.preferred):0;
        st.allocations=units-snapshot;
        st.spectra=diagnostic.samples;st.trace_loss=diagnostic.trace_error;st.below=diagnostic.negative;
        check3(diagnostic.samples==count,"Missed metric sample");
        st.planned=bytes;
    }
    void descriptor(float* z) {
        check3(ready && z,"Descriptor");
        auto g=(Germ*)germ.contents;
        auto q=(i8*)codes.contents;
        int r=base.rank;
        for(int k=0;k<64;k++) {
            int i=int((2LL*k+1)*n/128),j=base.pivot[k%8];
            auto e=pullback3(i,j,k%8,g,base);
            float* site=z+48*k;
            for(int t=0;t<28;t++)site[t]=e.f[t];
            for(int s=0;s<16;s++) {
                int total=0;
                for(int l=0;l<r;l++)total+=int(q[(4*i+s/4)*r+l])*int(q[(4*j+s%4)*r+l]);
                site[28+s]=total*(scale3(g[i].scale)*scale3(g[j].scale));
            }
            site[44]=g[i].x[0]*.125f;
            site[45]=g[i].x[1]*.125f;
            site[46]=g[i].x[2]*.125f;
            site[47]=float(g[i].symbol)*.25f;
        }
    }
    void basis(int* pivot,float* row) {
        check3(n==1024 && ready && reference && pivot && row,"Finite basis");
        for(int k=0;k<8;k++)pivot[k]=base.pivot[k]/8;
        memcpy(row,radial,64*sizeof(float));
    }
    void observations(float* x,float* v) {
        check3(n<=4096 && x && v && reference,"Finite cross");
        const auto g=(const Germ*)germ.contents;
        for(int i=0;i<n;i++)memcpy(x+3*i,g[i].x,12);
        memcpy(v,context.contents,4*64*((n+63)/64));
    }
    void dump(int t,float* fields,void* raw,void* mode,void* layout) {
        check3(ready&&reference&&t>=0&&t<count&&fields&&raw&&mode&&layout,"Slab index");
        Command cmd=[rt.queue commandBuffer];Encoder e=[cmd computeCommandEncoder];
        bind(e,0,germ);bind(e,1,codes);params(e,2,t);bind(e,3,audit);
        run(e,rt.fields,(rows(t)*16+127)/128);
        [e endEncoding];[cmd commit];status3(cmd);
        auto g=(const Germ*)germ.contents;
        for(int i=t*tile;i<t*tile+rows(t);i++)for(int s=0;s<16;s++){
            Edge3 a=pullback3(i,column3(i,s,g,base),s,g,base);
            Edge3 b=original3(i,s,g,base);
            check3(memcmp(&a,&b,sizeof(Edge3))==0,"Host materialized field discrepancy");
        }
        memcpy(fields,audit.contents,rows(t)*16*46*4);
        memcpy(raw,(Germ*)germ.contents+t*tile,rows(t)*sizeof(Germ));
        memcpy(mode,(i8*)codes.contents+t*tile*4*base.rank,rows(t)*4*base.rank);
        memcpy(layout,(char*)chart.contents+t*256,sizeof(Chart));
    }
};
extern "C" const char* section_error(){return last.c_str();}
extern "C" uint64_t section_cost(){return charged.load();}
extern "C" void* section_open(int n,int rank,int tile,int fit,int ref,int ribbon){
    @autoreleasepool {
        try{return new Sweep3(n,rank,tile,fit,ref,ribbon);}
        catch(const std::exception& e){last=e.what();return nullptr;}
    }
}
extern "C" int section_lift(void* v){
    @autoreleasepool{
        try{((Sweep3*)v)->init_ane();return 0;}
        catch(const std::exception& e){last=e.what();return 1;}
    }
}
extern "C" int section_prepare(void* v,unsigned long long s,const float* x,const uint8_t* sym,const int* mate) {
    @autoreleasepool{
        try{((Sweep3*)v)->prepare(s,x,sym,mate);return 0;}
        catch(const std::exception& e){last=e.what();return 1;}
    }
}
extern "C" int section_apply(void* v,const float* w,const float* y,float* pred,float* grad,double* loss,int ane,Stats3* stat) {
    @autoreleasepool{
        try{((Sweep3*)v)->run_one(w,y,pred,grad,loss,ane,*stat);return 0;}
        catch(const std::exception& e){last=e.what();return 1;}
    }
}
extern "C" int section_dump(void* v,int t,float* x,void* a,void* b,void* m) {
    @autoreleasepool{
        try{((Sweep3*)v)->dump(t,x,a,b,m);return 0;}
        catch(const std::exception& e){last=e.what();return 1;}
    }
}
extern "C" void section_close(void* p){@autoreleasepool{delete (Sweep3*)p;}}
extern "C" int section_descriptor(void* v,float* z){
    try{((Sweep3*)v)->descriptor(z);return 0;}
    catch(const std::exception& e){last=e.what();return 1;}
}

extern "C" int section_observations(void* obj,float* x,float* v) {
    try{((Sweep3*)obj)->observations(x,v);return 0;}
    catch(const std::exception& e){last=e.what();return 1;}
}

extern "C" int section_basis(void* obj,int* ids,float* row){
    try{((Sweep3*)obj)->basis(ids,row);return 0;}
    catch(const std::exception& e){last=e.what();return 1;}
}
