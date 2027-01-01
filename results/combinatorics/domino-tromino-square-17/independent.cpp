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

// Generate complete geometric tile sets, then count completions backwards.
Z answer(int n){
    vector<vector<int>> edges(n*n);
    for(int a=0;a<n*n;a++)for(int b=a+1;b<n*n;b++)
        if(abs(a/n-b/n)+abs(a%n-b%n)==1)edges[a].push_back(1<<(b-a-1));
    for(int row=0;row+1<n;row++)for(int col=0;col+1<n;col++){
        int a=row*n+col;
        int cell[4]={a,a+1,a+n,a+n+1};
        for(int skip=0;skip<=4;skip++){
            int first=skip==0?cell[1]:cell[0];
            int rest=0;
            for(int j=0;j<4;j++)if(skip!=j&&cell[j]!=first)
                rest|=1<<(cell[j]-first-1);
            edges[first].push_back(rest);
        }
    }
    int states=1<<(n+1);
    vector<Z>v(states),t(states);v[0]=1;
    for(int i=n*n-1;i>=0;i--){
        for(int j=0;j<states/2;j++){
            t[2*j+1]=v[j];Z z=0;
            for(int e:edges[i])if(!(e&j))z=add(z,v[j|e]);
            t[2*j]=z;
        }
        v.swap(t);
    }
    return v[0];
}
int main(int argc,char**argv){
    assert(argc>=2);int n=atoi(argv[1]);assert(1<=n&&n<=17);
    if(argc==2)cout<<n<<" "<<answer(n)<<endl;
    for(int k=2;k<argc;k++){
        modulus_value=stoull(argv[k]);
        assert(modulus_value>1&&modulus_value<(Z(1)<<62));
        cout<<n<<" "<<modulus_value<<" "<<answer(n)<<endl;
    }
}
