// (c) 2026 Vlad-Andrei Pomirleanu
// Exact finite-neighbour enumeration for radial and interface observables.
#include <cstdint>
#include <array>
#include <cmath>
#include <algorithm>
#include <vector>
#include <thread>
#include <stdexcept>
#include <numeric>
namespace {
struct Point{float x,y,z;};
struct Cell{int a,b,c;};
inline double square(double z){return z*z;}
inline double norm2(Point a,Point b){
    return square(double(a.x)-b.x)+square(double(a.y)-b.y)+square(double(a.z)-b.z);
}
using Bin=std::array<uint64_t,162>;
void shell(int n,const Point* x,const Point* y,const int* chain,int mode,uint64_t* out){
    constexpr double side=15.;
    Point lo=x[0],hi=x[0];
    for(int i=1;i<n;i++){
        lo.x=std::min(lo.x,x[i].x);lo.y=std::min(lo.y,x[i].y);lo.z=std::min(lo.z,x[i].z);
        hi.x=std::max(hi.x,x[i].x);hi.y=std::max(hi.y,x[i].y);hi.z=std::max(hi.z,x[i].z);
    }
    int nx=int((double(hi.x)-lo.x)/side)+1,ny=int((double(hi.y)-lo.y)/side)+1,nz=int((double(hi.z)-lo.z)/side)+1;
    if(nx<1||ny<1||nz<1||int64_t(nx)*ny*nz>8000000)throw std::runtime_error("Cell extent");
    int count=nx*ny*nz;
    auto id=[=](int a,int b,int c){return a+nx*(b+ny*c);};
    std::vector<int> row(count+1),indices(n);
    std::vector<Cell> v(n);
    for(int i=0;i<n;i++){
        auto r=x[i];
        Cell u={int((double(r.x)-lo.x)/side),int((double(r.y)-lo.y)/side),int((double(r.z)-lo.z)/side)};
        v[i]=u;row[id(u.a,u.b,u.c)+1]++;
    }
    std::partial_sum(row.begin(),row.end(),row.begin());
    auto q=row;
    for(int i=0;i<n;i++){auto u=v[i];indices[q[id(u.a,u.b,u.c)]++]=i;}
    std::vector<Point> sorted(n);
    for(int i=0;i<n;i++)sorted[i]=x[indices[i]];
    int threads=std::min(8,std::max(1,n/2048));
    std::vector<Bin> hist(threads);
    auto evaluate=[&](int t){
        auto& b=hist[t];
        b.fill(0);
        for(int p=64*t;p<n;p+=threads*64){
            for(int j=p;j<std::min(n,p+64);j++){
                int i=indices[j];auto c=v[i];auto r=x[i];
                for(int l=std::max(0,c.c-1);l<=std::min(nz-1,c.c+1);l++)
                for(int h=std::max(0,c.b-1);h<=std::min(ny-1,c.b+1);h++){
                    int first=id(std::max(0,c.a-1),h,l),last=id(std::min(nx-1,c.a+1),h,l);
                    int start=std::max(j+1,row[first]),end=row[last+1];
                    for(int k=start;k<end;k++){
                        double d2=norm2(r,sorted[k]);
                        if(d2>=225.)continue;
                        double d=std::sqrt(d2);
                        if(mode==0){b[std::min(149,int(d*10.))]++;continue;}
                        int m=indices[k];
                        bool contact=d2<64.&&chain[m]!=chain[i];
                        if(contact)b[150]++;
                        if(mode==1){
                            double r2=norm2(y[i],y[m]);double error=std::abs(std::sqrt(r2)-d);
                            if(contact&&r2<64.)b[151]++;
                            b[152]++;
                            b[153]+=error<.5;b[154]+=error<1.;b[155]+=error<2.;b[156]+=error<4.;
                        }
                    }
                }
            }
        }
    };
    std::thread jobs[8];
    for(int t=1;t<threads;t++)jobs[t]=std::thread(evaluate,t);
    evaluate(0);
    for(int t=1;t<threads;t++)jobs[t].join();
    std::fill_n(out,162,0);
    for(auto& bin:hist)for(int j=0;j<162;j++)out[j]+=bin[j];
}
}
extern "C" int shell4(int n,const Point* x,const Point* y,const int* chain,int mode,uint64_t* out){
    try{shell(n,x,y,chain,mode,out);return 0;}catch(...){return 1;}
}
