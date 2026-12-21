// (c) 2026 Vlad-Andrei Pomirleanu
#define ACCELERATE_NEW_LAPACK
#include <Accelerate/Accelerate.h>
#include <arm_neon.h>
#include <algorithm>
#include <array>
#include <vector>
#include <cstring>
#include <numeric>
#include <cmath>
#include <stdexcept>
#include <thread>
#include <cstdint>
namespace {
template<class F> void parallel(int n, F work){
    unsigned count=std::min(8,std::max(1,(n+127)/128));
    std::thread threads[8];
    for(int t=1;t<count;t++)threads[t]=std::thread([=,&work]{for(int j=t;j<n;j+=count)work(j);});
    for(int j=0;j<n;j+=count)work(j);
    for(int t=1;t<count;t++)threads[t].join();
}
uint64_t mix(uint64_t a){
    a+=0x9e3779b97f4a7c15ULL;
    a=(a^(a>>30))*0xbf58476d1ce4e5b9ULL;
    a=(a^(a>>27))*0x94d049bb133111ebULL;
    return a^(a>>31);
}
float dot(const float* a,const float* b,int n){
    float32x4_t t=vdupq_n_f32(0.f);
    for(int i=0;i<n;i+=4)t=vfmaq_f32(t,vld1q_f32(a+i),vld1q_f32(b+i));
    return vaddvq_f32(t);
}
struct Germ{
    int8_t q[4][64];
    __fp16 scale;
};
static_assert(sizeof(Germ)==258);
void project(Germ& g,float32x4_t* t){
    for(int d=1;d<64;d*=2)for(int j=0;j<64;j+=2*d)for(int r=j;r<j+d;r++){
        auto a=t[r],b=t[r+d];
        t[r]=a+b;t[r+d]=a-b;
    }
    auto top=vdupq_n_f32(0.f);
    for(int j=0;j<64;j++)top=vmaxq_f32(top,vabsq_f32(t[j]));
    float bound=vmaxvq_f32(top)*.125f;
    g.scale=std::exp2f(std::ceil(std::log2f(std::max(bound/127.f,0x1p-22f))));
    auto fac=vdupq_n_f32(.125f/float(g.scale));
    for(int j=0;j<64;j++){
        int32x4_t u=vcvtnq_s32_f32(t[j]*fac);
        g.q[0][j]=u[0];g.q[1][j]=u[1];g.q[2][j]=u[2];g.q[3][j]=u[3];
    }
}
int exact(const int8_t* a,const int8_t* b){
    int32x4_t p=vdupq_n_s32(0);
    for(int j=0;j<64;j+=16)p=vdotq_s32(p,vld1q_s8(a+j),vld1q_s8(b+j));
    return vaddvq_s32(p);
}
struct Section {
    int n;
    const float* e;
    const int* near;
    float *x,*m;
    uint16_t *route,*code;
    int *piv;
    std::vector<float> inv,diag;
    std::vector<Germ> q;
    Section(int sites,const float* a,const int* b,float* c,float* d,uint16_t* r,uint16_t* u,int* p):
        n(sites),e(a),near(b),x(c),m(d),route(r),code(u),piv(p),inv(n),diag(n,1.0001f),q(c&&r?n:0){}
    void seed(int i){
        const float* row=e+32*i;
        float* h=x+64*i;
        std::copy_n(row,32,h);
        inv[i]=1.f/std::sqrt(dot(row,row,32)+1.f);
        // Level zero is the site. Level one is the reciprocal exchange.
        // Six further levels compare reflected dyadic contour neighbours.
        float32x4_t t[64];
        int deg=0;
        for(int j=0;j<4;j++)deg+=near[4*i+j]>=0;
        for(int z=0;z<8;z++){
            auto base=vld1q_f32(row+4*z),s=vdupq_n_f32(0.f);
            t[z]=base;
            for(int j=0;j<deg;j++)s+=vld1q_f32(e+32*near[4*i+j]+4*z);
            t[8+z]=deg?s/float(deg)-base:vdupq_n_f32(0.f);
            for(int r=0;r<6;r++){
                auto lo=vld1q_f32(e+32*std::max(0,i-(1<<r))+4*z);
                auto hi=vld1q_f32(e+32*std::min(n-1,i+(1<<r))+4*z);
                t[16+8*r+z]=base-.5f*(lo+hi);
            }
        }
        project(q[i],t);
        float s=q[i].scale;
        for(int j=0;j<4;j++){
            auto a=q[i].q[j];int energy=exact(a,a);
            h[48+j]=std::log1p(energy*s*s*.03125f)-.6f;
            h[52+j]=a[0]*s;
            for(int r=0;r<2;r++){
                int sum=0;
                for(int l=1+31*r;l<=31+31*r;l++)sum+=int(a[l])*int(a[l]);
                h[56+2*j+r]=std::sqrt(sum*.03125f)*s-.5f;
            }
        }
        uint64_t k=0;
        for(int j=0;j<32;j++)k=mix(k^uint32_t(lrintf(64*row[j])));
        code[i]=k%4096;
    }
    float cos(int i,int j)const{
        return std::clamp((1.f+dot(e+32*i,e+32*j,32))*inv[i]*inv[j],-1.f,1.f);
    }
    float K(int i,int j)const{
        if(i==j)return 1.0001f;
        float u=.5f+.5f*cos(i,j);
        return u*u;
    }
    double D(int i,int j)const{
        if(i==j)return 0.;
        double r=1.-cos(i,j);
        return r+.85*r*r;
    }
    void factor(int lo,int hi,int start,int count,int* p){
        for(int r=start;r<start+count;r++){
            double mass=0.;
            for(int i=lo;i<hi;i++)mass+=diag[i];
            int a=-1;
            if(mass>1.e-8){
                double pick=mass*double(mix(uint64_t(lo)*17+r+71)>>11)*0x1p-53;
                for(int i=lo;i<hi;i++)if((pick-=diag[i])<0){a=i;break;}
            }
            p[r]=a;
            if(a<0){
                for(int i=lo;i<hi;i++)x[64*i+32+r]=0.f;
                continue;
            }
            float root=std::sqrt(diag[a]);
            float* v=x+64*a+32;
            for(int i=lo;i<hi;i++){
                float* u=x+64*i+32;
                double z=K(a,i);
                for(int j=0;j<r;j++)z-=double(v[j])*u[j];
                u[r]=i==a?root:float(z/root);
                diag[i]=std::max(0.f,diag[i]-u[r]*u[r]);
            }
            diag[a]=0.f;
        }
    }
    double jump(int leaf,int limit=16){
        int lo=64*leaf,hi=std::min(n,lo+64),p[16],k=0;
        for(int j=0;j<limit;j++)if(piv[leaf*16+j]>=0)p[k++]=piv[leaf*16+j];
        if(!k)return -1;
        double v[256]={},val[16],means[16]={},global=0.,work[1024];
        for(int j=0;j<k;j++){
            for(int i=0;i<k;i++)means[j]+=(v[i+j*k]=-.5*D(p[i],p[j]))/k;
            global+=means[j]/k;
        }
        for(int j=0;j<k;j++)for(int i=0;i<k;i++)v[i+j*k]+=global-means[i]-means[j];
        int len=1024,info=0;
        char job='V',tri='U';
        dsyev_(&job,&tri,&k,v,&k,val,work,&len,&info);
        if(info)return -1;
        double negative=0.;
        for(int j=0;j<k;j++){
            double abs=std::abs(val[j]);
            if(val[j]<0.)negative+=abs;
            double scale=abs<1.e-5?0.:std::copysign(1./std::sqrt(abs+.025),val[j]);
            int a=0;
            for(int i=1;i<k;i++)if(std::abs(v[j*k+i])>std::abs(v[j*k+a]))a=i;
            if(v[j*k+a]<0.)scale=-scale;
            for(int i=0;i<k;i++)v[j*k+i]*=scale;
        }
        for(int i=lo;i<hi;i++){
            double z[16],mean=0.;
            for(int j=0;j<k;j++)mean+=(z[j]=-.5*D(i,p[j]))/k;
            for(int j=0;j<k;j++)z[j]+=global-mean-means[j];
            for(int j=0;j<k;j++){
                double a=0.;
                for(int b=0;b<k;b++)a+=v[j*k+b]*z[b];
                m[64*i+j]=std::clamp(float(a),-3.f,3.f);
            }
        }
        return negative;
    }
    void global_only(){
        for(int i=0;i<n;i++)inv[i]=1.f/std::sqrt(dot(e+32*i,e+32*i,32)+1.f);
        parallel((n+63)/64,[&](int j){jump(j,8);});
    }
    void residual(int i){
        int deg=0;float* b=m+64*i;
        for(int t=0;t<4;t++){
            int j=near[4*i+t];
            if(j<0)break;
            deg++;
            float* u=b+16+8*t;
            u[0]=cos(i,j);u[1]=K(i,j);
            u[2]=dot(x+64*i+32,x+64*j+32,8);
            u[3]=0.;u[4]=0.;u[5]=0.;u[6]=0.;u[7]=0.;
            int a=0,c=0;
            while(a<4&&c<4){
                int y=near[4*i+a],z=near[4*j+c];
                if(y<0||z<0)break;
                if(y==z){u[3]+=.5f;u[4]+=cos(i,y)*cos(y,j)*.5f;}
                a+=y<=z;c+=y>=z;
            }
            float f=float(q[i].scale)*float(q[j].scale)*.015625f;
            for(int r=0;r<4;r++)for(int s=0;s<4;s++){
                int d=exact(q[i].q[r],q[j].q[s]);
                b[48+4*r+s]+=f*d;
                if(r==s)u[5]+=.25f*f*d;
            }
            u[6]=std::abs(e[32*i+8]-e[32*j+8]);
            u[7]=dot(x+64*i+48,x+64*j+48,8)*.125f;
        }
        for(int j=48;j<64;j++)b[j]/=std::max(1,deg);
    }
    void run(double* stats){
        int leaves=(n+63)/64,tiles=(n+4095)/4096;
        std::fill_n(m,n*64,0.f);
        parallel(n,[&](int i){seed(i);});
        int global[16]={};
        factor(0,n,0,8,global);
        stats[0]=std::accumulate(diag.begin(),diag.end(),0.)/n;
        parallel(tiles,[&](int t){
            int p[16]={};
            std::copy_n(global,8,p);
            factor(t*4096,std::min(n,t*4096+4096),8,4,p);
            for(int j=t*64;j<std::min(leaves,t*64+64);j++)std::copy_n(p,12,piv+16*j);
        });
        stats[1]=std::accumulate(diag.begin(),diag.end(),0.)/n;
        std::vector<double> neg(leaves);
        parallel(leaves,[&](int l){
            factor(l*64,std::min(n,l*64+64),12,4,piv+l*16);
            neg[l]=jump(l);
        });
        stats[2]=std::accumulate(diag.begin(),diag.end(),0.)/n;
        stats[3]=std::accumulate(neg.begin(),neg.end(),0.)/leaves;
        stats[4]=std::count_if(neg.begin(),neg.end(),[](double x){return x<0.;});
        parallel(n,[&](int i){residual(i);});
        for(int b=0;b<(n+7)/8;b++){
            uint64_t k=0;
            for(int j=8*b;j<std::min(n,8*b+8);j++)k=mix(k^code[j]);
            for(int t=0;t<10;t++){k=mix(k);route[b*10+t]=k%(t<6?16:20);}
        }
    }
};
}
extern "C" void global4(int n,const float* e,float* m,int* piv){
    Section chart(n,e,nullptr,nullptr,m,nullptr,nullptr,piv);
    chart.global_only();
}
extern "C" int prepare4(int n,const float* e,const int* near,float* x,float* m,uint16_t* route,
                        uint16_t* code,int* piv,double* stats,void* copy){
    try{
        Section chart(n,e,near,x,m,route,code,piv);
        chart.run(stats);
        if(copy)memcpy(copy,chart.q.data(),n*sizeof(Germ));
        return 0;
    }catch(...){return 1;}
}
extern "C" void match4(int n,const int* source,const int* dest,int cap,int* near){
    for(int i=0;i<n;i++){
        int a=source[i],b=dest[i];
        if(a==b)continue;
        int* u=near+4*a;int* v=near+4*b;
        if(u[cap-1]!=-1||v[cap-1]!=-1)continue;
        int j=0,k=0;while(u[j]>=0)j++;while(v[k]>=0)k++;
        if(std::find(u,u+j,b)!=u+j)continue;
        u[j]=b;v[k]=a;
        std::sort(u,u+j+1);std::sort(v,v+k+1);
    }
}

