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
// A state records the two last choices on one checkerboard color.
int expand(int x,int a){
    int b=0;
    for(int j=a;x;j+=2,x>>=1)if(x&1)b|=1<<j;
    return b;
}
Z side(int n,int c){
    int w=(n+1)/2,m=1<<w;
    vector<Z>v(m*m),t(m*m);
    for(int i=0;i<(1<<((n+1-c)/2));i++)v[i]=1;
    for(int i=0;i<n;i++){
        int a=(i+c)&1;
        int all=(1<<((n+a)/2))-1;
        fill(t.begin(),t.end(),0);
        for(int j=0;j<m*m;j++)if(v[j]){
            int previous=j/m,horizontal=expand(j%m,a),need=0;
            bool possible=true;
            for(int q=1-a;q<n;q+=2){
                int s=(previous>>(q/2)&1)+(horizontal>>(q+1)&1);
                if(q>0)s+=horizontal>>(q-1)&1;
                if(s==0){possible=false;break;}
                if(s==1)need|=1<<(q/2);
            }
            if(!possible||(i+1==n&&need))continue;
            int extra=i+1==n?0:all^need;
            for(int z=extra;;z=(z-1)&extra){
                int k=(j%m)*m+need+z;
                t[k]=plusp(t[k],v[j]);
                if(!z)break;
            }
        }
        v.swap(t);
    }
    Z total=0;for(Z a:v)total=plusp(total,a);
    return total;
}
Z answer(int n){return Wide(side(n,0))*side(n,1)%mod;}
int main(int argc,char**argv){
    assert(argc>=3);
    int n=atoi(argv[1]);assert(1<=n&&n<=14);
    for(int k=2;k<argc;k++){
        mod=stoull(argv[k]);assert(mod>1&&mod<(Z(1)<<62));
        cout<<n<<" "<<mod<<" "<<answer(n)<<endl;
    }
}
