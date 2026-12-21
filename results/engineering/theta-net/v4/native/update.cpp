// (c) 2026 Vlad-Andrei Pomirleanu
#include <cmath>
#include <algorithm>
#include <arm_neon.h>
#include <cstddef>
extern "C" int adam4(int n,float* theta,const float* grad,float* first,float* second,float* avg,
                     float rate,float c1,float c2,float weight_decay,float beta){
    float32x4_t norm=vdupq_n_f32(0.f);
    for(int k=0;k<n;k+=4){
        auto g=vld1q_f32(grad+k);
        norm=vfmaq_f32(norm,g,g);
    }
    float mag=std::sqrt(vaddvq_f32(norm));
    if(!std::isfinite(mag))return 1;
    float clip=std::min(1.f,1.f/std::max(mag,1.e-10f));
    for(int k=0;k<n;k+=4){
        auto g=vld1q_f32(grad+k)*clip;
        auto w=vld1q_f32(theta+k);
        auto u=vld1q_f32(first+k)*.9f+.1f*g;
        auto v=vld1q_f32(second+k)*.999f+.001f*g*g;
        auto y=w-rate*(u*c1/(vsqrtq_f32(c2*v)+1.e-8f)+weight_decay*w);
        auto e=beta*vld1q_f32(avg+k)+(1.f-beta)*y;
        vst1q_f32(first+k,u);vst1q_f32(second+k,v);
        vst1q_f32(theta+k,y);vst1q_f32(avg+k,e);
    }
    return 0;
}
