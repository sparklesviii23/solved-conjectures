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

// Disjoint checkerboard halves. Test all triples of masks directly.
Z side(int n,int c){
    vector<vector<int>> masks(n+2);masks[0]={0};masks[n+1]={0};
    for(int i=1;i<=n;i++){
        int allowed=0;
        for(int j=0;j<n;j++)if((i-1+j)%2==c)allowed|=1<<j;
        for(int k=0;k<(1<<n);k++)if(!(k&~allowed))masks[i].push_back(k);
    }
    vector<Z>v(masks[1].size(),1);
    for(int i=1;i<=n;i++){
        int x=masks[i-1].size(),y=masks[i].size(),z=masks[i+1].size();
        vector<Z>t(y*z);
        int target=0;
        for(int q=0;q<n;q++)if((i-1+q)%2!=c)target|=1<<q;
        for(int p=0;p<x;p++)for(int q=0;q<y;q++)for(int r=0;r<z;r++){
            int a=masks[i-1][p],b=masks[i][q]<<1,d=masks[i][q]>>1,e=masks[i+1][r];
            int twice=(a&b)|(d&e)|((a|b)&(d|e));
            if((target&twice)==target)t[q*z+r]=add(t[q*z+r],v[p*y+q]);
        }
        v.swap(t);
    }
    Z total=0;for(Z a:v)total=add(total,a);return total;
}
Z answer(int n){return multiply(side(n,0),side(n,1));}
int main(int argc,char**argv){
    assert(argc>=2);int n=atoi(argv[1]);assert(1<=n&&n<=14);
    if(argc==2)cout<<n<<" "<<answer(n)<<endl;
    for(int k=2;k<argc;k++){
        modulus_value=stoull(argv[k]);
        assert(modulus_value>1&&modulus_value<(Z(1)<<62));
        cout<<n<<" "<<modulus_value<<" "<<answer(n)<<endl;
    }
}
