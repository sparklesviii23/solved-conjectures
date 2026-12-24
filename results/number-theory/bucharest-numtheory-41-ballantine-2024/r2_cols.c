/* r2_cols.c -- exact check of Conjecture 5 (ii) and (i) for 1 <= j <= J and 2 <= n <= N-1,
   using only the columns j <= J of prod_k 1/(1-(1+ky)q^k) (truncated in y).
   Build: cc -O2 -o r2_cols r2_cols.c -I/opt/homebrew/include -L/opt/homebrew/lib -lgmp
   Run:   ./r2_cols N J                                                                  */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <gmp.h>
static double lg(const mpz_t x){ long e; double d=mpz_get_d_2exp(&e,x); return log(d)+e*log(2.0); }
int main(int argc,char**argv){
  int N=atoi(argv[1]), J=atoi(argv[2]);
  mpz_t *c=malloc((size_t)(N+1)*(J+1)*sizeof(mpz_t));
  #define C(n,j) c[(size_t)(n)*(J+1)+(j)]
  for(size_t i=0;i<(size_t)(N+1)*(J+1);i++) mpz_init(c[i]);
  mpz_set_ui(C(0,0),1);
  for(int k=1;k<=N;k++){
    for(int n=k;n<=N;n++){
      int jm = n-k<J? n-k : J;
      for(int j=jm;j>=0;j--){ mpz_t *a=&C(n-k,j); if(!mpz_sgn(*a)) continue;
        mpz_add(C(n,j),C(n,j),*a); if(j<J) mpz_addmul_ui(C(n,j+1),*a,k); }
    }
    if(k%5000==0) fprintf(stderr,"k=%d\n",k);
  }
  mpz_t L,R,t; mpz_inits(L,R,t,NULL); long v1=0,v2=0;
  for(int j=1;j<=J;j++){ double mn=1e9; int an=0;
    for(int n=2;n<=N-1;n++){
      if(n-1<j) continue; /* e(n-1)=0 */
      mpz_mul(L,C(n,j),C(n,j)); mpz_mul(L,L,C(n-1,0)); mpz_mul(L,L,C(n+1,0));
      mpz_mul(R,C(n-1,j),C(n+1,j)); mpz_mul(t,C(n,0),C(n,0)); mpz_mul(R,R,t);
      if(mpz_cmp(L,R)<0){v1++; printf("VIOL (i) j=%d n=%d\n",j,n);} 
      mpz_mul_ui(L,L,(unsigned long)(n-1)*(n+1)); mpz_mul_ui(R,R,(unsigned long)n*n);
      int s=mpz_cmp(L,R);
      if(j==1){ if(s!=0) printf("j=1 not equality n=%d\n",n); continue; }
      if(s<0){v2++; printf("VIOL (ii) j=%d n=%d\n",j,n);} 
      if(n>=100){ double m=(lg(L)-lg(R))*(double)n*n/(j-1); if(m<mn){mn=m;an=n;} }
    }
    printf("j=%d: min n^2*logmargin/(j-1) over 100<=n<=%d: %.5f at n=%d\n",j,N-1,mn,an);
  }
  printf("N=%d J=%d violations (i)=%ld (ii)=%ld\n",N,J,v1,v2);
  return 0;
}
