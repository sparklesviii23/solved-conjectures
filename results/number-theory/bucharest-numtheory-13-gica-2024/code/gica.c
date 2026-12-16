// Verify Gica's Strong Conjecture for 164<=n<=N:
// exists a,b>=1, a+b=n, Omega(ab) even, every prime divisor of ab < n/4 (strict, i.e. 4*q < n).
// Also lists failures for 4<=n<=163. Usage: gica N
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){
  long N=atol(argv[1]);
  uint32_t *gpf=calloc(N+1,4); uint8_t *om=calloc(N+1,1);
  // gpf: greatest prime factor; om: Omega
  for(long i=2;i<=N;i++) if(gpf[i]==0){ for(long j=i;j<=N;j+=i) gpf[j]=i;
     for(long pk=i;pk<=N;pk*=i){ for(long j=pk;j<=N;j+=pk) om[j]++; if(pk>N/i) break;} }
  gpf[1]=1;
  long maxa=0, maxan=0; int nfail=0;
  for(long n=4;n<=N;n++){
    int ok=0; long a;
    for(a=1;a<=n/2;a++){ long b=n-a;
      if(((om[a]+om[b])&1)==0 && 4L*gpf[a]<n && 4L*gpf[b]<n){ok=1;break;} }
    if(!ok){ if(n>163) printf("FAIL n=%ld\n",n); else {printf("small failure n=%ld\n",n);} nfail++; }
    else if(a>maxa){maxa=a;maxan=n;}
  }
  printf("N=%ld done; failures=%d; largest minimal a=%ld at n=%ld\n",N,nfail,maxa,maxan);
  return 0;
}
