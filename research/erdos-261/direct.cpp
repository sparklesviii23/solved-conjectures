// Enumerate every feasible residual, with no greedy or flag shortcut.
#include <cstdint>
#include <cstdio>
int main() {
    using U = uint32_t;
    constexpr U n=1743073;
    U a[4]={n}, size=1;
    for(U k=n+1;k<800000000;++k){
        U b[4], count=0;
        for(U i=0;i<size;++i){
            for(U bit=0;bit<=1;++bit){
                if(2*a[i]<bit*k)continue;
                U t=2*a[i]-bit*k;
                if(t==0){ std::printf("first finish for %u at %u\n",n,k); return 0; }
                if(t>=k+2)continue;
                U j=0;
                while(j<count && b[j]!=t)++j;
                if(j==count){
                    if(count==4)return 2;
                    b[count++]=t;
                }
            }
        }
        size=count;
        for(U i=0;i<size;++i)a[i]=b[i];
    }
    return 1;
}
