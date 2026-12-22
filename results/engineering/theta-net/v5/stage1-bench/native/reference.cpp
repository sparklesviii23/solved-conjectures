// (c) 2026 Vlad-Andrei Pomirleanu
// Double precision label generator. These arrays never enter an input encoder.
#include <Accelerate/Accelerate.h>
#include <array>
#include <cmath>
#include <algorithm>
#include <atomic>
#include <vector>
#include <thread>
#include <cstdint>

extern "C" int green_labels(int n,const double* x,const double* q,
    const double* k,const double* dk,double* y,int workers) {
    if(n<=0||workers<1||workers>12)return -1;
    constexpr int W=512;
    std::atomic<int> next(0);
    std::vector<std::jthread> pool;
    for(int t=0;t<workers;t++)pool.emplace_back([&]{
        alignas(64) double r[W],v[W],weight[W],ex[W],a[W],b[W],c[W];
        for(;;){
            int start=next.fetch_add(12);
            if(start>=n)return;
            for(int i=start;i<std::min(n,start+12);i++){
                double pot=0.,fx=0.,fy=0.,fz=0.,field=0.;
                for(int h=0;h<n;h+=W){
                    int len=std::min(n-h,W);
                    for(int l=0;l<len;l++){
                        int j=h+l;
                        a[l]=x[3*i]-x[3*j];b[l]=x[3*i+1]-x[3*j+1];c[l]=x[3*i+2]-x[3*j+2];
                        r[l]=std::sqrt(.16+a[l]*a[l]+b[l]*b[l]+c[l]*c[l]);
                        v[l]=.5*(k[i]+k[j]);ex[l]=-v[l]*r[l];
                    }
                    vvexp(weight,ex,&len);
                    if(i>=h&&i<h+len)weight[i-h]=0.;
                    for(int l=0;l<len;l++){
                        double g=weight[l]*q[h+l],s=g/r[l],u=s*(v[l]+1./r[l])/r[l];
                        pot+=s;field+=.5*g;fx+=a[l]*u;fy+=b[l]*u;fz+=c[l]*u;
                    }
                }
                y[4*i]=pot;y[4*i+1]=q[i]*(fx+field*dk[3*i]);
                y[4*i+2]=q[i]*(fy+field*dk[3*i+1]);y[4*i+3]=q[i]*(fz+field*dk[3*i+2]);
            }
        }
    });
    return 0;
}
