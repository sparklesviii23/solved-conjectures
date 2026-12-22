// (c) 2026 Vlad-Andrei Pomirleanu
// FP32 preparation. Each reduction has a fixed order. Only disjoint rows run concurrently.
#include <arm_neon.h>
#include <dispatch/dispatch.h>
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstring>
#include <numeric>
#include <stdexcept>
#include <utility>
#include <vector>

namespace {
using std::vector;
using std::pair;
using std::min;
using std::max;
using u8 = unsigned char;
using V = float32x4_t;
constexpr int F = 48, S = 256, B = 64;
template<class Func> void parallel(int count, Func f) {
    if (count < 2) { if (count) f(0); return; }
    dispatch_apply_f(count, dispatch_get_global_queue(QOS_CLASS_USER_INITIATED, 0), &f,
        [](void* arg, size_t i) { (*static_cast<Func*>(arg))(int(i)); });
}

template<class Func> void blocks(int n, int block, Func f) {
    parallel((n + block - 1) / block, [&](int t){
        f(t * block, min(n, (t + 1) * block));
    });
}
inline float dot(const float *a, const float *b, int size) {
    V q0 = {}, q1 = {}, q2 = {}, q3 = {};
    for(int k=0;k<size;k+=16) {
        q0 = vfmaq_f32(q0, vld1q_f32(a+k), vld1q_f32(b+k));
        q1 = vfmaq_f32(q1, vld1q_f32(a+k+4), vld1q_f32(b+k+4));
        q2 = vfmaq_f32(q2, vld1q_f32(a+k+8), vld1q_f32(b+k+8));
        q3 = vfmaq_f32(q3, vld1q_f32(a+k+12), vld1q_f32(b+k+12));
    }
    return vaddvq_f32(q0+q1+q2+q3);
}

// A weighted dot product avoids copying the normalized feature table.
void schur(const float *f, int n, int rank, int *piv, const u8 *free, int offset) {
    alignas(64) float scale[F] = {}, w[F];
    int count=0;
    for(int i=0;i<n;++i) {
        if(free && !free[i]) continue;
        ++count;
        for(int j=0;j<F;j+=4) {
            V a=vld1q_f32(f+i*F+j);
            vst1q_f32(scale+j, vfmaq_f32(vld1q_f32(scale+j),a,a));
        }
    }
    for(float &v:scale) v=1.f/(v/max(1,count)+.025f);
    vector<float> residual(n), work(n*rank);
    for(int i=0;i<n;++i) {
        for(int j=0;j<F;++j) w[j]=scale[j]*f[i*F+j];
        residual[i]=(!free || free[i])?dot(w,f+i*F,F):-1.f;
    }
    for(int k=0;k<rank;++k) {
        int p=std::max_element(residual.begin(),residual.end())-residual.begin();
        if(residual[p]<0.f) { piv[k]=offset; continue; }
        piv[k]=p+offset;
        if(residual[p]>1.e-6f) {
            for(int j=0;j<F;++j) w[j]=scale[j]*f[p*F+j];
            float gain=1.f/std::sqrt(residual[p]);
            for(int i=0;i<n;++i) {
                if(residual[i]<0.f) continue;
                float col=dot(w,f+i*F,F);
                for(int l=0;l<k;++l) col-=work[l*n+i]*work[l*n+p];
                float z=col*gain;
                work[k*n+i]=z;
                residual[i]=max(0.f,residual[i]-z*z);
            }
        }
        residual[p]=-1.f;
    }
}

struct Adj {
    int col[12], type[12], size=0;
    bool add(int j,int kind) {
        for(int h=0;h<size;h++) if(col[h]==j) return true;
        if(size>=12) return false;
        col[size]=j; type[size++]=kind;
        return true;
    }
    int find(int j) const {
        for(int t=0;t<size;t++) if(col[t]==j) return type[t];
        return -1;
    }
};

struct Graph {
    int n;
    vector<Adj> adj;
    vector<pair<int,int>> pairs;
    Graph(int n):n(n),adj(n) {
        for(int i=1;i<n;i++) link(i-1,i,0);
    }
    void link(int i,int j,int kind) {
        if(i<0 || j>=n || i>=j || !adj[i].add(j,kind) || !adj[j].add(i,kind))
            throw std::invalid_argument("Invalid edge");
        if(kind) pairs.push_back({i,j});
    }
    int bfs(int root,int *d,int *parent=nullptr,int *kind=nullptr) const {
        vector<int> q(n);
        std::fill_n(d,n,-1);
        d[root]=0; q[0]=root;
        if(parent) { parent[root]=root; kind[root]=0; }
        int tail=1;
        for(int h=0;h<tail;h++) {
            int v=q[h];
            auto &a=adj[v];
            for(int j=0;j<a.size;j++){
                int z=a.col[j];
                if(d[z]>=0) continue;
                d[z]=d[v]+1;
                if(parent) {parent[z]=v;kind[z]=a.type[j];}
                q[tail++]=z;
            }
        }
        return max(1,d[q[n-1]]);
    }
    void neighbors(const u8* blocked, int k, int *table, bool leaves) const {
        vector<int> size(n);
        std::fill_n(table,n*k,-1);
        auto allow=[&](int i, int j) {
            for(int h=0;h<size[i];++h) {
                int v=table[i*k+h];
                if(v==j || (leaves && i/B!=j/B && v/B==j/B)) return false;
            }
            return true;
        };
        auto insert=[&](int i,int j) {
            if(blocked[i] || blocked[j] || size[i]==k || size[j]==k ||
                    !allow(i,j) || !allow(j,i)) return;
            table[i*k+size[i]++]=j;
            table[j*k+size[j]++]=i;
        };
        for(int i=0;i+1<n;i++) insert(i,i+1);
        for(auto [i,j]:pairs) insert(i,j);
        for(int d:{2,3,4,12,24,48,8,16,32,64,96,5,6,7,9})
            for(int i=0;i+d<n;++i) insert(i,i+d);
        for(int i=0;i<n;i++) std::sort(table+i*k,table+i*k+size[i]);
    }
};

void bridges(Graph &g,const float* x,const float* modes) {
    int n=g.n;
    vector<int> centers, group(n,-1);
    vector<float> pooled;
    for(int a=0;a<n;) {
        if(x[a*20+13]<.5f){a++;continue;}
        int b=a+1;
        while(b<n && x[b*20+13]>.5f) ++b;
        int id=int(centers.size());
        centers.push_back((a+b)/2);
        pooled.resize((id+1)*S);
        float *avg=pooled.data()+id*S;
        for(int i=a;i<b;++i) {
            group[i]=id;
            for(int h=0;h<S;++h) avg[h]+=modes[i*S+h];
        }
        float scale=1.f/std::sqrt(dot(avg,avg,S)+1.e-8f);
        for(int h=0;h<S;++h) avg[h]*=scale;
        a=b;
    }
    int m=centers.size();
    vector<uint32_t> mask(m);
    for(auto [i,j]:g.pairs) {
        int a=group[i],b=group[j];
        if(a>=0 && b>a && b-a<=32) mask[a]|=uint32_t(1)<<(b-a-1);
    }
    vector<std::pair<float,pair<int,int>>> cand;
    const float cutoff=std::sqrt(2.f*std::log(512.f)/256.f);
    for(int a=0;a<m;++a) for(int b=a+1;b<min(a+33,m);++b) {
        if(mask[a] & (uint32_t(1)<<(b-a-1))) continue;
        float z=dot(pooled.data()+a*S,pooled.data()+b*S,S);
        if(z>cutoff) cand.push_back({-z,{a,b}});
    }
    // Stable radix order for negative binary32 scores. Equal scores retain
    // the lexicographic endpoint order of the generating loops.
    if(cand.size()>1) {
        decltype(cand) temp(cand.size());
        for(int shift=0;shift<32;shift+=8) {
            auto bucket=[&](float score) {
                uint32_t bits;
                std::memcpy(&bits,&score,sizeof(bits));
                return (~bits>>shift)&255u;
            };
            std::array<int,256> count{};
            for(auto &item:cand) ++count[bucket(item.first)];
            int index=0;
            for(int &v:count) {int old=v;v=index;index+=old;}
            for(auto &item:cand)temp[count[bucket(item.first)]++]=item;
            cand.swap(temp);
        }
    }
    vector<int> degree(m);
    for(auto &item:cand) {
        auto [a,b]=item.second;
        if(degree[a]<2 && degree[b]<2) {
            ++degree[a];++degree[b];
            g.link(centers[a],centers[b],3);
        }
    }
}

// Inverse of a positive tridiagonal matrix with a bounded-rank spring correction.
struct Band {
    int n,p;
    vector<float> inv, sub;
    float *diag, *off, *z, *c;
    Band(int n,int p,float *diag,float *off,float *z,float *c):
        n(n),p(p),inv(n),sub(n),diag(diag),off(off),z(z),c(c) {}
    void solve(float *v,int r) const {
        for(int i=1;i<n;i++)
            for(int j=0;j<r;j++) v[i*r+j]-=sub[i]*v[(i-1)*r+j];
        for(int j=0;j<r;++j) v[(n-1)*r+j]*=inv[n-1];
        for(int i=n-2;i>=0;i--)
            for(int j=0;j<r;j++) v[i*r+j]=v[i*r+j]*inv[i]-sub[i+1]*v[(i+1)*r+j];
    }
    void build(const vector<pair<int,int>>& pairs,float lam,float mu,float ridge,
               const float *features) {
        const float strength=std::sqrt(mu);
        for(int i=0;i<n-1;i++)
            off[i]=-lam*((features && features[i*20+13]>.5f &&
                         features[(i+1)*20+13]>.5f)?2.4f:1.f);
        for(int i=0;i<n;++i) {
            diag[i]=ridge-(i?off[i-1]:0.f)-(i+1<n?off[i]:0.f);
            sub[i]=i?off[i-1]*inv[i-1]:0;
            inv[i]=1.f/(diag[i]-(i?off[i-1]*sub[i]:0.f));
        }
        std::fill_n(z,n*p,0.f);
        int r=min(int(pairs.size()),p);
        for(int j=0;j<r;++j) {
            auto [a,b]=pairs[j];
            z[a*p+j]=strength; z[b*p+j]=-strength;
        }
        solve(z,p);
        float h[8][8]={};
        for(int i=0;i<p;i++) {
            for(int j=0;j<=i;j++) {
                float v=i==j?1.f:0.f;
                if(i<r) {
                    auto [a,b]=pairs[i];
                    v+=strength*(z[a*p+j]-z[b*p+j]);
                }
                for(int k=0;k<j;k++) v-=h[i][k]*h[j][k];
                h[i][j]=(i==j)?std::sqrt(v):v/h[j][j];
            }
        }
        for(int i=0;i<p;i++) {
            float *y=c+i*n;
            for(int t=0;t<n;t++) y[t]=z[t*p+i];
            for(int j=0;j<i;j++)
                for(int t=0;t<n;t++) y[t]-=h[i][j]*c[j*n+t];
            float gain=1.f/h[i][i];
            for(int t=0;t<n;t++) y[t]*=gain;
        }
        for(int i=p-1;i>=0;i--) {
            float *y=c+i*n;
            for(int j=i+1;j<p;j++)
                for(int t=0;t<n;t++) y[t]-=h[j][i]*c[j*n+t];
            float gain=1.f/h[i][i];
            for(int t=0;t<n;t++) y[t]*=gain;
        }
    }
    void apply(float *y) const {
        V dotp[8]={};
        for(int j=0;j<p;++j)
            for(int i=0;i<n;i++) dotp[j]=vfmaq_n_f32(dotp[j],vld1q_f32(y+i*4),c[j*n+i]);
        solve(y,4);
        for(int i=0;i<n;i++) {
            V u=vld1q_f32(y+i*4);
            for(int j=0;j<p;j++) u=vfmsq_n_f32(u,dotp[j],z[i*p+j]);
            vst1q_f32(y+i*4,u);
        }
    }
    void chebyshev(float *initial,const float *modes) const {
        // Three independent right-hand sides. T3(t)=4t^3-3t with t=1.2 ridge K^-1.
        vector<float> a(n*4),b(n*4);
        for(int i=0;i<n;++i) {
            float x=3.14159265359f*(float(i)+.5f)/n;
            for(int j=0;j<3;++j) a[4*i+j]=std::cos((j+1)*x)+.065f*modes[i*S+j];
        }
        apply(a.data());
        for(int i=0;i<4*n;i++) b[i]=a[i]*.024f;
        apply(b.data());
        apply(b.data());
        V total={};
        for(int i=0;i<n;++i) {
            V t=vld1q_f32(b.data()+4*i)*(4.f*.024f*.024f)-vld1q_f32(a.data()+4*i)*.072f;
            vst1q_f32(a.data()+4*i,t);total+=t;
        }
        V scale={}; total/=float(n);
        for(int i=0;i<n;++i) {
            V v=vld1q_f32(a.data()+4*i)-total;
            vst1q_f32(a.data()+4*i,v);
            scale=vfmaq_f32(scale,v,v);
        }
        const float radius=std::sqrt(16.f+.22f*n)*.89f;
        float gain[3];
        for(int j=0;j<3;j++)
            gain[j]=radius*std::sqrt(n/(scale[j]+1.e-8f))*(j==0?.8f:(j==1?.48f:.36f));
        for(int i=0;i<n;++i) for(int j=0;j<3;++j)
            initial[3*i+j]=gain[j]*a[4*i+j];
    }
};

enum Field { NODE, MODES, PIV, LP, LV, FREE, NBR, VALID, COL, KEEP, PARENTS, STARS, STAR_VALID,
             INITIAL, BOND, LOCAL, PRIOR, EDGE, INJECT, Z, C, DIAG, OFF, PATH, KINDS, GAPRUN };
struct Prep {
    int n,p,l,k,m,a,h;
    const float *x;
    bool ribbon;
    void** arrays;
    template<class T> T *ptr(int id) const { return static_cast<T*>(arrays[id]); }
    Prep(int n,int p,int l,int k,const float *x,bool ribbon,void** arrays):
        n(n),p(p),l(l),k(k),m(p+l+k),a(p+l),h(p+l+k),x(x),ribbon(ribbon),arrays(arrays) {}
    void node_features(Graph &graph) {
        int *parent=ptr<int>(PARENTS), *star=ptr<int>(STARS);
        vector<int> depth(n),kind(n);
        int max_depth=graph.bfs(0,depth.data(),parent,kind.data());
        blocks(n,1024,[&](int start,int end) {
            for(int i=start;i<end;i++) {
                float *site=ptr<float>(NODE)+F*i;
                for(int j=0;j<20;j++) site[j]=(!ribbon && j<12)?0.f:x[i*20+j];
                const float *field=ptr<float>(MODES)+i*S;
                V q[4]={};
                for(int t=0;t<64;t++) {
                    V w=vld1q_f32(field+4*t);
                    for(int j=0;j<4;j++) q[j]=vfmaq_n_f32(q[j],w,w[j]);
                }
                for(int j=0;j<4;j++) vst1q_f32(site+20+4*j,q[j]);
                std::fill_n(site+36,4,0.f);
                site[ribbon?38:36]=1.f;
                if(ribbon) {
                    // The four cut coordinates are already present in the node field.
                    vst1q_f32(site+44,vld1q_f32(x+i*20+16));
                }else{
                    std::fill_n(site+40,4,0.f);
                    site[40+kind[i]]=1.f;
                    float pos=float(i)/n;
                    site[44]=pos; site[45]=float(depth[i])/max_depth;
                    site[46]=std::sin(6.28f*pos);site[47]=std::cos(6.28f*pos);
                }
                int t=0;
                for(int jump:{-1,1,2,-2,3,-3})
                    if(i+jump>=0 && i+jump<n && t<3) star[3*i+t++]=i+jump;
                ptr<u8>(STAR_VALID)[i]=(t==3);
            }
        });
        if(!ribbon) {
            int *run=ptr<int>(GAPRUN);
            run[0]=0;
            for(int i=1;i<n;i++) run[i]=run[i-1]+(x[20*i+13]!=x[20*(i-1)+13]);
        }
    }
    void topology(Graph &graph) {
        float *node=ptr<float>(NODE);
        int *piv=ptr<int>(PIV), *lp=ptr<int>(LP);
        u8 *free=ptr<u8>(FREE),*lv=ptr<u8>(LV);
        std::fill_n(free,n,1);
        schur(node,n,p,piv,nullptr,0);
        for(int i=0;i<p;++i) free[piv[i]]=0;
        vector<u8> blocked(n);
        for(int i=0;i<n;i++) blocked[i]=!free[i];
        if(l) blocks((n+B-1)/B,8,[&](int start,int end) {
            for(int b=start;b<end;b++) {
                int i=b*B, rows=min(B,n-i);
                int count=min(l,std::accumulate(free+i,free+i+rows,0));
                schur(node+i*F,rows,count,lp+b*l,free+i,i);
                for(int t=0;t<l;t++) {
                    lv[b*l+t]=t<count;
                    if(t<count) blocked[lp[b*l+t]]=1;
                    else lp[b*l+t]=i;
                }
            }
        });
        int *paths=ptr<int>(PATH);
        parallel(p+1,[&](int t){
            if(t<p) graph.bfs(piv[t],paths+t*n);
            else graph.neighbors(blocked.data(),k,ptr<int>(NBR),l>0);
        });
    }
    void geometry(const Graph &graph) {
        const int *piv=ptr<int>(PIV), *lp=ptr<int>(LP), *nbr=ptr<int>(NBR);
        const int *parent=ptr<int>(PARENTS),*run=ptr<int>(GAPRUN), *path=ptr<int>(PATH);
        const float *init=ptr<float>(INITIAL);
        blocks(n,512,[&](int start,int end) {
            for(int i=start;i<end;i++) {
                for(int t=0;t<h;++t) {
                    int j=t<p?piv[t]:(t<a?lp[(i/B)*l+t-p]:nbr[i*k+t-a]);
                    bool keep=i!=j && j>=0 && (t<p || t>=a || ptr<u8>(LV)[i/B*l+t-p]);
                    j=max(0,j);
                    int e=i*h+t, idx=i*m+t;
                    ptr<int>(COL)[e]=j;
                    ptr<u8>(KEEP)[e]=ptr<u8>(VALID)[idx]=keep;
                    int gap=std::abs(i-j);
                    int hops=gap;
                    if(t<p) hops=path[t*n+i];
                    else for(int q=0;q<p;q++) hops=min(hops,path[q*n+i]+path[q*n+j]);
                    int kind=graph.adj[i].find(j);
                    ptr<int>(KINDS)[e]=kind;
                    bool bond=gap==1,link=kind==1,bridge=kind>1;
                    float dist=bridge?1.55f:(link?1.7f:float(hops));
                    float prior,local;
                    if(!ribbon) {
                        bool same=run[i]==run[j] && x[20*i+13]>.5f, near=same && gap<=4;
                        if(bond) prior=1.5f;
                        else if(bridge) prior=2.55f;
                        else if(link) prior=3.f;
                        else if(near) {
                            float u=1.6f*std::sin(.872664626f*gap),v=.8647f*gap;
                            prior=std::sqrt(u*u+v*v);
                        }
                        else if(same) prior=.8f*gap+.58f;
                        else prior=min(1.48f*std::pow(dist,.681f),12.5f+.2f*std::sqrt(dist));
                        local=bond?1.f:(bridge?.72f:((link||near)?.24f:0.f));
                    } else {
                        float d=float(gap)-1.f;
                        float arc=5.9f*gap/std::sqrt(1.f+.092f*d+d*d/39.0625f);
                        float blend=min(.72f,max(0.f,(gap-4.f)/13.f));
                        prior=bond?5.9f:(link?15.15f:(bridge?6.6f:
                            arc+blend*(8.55f*std::sqrt(dist+1.f)-arc)));
                        local=(bond||link)?1.f:(bridge?.8f:0.f);
                    }
                    ptr<float>(PRIOR)[e]=prior;
                    ptr<float>(LOCAL)[e]=local;
                    ptr<u8>(BOND)[e]=bond && keep;
                    float *v=ptr<float>(EDGE)+24*idx;
                    float *inj=ptr<float>(INJECT)+4*idx;
                    if(keep) {
                        float q=0.f;
                        for(int c=0;c<3;c++){
                            float r=init[3*i+c]-init[3*j+c]; q+=r*r;
                        }
                        float r=std::sqrt(q);
                        v[0]=1.f;v[1]=i<j?-1.f:1.f;v[2]=float(i-j)/n;
                        v[3]=std::log1p(float(gap))*.2f;v[4]=1.f/(1.f+gap);
                        v[5]=.25f*std::log1p(dist); v[6]=1.f/(1.f+dist);
                        v[7]=std::tanh(prior*.1f);v[8]=std::tanh(r*.1f);
                        v[9]=bond; v[10]=local;v[11]=link;v[12]=bridge;
                        v[13]=parent[i]==j || parent[j]==i;v[14]=float(std::abs(parent[i]-parent[j]))/n;
                        v[15]=gap<=4;v[16]=gap>=12;v[17]=std::tanh(.25f*(r-prior));
                        std::fill_n(v+18,6,0.f);
                        if(ribbon) {
                            v[2]=std::tanh(float(i-j)/6.f); v[3]=std::tanh(float(gap)/12.f);
                            v[5]=std::tanh(dist/6.f);v[7]=1.f/(1.f+prior/5.9f);
                            v[8]=std::tanh((r-prior)/(prior+5.9f));
                            v[13]=bridge;v[14]=link;
                            v[17]=std::tanh((r-prior)/(prior+1.f));
                            v[18]=link;v[19]=x[20*i+16];v[20]=x[20*j+16];
                            v[21]=bridge;v[22]=float(gap>=12);v[23]=1.f/(1.f+gap);
                        }
                        inj[0]=v[11];inj[1]=v[12];inj[2]=local;inj[3]=v[17];
                    } else {
                        std::fill_n(v,24,0.f); std::fill_n(inj,4,0.f);
                    }
                }
            }
        });
    }
    void run(const float *raw,const int *links,int nlinks,const int *extra,int nextra) {
        Graph graph(n);
        for(int e=0;e<nlinks;e++) graph.link(links[2*e],links[2*e+1],1);
        for(int e=0;e<nextra;e++) graph.link(extra[2*e],extra[2*e+1],2);
        float *modes=ptr<float>(MODES);
        if(!ribbon) {
            blocks(n,512,[&](int start,int end) {
                for(int i=start;i<end;i+=16)
                    for(int t=0;t<64;t++) for(int j=i;j<min(i+16,end);++j)
                        vst1q_f32(modes+j*S+t*4, vld1q_f32(raw+(n*t+j)*4)*.125f);
            });
            bridges(graph,x,modes);
        }
        node_features(graph);
        auto &pairs=graph.pairs;
        std::partial_sort(pairs.begin(),pairs.begin()+min(p,int(pairs.size())),pairs.end(),
            [](auto a,auto b){
                int d=a.first-a.second,e=b.first-b.second;
                return d==e?a<b:d<e;
            });
        parallel(2,[&](int part) {
            if(part==0) topology(graph);
            else {
                Band band(n,p,ptr<float>(DIAG),ptr<float>(OFF),ptr<float>(Z),ptr<float>(C));
                if(!ribbon) {
                    band.build(pairs,1.f,.15f,.02f,x);
                    band.chebyshev(ptr<float>(INITIAL),modes);
                }
                band.build(pairs,ribbon?1.8f:.55f,ribbon?4.f:.35f,1.f,nullptr);
            }
        });
        geometry(graph);
    }
};
}

