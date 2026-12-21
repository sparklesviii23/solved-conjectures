// (c) 2026 Vlad-Andrei Pomirleanu
// The packed zero and Nyquist entries are real and must never be multiplied as a complex pair.
#define ACCELERATE_NEW_LAPACK
#include <Accelerate/Accelerate.h>
#include <arm_neon.h>
#include <algorithm>
#include <bit>
#include <vector>
#include <cmath>
#include <cstdint>
#include <dispatch/dispatch.h>
extern "C" const char* hankel_owner(){return "(c) 2026 Vlad-Andrei Pomirleanu";}

extern "C" int hankel(int n,const double *x,const double *w,double *out) {
    if(n<1||n>1048576||!x||!w||!out) return -1;
    const unsigned size=std::max(16u,std::bit_ceil(unsigned(2*n-1))),m=size/2;
    const unsigned logn=std::countr_zero(size);
    FFTSetupD plan=vDSP_create_fftsetupD(logn,kFFTRadix2);
    if(!plan) return -2;
    std::vector<double> field(5*size);
    DSPDoubleSplitComplex a[5];
    for(int j=0;j<5;j++) a[j]={field.data()+j*size,field.data()+j*size+m};
    for(int j=0;j<4;j++) {
        for(int i=0;i<n;++i) (i&1?a[j].imagp:a[j].realp)[i/2]=x[4*i+j];
        vDSP_fft_zripD(plan,a+j,1,logn,FFT_FORWARD);
    }
    for(int j=0;j<4;j++)for(int k=j;k<4;k++) {
        const double f=(j==k?w[5*j]:w[4*j+k]+w[4*k+j])/(4.*size);
        if(f==0) continue;
        a[4].realp[0]+=f*a[j].realp[0]*a[k].realp[0];
        a[4].imagp[0]+=f*a[j].imagp[0]*a[k].imagp[0];
        for(unsigned r=1;r<m;r++) {
            double u=a[j].realp[r],v=a[j].imagp[r],p=a[k].realp[r],q=a[k].imagp[r];
            a[4].realp[r]+=f*(u*p-v*q);
            a[4].imagp[r]+=f*(u*q+v*p);
        }
    }
    vDSP_fft_zripD(plan,&a[4],1,logn,FFT_INVERSE);
    for(int j=0;j<2*n-1;j++) out[j]=(j&1?a[4].imagp:a[4].realp)[j/2];
    vDSP_destroy_fftsetupD(plan);
    return 0;
}
extern "C" int lattice_gram(int n,int width,const int8_t* q,int edges,const int32_t* i,const int32_t* j,int32_t* y){
    if(n<1 || (width!=16 && width!=64) || edges<0 || !q || !i || !j || !y)return -1;
    for(int t=0;t<edges;t++) if(i[t]<0||j[t]<0||i[t]>=n||j[t]>=n)return -2;
    dispatch_apply((edges+511)/512,dispatch_get_global_queue(QOS_CLASS_USER_INITIATED,0),^(size_t b){
        for(int t=int(b)*512;t<std::min(edges,int(b+1)*512);++t) {
            for(int u=0;u<4;u++)for(int v=0;v<4;v++){
                int32x4_t h=vdupq_n_s32(0);
                const int8_t* left=q+(i[t]*4+u)*width;
                const int8_t* right=q+(j[t]*4+v)*width;
                for(int l=0;l<width;l+=16) h=vdotq_s32(h,vld1q_s8(left+l),vld1q_s8(right+l));
                y[t*16+u*4+v]=vaddvq_s32(h);
            }
        }
    });
    return 0;
}

// A PSD Schur pivot is chosen without forming the n by n Gram matrix.
extern "C" int pivots(int n,int d,int r,const float* x,int* idx,float* factor){
    if(n<r||r<1||r>32||d<1||n>4096) return -1;
    std::vector<float> remain(n);
    for(int i=0;i<n;i++) remain[i]=cblas_sdot(d,x+i*d,1,x+i*d,1);
    for(int k=0;k<r;k++){
        int id=int(std::max_element(remain.begin(),remain.end())-remain.begin());
        idx[k]=id;
        float scale=1.f/std::sqrt(std::max(remain[id],1.e-12f));
        cblas_sgemv(CblasRowMajor,CblasNoTrans,n,d,scale,x,d,x+id*d,1,0.f,factor+k*n,1);
        if(k)cblas_sgemv(CblasColMajor,CblasNoTrans,n,k,-scale,factor,n,factor+id,n,1.f,factor+k*n,1);
        for(int i=0;i<n;i++)remain[i]-=factor[k*n+i]*factor[k*n+i];
        remain[id]=-1.e30f;
    }
    return 0;
}
extern "C" int schoenberg(int n,double *m,double *sig){
    if(n<2||n>512||!m||!sig)return -1;
    std::vector<double> mean(n);
    double avg=0.;
    for(int i=0;i<n;i++) {
        for(int j=0;j<n;j++){double &v=m[i*n+j];v*=-.5*v;mean[i]+=v/n;}
        avg+=mean[i]/n;
    }
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)m[i*n+j]+=avg-mean[i]-mean[j];
    char job='V',tri='U';
    int lwork=std::max(1,64*n),info=0;
    std::vector<double> work(lwork);
    dsyev_(&job,&tri,&n,m,&n,sig,work.data(),&lwork,&info);
    return info;
}
