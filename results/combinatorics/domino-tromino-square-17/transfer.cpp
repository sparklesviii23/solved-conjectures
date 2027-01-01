#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using Z=uint64_t;
using Wide=unsigned __int128;
Z mod;
inline Z plusp(Z a,Z b){Z v=a+b;return v>=mod?v-mod:v;}
// Process the first available cell in row-major order. Bits indicate cells
// already covered by tiles started at earlier cells.
Z answer(int n){
    int states=1<<(n+1),south=1<<n;
    vector<Z>v(states),t(states);v[0]=1;
    for(int pos=0;pos<n*n;pos++){
        bool right=pos%n+1<n,left=pos%n!=0,down=pos+n<n*n;
        vector<int> shapes;
        if(right)shapes.push_back(3);
        if(down)shapes.push_back(1+south);
        if(right&&down){
            shapes.push_back(1+2+south);
            shapes.push_back(1+2+2*south);
            shapes.push_back(1+3*south);
            shapes.push_back(1+2+3*south);
        }
        if(left&&down)shapes.push_back(1+south+south/2);
        fill(t.begin(),t.end(),0);
        for(int j=0;j<states;j+=2){
            t[j>>1]=plusp(t[j>>1],v[j+1]);
            if(!v[j])continue;
            for(int s:shapes)if(!(s&j)){
                int k=(j|s)>>1;
                t[k]=plusp(t[k],v[j]);
            }
        }
        v.swap(t);
    }
    return v[0];
}
int main(int argc,char**argv){
    assert(argc>=3);
    int n=atoi(argv[1]);assert(1<=n&&n<=17);
    for(int k=2;k<argc;k++){
        mod=stoull(argv[k]);assert(mod>1&&mod<(Z(1)<<62));
        cout<<n<<" "<<mod<<" "<<answer(n)<<endl;
    }
}
