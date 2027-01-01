// Second computation. Full height, unsigned 63-bit moduli.
#include <cstdint>
#include <vector>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cassert>
using namespace std;
using U=uint64_t;
inline U plusmod(U a,U b,U p){U s=a+b;return s<p?s:s-p;}
U fers(int n,U p){
 int N=1<<n;
 vector<U> a(N,1),b(N);
 for(int h=1;h<n;h++){
   for(int i=0;i<N;i++){
     int allowed=N-1;
     for(int j=0;j<n;j++)if(i&(1<<j)){
         allowed&=~(1<<((j+1)%n));
         allowed&=~(1<<((j+n-1)%n));
     }
     U s=a[0];
     for(int x=allowed;x;x=(x-1)&allowed)s=plusmod(s,a[x],p);
     b[i]=s;
   }
   a.swap(b);
 }
 U z=0;for(U x:a)z=plusmod(x,z,p);return z;
}
int main(int argc,char**argv){
 assert(argc>=3);
 int n=atoi(argv[1]);assert(n>=2&&n<=21);
 for(int k=2;k<argc;k++){
    U p=strtoull(argv[k],nullptr,10);assert(p>1&&p<(1ULL<<63));
    U s=fers(n,p);
    printf("%d %llu %llu\n",n,(unsigned long long)p,(unsigned long long)s);fflush(stdout);
 }
}
