// (c) 2026 Vlad-Andrei Pomirleanu
// Pivoted Cholesky on descriptors and on each conditional local kernel.
// All products have a bounded number of columns. A spatial pair table is absent.
#include <cstdint>
#include <cmath>
#include <vector>
#include <array>
#include <thread>
#include <atomic>
#include <algorithm>
#include <numeric>
#include <stdexcept>
#include <cstring>

namespace {
constexpr int L=64,G=16,B=8,D=24,F=64;
struct Row {
    float a[D]{},cross[D]{},res[B]{},len=0,diag=0;
};
struct Leaf {
    int pivot[B];
    double gram[B][D]{};
};
struct alignas(64) Factor {
    const int n,g,b,k;
    const float* f;
    const float* x;
    const int* near;
    float *out,*tri,*low;
    int *piv,*order,*inverse;
    std::vector<Row> r;
    std::vector<Leaf> leaf;
    double gram[G][G+1]{};
    int anchor[G];
    double trace[3]{};
    int start(int i)const{return inverse[i]/L;}
    Factor(int n,int g,int b,int k,const float* f,const float* x,const int* near,
           float* out,float* tri,float* low,int* piv,int* order,int* inverse):
        n(n),g(g),b(b),k(k),f(f),x(x),near(near),out(out),tri(tri),low(low),
        piv(piv),order(order),inverse(inverse),r(n),leaf((n+L-1)/L){}
    template<class T> void parallel(int count,T fn) {
        if(n<4096){for(int i=0;i<count;i++)fn(i);return;}
        std::atomic<int> next(0);
        std::vector<std::jthread> pool;
        for(int p=0;p<8;p++)pool.emplace_back([&]{
            int i;
            while((i=next.fetch_add(1))<count)fn(i);
        });
    }
    static float dot(const float* a,const float* b,int d) {
        float s0=0,s1=0,s2=0,s3=0;
        int j=0;
        for(;j+3<d;j+=4){
            s0+=a[j]*b[j];s1+=a[j+1]*b[j+1];s2+=a[j+2]*b[j+2];s3+=a[j+3]*b[j+3];
        }
        for(;j<d;j++)s0+=a[j]*b[j];
        return (s0+s1)+(s2+s3);
    }
    float kernel(int i,int j)const{
        if(i==j)return 1.015f;
        float c=dot(f+64*i,f+64*j,F)*r[i].len*r[j].len;
        float u=x[3*i]-x[3*j],v=x[3*i+1]-x[3*j+1],w=x[3*i+2]-x[3*j+2];
        float s=.5f+.5f*c;
        return .5f*(s*s+std::exp(-.0078125f*(u*u+v*v+w*w)));
    }
    float base(int i,int j)const{
        return dot(r[i].a,r[j].a,g+(start(i)==start(j)?b:0));
    }
    float entry(int i,int j)const{
        float v=base(i,j);
        for(int s=0;s<k;s++)if(near[16*i+s]==j)return v+r[i].res[s];
        return v;
    }
    void select(int lower,int upper,int col,int rank,int* indices,bool local){
        // Use the original vertex index for an exact tie between residuals.
        for(int l=col;l<col+rank;l++){
            int p=-1;float top=0.f;
            for(int t=lower;t<upper;t++){
                int i=local?order[t]:t;
                if(r[i].diag>top||(r[i].diag==top&&i<p)){top=r[i].diag;p=i;}
            }
            indices[l-col]=p;
            if(p<0||top<1.e-7f){indices[l-col]=-1;continue;}
            float h=std::sqrt(top);
            for(int t=lower;t<upper;t++){
                int i=local?order[t]:t;
                float z=i==p?h:(r[i].diag<=0?0.f:(kernel(i,p)-dot(r[i].a,r[p].a,l))/h);
                r[i].a[l]=z;
                r[i].diag=i==p?0.f:std::max(0.f,r[i].diag-z*z);
            }
        }
    }
    void compute(){
        for(int i=0;i<n;i++){
            float ff=dot(f+64*i,f+64*i,F);
            if(!(ff>0))throw std::runtime_error("Descriptor norm");
            r[i].len=1.f/std::sqrt(ff);r[i].diag=1.015f;trace[0]+=r[i].diag;
        }
        select(0,n,0,g,anchor,false);
        for(int i=0;i<n;i++){
            trace[1]+=r[i].diag;
            for(int j=0;j<g;j++)for(int l=0;l<g;l++)gram[j][l]+=double(r[i].a[j])*r[i].a[l];
        }
        parallel(leaf.size(),[&](int h){
            int end=std::min(n,(h+1)*L);
            auto& box=leaf[h];
            select(h*L,end,g,b,box.pivot,true);
            for(int t=h*L;t<end;t++){
                auto a=r[order[t]].a;
                for(int l=0;l<b;l++)for(int j=0;j<g+b;j++)box.gram[l][j]+=double(a[g+l])*a[j];
            }
        });
        for(int i=0;i<n;i++)trace[2]+=r[i].diag;
        std::copy(anchor,anchor+g,piv);
        parallel(leaf.size(),[&](int h){
            int end=std::min(n,(h+1)*L);
            std::copy(leaf[h].pivot,leaf[h].pivot+b,piv+g+h*b);
            for(int t=h*L;t<end;t++){
                int i=order[t];auto& u=r[i];const auto& loc=leaf[h];
                for(int j=0;j<g;j++){
                    double a=0.;
                    for(int l=0;l<g;l++)a+=gram[j][l]*u.a[l];
                    for(int l=0;l<b;l++)a+=loc.gram[l][j]*u.a[g+l];
                    u.cross[j]=float(a);
                }
                for(int j=0;j<b;j++){
                    double a=0.;
                    for(int l=0;l<g+b;l++)a+=loc.gram[j][l]*u.a[l];
                    u.cross[g+j]=float(a);
                }
                for(int j=0;j<k;j++){
                    int p=near[16*i+j];
                    float rr=kernel(i,p)-base(i,p);u.res[j]=rr;
                    for(int l=0;l<g+(start(p)==h?b:0);l++)u.cross[l]+=rr*r[p].a[l];
                }
                if(low)std::copy(u.a,u.a+g+b,low+25*i);
            }
        });
        parallel(leaf.size(),[&](int h){
            for(int t=h*L;t<std::min(n,(h+1)*L);t++){
                int i=order[t];float* a=out+64*i;float* v=tri+64*i;
                float s=0.f,d=0.f;
                for(int l=0;l<g+b+k;l++){
                    int p=l<g?anchor[l]:l<g+b?leaf[h].pivot[l-g]:near[16*i+l-g-b];
                    if(p<0)continue;
                    float p1=entry(i,p),p2=triangle(i,p);
                    float group=l<g?1.f/g:l<g+b?1.f/b:1.f/k;
                    p1*=group;p2*=group;
                    for(int j=0;j<64;j++){
                        float w=f[p*64+j];a[j]+=p1*w;v[j]+=p2*w;
                    }
                    s+=std::abs(p1);d+=std::abs(p2);
                }
                for(int j=0;j<64;j++){
                    a[j]/=s+.001f;
                    v[j]/=d+.001f;
                }
            }
        });
    }
    float triangle(int i,int p)const{
        // Compute (A A^T)[i,p] without visiting non-requested output pairs.
        int h=start(p);const auto& box=leaf[h];
        float val=dot(r[i].cross,r[p].a,g+(start(i)==h?b:0));
        if(start(i)!=h&&b){
            for(int j=0;j<b;j++){
                double v=0;
                for(int l=0;l<g;l++)v+=r[i].a[l]*box.gram[j][l];
                val+=r[p].a[g+j]*float(v);
            }
            for(int l=0;l<k;l++){
                int t=near[i*16+l];
                if(start(t)==h)val+=r[i].res[l]*dot(r[t].a+g,r[p].a+g,b);
            }
        }
        for(int l=0;l<k;l++)val+=entry(i,near[p*16+l])*r[p].res[l];
        return val;
    }
};
}

extern "C" int factor(int n,int g,int b,int k,const float* f,const float* x,
                     const int* near,int* order,int* inv,float* out,float* tri,float* low,
                     int* piv,double* stat,int queries,const int* pairs,float* results){
    try{
        if(n<16||g>G||b>B||k>B||g+b+k>32||g<1||b<0||k<1)return -1;
        for(int i=0;i<n;i++){
            if(order[i]<0||order[i]>=n||inv[order[i]]!=i)return -2;
            for(int j=0;j<k;j++)if(near[16*i+j]<0||near[16*i+j]>=n||near[16*i+j]==i)return -3;
        }
        Factor m(n,g,b,k,f,x,near,out,tri,low,piv,order,inv);m.compute();
        for(int j=0;j<3;j++)stat[j]=m.trace[j];
        stat[3]=n*sizeof(Row)+m.leaf.size()*sizeof(Leaf)+sizeof(Factor);
        for(int j=0;j<queries;j++){
            int a=pairs[2*j],b=pairs[2*j+1];
            if(std::min(a,b)<0||std::max(a,b)>=n)return -4;
            results[2*j]=m.entry(a,b);
            results[2*j+1]=m.triangle(a,b);
        }
        return 0;
    } catch(...) {return -5;}
}
