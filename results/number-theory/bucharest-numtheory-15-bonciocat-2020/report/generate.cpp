// c++ -std=c++17 -O3 generate.cpp -o /tmp/bc_generate
// Nonregular D(n) triples compatible with a quadruple's parity, plus regular ones to R.
#include <iostream>
#include <vector>
#include <tuple>
#include <set>
#include <cmath>
#include <cassert>
#include <algorithm>
using namespace std;
using Z=long long;
using W=__int128;
using Triple=tuple<Z,Z,Z>;
static Z root(Z x){
    assert(x>=0);
    Z s=sqrt((double)x);
    while((W)s*s>x)--s;
    while((W)(s+1)*(s+1)<=x)++s;
    return s;
}
static bool square(Z x){
    if(x<0)return false;
    Z s=root(x);
    return s*s==x;
}
static set<Triple> all;
int main(int argc,char**argv){
    assert(argc==4);
    Z n=stoll(argv[1]),C=stoll(argv[2]),R=stoll(argv[3]),m=abs(n);
    assert(n==-3||n==3||n==5||n==8||n==20);
    assert(C>=5000 && C<=1000000000 && 0<=R && R<=C);
    auto parity=[n](Z a){
        if(n==-3||n==5)return a%4==2;
        if(n==3)return (a%4)!=0;
        if(n==8)return (a&1) || a%16==4||a%16==8||a%16==12;
        return (a&1)||a%8==4;
    };
    auto keep=[&](Z a,Z b,Z c,Z r){
        if(!(a<b && b<c && c<=C))return;
        if(!parity(c))return;
        int odd=(a&1)+(b&1)+(c&1);
        if((n==3||n==8)&&odd<2)return;
        if(n==20&&odd==3)return;
        if(!square(a*c+n)||!square(b*c+n))return;
        if((W)(c-a-b)*(c-a-b)==4*(W)r*r && c>R)return;
        all.emplace(a,b,c);
    };
    Z cutoff=max(n*n*C,R*R);
    Z limit=root(cutoff+n);
    vector<bool> comp(limit+20);
    vector<Z> primes;
    for(Z i=2;i<(Z)comp.size();i++)if(!comp[i]){
        primes.push_back(i);
        for(Z j=i*i;j<(Z)comp.size();j+=i)comp[j]=true;
    }
    for(Z r=0;r<=limit;r++){
        Z D=r*r-n;
        if(D<=0)continue;
        Z rem=D;
        vector<Z> divs={1};
        for(Z p:primes){
            if(p*p>rem)break;
            if(rem%p==0){
                int len=divs.size();
                Z f=1;
                while(rem%p==0){
                    rem/=p; f*=p;
                    for(int i=0;i<len;i++)divs.push_back(f*divs[i]);
                }
            }
        }
        if(rem>1){
            int len=divs.size();
            for(int i=0;i<len;i++)divs.push_back(rem*divs[i]);
        }
        for(Z a:divs){
            Z b=D/a;
            if(a>=b||b>=C||!parity(a)||!parity(b))continue;
            if((n==3||n==8)&&!(a&1)&&!(b&1))continue;
            if(b<R && a+b+2*r<=R)keep(a,b,a+b+2*r,r);
            // Small D, or the possibility of a negative descent value.
            Z hi=D<3*m?C:min(C,6*n*n);
            if(b<hi){
                for(Z s=root(a*b+n)+1;s<=root(a*hi+n);s++)
                    if((s*s-n)%a==0)keep(a,b,(s*s-n)/a,r);
            }
            if(D<3*m || D>n*n*C)continue;
            // For a positive nonzero descent value e, e<=n^2*C/(ab).
            Z upper=root(n*n+n*n*C/b);
            for(Z u=m+1;u<=upper;u++){
                if((u*u-n*n)%a!=0)continue;
                Z e=(u*u-n*n)/a;
                Z v=root(b*e+n*n);
                if(v*v!=b*e+n*n)continue;
                for(Z sg:{-1,1}){
                    W num=(2*(W)D+n)*e+sg*2*(W)r*u*v;
                    if(num%(n*n)!=0)continue;
                    W c=a+b+num/(n*n);
                    if(b<c&&c<=C)keep(a,b,(Z)c,r);
                }
            }
        }
    }
    Z nr=0,rare=0;
    for(auto [a,b,c]:all){
        bool reg=(W)(c-a-b)*(c-a-b)==4*(W)(a*b+n);
        if(!reg)++nr;
        int odd=(a&1)+(b&1)+(c&1);
        if(odd==3|| (n==20&&odd==1))++rare;
        cout<<(reg?"E ":"T ")<<a<<" "<<b<<" "<<c<<"\n";
    }
    cerr<<"n="<<n<<" sporadic="<<nr<<" rare="<<rare<<" regular="<<all.size()-nr<<endl;
}
