// (c) 2026 Vlad-Andrei Pomirleanu

extern "C" const char* sigma_partition_owner() {
    return "(c) 2026 Vlad-Andrei Pomirleanu";
}
// Cooperative non-crossing stacks. All output indices use zero origin.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <vector>

namespace {
using real = double;
constexpr int loop = 4;
struct Table {
    std::vector<real> q, h, v, bq, bh, bu;
    std::vector<int> choice, inner;
    std::vector<uint8_t> extend;
    void size(int n) {
        q.resize(n); h.resize(n); v.resize(n);
        bq.assign(n,0); bh.assign(n,0); bu.assign(n,0);
        choice.resize(n); inner.resize(n); extend.resize(n);
    }
};
thread_local Table t;
struct Span {int left, right, state;};

real complete(int n,const uint8_t* x,const real* w, real init,real stack,float* marginal,int* pair,real* mode) {
    t.size(n*n);
    const int stride=n-1;
    auto q=t.q.data(), h=t.h.data(), v=t.v.data();
    auto bq=t.bq.data(), bh=t.bh.data(), bu=t.bu.data();
    std::vector<real> u(n,1), vu(n,1), vh(n,0);
    for(int i=n-1;i>=0;--i) {
        const int row=i*n;
        const real* weights=w+4*x[i];
        q[row+i]=v[row+i]=1;
        t.choice[row+i]=-1;
        for(int j=i+1;j<n;++j){
            q[row+j]=q[row+n+j]; v[row+j]=v[row+n+j]; t.choice[row+j]=-1;
        }
        // Values of the next row are still required at column k-1.
        real last_u=1,last_vu=1,last_vh=0;
        for(int k=i;k<n;++k) {
            const int d=row+k;
            const real old_u=u[k],old_vu=vu[k],old_vh=vh[k];
            u[k]=q[d];vu[k]=v[d];t.inner[d]=t.choice[d];
            const real a=(k-i>=loop)?weights[x[k]]:0;
            h[d]=vh[k]=0;
            if(a>0){
                const real mult=a*stack;
                h[d]=a*last_u+mult*h[d+stride];
                t.extend[d]=(stack*last_vh>last_vu);
                vh[k]=a*std::max(last_vu,stack*last_vh);
                const real b=init*mult*h[d+stride];
                const real vb=init*mult*last_vh;
                if(b>0){
                    q[d]+=b;
                    if(vb>v[d]){v[d]=vb; t.choice[d]=k;}
                    const int tail=(k+1)*n;
                    for(int j=k+1;j<n;++j){
                        q[row+j]+=b*q[tail+j];
                        const real candidate=vb*v[tail+j];
                        if(candidate>v[row+j]){
                            v[row+j]=candidate; t.choice[row+j]=k;
                        }
                    }
                }
            }
            last_u=old_u;last_vu=old_vu;last_vh=old_vh;
        }
    }
    const real z=q[n-1];
    if(!std::isfinite(z)||z<1)return -1;
    bq[n-1]=1/z;
    for(int i=0;i<n;++i){
        const int row=i*n;
        const real* weights=w+4*x[i];
        for(int j=i;j<n;++j) bu[row+j]+=bq[row+j];
        for(int k=i+loop;k<n;++k){
            const real a=weights[x[k]];
            if(a==0)continue;
            const int d=row+k;
            const real b=init*a*stack*h[d+stride];
            real db=bq[d];
            if(b>0){
                const int tail=(k+1)*n;
                for(int j=k+1;j<n;++j){
                    db+=bu[row+j]*q[tail+j];
                    bq[tail+j]+=bu[row+j]*b;
                }
            }
            bu[d+stride]+=bh[d]*a;
            bh[d+stride]+=(bh[d]+init*db)*stack*a;
            marginal[d]=marginal[k*n+i]=float(db*b+bh[d]*h[d]);
        }
        for(int j=i+1;j<n;++j)bq[row+n+j]+=bu[row+j];
    }
    // Trace an optimum. U excludes a pair between both endpoints.
    std::vector<Span> todo{{0,n-1,0}};
    while(!todo.empty()){
        auto [i,j,state]=todo.back();todo.pop_back();
        if(j-i<loop)continue;
        int d=i*n+j;
        if(state==2){
            pair[i]=j;pair[j]=i;
            todo.push_back({i+1,j-1,t.extend[d]?2:1});
        }else{
            int k=state==0?t.choice[d]:t.inner[d];
            if(k<0)todo.push_back({i+1,j,0});
            else{
                pair[i]=k;pair[k]=i;
                todo.push_back({i+1,k-1,2});
                todo.push_back({k+1,j,0});
            }
        }
    }
    *mode=v[n-1];
    return z;
}

// Above the exact range, disjoint intervals of width W can contain stacks.
// Prefix rescaling bounds the partition and optimum for arbitrarily long chains.
real banded(int n,int width,const uint8_t* x,const real* w,real init,real stack,
            float* upper,int* pair,real* mode){
    const int count=n*width;
    t.size(count);
    auto h=t.h.data(), v=t.v.data(), bh=t.bh.data();
    std::fill_n(h,count,0);std::fill_n(v,count,0);
    std::vector<real> q(n+1), best(n+1), flow(n+1);
    std::vector<int> first(n+1,-1);
    for(int j=0;j<n;++j){
        real temp=1;
        best[j+1]=best[j];
        for(int d=loop;d<=std::min(j,width-1);++d){
            const int i=j-d, ij=i*width+d, mid=ij+width-2;
            const real a=w[4*x[i]+x[j]];
            if(a==0)continue;
            h[ij]=a*(1+stack*h[mid]);
            t.extend[ij]=stack*v[mid]>1;
            v[ij]=a*std::max(1.,stack*v[mid]);
            if(h[mid]>0){
                real b=init*a*stack*h[mid];
                temp+=std::exp(q[i]-q[j])*b;
                real vb=best[i]+std::log(init*a*stack*v[mid]);
                if(vb>best[j+1]){best[j+1]=vb;first[j+1]=i;}
            }
        }
        q[j+1]=q[j]+std::log(temp);
    }
    flow[n]=1;
    for(int j=n-1;j>=0;--j){
        flow[j]+=flow[j+1]*std::exp(q[j]-q[j+1]);
        for(int d=loop;d<=std::min(j,width-1);++d){
            int i=j-d, ij=i*width+d, mid=ij+width-2;
            const real a=w[4*x[i]+x[j]];
            if(a==0)continue;
            real db=flow[j+1]*std::exp(q[i]-q[j+1]);
            real weight=db*init*a*stack*h[mid];
            flow[i]+=weight;
            bh[mid]+=(bh[ij]+init*db)*a*stack;
            upper[ij]=float(weight+bh[ij]*h[ij]);
        }
    }
    for(int j=n-1;j>=0;){
        int i=first[j+1];
        if(i<0){--j;continue;}
        int next=i-1;pair[i]=j;pair[j]=i;++i;--j;
        while(i<j){
            pair[i]=j;pair[j]=i;
            if(!t.extend[i*width+j-i])break;
            ++i;--j;
        }
        j=next;
    }
    *mode=best[n];
    return q[n];
}
}
extern "C" int partition(int n,int width,const uint8_t *x,const real *w,real init,real stack,
                         float *p,int *pair,real *logs){
    if(n<1||width<=0||width>n||n>1000000||init<=0||stack<=0)return 1;
    std::fill_n(p,n*width,0);
    std::fill_n(pair,n,-1);
    if(n<=300&&width==n){
        real z=complete(n,x,w,init,stack,p,pair,logs+1);
        if(z<1)return 2;
        logs[0]=std::log(z);logs[1]=std::log(logs[1]);
    }else{
        logs[0]=banded(n,width,x,w,init,stack,p,pair,logs+1);
    }
    return 0;
}