extern "C" int prepare_v2(int n,int p,int l,int k,int ribbon,const float *x,const float *raw,
        const int *links,int nlinks,const int *extra,int nextra,void** arrays) {
    if(n<=512 || p<1 || p>8 || (l!=4 && l!=0) || k<1 || 2*(p+l)+k>36) return -1;
    try {
        Prep task(n,p,l,k,x,ribbon,arrays);
        task.run(raw,links,nlinks,extra,nextra);
        return 0;
    } catch(...) {return -2;}
}

extern "C" int pivots_v2(int n,int p,const float *x,int *out) {
    if(n<1 || p>n || p<1 || p>8) return -1;
    schur(x,n,p,out,nullptr,0);
    return 0;
}

extern "C" const char* theta_prep_owner() {
    return "(c) 2026 Vlad-Andrei Pomirleanu";
}

// Independent integer reference for the 2048 by 2048 product check.
// Each accepted inner product is at most 2^61 in absolute value.
extern "C" int product_witness_v2(int n, const int32_t *a, const int32_t *b, int64_t *z) {
    if (!a || !b || !z || n < 4 || n > 2048 || n % 4) return 1;
    constexpr int32_t bound = 1 << 25;
    for (int i = 0; i < n * n; ++i) {
        if (a[i] < -bound || a[i] > bound || b[i] < -bound || b[i] > bound) return 2;
    }
    parallel(n/4, [=](int block) {
        for (int j = 0; j < n; j += 2) {
            int64x2_t c[4][2] = {};
            for (int t = 0; t < n; t += 4) {
                int32x4_t u = vld1q_s32(b + j*n + t);
                int32x4_t v = vld1q_s32(b + (j+1)*n + t);
                #pragma clang loop unroll(full)
                for (int r = 0; r < 4; ++r) {
                    int32x4_t x = vld1q_s32(a + (4*block+r)*n + t);
                    c[r][0] = vmlal_s32(c[r][0], vget_low_s32(x), vget_low_s32(u));
                    c[r][1] = vmlal_s32(c[r][1], vget_low_s32(x), vget_low_s32(v));
                    c[r][0] = vmlal_high_s32(c[r][0], x, u);
                    c[r][1] = vmlal_high_s32(c[r][1], x, v);
                }
            }
            for (int r = 0; r < 4; ++r) {
                z[(4*block+r)*n+j]   = vaddvq_s64(c[r][0]);
                z[(4*block+r)*n+j+1] = vaddvq_s64(c[r][1]);
            }
        }
    });
    return 0;
}