// Pair spare ports in the measured order. These comparisons encode no extra
// distance measurements. A two-edge switch closes any final unmatched pair.
extern "C" int complete4(int n,int* near){
    if(n<5)return -1;
    auto has=[&](int a,int b){
        return std::find(near+4*a,near+4*a+4,b)!=near+4*a+4;
    };
    auto put=[&](int a,int old,int b){
        auto t=near+4*a;auto p=std::find(t,t+4,old);
        if(p==t+4)return false;
        *p=b;return true;
    };
    std::vector<int> stubs;
    for(int i=0;i<4*n;i++)if(near[i]<0)stubs.push_back(i/4);
    if(stubs.size()%2)return -1;
    int count=int(stubs.size()/2),cursor=0;
    for(size_t h=0;h<stubs.size();h+=2){
        int i=stubs[h];size_t t=h+1;
        while(t<stubs.size()&&t<h+24&&(stubs[t]==i||has(i,stubs[t])))t++;
        if(t<stubs.size()&&t<h+24){
            std::swap(stubs[h+1],stubs[t]);int j=stubs[h+1];
            if(!put(i,-1,j)||!put(j,-1,i))return -1;
        }else{
            int j=stubs[h+1];bool found=false;
            for(int l=0;l<4*n;l++){
                int edge=(cursor+l)%(4*n),a=edge/4,b=near[edge];
                if(b<0||i==a||i==b||j==a||j==b||has(i,a)||has(j,b))continue;
                if(!put(a,b,i)||!put(b,a,j)||!put(i,-1,a)||!put(j,-1,b))return -1;
                found=true;cursor=(edge+1)%(4*n);break;
            }
            if(!found)return -1;
        }
    }
    for(int i=0;i<n;i++)std::sort(near+4*i,near+4*i+4);
    return count;
}
