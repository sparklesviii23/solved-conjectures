// (c) 2026 Vlad-Andrei Pomirleanu
// Stable row binning of undirected edges, moment restriction and ordered local frames.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <vector>

namespace {
struct Edge { int b; float w,d; };
struct Moments { double mass,first,second; int row; };
constexpr int MaxSites = 1<<20;
constexpr int MaxEdges = 1<<25;
struct Vec {
    double x,y,z;
    Vec operator-(Vec b) const {return {x-b.x,y-b.y,z-b.z};}
    double square() const {return (x*x+y*y)+z*z;}
    Vec cross(Vec b) const {return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
    Vec unit() const {
        double norm=std::max(std::sqrt(square()),1.e-30);
        return {x/norm,y/norm,z/norm};
    }
};
static_assert(sizeof(Vec)==3*sizeof(double));
}

extern "C" int project_moments(int n,int m,int e,const int *group,
    const int *a,const int *b,const float *d,const float *w,
    int *out_a,int *out_b,float *out_d,float *out_w,double *intercept) {
    if(n<=0 || n>MaxSites || m<=0 || m>n || e<0 || e>MaxEdges) return -1;
    try {
        std::vector<int> start(m+1,0);
        for(int i=0;i<n;++i) if(unsigned(group[i])>=unsigned(m)) return -2;
        for(int i=0;i<e;++i) {
            if(unsigned(a[i])>=unsigned(n) || unsigned(b[i])>=unsigned(n)) return -3;
            ++start[std::min(group[a[i]],group[b[i]])+1];
        }
        for(int i=1;i<=m;++i) start[i]+=start[i-1];
        auto fill=start;
        std::vector<Edge> packet(e);
        for(int i=0;i<e;++i) {
            int u=group[a[i]], v=group[b[i]];
            packet[fill[std::min(u,v)]++]={std::max(u,v),w[i],d[i]};
        }
        std::vector<Moments> pool(m,Moments{0.,0.,0.,-1});
        std::vector<int> ids;
        int used=0;
        double constant=0.;
        for(int i=0;i<m;++i) {
            ids.clear();
            for(int j=start[i];j<start[i+1];++j) {
                const Edge h=packet[j];
                Moments &z=pool[h.b];
                if(z.row!=i) {
                    z={0.,0.,0.,i};
                    ids.push_back(h.b);
                }
                const double wd=double(h.w)*double(h.d);
                z.mass+=double(h.w);
                z.first+=wd;
                z.second+=wd*double(h.d);
            }
            std::sort(ids.begin(),ids.end());
            for(int id:ids) {
                const Moments &z=pool[id];
                if(i==id) {constant+=z.second;continue;}
                const double length=z.first/std::max(z.mass,1.e-14);
                constant+=z.second-z.first*length;
                out_a[used]=i; out_b[used]=id;
                out_d[used]=float(length); out_w[used]=float(z.mass);
                ++used;
            }
        }
        *intercept=constant;
        return used;
    } catch(...) {return -4;}
}

extern "C" int ordered_frames(int n,int k,const Vec *centers,const int *near,Vec *out) {
    if(n<3 || n>MaxSites || k<0 || k>16) return -1;
    const int shifts[5]={1,2,3,n/3,std::max(1,n/2)};
    int bad=0;
    for(int i=0;i<n;++i) {
        Vec first{},second{};
        bool have=false,full=false;
        for(int j=0;j<k+5;++j) {
            int index=j<k?near[i*k+j]:(i+shifts[j-k])%n;
            if(index<0) continue;
            if(index>=n) return -2;
            Vec v=centers[index]-centers[i];
            if(!(v.square()>1.e-20)) continue;
            if(!have) {first=v;have=true;continue;}
            if(first.cross(v).square()>1.e-16*std::max(1.e-14,first.square()*v.square())) {
                second=v;full=true;break;
            }
        }
        if(!full) {
            out[3*i]={1.,0.,0.};out[3*i+1]={0.,1.,0.};out[3*i+2]={0.,0.,1.};
            ++bad;
        } else {
            const Vec u=first.unit(),h=u.cross(second).unit();
            out[3*i]=u;out[3*i+1]=h.cross(u);out[3*i+2]=h;
        }
    }
    return bad;
}

extern "C" int row_means(int n,int m,int width,const int *group,
                         const float *rows,double *out) {
    if(n<=0 || n>MaxSites || m<=0 || m>n || width<1 || width>32) return -1;
    try {
        std::vector<int> count(m,0);
        std::fill_n(out,m*width,0.);
        for(int i=0;i<n;++i) {
            const int j=group[i];
            if(unsigned(j)>=unsigned(m)) return -2;
            ++count[j];
            for(int k=0;k<width;++k) out[j*width+k]+=double(rows[i*width+k]);
        }
        for(int i=0;i<m;++i) {
            if(!count[i]) return -3;
            for(int k=0;k<width;++k) out[i*width+k]/=count[i];
        }
        return 0;
    } catch(...) {return -4;}
}
