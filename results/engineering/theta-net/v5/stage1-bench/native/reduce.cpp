// (c) 2026 Vlad-Andrei Pomirleanu
// Readout pullback. Round at the same scale as the device moments.
#include <cstdint>
#include <cmath>
#include <limits>
#include <vector>
#include <algorithm>
#include <arm_neon.h>

namespace {
bool add(int64_t* sums,const float* x,int n){
    int i=0;
    for(;i+3<n;i+=4){
        auto v=vld1q_f32(x+i);
        if(vmaxvq_f32(vabsq_f32(v))>=0x1p17f)return false;
        auto t=vmulq_n_f32(v,0x1p44f);
        auto a=vcvtnq_s64_f64(vcvt_f64_f32(vget_low_f32(t)));
        auto b=vcvtnq_s64_f64(vcvt_high_f64_f32(t));
        vst1q_s64(sums+i,vaddq_s64(vld1q_s64(sums+i),a));
        vst1q_s64(sums+i+2,vaddq_s64(vld1q_s64(sums+i+2),b));
    }
    for(;i<n;i++){
        if(!(std::abs(x[i])<0x1p17f))return false;
        sums[i]+=std::llrint(x[i]*0x1p44f);
    }
    return true;
}
void store(float* output,const std::vector<int64_t>& sums){
    for(size_t i=0;i<sums.size();i++)output[i]=float(sums[i])*0x1p-44f;
}
}
extern "C" int grid_sum(int rows,int cols,const float* x,float* y){
    if(rows<=0||cols<=0)return 1;
    std::vector<int64_t> sums(cols);
    for(int r=0;r<rows;r++)if(!add(sums.data(),x+r*cols,cols))return 2;
    store(y,sums);
    return 0;
}
extern "C" int scatter_sum(int n,int rows,const int* left,const int* right,
                const float* l,const float* r,float* y){
    std::vector<int64_t> sums(n*64);
    for(int j=0;j<rows;j++){
        if(left[j]<0||left[j]>=n||right[j]<0||right[j]>=n)return 1;
        if(!add(sums.data()+64*left[j],l+j*64,64)||!add(sums.data()+64*right[j],r+j*64,64))return 2;
    }
    store(y,sums);
    return 0;
}

extern "C" int accumulate_edges(int n,int width,int edges,const int* ids,
                                const float* dg,float* grad){
    for(int t=0;t<edges;t++){
        int i=ids[t];
        if(i<0||i>=n)return 1;
        float* u=grad+i*width;
        const float* v=dg+t*width;
        for(int j=0;j<width;j++)u[j]+=v[j];
    }
    return 0;
}
