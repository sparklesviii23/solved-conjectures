// (c) 2026 Vlad-Andrei Pomirleanu
// Integer cell ranks and stable radix passes. Each unordered site pair occurs once.
#include <cstdint>
#include <cmath>
#include <algorithm>
#include <vector>
#include <array>
#include <cstring>

namespace {
struct Point {uint64_t key; int i;};
struct Run {uint64_t key;int begin,end;};
constexpr int bits=20;
constexpr int offset=1<<(bits-1);

template<class Fn> int visit(int n,const float *x,float radius,Fn emit,int *peak) {
    std::vector<Point> a(n),b(n);
    for(int i=0;i<n;++i) {
        uint64_t rank=0;
        for(int j=0;j<3;++j) {
            float t=std::floor(x[i*3+j]/radius);
            if(!std::isfinite(t) || std::abs(t)>=offset-2)return 1;
            rank=(rank<<bits) + uint64_t(int(t)+offset);
        }
        a[i]={rank,i};
    }
    for(int start=0;start<60;start+=10) {
        std::array<int,1024> count={};
        for(auto pt:a) count[(pt.key>>start)&1023]++;
        int pos=0;
        for(int &v:count) {int old=v;v=pos;pos+=old;}
        for(auto pt:a) b[count[(pt.key>>start)&1023]++]=pt;
        a.swap(b);
    }
    std::vector<Run> runs;
    runs.reserve(n);
    for(int i=0,j;i<n;i=j) {
        for(j=i+1;j<n && a[j].key==a[i].key;++j){}
        *peak=std::max(*peak,j-i);
        // Reject a singular point cloud before an unbounded local traversal.
        if(j-i>256)return 2;
        runs.push_back({a[i].key,i,j});
    }
    constexpr uint64_t row=1ULL<<bits, slab=row*row;
    // The positive half stencil has 13 offsets, with no carry at the guard cells.
    constexpr uint64_t next[13]={1,row-1,row,row+1,
        slab-row-1,slab-row,slab-row+1,slab-1,slab,slab+1,slab+row-1,slab+row,slab+row+1};
    const float rmax=radius*radius;
    const auto test=[&](int p,int q){
        if(std::abs(p-q)<=1)return;
        float dx=x[p*3]-x[q*3],dy=x[p*3+1]-x[q*3+1],dz=x[p*3+2]-x[q*3+2];
        float r2=dx*dx+dy*dy+dz*dz;
        if(r2<rmax)emit(p,q,r2);
    };
    for(const Run &cell:runs)
        for(int i=cell.begin;i+1<cell.end;++i)
            for(int j=i+1;j<cell.end;++j)test(a[i].i,a[j].i);
    for(const uint64_t shift:next) {
        const Run *it=runs.data(), *stop=it+runs.size();
        for(const auto &left:runs) {
            uint64_t key=left.key+shift;
            while(it!=stop && it->key<key)++it;
            if(it==stop)break;
            if(it->key==key){
                for(int i=left.begin;i<left.end;++i)
                    for(int j=it->begin;j<it->end;++j)test(a[i].i,a[j].i);
                ++it;
            }
        }
    }
    return 0;
}
}

// Emit symmetric exclusion forces. The derivative uses the same discrete cells.
extern "C" int exclude_v2(int n,int sheets,const float *x,float radius,
          float gain,const float *seed,float *out,float *energy,int *stats) {
    if(n<1 || sheets<1 || radius<=0)return 5;
    std::fill_n(out,3*sheets*n,0.f);
    for(int t=0;t<sheets;++t) {
        int count=0, peak=0;
        float value=0.f;
        const float *v=x+t*3*n;
        float *y=out+t*3*n;
        int code=visit(n,v,radius,[&](int i,int j,float r2){
            ++count;
            float r=std::sqrt(r2+1.e-6f), c=gain*std::max(0.f,radius/r-1.f);
            float extra=0.f;
            value+=(r-radius)*(r-radius);
            if(seed) {
                for(int k=0;k<3;++k)
                    extra+=(seed[t*3*n+3*i+k]-seed[t*3*n+3*j+k])*(v[3*i+k]-v[3*j+k]);
                extra*=-gain*radius/(r*r*r);
            }
            for(int k=0;k<3;k++){
                float d=v[3*i+k]-v[3*j+k];
                float z=seed?c*(seed[t*3*n+3*i+k]-seed[t*3*n+3*j+k])+extra*d:c*d;
                y[3*i+k]+=z;
                y[3*j+k]-=z;
            }
        },&peak);
        if(code)return code;
        energy[t]=value;
        stats[2*t]=count;
        stats[2*t+1]=peak;
    }
    return 0;
}

