// Outward enclosures. Compile with -ffp-model=strict (Clang), assertions enabled.
// Finite binary64 bounds, round-to-nearest + outward bias. MPFR for exponentials.
#pragma once
#include <mpfr.h>
#include <algorithm>
#include <cassert>
#include <cmath>
#include <limits>
#include <cfenv>
#include <iostream>
using std::min;
using std::max;
static_assert(std::numeric_limits<double>::is_iec559);
inline double down(double x) { return x-(std::abs(x)*0x1p-50+0x1p-990); }
inline double up(double x)   { return x+(std::abs(x)*0x1p-50+0x1p-990); }
struct I {
    double l,h;
    I():l(0),h(0){}
    I(double a):l(a),h(a){}
    I(double a,double b):l(a),h(b){assert(a<=b && std::isfinite(a) && std::isfinite(b));}
    I operator-()const{return {-h,-l};}
};
inline std::ostream& operator<<(std::ostream& s,I x){return s<<'['<<x.l<<','<<x.h<<']';}
inline I operator+(I x,I y){return {down(x.l+y.l),up(x.h+y.h)};}
inline I operator-(I x,I y){return {down(x.l-y.h),up(x.h-y.l)};}
inline I operator*(I x,I y){
    double s1=x.l*y.l,s2=x.l*y.h,s3=x.h*y.l,s4=x.h*y.h;
    return {down(min(min(s1,s2),min(s3,s4))),up(max(max(s1,s2),max(s3,s4)))};
}
inline I inv(I y){assert(y.l>0||y.h<0);return {down(1/y.h),up(1/y.l)};}
inline I operator/(I x,I y){return x*inv(y);}
inline double mag(I a){return max(-a.l,a.h);}
inline I sqr(I a){
    if(a.l<=0 && a.h>=0)return {0,up(mag(a)*mag(a))};
    return a*a;
}
inline I inflate(I a,double r){return a+I(-r,r);}
inline I powi(I a,int n){
    assert(n>=0);
    I t(1);
    while(n){
        if(n&1)t=t*a;
        n>>=1;
        if(n)a=sqr(a);
    }
    return t;
}
inline I root(I a){
    assert(a.l>=0);
    return {max(0.,down(std::sqrt(a.l))),up(std::sqrt(a.h))};
}
inline I expI(I x){
    mpfr_t z;
    mpfr_init2(z,64);
    mpfr_set_d(z,x.l,MPFR_RNDD);
    mpfr_exp(z,z,MPFR_RNDD);
    double a=mpfr_get_d(z,MPFR_RNDD);
    mpfr_set_d(z,x.h,MPFR_RNDU);
    mpfr_exp(z,z,MPFR_RNDU);
    double b=mpfr_get_d(z,MPFR_RNDU);
    mpfr_clear(z);
    return {a,b};
}
inline I piI(){return {3.141592653589792,3.141592653589795};}
inline void startI(){
    assert(std::fegetround()==FE_TONEAREST);
    volatile double c=0x1p-1022;
    assert(c*0.5>0);
}
