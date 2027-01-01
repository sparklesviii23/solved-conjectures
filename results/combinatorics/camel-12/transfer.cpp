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
// Compact the sites of a fixed checkerboard color in each row.
int expand(int bits,int offset){
    int mask=0;
    for(int j=offset;bits;j+=2,bits>>=1)if(bits&1)mask|=1<<j;
    return mask;
}
int compact(int mask,int offset,int n){
    int bits=0;
    for(int j=offset;j<n;j+=2)if(mask>>j&1)bits|=1<<(j/2);
    return bits;
}
Z color(int n,int c){
    int w=(n+1)/2,m=1<<w,cap=m*m*m;
    vector<Z>v(cap),t(cap);v[0]=1;
    for(int row=0;row<n;row++){
        int offset=(row+c)%2;
        int all=(1<<((n+1-offset)/2))-1;
        vector<int>d1(m),d3(m);
        for(int a=0;a<m;a++){
            int b=expand(a,offset^1);
            d1[a]=compact((b<<3)|(b>>3),offset,n);
            d3[a]=compact((b<<1)|(b>>1),offset,n);
        }
        fill(t.begin(),t.end(),0);
        for(int j=0;j<cap;j++)if(v[j]){
            int free=all&~(d1[j%m]|d3[j/(m*m)]);
            int base=(j*m)%cap;
            for(int z=free;;z=(z-1)&free){
                t[base+z]=plusp(t[base+z],v[j]);
                if(z==0)break;
            }
        }
        t.swap(v);
    }
    Z total=0;for(Z a:v)total=plusp(total,a);
    return total;
}
Z answer(int n){return Wide(color(n,0))*color(n,1)%mod;}
int main(int argc,char**argv){
    assert(argc>=3);
    int n=atoi(argv[1]);assert(1<=n&&n<=12);
    for(int k=2;k<argc;k++){
        mod=stoull(argv[k]);assert(mod>1&&mod<(Z(1)<<62));
        cout<<n<<" "<<mod<<" "<<answer(n)<<endl;
    }
}