namespace {
struct Contact {
    int i,j;
    float alpha, d[3], factor, slope;
};
}

extern "C" int project_v2(int n,int sheets,int bodies,const int *group,const float *mass,
        const float *x,const float *seed,float *out,int rounds,float radius) {
    if(n<1 || sheets<1 || bodies<1 || rounds<0 || radius<=0)return 5;
    for(int i=0;i<n;++i)if(group[i]<0 || group[i]>=bodies || mass[group[i]]<=0)return 6;
    for(int t=0;t<sheets;++t) {
        const float *src=x+t*3*n;
        float *dest=out+t*3*n;
        std::vector<float> positions(src,src+3*n),move(3*bodies);
        std::vector<Contact> tape;
        for(int iter=0;iter<rounds;iter++){
            float *v=positions.data();
            std::fill(move.begin(),move.end(),0.f);
            int peak=0,changed=0;
            int code=visit(n,v,radius,[&](int i,int j,float){
                int a=group[i],b=group[j];
                if(a==b)return;
                float r2=0.f;
                Contact c;
                c.i=i;c.j=j;
                for(int h=0;h<3;h++){
                    c.d[h]=(v[i*3+h]-v[j*3+h])+(move[a*3+h]-move[b*3+h]);
                    r2+=c.d[h]*c.d[h];
                }
                if(r2>=radius*radius)return;
                ++changed;
                if(r2<1.e-10f){
                    c.d[0]=1.e-5f;c.d[1]=c.d[2]=0;r2=1.e-10f;
                }
                c.alpha=mass[b]/(mass[a]+mass[b]);
                c.factor=(radius+.025f)/std::sqrt(r2)-1.f;
                c.slope=-(c.factor+1.f)/r2;
                for(int h=0;h<3;h++){
                    float d=c.d[h]*c.factor;
                    move[a*3+h]+=c.alpha*d;
                    move[b*3+h]-=(1.f-c.alpha)*d;
                }
                if(seed)tape.push_back(c);
            },&peak);
            if(code)return code;
            if(!changed)break;
            for(int i=0;i<n;++i) for(int h=0;h<3;h++)
                positions[3*i+h]+=move[3*group[i]+h];
        }
        if(!seed) {
            std::copy(positions.begin(),positions.end(),dest);
        } else {
            // Differentiate the active Euclidean projections in reverse order.
            std::copy_n(seed+t*3*n,3*n,dest);
            std::fill(move.begin(),move.end(),0.f);
            for(int i=0;i<n;++i)for(int h=0;h<3;h++)move[3*group[i]+h]+=dest[3*i+h];
            for(auto it=tape.rbegin();it!=tape.rend();++it) {
                auto &c=*it;
                int a=group[c.i],b=group[c.j];
                float z[3],inner=0;
                for(int h=0;h<3;++h) {
                    z[h]=c.alpha*move[3*a+h]-(1.f-c.alpha)*move[3*b+h];
                    inner+=z[h]*c.d[h];
                }
                for(int h=0;h<3;++h) {
                    float v=c.factor*z[h]+c.slope*inner*c.d[h];
                    dest[3*c.i+h]+=v;dest[3*c.j+h]-=v;
                    move[3*a+h]+=v;move[3*b+h]-=v;
                }
            }
        }
    }
    return 0;
}

extern "C" const char* theta_cells_owner() {
    return "(c) 2026 Vlad-Andrei Pomirleanu";
}
