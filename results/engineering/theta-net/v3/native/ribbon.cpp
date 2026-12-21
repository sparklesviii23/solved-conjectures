// (c) 2026 Vlad-Andrei Pomirleanu
// An ordered loop tree and four simultaneous elastic sheets. Every edge is processed twice.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <vector>
#include <limits>
#include <dispatch/dispatch.h>
extern "C" const char* ribbon_owner(){return "(c) 2026 Vlad-Andrei Pomirleanu";}
namespace {
struct Pt {
    float x,y,z;
    Pt operator+(Pt b)const{return {x+b.x,y+b.y,z+b.z};}
    Pt operator-(Pt b)const{return {x-b.x,y-b.y,z-b.z};}
    Pt operator*(float f)const{return {x*f,y*f,z*f};}
};
float sq(Pt a){return a.x*a.x+a.y*a.y+a.z*a.z;}
float len(Pt a){return std::sqrt(sq(a)+.0025f);}
Pt transverse(Pt a,Pt b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
Pt unit(Pt a){return a*(1.f/len(a));}
struct Interval {int lo,hi;Pt start,end,normal;};
inline Pt force(Pt x,Pt y,float target,float mass){
    Pt r=x-y;
    return r*((target/len(r)-1.f)*mass);
}
}
extern "C" int ribbon_seed3(int n,const uint8_t* symbol,const int* mate,const float* bands,Pt* x) {
    if(n<256 || n>131072)return 1;
    std::vector<Interval> queue;
    queue.push_back({0,n-1,{0,0,0},{5.9f,0,0},{0,0,1}});
    std::vector<int> sites;
    while(!queue.empty()){
        Interval span=queue.back();queue.pop_back();
        int a=span.lo,b=span.hi;
        if(a>b)continue;
        sites.clear();
        for(int i=a;i<=b;i++){
            int j=mate[i];
            sites.push_back(i);
            if(j>i){
                if(j>b||mate[j]!=i)return 2;
                sites.push_back(j);i=j;
            }
        }
        int count=int(sites.size());
        Pt e=unit(span.end-span.start);
        Pt normal=unit(span.normal);
        Pt f=unit(transverse(normal,e));
        if(sq(f)<.25f)f=unit(transverse({0,1,0},e));
        Pt center=(span.start+span.end)*.5f;
        float perim=5.9f*(count+1);
        for(int id:sites)if(mate[id]>id)perim+=9.25f;
        float r=std::max(3.f,perim/6.28318530718f);
        float walk=2.95f;
        for(int k=0;k<count;k++){
            int i=sites[k];
            float phase=(walk+2.95f)/r;
            Pt offset=normal*((float(symbol[i])-1.5f)*.7f+.35f*bands[4*i]);
            x[i]=center+(e*std::sin(phase)+f*(1.f-std::cos(phase)))*r+offset;
            walk+=(mate[i]>i?15.15f:5.9f);
        }
        for(int id=0;id<count;id++){
            int i=sites[id],j=mate[i];
            if(j<=i)continue;
            int k=1;
            while(i+k<j-k && mate[i+k]==j-k)++k;
            Pt c=(x[i]+x[j])*.5f;
            Pt u=unit(x[j]-x[i]);
            Pt v=unit(transverse(normal,u));
            if(sq(v)<.5f)v=f;
            Pt w=unit(transverse(u,v));
            for(int t=0;t<k;t++){
                float angle=.45375896f*t;
                Pt d=(u*std::cos(angle)+v*std::sin(angle))*7.575f;
                Pt base=c+w*(2.8f*t);
                x[i+t]=base-d;x[j-t]=base+d;
            }
            queue.push_back({i+k,j-k,x[i+k-1],x[j-k+1],unit(v+w*.25f)});
            ++id;
        }
    }
    return 0;
}
extern "C" int ribbon_sheets3(int n,const uint8_t* symbol,const int* mate,const float* bands,
                               const Pt* seed,const Pt* response,Pt* sheets,double* energies,int* pairs){
    if(n<256 || n>131072)return 1;
    std::fill_n(pairs,6,-1);
    // Contour buckets are logarithmically spaced. Each trial is decided without a position label.
    for(int t=0;t<3;t++){
        float best=-1.e25f;
        for(int i=0;i<n;i++){
            for(int d:{12,16,24,32,48,64,96,128,256,512,1024,2048,4096,8192,16384,32768,65536}){
                int j=i+d;
                if(j>=n)break;
                if(mate[i]==j)continue;
                bool free=true;
                for(int l=0;l<2*t;l++)if(std::abs(i-pairs[l])<4||std::abs(j-pairs[l])<4) free=false;
                if(!free)continue;
                float f=1.f*(symbol[i]+symbol[j]==3)+bands[4*i+2]+bands[4*j+2];
                float r=len(seed[i]-seed[j]);
                float value=f-.12f*std::abs(r-7.f)-.002f*len(response[i]-response[j]);
                if(value>best){best=value;pairs[2*t]=i;pairs[2*t+1]=j;}
            }
        }
    }
    if(pairs[4]<0)return 2;
    dispatch_apply(4,dispatch_get_global_queue(QOS_CLASS_USER_INITIATED,0),^(size_t p){
        Pt* x=sheets+n*p;
        std::vector<Pt> y(n);
        for(int i=0;i<n;i++)x[i]=seed[i]+(response[i]-seed[i])*.21f;
        for(int step=0;step<24;step++){
            for(int i=0;i<n;i++){
                Pt v=x[i];
                Pt f=(seed[i]-v)*.011f;
                if(i>0)f=f+force(v,x[i-1],5.9f,.30f);
                if(i+1<n)f=f+force(v,x[i+1],5.9f,.30f);
                int j=mate[i];
                if(j>=0){
                    f=f+force(v,x[j],15.15f,.25f);
                    if(j>0 && i+1<n && mate[i+1]==j-1)f=f+force(v,x[j-1],14.1f,.075f);
                    if(j+1<n && i>0 && mate[i-1]==j+1)f=f+force(v,x[j+1],16.8f,.075f);
                }
                y[i]=v+f;
            }
            for(int h=0;h<int(p);h++){
                int i=pairs[2*h],j=pairs[2*h+1];
                Pt delta=force(y[i],y[j],6.35f,.38f);
                y[i]=y[i]+delta;y[j]=y[j]-delta;
            }
            std::copy(y.begin(),y.end(),x);
        }
        double energy=0.;
        for(int i=0;i<n;i++){
            float v=0;
            if(i){float d=len(x[i-1]-x[i])-5.9f;v+=d*d;}
            if(mate[i]>i){float d=len(x[mate[i]]-x[i])-15.15f;v+=.65f*d*d;}
            energy+=v+.01f*sq(x[i]-seed[i]);
        }
        for(int k=0;k<int(p);k++){
            float d=len(x[pairs[2*k]]-x[pairs[2*k+1]])-6.35f;
            energy+=d*d-12.f;
        }
        energies[p]=energy;
    });
    return 0;
}
