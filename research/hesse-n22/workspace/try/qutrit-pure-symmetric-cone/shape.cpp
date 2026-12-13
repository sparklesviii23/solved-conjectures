// Integer proof of a restricted quadratic envelope.
#include <cstdint>
#include <cassert>
#include <algorithm>
#include <cstdio>
#include <cmath>
#include <cstdlib>
#ifdef NDEBUG
#error Enable assertions
#endif
using I=int64_t;
using Z=__int128;
using std::min;using std::max;
#ifndef SCALE_BITS
#define SCALE_BITS 40
#endif
static_assert(SCALE_BITS>=36 && SCALE_BITS<=43);
constexpr I O=I(1)<<SCALE_BITS;
#include "net.hpp"
struct Range{I l,h;};
constexpr Range one{O,O},half{O/2,O/2};
Range rational(I a,I b){assert(a>=0 && b>0);return {I(Z(a)*O/b),I((Z(a)*O+b-1)/b)};}
const Range V=rational(79313,100000),A=rational(20687,300000);
Range operator+(Range x,Range y){return{x.l+y.l,x.h+y.h};}
Range operator-(Range x,Range y){return{x.l-y.h,x.h-y.l};}
Range operator*(Range x,Range y){
    Z a=Z(x.l)*y.l,b=Z(x.l)*y.h,c=Z(x.h)*y.l,d=Z(x.h)*y.h;
    return {I(min(min(a,b),min(c,d))>>SCALE_BITS),I((max(max(a,b),max(c,d))+O-1)>>SCALE_BITS)};
}
Range sq(Range x){
    Range y=x*x;
    y.l=max(y.l,I(0));return y;
}
I floorroot(I a){
    assert(a>=0 && a<=4*O);
    const Z x=Z(a)*O;
    I t=I(std::sqrt(double(x)));
    assert(t>=0 && t<=3*O);
    while(Z(t)*t>x)--t;
    while(Z(t+1)*(t+1)<=x)++t;
    return t;
}
struct Cell{Range u,v,t,p;};
int filter(const Cell& c){
    Range u=sq(c.u*rational(4,3)),t=c.t,a=c.p*half,s=(one-t)*half,b=s-a;
    if(b.h<0 || a.h<A.l)return 1;
    Range x{I(Z(u.l)*O/(O+u.l)),I((Z(u.h)*O+O+u.h-1)/(O+u.h))};
    if(x.l>rational(637415,1000000).h)return 1;
    Range r=c.v+c.v-one;
    Range y=x*(one-x);
    Range d2=(one-r)*(y+y);
    if((sq(V*s)-sq(a)*d2).h<0)return 2;
    for(int k=0;k<2;++k){
        Range g=k?(V+A)*s-A*t:(V+A)*t-A*s;
        Range l=k?t-a:a-t;
        Range h=k?g-b:g+b;
        if(h.h<0 || (g*(g+l)-a*t*x).h<0)return 2;
    }
    Range h=a-A,delta=sq(h)-sq(a)*d2;
    if(delta.h<0)return 3;
    Range F=(h+Range{floorroot(max(I(0),delta.l)),floorroot(delta.h)+1})*half;
    Range l=t+b-a*(one-x),m=b-a*x;
    if((l+F).h<0 || (m+F).h<0)return 4;
    Range det=l*m-sq(a)*y*c.v;
    if((det+(one-a-a-A)*F-sq(a)*d2*rational(1,4)).h<0)return 4;
    return 0;
}
struct Net{I h[693];};
constexpr int N[]={10,6,2,2},M[]={63,9,3,1};
void split(const Net& z,Net& a,Net& b,int u){
    const int n=N[u],s=M[u];
    for(int j=0;j<693;++j)if((j/s)%(n+1)==0){
        I x[11];
        for(int p=0;p<=n;++p)x[p]=z.h[j+p*s];
        for(int p=0;p<=n;++p){
            a.h[j+p*s]=x[0];b.h[j+(n-p)*s]=x[n-p];
            for(int q=0;q<n-p;++q)x[q]=(x[q]+x[q+1])>>1;
        }
    }
}
I visited=0,bounds[5]={},pass=0;
int maxdepth=0;
void scan(const Net& z,Cell b,int k){
    ++visited;maxdepth=max(k,maxdepth);
    int h=filter(b);
    if(h){++bounds[h];return;}
    if(*std::min_element(z.h,z.h+693)>=0){++pass;return;}
    if(k>=104){
        std::printf("incomplete %.14f %.14f %.14f %.14f\n",double(b.u.l)/O,double(b.v.l)/O,double(b.t.l)/O,double(b.p.l)/O);
        std::exit(1);
    }
    Net a,d;
    int j=k%4;
#ifdef REVERSE
    j=3-j;
#endif
    split(z,a,d,j);
    Range* r=j==0?&b.u:(j==1?&b.v:(j==2?&b.t:&b.p));
    I m=(r->l+r->h)/2;
    assert(m>r->l && m<r->h);
    I old=r->h;
    r->h=m;scan(a,b,k+1);
    r->h=old;r->l=m;scan(d,b,k+1);
}
int main(){
    Net n;
    std::copy(root,root+693,n.h);
    Range a{0,O};scan(n,{a,a,a,a},0);
    std::printf("nodes %lld maxdepth %d accepted %lld\n",(long long)visited,maxdepth,(long long)pass);
    I sum=pass;
    for(int i=1;i<=4;++i){
        std::printf("filter %d %lld\n",i,(long long)bounds[i]);
        sum+=bounds[i];
    }
    assert(2*sum==visited+1);
    std::puts("PASS");
}
