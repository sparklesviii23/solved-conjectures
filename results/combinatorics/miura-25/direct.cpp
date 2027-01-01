// Full 24-transfer check with explicit current vertical colour differences.
#include <iostream>
#include <cstdint>
#include <vector>
#include <cstdlib>
#include <cassert>
using namespace std;
using Z=uint64_t;
inline Z plusmod(Z a,Z b,Z p){
    Z s=a+b;
    return s>=p?s-p:s;
}
Z solve(int n,Z p) {
    size_t m=1UL<<(n-1);
    vector<Z> L(m,1),R(m);
    for(int row=1;row<n;row++){
        R=L;
        for(size_t stride=m/2;stride;stride/=2){
            for(size_t base=0;base<m;base+=2*stride){
                Z *l=L.data()+base,*r=R.data()+base+stride;
                for(size_t j=0;j<stride;j++)r[j]=l[j]=plusmod(l[j],r[j],p);
            }
        }
        for(size_t i=0;i<m;i++)L[i]=plusmod(L[i],R[i],p);
    }
    Z s=0;for(auto x:L)s=plusmod(s,x,p);return s;
}
int main(int argc,char**argv){
    assert(argc>=3);
    int n=atoi(argv[1]);assert(n>0&&n<=25);
    for(int i=2;i<argc;i++){
        Z p=strtoull(argv[i],nullptr,10);assert(p>1&&p<(1ull<<63));
        cout<<n<<" "<<p<<" "<<solve(n,p)<<endl;
    }
}
