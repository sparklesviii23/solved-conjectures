// Outward dyadic intervals. All endpoints are signed integers in units 2^-38.
// Floating point only suggests a square root and subdivision heuristics.
#pragma once
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
using Z = int64_t;
using Wide = __int128;
#ifndef PAIR_BITS
#define PAIR_BITS 38
#endif
constexpr int SHIFT=PAIR_BITS, N=5;
static_assert(SHIFT==38 || SHIFT==40);
constexpr Z ONE=Z(1)<<SHIFT, LIM=(Z(1)<<62)-1;
struct Unresolved {};
inline Z narrow(Wide x) {
    if(x < -LIM || x > LIM) throw Unresolved{};
    return Z(x);
}
inline Z floorprod(Wide x) {return narrow(x>>SHIFT);}
inline Z ceilprod(Wide x) {return -floorprod(-x);}
inline Z isqrt(Z v) {
    if(v<0) throw Unresolved{};
    Wide n=Wide(v)*ONE;
    Z r=Z(std::sqrt(double(n)));
    while (Wide(r)*r>n) --r;
    while (Wide(r+1)*(r+1)<=n) ++r;
    return r;
}
struct I {
    Z lo=0,hi=0;
    I()=default;
    I(int v):lo(narrow(Wide(v)*ONE)),hi(lo){}
    static I span(Z l,Z h) {
#ifdef CHECK_INVARIANTS
        if(l>h||l < -LIM||h>LIM)throw std::logic_error("interval invariant");
#endif
        I x;x.lo=l;x.hi=h;return x;}
    static I exact(Z v){return span(v,v);}
    Z center()const{return (lo+hi)>>1;}
    I mid()const{return exact(center());}
    Z rad()const{return hi-center();}
    Z mag()const{return std::max(-lo,hi);}
    double val()const{return double(center())/ONE;}
    I left()const{return span(lo,center());}
    I right()const{return span(center(),hi);}
};
inline I rat(Z a,Z b=1000000) {
    if(b<=0) throw std::logic_error("denominator");
    Wide p=Wide(a)*ONE;
    return I::span(narrow(p/b-(p%b<0)),narrow(p/b+(p%b>0)));
}
inline I hull(I a,I b){return I::span(std::min(a.lo,b.lo),std::max(a.hi,b.hi));}
inline I operator+(I x,I y) {return I::span(narrow(x.lo+y.lo),narrow(x.hi+y.hi));}
inline I operator-(I x,I y) {return I::span(narrow(x.lo-y.hi),narrow(x.hi-y.lo));}
inline I operator-(I x) {return I::span(-x.hi,-x.lo);}
inline I operator*(I x,I y) {
    Wide a=Wide(x.lo)*y.lo,b=Wide(x.lo)*y.hi,c=Wide(x.hi)*y.lo,d=Wide(x.hi)*y.hi;
    return I::span(floorprod(std::min({a,b,c,d})),ceilprod(std::max({a,b,c,d})));
}
inline I sqr(I x) {
    Z a=x.mag(),b=std::max({x.lo,-x.hi,Z(0)});
    return I::span(floorprod(Wide(b)*b),ceilprod(Wide(a)*a));
}
inline I inv(I y) {
    if(y.lo<=0)throw Unresolved{};
    constexpr Wide v=Wide(ONE)*ONE;
    return I::span(narrow(v/y.hi),narrow((v+y.lo-1)/y.lo));
}
inline I operator/(I x,I y) {return x*inv(y);}
inline I root(I x) {return I::span(isqrt(std::max(x.lo,Z(0))),isqrt(x.hi)+1);}
inline I unit(I x) {return I::span(std::max(x.lo,-ONE),std::min(x.hi,ONE));}
inline I pos(I x) {return I::span(std::max(x.lo,Z(0)),x.hi);}
inline I range(I x){return x;}
using Vec=std::array<I,N>;
struct Jet {
    I b;
    Vec g;
    Jet()=default;
    Jet(I v):b(v){}
    Jet(int v):b(v){}
    Jet(I v,int i):b(v){g[i]=1;}
};
inline I range(const Jet&x){return x.b;}
inline Jet operator+(const Jet&x,const Jet&y){Jet z(x.b+y.b);for(int i=0;i<N;++i)z.g[i]=x.g[i]+y.g[i];return z;}
inline Jet operator-(const Jet&x,const Jet&y){Jet z(x.b-y.b);for(int i=0;i<N;++i)z.g[i]=x.g[i]-y.g[i];return z;}
inline Jet operator-(const Jet&x){Jet z(-x.b);for(int i=0;i<N;++i)z.g[i]=-x.g[i];return z;}
inline Jet operator*(const Jet&x,const Jet&y){Jet z(x.b*y.b);for(int i=0;i<N;++i)z.g[i]=x.b*y.g[i]+y.b*x.g[i];return z;}
inline Jet chain(const Jet&x,I value,I slope){Jet z(value);for(int i=0;i<N;++i)z.g[i]=x.g[i]*slope;return z;}
inline Jet operator*(I x,const Jet&y){return chain(y,x*y.b,x);}
inline Jet operator*(const Jet&x,I y){return y*x;}
inline Jet operator+(I x,Jet y){y.b=x+y.b;return y;}
inline Jet operator+(Jet x,I y){x.b=x.b+y;return x;}
inline Jet operator-(Jet x,I y){x.b=x.b-y;return x;}
inline Jet operator-(I x,const Jet&y){return -y+x;}
inline Jet sqr(const Jet&x){return chain(x,sqr(x.b),x.b+x.b);}
inline Jet inv(const Jet&x){I t=inv(x.b);return chain(x,t,-sqr(t));}
inline Jet operator/(const Jet&x,const Jet&y){return x*inv(y);}
inline Jet operator/(const Jet&x,I y){return x*inv(y);}
inline Jet operator/(I x,const Jet&y){return x*inv(y);}
inline Jet root(const Jet&x){I r=root(x.b);return chain(x,r,inv(r+r));}
inline Jet pos(Jet x){x.b=pos(x.b);return x;}
inline Jet unit(Jet x){x.b=unit(x.b);return x;}
