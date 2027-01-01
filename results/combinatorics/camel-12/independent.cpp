#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using Z=uint64_t;
// With no modulus, unsigned wraparound implements Z/(2^64).
Z modulus_value=0;
inline Z add(Z a,Z b){
    Z t=a+b;
    return t>=modulus_value?t-modulus_value:t;
}
[[maybe_unused]] Z multiply(Z a,Z b){
    if(!modulus_value)return a*b;
    return (unsigned __int128)a*b%modulus_value;
}

// Fix one checkerboard color. Enumerate even rows, tracking the union
// of their attacks in odd rows which still have future neighbors.
int attacks(int n,int c,int i,int mask){
    int w=(n+1)/2,covered=0;
    for(int j=c;j<n;j+=2)if((mask>>(j/2))&1){
        for(int a=0;a<4;a++){
            int r=i-3+2*a;
            if(r<0||r>=n)continue;
            for(int k=1-c;k<n;k+=2){
                int dx=abs(r-i),dy=abs(k-j);
                if(dx*dy==3)covered|=1<<(a*w+k/2);
            }
        }
    }
    return covered;
}
Z side(int n,int c){
    int w=(n+1)/2,slots=1<<(3*w),low=(1<<w)-1;
    int ne=(n+1-c)/2,no=(n+c)/2;
    vector<Z>v(slots),t(slots);v[0]=1;
    for(int i=0;i<n;i+=2){
        fill(t.begin(),t.end(),0);
        for(int j=0;j<(1<<ne);j++){
            int mask=attacks(n,c,i,j);
            for(int k=0;k<slots;k++)if(v[k]){
                int b=k|mask;
                int free=i<3?0:no-__builtin_popcount(b&low);
                t[b>>w]=add(t[b>>w],multiply(v[k],Z(1)<<free));
            }
        }
        v.swap(t);
    }
    int start=2*((n+1)/2)-3,remaining=0;
    for(int r=start;r<n;r+=2)if(r>=0)remaining+=no;
    Z total=0;
    for(int j=0;j<slots;j++)if(v[j])total=add(total,multiply(v[j],Z(1)<<(remaining-__builtin_popcount(j))));
    return total;
}
Z answer(int n){return multiply(side(n,0),side(n,1));}
int main(int argc,char**argv){
    assert(argc>=2);int n=atoi(argv[1]);assert(1<=n&&n<=12);
    if(argc==2)cout<<n<<" "<<answer(n)<<endl;
    for(int k=2;k<argc;k++){
        modulus_value=stoull(argv[k]);
        assert(modulus_value>1&&modulus_value<(Z(1)<<62));
        cout<<n<<" "<<modulus_value<<" "<<answer(n)<<endl;
    }
}
