// r3_M.c KMAX PMAX : the constants of Theorem A (round3.md).
// u_k = sum_{S subset [1,k-1]} (-1)^{|S|} prod_p (1 - nu_p(T)/p^2),  T = {0,k} u S,
// nu_p(T) = number of residues of T mod p. Primes p > k give the factor (1-|T|/p^2); their product is
// taken over k < p <= PMAX (truncation error <= (k+1) * sum_{p>PMAX} 1/p^2 per u_k, see round3.md).
// Optional third argument 1: multiply by exp(-n/(PMAX log PMAX)), an estimate of the primes p > PMAX.
// Rigorous truncation bound without it: |error in u_k| <= (k+1)/PMAX, so |error in M| <= sum (k+1)/(k^2 PMAX).
// Prints u_k, partial sums of u_k, k u_k, u_k/k^2, then M = sum u_k/k^2, kappa = pi^4 M/9, c = pi^4 M/54.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long double LD;
int main(int argc,char**argv){ int KM=atoi(argv[1]); long PM=atol(argv[2]); int tc=argc>3?atoi(argv[3]):0;
  LD corr = tc? 1.0L/((LD)PM*logl((LD)PM)) : 0;  // approx sum_{p>PM} 1/p^2 (prime number theorem), only if tc=1
  char*sv=calloc(PM+1,1); for(long i=2;i*i<=PM;i++) if(!sv[i]) for(long j=i*i;j<=PM;j+=i) sv[j]=1;
  int sp[64],ns=0; for(int p=2;p<=KM;p++) if(!sv[p]) sp[ns++]=p;
  LD su=0,sku=0,M=0;
  for(int k=1;k<=KM;k++){
    // R[n] = prod_{k<p<=PM} (1-n/p^2), n = 0..k+1
    LD R[80]; for(int n=0;n<=k+1;n++){ LD lg=0; for(long p=k+1;p<=PM;p++) if(!sv[p]) lg+=log1pl(-(LD)n/((LD)p*p)); R[n]=expl(lg - corr*n); }
    int nsm=0; while(nsm<ns && sp[nsm]<=k) nsm++;
    int w=k-1; LD u=0;
    for(long S=0;S<(1L<<w);S++){
      int sz=2+__builtin_popcountl(S); LD pr=R[sz];
      for(int t=0;t<nsm;t++){ int p=sp[t]; unsigned long long res=0;
        res|=1ULL<<0; res|=1ULL<<(k%p);
        for(int i=0;i<w;i++) if(S>>i&1) res|=1ULL<<((i+1)%p);
        int nu=__builtin_popcountll(res); pr*=1-(LD)nu/((LD)p*p); }
      if(__builtin_popcountl(S)&1) u-=pr; else u+=pr; }
    if(k==1){ // T={0,1}: no subsets; handled by loop (w=0 -> S=0 only)
    }
    su+=u; sku+=k*u; M+=u/((LD)k*k);
    printf("k=%2d u_k=%.15Le  sum u=%.15Lf  sum k u=%.15Lf  M_partial=%.15Lf\n",k,u,su,sku,M); fflush(stdout); }
  LD z2=6/(M_PI*M_PI);
  LD tail=(z2-su)/((LD)(KM+1)*(KM+1));
  printf("6/pi^2=%.15Lf ; tail bound sum_{k>%d} u_k/k^2 <= (6/pi^2 - sum u)/(%d)^2 = %.3Le\n",z2,KM,KM+1,tail);
  LD trunc=0; for(int k=1;k<=KM;k++) trunc+=(LD)(k+1)/((LD)k*k*PM);
  printf("prime-truncation bound (uncorrected run): |dM| <= %.3Le\n",trunc);
  LD pi4=powl(M_PI,4);
  printf("M in [%.12Lf, %.12Lf]\nkappa = pi^4 M/9 in [%.12Lf, %.12Lf]\nc = pi^4 M/54 in [%.12Lf, %.12Lf]\n",M,M+tail,pi4*M/9,pi4*(M+tail)/9,pi4*M/54,pi4*(M+tail)/54);
}
