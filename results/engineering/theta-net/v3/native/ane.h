// (c) 2026 Vlad-Andrei Pomirleanu
// Inference only. Device preference is reported separately from observed timings.
#pragma once
#import <CoreML/CoreML.h>
#include <string>
#include <stdexcept>
struct Pointwise {
    MLModel* model=nil;
    MLDictionaryFeatureProvider* in[2]={nil,nil};
    MLPredictionOptions* opt[2]={nil,nil};
    MLMultiArray* x[2]={nil,nil};
    MLMultiArray* y[2]={nil,nil};
    bool preferred=false;
    static void require(bool ok,NSError* e) {
        if(!ok)throw std::runtime_error(e?[[e localizedDescription] UTF8String]:"Pointwise lift unavailable");
    }
    void open(NSString* path,float* a,float* b,int width) {
        if(width!=4096)throw std::invalid_argument("Pointwise tile extent");
        NSError* err=nil;
        MLModelConfiguration* c=[MLModelConfiguration new];
        c.computeUnits=MLComputeUnitsCPUAndNeuralEngine;
        NSURL* url=[MLModel compileModelAtURL:[NSURL fileURLWithPath:path] error:&err];
        require(url!=nil,err);
        model=[MLModel modelWithContentsOfURL:url configuration:c error:&err];
        require(model!=nil,err);
        if(@available(macOS 14.4,*)) {
            dispatch_semaphore_t latch=dispatch_semaphore_create(0);
            __block bool neural=false;
            [MLComputePlan loadContentsOfURL:url configuration:c completionHandler:^(MLComputePlan* plan,NSError* e) {
                for(MLModelStructureNeuralNetworkLayer* layer in plan.modelStructure.neuralNetwork.layers){
                    MLComputePlanDeviceUsage* usage=[plan computeDeviceUsageForNeuralNetworkLayer:layer];
                    if([usage.preferredComputeDevice isKindOfClass:[MLNeuralEngineComputeDevice class]])neural=true;
                }
                dispatch_semaphore_signal(latch);
            }];
            if(!dispatch_semaphore_wait(latch,dispatch_time(DISPATCH_TIME_NOW,15*NSEC_PER_SEC)))preferred=neural;
        }
        for(int p=0;p<2;++p){
            x[p]=[[MLMultiArray alloc] initWithShape:@[@1,@16,@1,@(width)] dataType:MLMultiArrayDataTypeFloat32 error:&err];
            require(x[p]!=nil,err);
            y[p]=[[MLMultiArray alloc] initWithDataPointer:p?b:a shape:@[@1,@16,@1,@(width)]
                  dataType:MLMultiArrayDataTypeFloat32 strides:@[@(16*width),@(width),@(width),@1]
                  deallocator:nil error:&err];
            require(y[p]!=nil,err);
            in[p]=[[MLDictionaryFeatureProvider alloc] initWithDictionary:@{@"section":x[p]} error:&err];
            require(in[p]!=nil,err);
            opt[p]=[MLPredictionOptions new];
            opt[p].outputBackings=@{@"lift":y[p]};
        }
        [[NSFileManager defaultManager] removeItemAtURL:url error:nil];
    }
    void apply(int side,const Germ* g,int rows,int width) {
        if(!model)throw std::runtime_error("Missing pointwise lift");
        NSError* e=nil;
        float* v=(float*)x[side].dataPointer;
        std::fill_n(v,16*width,0.f);
        for(int i=0;i<rows;i++){
            const Germ& a=g[i];
            for(int j=0;j<8;j++)v[width*j+i]=std::min(1.f,a.d[j]*(1.f/4096.f));
            for(int j=0;j<3;j++)v[width*(8+j)+i]=a.x[j]*.125f;
            v[width*11+i]=a.state/255.f;
            v[width*(12+a.symbol)+i]=1.f;
        }
        id<MLFeatureProvider> result=[model predictionFromFeatures:in[side] options:opt[side] error:&e];
        require(result!=nil,e);
        MLMultiArray* output=[result featureValueForName:@"lift"].multiArrayValue;
        require(output!=nil&&output.count==16*width,e);
        if(output.dataPointer!=y[side].dataPointer){
            if(output.dataType!=MLMultiArrayDataTypeFloat32)throw std::runtime_error("Unexpected embedding type");
            for(int j=0;j<16;j++)for(int i=0;i<width;i++)
                ((float*)y[side].dataPointer)[j*width+i]=((float*)output.dataPointer)[j*[output.strides[1] intValue]+i*[output.strides[3] intValue]];
        }
    }
};
