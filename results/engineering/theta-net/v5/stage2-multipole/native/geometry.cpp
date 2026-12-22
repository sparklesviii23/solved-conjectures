// (c) 2026 Vlad-Andrei Pomirleanu
// Fixed-width exponential kernels, two levels of pivoted Cholesky and exact 3-D neighbor queries.
#include <algorithm>
#include <array>
#include <atomic>
#include <cmath>
#include <cstdint>
#include <limits>
#include <thread>
#include <vector>
namespace spatial {
constexpr int B=64,M=5,MG=24,ML=8;
constexpr double diagonal=1.+1e-5;
constexpr double length[M]={1.5,4.5,13.5,40.,120.};
template<class F> void parallel(int n, int grain, F act) {
    if(n<=grain) { act(0,n);return; }
    std::atomic<int> next{0};
    auto work=[&]() {
        for(int a;(a=next.fetch_add(grain,std::memory_order_relaxed))<n;)act(a,std::min(n,a+grain));
    };
    std::thread pool[7];int count=std::min(7,(n-1)/grain);
    for(int i=0;i<count;i++)pool[i]=std::thread(work);
    work();
    for(int i=0;i<count;i++)pool[i].join();
}
inline double dist2(const double* x,const double* y) {
    double a=x[0]-y[0],b=x[1]-y[1],c=x[2]-y[2];
    return a*a+b*b+c*c;
}
struct node {
    int a,b,start=-1,count=0;
    double lo[3],hi[3];
    double bound(const double* p)const {
        double d=0;
        for(int j=0;j<3;j++){
            double x=std::max(0.,std::max(lo[j]-p[j],p[j]-hi[j]));
            d+=x*x;
        }
        return d;
    }
};
struct neighbors {
    const double* x;
    const uint64_t* code;
    std::vector<node> cells;
    void split(int id,int a,int b,int shift) {
        node t={a,b};
        for(int j=0;j<3;j++)t.lo[j]=t.hi[j]=x[3*a+j];
        for(int i=a+1;i<b;i++)for(int j=0;j<3;j++){
            t.lo[j]=std::min(t.lo[j],x[3*i+j]);t.hi[j]=std::max(t.hi[j],x[3*i+j]);
        }
        while(shift>=0 && code[a]>>shift==code[b-1]>>shift)shift-=3;
        if(b-a>24 && shift>=0) {
            int edge[9]={a};int k=0;
            for(int i=a+1;i<b;i++)if(code[i]>>shift!=code[i-1]>>shift)edge[++k]=i;
            edge[++k]=b;t.start=int(cells.size());t.count=k;cells.resize(t.start+k);
            for(int j=0;j<k;j++)split(t.start+j,edge[j],edge[j+1],shift-3);
        }
        cells[id]=t;
    }
    struct best {
        double d[16];int label[16];
        best() {for(int j=0;j<16;j++){d[j]=INFINITY;label[j]=-1;}}
        void insert(double r,int i) {
            if(r>d[15] || (r==d[15] && i>label[15]))return;
            int k=15;
            while(k>0 && (r<d[k-1] || (r==d[k-1] && i<label[k-1]))){
                d[k]=d[k-1];label[k]=label[k-1];--k;
            }
            d[k]=r;label[k]=i;
        }
    };
    void search(int id,int i,best& v)const {
        const node& q=cells[id];const double* p=x+3*i;
        if(q.count==0){
            for(int j=q.a;j<q.b;j++)if(i!=j)v.insert(dist2(p,x+3*j),j);
            return;
        }
        std::pair<double,int> list[8];int count=0;
        for(int j=q.start;j<q.start+q.count;j++) {
            double r=cells[j].bound(p);
            if(r<=v.d[15])list[count++]={r,j};
        }
        std::sort(list,list+count);
        for(int k=0;k<count && list[k].first<=v.d[15];k++)search(list[k].second,i,v);
    }
};
extern "C" int morton_neighbors(int n,const double* x,const uint64_t* code,int* out) {
    if(n<16 || n>1048576)return 1;
    neighbors tree{x,code,{}};
    tree.cells.resize(1);tree.split(0,0,n,60);
    parallel(n,2048,[&](int a,int b){
        for(int i=a;i<b;i++){
            neighbors::best v;tree.search(0,i,v);
            for(int j=0;j<16;j++)out[i*16+j]=v.label[j]<0?i:v.label[j];
        }
    });
    return 0;
}
inline double kernel(double r,int m,bool same){return std::exp(-r/length[m])*(same?1.:.96);}
inline double dot(const double* x,const double* y,int d){
    double p=0,q=0;int j=0;
    for(;j+1<d;j+=2){p+=x[j]*y[j];q+=x[j+1]*y[j+1];}
    return p+q+(j<d?x[j]*y[j]:0.);
}
inline int choose(double* resid,int n,const int* rank=nullptr) {
    double maximum=-1.;int pivot=-1;
    for(int i=0;i<n;i++) {
        double score=0.;
        for(int m=0;m<M;m++)score+=resid[i*M+m];
        if(score>maximum || (score==maximum && rank && rank[i]<rank[pivot])){maximum=score;pivot=i;}
    }
    return maximum>1.e-10?pivot:-1;
}
extern "C" int two_level(int n,int g,int l,const double* x,const int* species,const int* rank,
                        int* gc,int* lc,float* ug,float* ul,double* trace){
    if(n<16 || n>1048576 || g>MG || l>ML || g<1 || l<0)return 1;
    int nb=(n+B-1)/B;
    // The full precision work array contains only pivot columns. No site-site kernel.
    std::vector<double> global(size_t(n)*M*g),res(size_t(n)*M,diagonal);
    for(int p=0;p<std::min(g,n);p++) {
        int j=choose(res.data(),n,rank);
        if(j<0)return 2;
        gc[p]=j;
        double inv[M];
        for(int m=0;m<M;m++)inv[m]=1./std::sqrt(res[j*M+m]);
        parallel(n,8192,[&](int a,int b){
            for(int i=a;i<b;i++){
                double r=std::sqrt(dist2(x+3*i,x+3*j));
                for(int m=0;m<M;m++) {
                    double* u=global.data()+(i*M+m)*g;
                    const double* base=global.data()+(j*M+m)*g;
                    double k=i==j?diagonal:kernel(r,m,species[i]==species[j]);
                    double z=(k-dot(u,base,p))*inv[m];u[p]=z;
                    res[i*M+m]=i==j?0.:std::max(0.,res[i*M+m]-z*z);
                }
            }
        });
    }
    parallel(nb,64,[&](int a,int b){
        for(int s=a;s<b;s++){
            const int size=std::min(B,n-B*s);double* resid=res.data()+B*s*M;
            double local[B*M*ML]={};double* t=trace+s*2*M;
            for(int h=0;h<size;h++)for(int m=0;m<M;m++) {
                t[m]+=resid[h*M+m];
                const double* u=global.data()+((s*B+h)*M+m)*g;
                float* dest=ug+((s*M+m)*B+h)*g;
                for(int p=0;p<g;p++)dest[p]=float(u[p]);
            }
            for(int p=0;p<std::min(l,size);p++){
                int k=choose(resid,size);if(k<0)break;
                int j=s*B+k;lc[s*l+p]=j;
                double inv[M];
                for(int m=0;m<M;m++)inv[m]=1./std::sqrt(resid[k*M+m]);
                for(int h=0;h<size;h++){
                    int i=s*B+h;
                    double r=std::sqrt(dist2(x+3*i,x+3*j));
                    for(int m=0;m<M;m++){
                        double* u=local+(h*M+m)*l;
                        const double* other=local+(k*M+m)*l;
                        const double* ug1=global.data()+(i*M+m)*g;
                        const double* ug2=global.data()+(j*M+m)*g;
                        double z=((i==j?diagonal:kernel(r,m,species[i]==species[j]))
                                 -dot(ug1,ug2,g)-dot(u,other,p))*inv[m];
                        u[p]=z;resid[h*M+m]=i==j?0.:std::max(0.,resid[h*M+m]-z*z);
                        ul[((s*M+m)*B+h)*l+p]=float(z);
                    }
                }
            }
            for(int h=0;h<size;h++)for(int m=0;m<M;m++)t[M+m]+=resid[h*M+m];
        }
    });
    return 0;
}
}
