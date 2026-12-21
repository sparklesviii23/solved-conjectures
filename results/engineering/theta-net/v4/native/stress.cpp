// (c) 2026 Vlad-Andrei Pomirleanu
#include <vector>
#include <array>
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstring>
#include <thread>
#include <numeric>
namespace {
struct Point {
    float x,y,z;
    Point operator-(Point b)const{return {x-b.x,y-b.y,z-b.z};}
    Point operator+(Point b)const{return {x+b.x,y+b.y,z+b.z};}
    Point operator*(float f)const{return {x*f,y*f,z*f};}
    float norm()const{return std::sqrt(x*x+y*y+z*z+1.e-14f);}
};
struct Edge{int j;float d,w;};
template<class F> void parallel(int n, F work){
    unsigned count=std::min(8,std::max(1,(n+8191)/8192));
    std::thread threads[8];
    for(int t=1;t<count;t++)threads[t]=std::thread([=,&work]{work(int64_t(n)*t/count,int64_t(n)*(t+1)/count);});
    work(0,n/count);
    for(int t=1;t<count;t++)threads[t].join();
}
void summarize(int n,const Point* x,int size,const int* a,const int* b,const float* d,const float* w,
               float* e,int shift,float unit){
    struct Stats{
        double dist,square,count,weight,stress,abs;
        Point r;
    };
    std::vector<Stats> u(n);
    auto add=[&](int i,int j,int k){
        auto v=x[j]-x[i];
        float f=v.norm(),delta=f-d[k];
        auto& p=u[i];p.count++;p.dist+=d[k];p.weight+=w[k];p.square+=double(d[k])*d[k];
        p.r=p.r+v*(w[k]*delta/f);p.stress+=w[k]*delta;p.abs+=w[k]*std::abs(delta);
    };
    for(int k=0;k<size;k++){add(a[k],b[k],k);add(b[k],a[k],k);}
    for(int i=0;i<n;i++){
        auto& p=u[i];float* row=e+32*i+shift;
        double mean=p.dist/std::max(p.count,1.),z=1./(std::max(1.e-8,p.weight)*unit);
        row[0]=std::log1p(p.count);row[1]=std::log1p(mean/unit);
        row[2]=std::sqrt(std::max(0.,p.square/std::max(p.count,1.)-mean*mean))/(mean+unit*.25);
        row[3]=p.stress*z;
        row[4]=p.abs*z;
        row[5]=p.r.x*z;row[6]=p.r.y*z;row[7]=p.r.z*z;
    }
}
}
extern "C" void summarize4(int n,const Point* x,int size,const int* a,const int* b,const float* d,const float* w,
                           float* e,int shift,float unit){summarize(n,x,size,a,b,d,w,e,shift,unit);}
extern "C" int relax4(int n,Point* x,int size,const int* a,const int* b,const float* d,const float* w,
                      int steps,float rate,float keep,float bound,float robust){
    try{
        std::vector<Point> storage(n),origin(x,x+n);
        std::vector<int> row(n+1);
        for(int k=0;k<size;k++){row[a[k]+1]++;row[b[k]+1]++;}
        std::partial_sum(row.begin(),row.end(),row.begin());
        std::vector<int> q(row);
        std::vector<Edge> v(2*size);
        for(int k=0;k<size;k++){
            v[q[a[k]]++]={b[k],d[k],w[k]};
            v[q[b[k]]++]={a[k],d[k],w[k]};
        }
        Point* y=storage.data();auto start=x;
        for(int t=0;t<steps;t++){
            parallel(n,[&](int lo,int hi){
                for(int i=lo;i<hi;i++){
                    Point s={0,0,0};float sum=0;
                    for(int j=row[i];j<row[i+1];j++){
                        auto& e=v[j];Point r=x[e.j]-x[i];
                        float z=r.norm(),diff=z-e.d;
                        float weight=e.w;
                        if(robust>0)weight/=1.f+std::abs(diff)/(robust+.125f*e.d);
                        s=s+r*(weight*diff/z);sum+=weight;
                    }
                    Point p=(s*(1.f/std::max(sum,1.e-8f))+(origin[i]-x[i])*keep)*(rate/(1.f+keep));
                    if(bound>0)p=p*std::min(1.f,bound/p.norm());
                    y[i]=x[i]+p;
                }
            });
            std::swap(x,y);
        }
        if(x!=start)std::copy_n(x,n,start);
        return 0;
    }catch(...){return 1;}
}
extern "C" void normals4(int n,const Point* x,int nf,const int* f,Point* out){
    std::fill_n(out,n,Point{0,0,0});
    for(int i=0;i<nf;i++){
        int a=f[3*i],b=f[3*i+1],c=f[3*i+2];
        Point v=x[b]-x[a],u=x[c]-x[a];
        Point z={v.y*u.z-v.z*u.y,v.z*u.x-v.x*u.z,v.x*u.y-v.y*u.x};
        out[a]=out[a]+z;out[b]=out[b]+z;out[c]=out[c]+z;
    }
    for(int i=0;i<n;i++)out[i]=out[i]*(1.f/out[i].norm());
}
extern "C" void distance4(int size,const Point* x,const int* a,const int* b,float* d){
    parallel(size,[&](int lo,int hi){
        for(int i=lo;i<hi;i++)d[i]=(x[a[i]]-x[b[i]]).norm();
    });
}

extern "C" int exclude4(int n,Point* x,float limit,int steps){
    try{
        int slots=128;while(slots<2*n)slots*=2;
        std::vector<int> head(slots),next(n);
        std::vector<Point> tmp(n);
        auto bucket=[&](int a,int b,int c){
            return int((uint32_t(a)*73856093U^uint32_t(b)*19349663U^uint32_t(c)*83492791U)&(slots-1));
        };
        auto cell=[&](float v){return int(std::floor(v/limit));};
        auto start=x;auto y=tmp.data();
        for(int s=0;s<steps;s++){
            std::fill(head.begin(),head.end(),-1);
            for(int i=0;i<n;i++){
                auto a=x[i];int key=bucket(cell(a.x),cell(a.y),cell(a.z));
                next[i]=head[key];head[key]=i;
            }
            parallel(n,[&](int lo,int hi){
                for(int i=lo;i<hi;i++){
                    Point p=x[i],sum={0,0,0};int count=0;
                    int a=cell(p.x),b=cell(p.y),c=cell(p.z);
                    for(int h=-1;h<=1;h++)for(int k=-1;k<=1;k++)for(int l=-1;l<=1;l++){
                        int key=bucket(a+h,b+k,c+l);
                        for(int j=head[key];j>=0;j=next[j]){
                            if(std::abs(i-j)<=1)continue;
                            Point r=p-x[j];float d=r.norm();
                            if(d>=limit)continue;
                            if(cell(x[j].x)!=a+h||cell(x[j].y)!=b+k||cell(x[j].z)!=c+l)continue;
                            if(d<1.e-6f){r={(i<j?-1.f:1.f),0,0};d=1.f;}
                            sum=sum+r*((limit-d)/d);count++;
                        }
                    }
                    y[i]=p+sum*(.54f/std::sqrt(float(std::max(1,count))));
                }
            });
            std::swap(x,y);
        }
        if(x!=start)std::copy_n(x,n,start);
        return 0;
    }catch(...){return 1;}
}
