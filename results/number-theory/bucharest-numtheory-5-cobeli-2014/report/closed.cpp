// c++ -std=c++17 -O3 -I/opt/homebrew/include -L/opt/homebrew/lib closed.cpp -lgmpxx -lgmp -o /tmp/bc_closed
// Evaluation with the bitwise-AND abbreviation from research.md.
#include <gmpxx.h>
#include <cassert>
#include <iostream>
using Z=mpz_class;
using U=unsigned long;
Z power(const Z& x,U n){Z y;mpz_pow_ui(y.get_mpz_t(),x.get_mpz_t(),n);return y;}
Z J(const Z& x,U n){return (power(x,n)-1)/(x-1);}
Z K(const Z& x,U n){return (power(x,n)*((n-1)*x-n)+x)/((x-1)*(x-1));}
struct Formula {
    U t,w,tt,ttt;
    Z B,H,X,Y,Z3,F,E;
    Formula(U n):t(n),w(t+5),tt(t*t),ttt(t*tt),
       B(Z(1)<<w),H(B/2),X(power(B,t)),Y(power(B,tt)),Z3(power(B,ttt)),
       F(J(B,tt*tt)),E(J(B,ttt)){}
    Z ge(const Z& a,const Z& b,const Z& e)const{
        Z h=e<<(w-1);
        return ((h+a-b)&h)>>(w-1);
    }
    Z eq(const Z& a,const Z& b,const Z& e)const{
        return ge(a,b,e)&ge(b,a,e);
    }
    Z second(const Z& m)const{
        Z tmp=m*J(Y/X,t);
        return (tmp&((X-1)*J(Y,t)))*J(X,t);
    }
    Z first(const Z& m)const{return m*J(Y,t);}
    Z right(const Z& m)const{
        Z tmp=m*J(Y/B,tt);
        return (tmp&((B-1)*J(Y,tt)))*J(B,tt);
    }
    Z pairs(const Z& m)const{return m%(Y-1);}
    Z result(U r)const{
        Z j0=J(B,t),j1=J(X,t),j2=J(Y,t),j3=J(Z3,t);
        Z k0=K(B,t),k1=K(X,t),k2=K(Y,t),k3=K(Z3,t);
        Z q=k0*j1*j2*j3,a=j0*k1*j2*j3,x=j0*j1*k2*j3;
        Z ax=j0*k1*k2*j3,qy=k0*j1*j2*k3;
        Z units=pairs(ge(q,a+F,F)&ge(q,x+F,F)&eq(ax,qy+F,F));
        Z ranks=pairs(right(units)&ge(q,x,F)&ge(ax,qy,F));
        Z smallA=j0*k1*j2,smallX=j0*j1*k2;
        Z prefix=pairs(second(units)&ge(smallA,smallX,E));
        Z successive=first(units)&second(units)&eq(second(prefix),first(prefix)+E,E);
        Z left=first(ranks),rightRank=second(ranks);
        Z valid=successive&ge(rightRank,left+3*E,E);
        Z z=j0*j1*j2*k3;
        Z answer=(valid*j3)&ge((r+1)*F,z,F)&ge(z+left*j3,rightRank*j3,F);
        return 1+(answer%(B-1))-r;
    }
};
int main(int argc,char**argv){
    U stop=argc>1?std::stoul(argv[1]):3;
    const U published[]={0,0,3,15,41,84,153,247,367,523,721,961,1251,1588,1983,2437,2963,3548,4219,4954,5761};
    assert(stop<=20);
    for(U r=1;r<=stop;r++){
        Formula f(8*r);
        Z c=f.result(r);
        assert(c==published[r]);
        std::cout<<"r="<<r<<" t="<<f.t<<" field bits="<<f.w<<" C="<<c<<std::endl;
    }
}
