// (c) 2026 Vlad-Andrei Pomirleanu
// Compile against the unchanged partition, Fenwick tree and feature construction.
#include "../../native/engine.mm"
#define Params DenseParameterCount
#include "../../native/causal.cpp"
#undef Params
using HalfCell=uint16_t;
#include "layout.h"

namespace {
static_assert(sizeof(DenseIn)<=arena && sizeof(DenseWork)<=arena);
static_assert(WEIGHTS_D==tok::DenseParameterCount && ROWS_D%tok::B==0);

struct Dense {
    Pipeline inputs,affine,act,heads,parts,activation_error,gradient,bias;
    Dense(Engine &e) {
        NSError* err=nil;
        auto load=[&](NSString *path){
            NSError* failure=nil;
            NSString *text=[NSString stringWithContentsOfFile:path encoding:NSUTF8StringEncoding error:&failure];
            if(!text) throw std::runtime_error(failure.localizedDescription.UTF8String);
            return text;
        };
        auto layout=load(@"extensions/dense/layout.h");
        auto text=[load(@"extensions/dense/dense.metal") stringByReplacingOccurrencesOfString:@"// LAYOUT" withString:layout];
        MTLCompileOptions* options=[MTLCompileOptions new];
        options.languageVersion=MTLLanguageVersion3_1;
        options.mathMode=MTLMathModeSafe;
        options.mathFloatingPointFunctions=MTLMathFloatingPointFunctionsPrecise;
        auto previous=e.library;
        e.library=[e.device newLibraryWithSource:text options:options error:&err];
        if(!e.library) throw std::runtime_error(err.localizedDescription.UTF8String);
        inputs=e.get(@"operands");affine=e.get(@"input_affine");act=e.get(@"activate_hidden");
        heads=e.get(@"head_likelihood");parts=e.get(@"hidden_parts");activation_error=e.get(@"hidden_error");
        gradient=e.get(@"matrix_gradients");bias=e.get(@"bias_gradient");
        e.library=previous;
        if(heads.threadExecutionWidth!=32 || heads.maxTotalThreadsPerThreadgroup<256)
            throw std::runtime_error("Head tile requires eight 32-lane groups");
    }
    void launch(Engine& e,u32 n,bool back,bool first) {
        const u32 pad=(n+63u)&~63u;
        if(n==0 || pad>ROWS_D || pad%64) throw std::runtime_error("Dense extent");
        e.launch([&](auto run){
            ::Params shape{n,pad,u32(first),u32(back)};
            run(inputs,(first?MATRIX_D:pad*64)/128,128,shape);
            run(affine,pad,32,shape);
            run(act,pad*64/128,128,shape);
            run(heads,pad,256,shape);
            if(back) {
                run(parts,pad*8,32,shape);
                run(activation_error,pad*64/128,128,shape);
                run(gradient,64+8*256,32,shape);
                run(bias,2048,32,shape);
            }
        });
    }
};
Dense* net=nullptr;
}

extern "C" int prepare_dense() {
    return protect([&](Engine& e) {
        if(!net) net=new Dense(e);
        // Execute every pipeline on zero data before timing.
        std::memset(e.x,0,sizeof(DenseIn));
        net->launch(e,64,false,true);
        net->launch(e,64,true,false);
        const auto *out=reinterpret_cast<const DenseIn*>(e.x);
        if(std::abs(double(out->loss[0])-std::log(256.))>1.e-5 ||
           std::abs(out->gradient[MATRIX_D]+63.75f)>1.e-4f)
            throw std::runtime_error("Calibration on equal logits");
        return 0;
    });
}

extern "C" int step_dense(const u8* stream,int n,const u32* cuts,int m,
                          float* w,float* g,double* stats) {
    return protect([&](Engine& e) {
        if(!net || n<1 || n>100000000 || m<1 || m>n || cuts[0]!=0 || cuts[m]!=u32(n))
            throw std::runtime_error("Training dimensions");
        for(int i=0;i<m;++i)
            if(cuts[i+1]<=cuts[i] || cuts[i+1]-cuts[i]>16u) throw std::runtime_error("Invalid interval");
        auto t0=tok::Clock::now();
        tok::Pyramid pyramid(stream,cuts,m);
        const int blocks=(m+int(ROWS_D)-1)/int(ROWS_D);
        DenseIn* a=reinterpret_cast<DenseIn*>(e.x);
        std::copy_n(w,WEIGHTS_D,a->weight);
        auto ws=std::make_unique<tok::Workspace>();
        std::vector<double> sum(WEIGHTS_D,0.);
        double loss=0.,seen=0.,padded=0.;
        auto run=[&](int block,bool reverse){
            int start=block*ROWS_D,len=std::min(int(ROWS_D),m-start);
            for(int j=0;j<len;j+=tok::B) {
                int count=std::min(tok::B,len-j);
                ws->prepare(pyramid,stream,cuts,start+j,count);
                std::memcpy(a->x+j*64,ws->x,count*64*sizeof(float));
                std::memcpy(a->labels+j*8,ws->y,count*8);
            }
            if(!reverse) std::fill_n(a->loss,len*8,NAN);
            net->launch(e,len,reverse,!reverse && block==0);
            if(!reverse) {
                for(int j=0;j<len*8;++j) loss+=a->loss[j];
                seen+=len*8;
                padded+=((len+63)&~63)-len;
            } else {
                for(size_t j=0;j<WEIGHTS_D;++j) sum[j]+=a->gradient[j];
            }
        };
        auto t1=tok::Clock::now();
        for(int b=0;b<blocks;++b) run(b,false);
        auto t2=tok::Clock::now();
        for(int b=blocks-1;b>=0;--b) run(b,true);
        pyramid.undo();
        auto t3=tok::Clock::now();
        if(seen!=8.*m || !std::isfinite(loss) || padded>=64) throw std::runtime_error("Coverage");
        double gg=0.,uu=0.;
        for(size_t k=0;k<WEIGHTS_D;++k) {
            g[k]=float(sum[k]/seen);
            if(!std::isfinite(g[k])) throw std::runtime_error("Invalid derivative");
            float first=.1f*g[k],second=.001f*g[k]*g[k];
            float delta=.001f*(first/.1f)/(std::sqrt(second/.001f)+1.e-8f);
            w[k]-=delta;
            gg+=double(g[k])*g[k];
            uu+=double(delta)*delta;
        }
        auto t4=tok::Clock::now();
        auto dt=[](auto t,auto u){return std::chrono::duration<double>(u-t).count();};
        stats[0]=dt(t0,t1);stats[1]=dt(t1,t2);stats[2]=dt(t2,t3);stats[3]=dt(t3,t4);
        stats[4]=loss/seen;stats[5]=std::sqrt(gg);stats[6]=std::sqrt(uu);
        stats[7]=pyramid.m;stats[8]=seen;stats[9]=pyramid.inversions;stats[10]=padded;
        stats[11]=blocks;stats[12]=sizeof(DenseIn);stats[13]=sizeof(DenseWork);
        return 0;
    });
}
