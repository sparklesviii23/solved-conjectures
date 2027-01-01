// Free 3-colouring transfer. One corner is fixed. Width and modulus supplied at run time.
#include <cstdint>
#include <cstdlib>
#include <algorithm>
#include <vector>
#include <cassert>
#include <iostream>
using namespace std;
using U = uint32_t;
using Wide = unsigned __int128;
inline U add(U x,U y,U p) { U s=x+y; return min(s,s-p); }
static void pair_sum(U* __restrict lo,U* __restrict hi,int count,U p) {
    for(int i=0;i<count;i++){
        U z=add(lo[i],hi[count-1-i],p);
        lo[i]=hi[count-1-i]=z;
    }
}
// Keep the h=0 array. The h=1 array equals its reversal at each step.
void advance(U* a,int N,U p) {
    for(int bit=1;bit<N/2;bit*=2) {
        for(int i=0;i<N/2;i+=2*bit)
            pair_sum(a+i,a+N-i-2*bit,bit,p);
    }
    if(N==2)a[0]=add(a[0],a[0],p);
    else pair_sum(a,a+N/4,N/4,p);
    pair_sum(a,a+N/2,N/2,p);
}
U count_square(int n,U p) {
    if(n==1)return 1;
    int N=1<<(n-1);
    vector<U> a(N,1);
    for(int r=0;r<(n-1)/2;r++)advance(a.data(),N,p);
    vector<U> b;
    if(!(n&1)){ b=a; advance(b.data(),N,p); }
    auto &right=(n&1)?a:b;
    Wide total=0;
    for(int i=0;i<N;i++)total+=uint64_t(a[i])*right[i];
    return total%p;
}
int main(int argc,char**argv){
    assert(argc>=3);
    int n=atoi(argv[1]);assert(n>0&&n<=25);
    for(int i=2;i<argc;i++){
        U p=stoul(argv[i]);assert(p>1&&p<(1u<<31));
        cout<<n<<" "<<p<<" "<<count_square(n,p)<<endl;
    }
}
