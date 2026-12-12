#pragma once
#include "dyadic.hpp"
const I one=1,two=2,half=rat(1,2),third=rat(1,3),three4=rat(3,4);
const I s0=root(third),d0=root(two*third),c0=-third;
const I k=I(3)+s0,hk=two*k-I(4)*third;
const I q=two*third/(hk+root(sqr(hk)-I(4)*sqr(k)*third));
const I p=root(one-two*q),v=one-I(3)*q,A=sqr(p)+sqr(q)-sqr(v);
const I kap=two*sqr(v/p)-one,rho=one-two*kap;
const I K0=(sqr(p)-sqr(q))*half-p*q*(third-c0)/(I(4)*s0*d0);
const I beta=two*q*(q*s0+p*d0)/(K0*s0*(one-c0));
// degree-four trial
const I L=rat(2,5);
const I f11=rat(847724),f20=rat(-138167),f22=rat(784404),
 f31=rat(35713),f33=rat(141227),f40=rat(-67411),f42=rat(461078),f44=rat(-641705),
 b21=rat(-116459),b30=rat(-323575),b32=rat(-184995),b41=rat(31128),b43=rat(-163443),
 g20=rat(61981),g31=rat(29644),g42=rat(54742),h20=rat(167817);

const I sp=inv(I(12)*sqr(kap)),kc=inv(I(12)*kap);
I hval(I x){
    if(x.hi<=sp.lo)return kap*x+kc;
    if(x.lo>=sp.hi)return root(x*third);
    return hull(kap*x+kc,root(x*third));
}
I hprime(I x){
    if(x.hi<=sp.lo)return kap;
    if(x.lo>=sp.hi)return inv(root(I(12)*x));
    return hull(kap,inv(root(I(12)*x)));
}
I hmin(I x){return I::span(hval(I::exact(x.lo)).lo,hval(I::exact(x.hi)).hi);}
Jet hmin(const Jet&x){
    I slope=I::span(hprime(I::exact(x.b.hi)).lo,hprime(I::exact(x.b.lo)).hi);
    return chain(x,hmin(x.b),slope);
}
struct Chart {int quadrant,mode;}; // mode 1: h=z, mode 2: h=e, mode 0: unscaled
template<class T> struct Pair {
    T s,d,c,z,e,Zs,Es,r,a,b,u,w,m,W,D,base,prod;
    Pair(const std::array<T,N>&X,Chart j) {
        s=X[0];
        if(j.mode==0){z=X[1];e=X[2];}
        else {
            Zs=j.mode==1?T(one):X[2];
            Es=j.mode==2?T(one):X[2];
            z=X[1]*Zs;e=X[1]*Es;
        }
        r=X[3];T t=X[4];
        T se=sqr(s);
        c=two*se-one;d=root(one-se);
        T t2=sqr(t),it=inv(one+t2);
        T R=r*(one-t2)*it,S=two*r*t*it;
        if(j.quadrant==0){a=R;b=S;}
        if(j.quadrant==1){a=-S;b=R;}
        if(j.quadrant==2){a=-R;b=-S;}
        if(j.quadrant==3){a=S;b=-R;}
        u=unit(s*a+d*b);w=unit(s*a-d*b);
        T rem=pos(one-sqr(r));
        W=rem*(one-se+se*sqr(e));D=I(4)*se*(one-se)*rem;
        m=s*d+z*(d*a+s*e*b);
        prod=sqr(m)+sqr(z)*W;
        base=sqr(p)*(one-se)+sqr(q)*se-sqr(v)+A*sqr(e)/(one-sqr(e))+
             sqr(q)*(two*z*(s*a-e*d*b)+sqr(z)*(one-sqr(e)));
    }
    T defect(int sign=0) const {
        return base+two*p*q*(sign==0?root(prod):sign>0?m:-m);
    }
    template<bool small> std::array<T,2> row(T y,T l,T E)const{
        T x=z*E,x2=sqr(x),y2=sqr(y),rden=inv(sqr(one+L*x2));
        T f=y*f11+x*(f20+f22*y2+x*(y*(f31+f33*y2)+x*(f40+y2*(f42+f44*y2))));
        T bpart=b21*y+x*(b30+b32*y2+x*y*(b41+b43*y2));
        T gvar=x*(one-y),gbase=g20+gvar*(g31+g42*gvar);
        T bb=l-c*y,gg=rho*(one-c)*(one-y2)-D,hh=sqr(l)-c*y2-kap*(one-c);
        T gh=gbase*gg+h20*hh;
        if constexpr(!small){
            T F=three4+x*f*rden;
            T S=F*c+hmin(F)+rat(1,4)*(c-two*third)+x*rden*((x*bpart-beta)*bb+x*gh);
            return {S,T(one)};
        } else {
            T Fhat=E*f*rden;
            if(range(three4+z*Fhat).lo<=0)throw Unresolved{};
            T psi=inv(I(9)*sqr(half+root((three4+z*Fhat)*third)));
            T R=sqr(E)*rden*((bpart+beta*L*x*(two+L*x2))*bb+gh)-psi*sqr(Fhat);
            return {R,Fhat};
        }
    }
    T phi()const{
        return half*(row<false>(u,w,one+e)[0]+row<false>(w,u,one-e)[0]);
    }
    std::array<T,2> smooth()const{
        auto i=row<true>(u,w,one+e),j=row<true>(w,u,one-e);
        T R=half*(i[0]+j[0]),f=half*(i[1]+j[1]);
        T sd=s*d+s0*d0,ipq=p*q*half/sd;
        T K=(sqr(p)-sqr(q))*half-ipq*(third-c);
        T K1=ipq*(one+(third-c0)*(third-c)/(I(8)*s0*d0*sd));
        T J=q*(q/(s+s0)-p/(d+d0))-beta*(K*((one-c)*half/(s+s0)-s0)+K1*s0*(one-c0));
        T O=f+J*a/K,lam=one+z*O;
        T U=two*q*(q*s+p*d),V=two*q*(p*s-q*d);
        T ratio=two*p*q*W/(root(prod)+m);
        T obj=sqr(Zs)*(K*R+lam*(sqr(q)*(one-sqr(e))+ratio)+O*U*a)+
              (lam*V+K*beta*d*(one+c))*Zs*Es*b+lam*A*sqr(Es)/(one-sqr(e));
        return {obj,lam};
    }
};
