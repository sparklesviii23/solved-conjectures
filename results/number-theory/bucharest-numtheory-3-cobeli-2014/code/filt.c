// For m in [2,N]: print m if no prime q in (m/2, m] has (q-1) a binary submask of (m-1).
// (Such q divide W(m) exactly once whenever left edge exponents are <=1; see notes.)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){ long N=atol(argv[1]);
  uint8_t *pr=malloc(N+2); for(long i=0;i<=N+1;i++)pr[i]=1; pr[0]=pr[1]=0;
  for(long i=2;i*i<=N+1;i++) if(pr[i]) for(long j=i*i;j<=N+1;j+=i) pr[j]=0;
  for(long m=2;m<=N;m++){ long M=m-1; int found=0;
    // enumerate submasks s of M with s+1 > m/2, i.e. 2s+2>m
    for(long s=M;;s=(s-1)&M){ if(2*s+2>m && pr[s+1]){found=1;break;} if(s==0)break; }
    if(!found) printf("%ld\n",m);
  }
}
