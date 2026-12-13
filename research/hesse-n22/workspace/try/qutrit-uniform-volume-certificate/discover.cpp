// Integer verification. Compile with C++20 and assertions enabled.
#include <algorithm>
#include <array>
#include <vector>
#include <fstream>
#include <cassert>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <unordered_map>
using std::array; using std::min; using std::max; using std::swap;
using std::unordered_map; namespace chrono=std::chrono;
using I=int64_t;
using J=__int128;
#ifdef NDEBUG
#error Assertions required
#endif
inline I ceil16(I v){return (v+15)>>4;}
#include "data.hpp"
constexpr J SCALE=J(1)<<42;
static_assert(O==SCALE);
inline I up(I a,I b){return I((J(a)*b+O-1)>>42);}
inline I down(I a,I b){return I(J(a)*b>>42);}
inline I roof(I a,I b){assert(b>0);return a>0?(a+b-1)/b:a/b;}
inline I rad(J t){
    assert(t>=0 && t<=SCALE*SCALE);
    I x=I(sqrt(double(t)));
    assert(x>=0 && x<=O+2);
    while(J(x)*x>t)--x;
    while(J(x+1)*(x+1)<=t)++x;
    return x;
}
struct Block{
    I l,r,t,g[8][2];
    int kind;
};
std::vector<Block> boxes;
std::ofstream proof("proof.txt");
void emit(const char* type){
    proof<<type<<'\n';
}
void emit(){
    proof<<boxes.size()<<'\n';
    for(auto &a:boxes){
        proof<<a.kind<<' '<<a.l<<' '<<a.r;
        if(a.kind==3){
            proof<<' '<<a.t;
            for(int j=0;j<8;++j)for(int m=0;m<2;++m)proof<<' '<<a.g[j][m];
        }
        proof<<'\n';
    }
}
struct Count {
    I cubes,descend,skip,local0,local1,cheap,advanced,queries,tests,triangles;
} s[31];
int mx;
I visits;
Count* stats;
bool pass(const I*t,int d){
    ++stats->triangles;
    if(max(t[0],max(t[10],t[14]))>0)return false;
    bool ok=true;
    for(int i=0;i<15;++i)if(t[i]>0)ok=false;
    if(ok)return true;
    if(!d)return false;
    I u[15];
    for(int k=3;k>=0;--k){
        child(k,t,u);
        if(!pass(u,d-1))return false;
    }
    return true;
}
bool works(I x,I y,I z,I d,I g,int budget){
    ++stats->tests;
    const I l=O-g,m=up(l,l),b=O-rad(J(g)*d);
    I t[15];
    for(int i=0;i<15;++i){
        auto f=forms[i];
        t[i]=f[0]*m+f[1]*l+f[2]*b+f[3]*x+f[4]*y+f[5]*z;
    }
    return pass(t,budget);
}
using Point=array<I,4>;
struct Hash {
    size_t operator()(const Point& k) const {
        uint64_t a=43;
        for(auto t:k){a^=uint64_t(t);a*=0x9E3779B97F4A7C15ULL;a^=a>>29;}
        return a;
    }
};
unordered_map<Point,I,Hash> cached;
I lower(I x,I y,I z,I d,int level){
    if(x>y)swap(x,y);
    if(y>z)swap(y,z);
    if(x>y)swap(x,y);
    Point p{x,y,z,d};
    auto it=cached.find(p);
    if(it!=cached.end() && level<=9)return it->second;
    ++stats->queries;
    I l=O/3,r=O;
    for(int k=0;k<min(37,8+2*level);++k){
        const I g=(l+r)/2;
        if(works(x,y,z,d,g,min(20,level+6)))l=g;
        else r=g;
    }
    if(level<=9){if(cached.size()>200000)cached.clear();cached.emplace(p,l);}
    return l;
}
// W Bernstein data in x,y,z and power data in D.
struct Net {I w[216][3];};
void halve(const Net& in, Net& a, Net& b,int step){
    for(int i=0;i<216;++i)if((i/step)%6==0)for(int j=0;j<3;++j){
        I x[6];
        for(int p=0;p<6;++p)x[p]=in.w[i+p*step][j];
        for(int p=0;p<=5;++p){
            a.w[i+p*step][j]=x[0];
            b.w[i+(5-p)*step][j]=x[5-p];
            for(int q=0;q<5-p;++q)x[q]=(x[q]+x[q+1]+1)>>1;
        }
    }
}
inline I w2(const I* v,I l,I r){
    return v[0]+up(v[1],(l+r)/2)+up(up(v[2],l),r);
}
inline I blend5(I a,I b,I i){return (a*(5-i)+b*i)/5;}
inline I md(I g,I d,I e){return down(down(g,d),e);}
// The affine coefficients of W in D require l+r even.
bool cheap(const Net& a,I l,I r){
    assert(!((l+r)&1));
    const I g=9*(O/3)-TU;
    I bound[3]={md(g,l,l),md(g,l,r),md(g,r,r)};
    for(int i=0;i<216;++i){
        const I* v=a.w[i];
        I f0=w2(v,l,l),f1=w2(v,l,r),f2=w2(v,r,r);
        if(f0>bound[0] || f1>bound[1] || f2>bound[2])return false;
    }
    return true;
}
// A single nonnegative multiplier for the lower or upper Gram boundary.
// Each coefficient gives beta >= lambda*gamma. Keep the feasible interval.
struct Range{
    I a=0,b=1,c=1,d=0;
    bool ok=true;
    void add(I beta,I gamma){
        if(!ok)return;
        if(gamma>0){
            if(J(beta)*d<J(c)*gamma){c=beta;d=gamma;}
        }else if(gamma<0){
            if(-J(beta)*b>J(a)*(-gamma)){a=-beta;b=-gamma;}
        }else if(beta<0)ok=false;
        if(J(a)*d>J(b)*c)ok=false;
    }
};
bool full(const Net&a,I l,I r,I x,I y,I z,I h,int level){
    assert(!((l+r)&1));
    I G[8][2];
    Range lowerWall,upperWall;
    const I t=max(I(1),rad(SCALE*up(up(x+h/2,y+h/2),z+h/2)));

    for(int j=0;j<8;++j)
        for(int i=0;i<2;++i)
            G[j][i]=lower(x+(j>>2)*h,y+((j>>1)&1)*h,z+(j&1)*h,i?r:l,level);
    for(int i=0;i<6;++i)for(int j=0;j<6;++j)for(int k=0;k<6;++k){
        I f[2];
        for(int m=0;m<2;++m){
            I b[4];for(int t=0;t<4;++t)b[t]=blend5(G[2*t][m],G[2*t+1][m],k);
            f[m]=9*blend5(blend5(b[0],b[1],j),blend5(b[2],b[3],j),i)-TU;
        }
        const I *v=a.w[i*36+6*j+k];
        I ll=w2(v,l,l),lr=w2(v,l,r),rr=w2(v,r,r);
        I X=x+roof(i*h,5),Y=y+roof(j*h,5),Z=z+roof(k*h,5);
        I sumUpper=X+Y+Z,sumLower=x+y+z+(i+j+k)*h/5;
        I num=up(up(X,Y),Z);
        J t1=(J(num)*O+t-1)/t;
        assert(t1<100*O);
        I geom=t+I(t1);
        I a=sumUpper-O+geom,b=O-sumLower+geom;
        I beta[4]={md(f[0],l,l)-ll,md(f[1],l,l)+2*md(f[0],l,r)-ll-2*lr,
                   md(f[0],r,r)+2*md(f[1],l,r)-rr-2*lr,md(f[1],r,r)-rr};
        for(int p=0;p<4;++p){
            I D=(3-p)*l+p*r;
            I e=(p==0 || p==3)?3*beta[p]:beta[p];
            lowerWall.add(e,3*a+D);
            upperWall.add(e,3*b-D);
        }
        if(!lowerWall.ok && !upperWall.ok)return false;
    }
    Block info{l,r,t,{},3};
    for(int j=0;j<8;++j)for(int m=0;m<2;++m)info.g[j][m]=G[j][m];
    boxes.push_back(info);
    return true;
}
auto start=chrono::steady_clock::now();
void report(){
    printf("depth cubes split geometry local0 local1 cheap full corners tests triangles\n");
    for(int i=0;i<=mx;++i){
        const Count&a=s[i];
        printf("%d %lld %lld %lld %lld %lld %lld %lld %lld %lld %lld\n",i,
         (long long)a.cubes,(long long)a.descend,(long long)a.skip,(long long)a.local0,(long long)a.local1,
         (long long)a.cheap,(long long)a.advanced,(long long)a.queries,(long long)a.tests,(long long)a.triangles);
    }
    printf("visits %lld seconds %.3f\n",(long long)visits,chrono::duration<double>(chrono::steady_clock::now()-start).count());
    fflush(stdout);
}
bool interval(const Net&a,I x,I y,I z,I h,int level,I l,I r){
    if(l>r)return true;
    if(x>=O/4-H0 && z+h<=O/4+H0 && r<=H0){boxes.push_back(Block{l,r,0,{},0});++stats->local0;return true;}
    if(x>=O/4-H1 && z+h<=O/4+H1 && l>=3*O/8-H1 && r<=3*O/8+H1){boxes.push_back(Block{l,r,0,{},1});++stats->local1;return true;}
    if(cheap(a,l,r)){boxes.push_back(Block{l,r,0,{},2});++stats->cheap;return true;}
    if(full(a,l,r,x,y,z,h,level)){++stats->advanced;return true;}
    I mid=((l+r)/4)*2;
    if(r-l>h && mid>l && mid<r)
        return interval(a,x,y,z,h,level,l,mid) && interval(a,x,y,z,h,level,mid,r);
    if(level>=21){
        printf("undecided %.13f %.13f %.13f %.13f %.13f\n",double(x)/O,double(y)/O,double(z)/O,double(l)/O,double(r)/O);
        report();exit(1);
    }
    return false;
}
void cube(const Net& a,I x,I y,I z,int level){
    if(x>y || y>z)return;
    ++visits;mx=max(mx,level);
    if(visits%20000==0)report();
    stats=&s[level];++stats->cubes;
    I h=O>>level;
    I pi=up(up(x+h,y+h),z+h);
    I top=2*(rad(SCALE*pi)+1);
    I l=max(I(0),O-(x+y+z+3*h)-top);
    I r=min(O-z,O-(x+y+z)+top);
    assert(!((l+r)&1));
    if(r<l){++stats->skip;emit("E");return;}
    boxes.clear();
    if(interval(a,x,y,z,h,level,l,r)){emit();return;}
    emit("S");
    ++stats->descend;
    Net X[2],Y[2],Z[2];
    halve(a,X[0],X[1],36);
    for(int i=0;i<2;++i){
        halve(X[i],Y[0],Y[1],6);
        for(int j=0;j<2;++j){
            halve(Y[j],Z[0],Z[1],1);
            for(int k=0;k<2;++k)cube(Z[k],x+i*(h/2),y+j*(h/2),z+k*(h/2),level+1);
        }
    }
}
int main(){
    Net a;
    for(int i=0;i<216;++i)for(int j=0;j<3;++j)a.w[i][j]=root[i][j];
    cube(a,0,0,0,0);
    proof.close();assert(proof);report();puts("All sorted boxes verified.");
}
