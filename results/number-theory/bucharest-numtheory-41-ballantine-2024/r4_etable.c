/* r4_etable.c -- exact table of e_ip(s) = sum_{mu |- s} e_i(mu), 0 <= i <= s <= S (GMP), written as
   natural logarithms (double) to a binary file, row s holds i = 0..s.
   e_ip(s) = [y^i q^s] prod_k 1/(1-(1+ky)q^k).  Conversion: mpz_get_d_2exp truncates the mantissa
   (relative error < 2^-52); the log is then accurate to < 1e-15 absolute (checked downstream with a 1e-12 margin).
   Also prints exact checksums: sum_i e_ip(s) mod 1e9+7 for a few s.
   Build: cc -O2 -o r4_etable r4_etable.c -I/opt/homebrew/include -L/opt/homebrew/lib -lgmp -lm
   Run:   ./r4_etable S outfile                                                                    */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <gmp.h>
int main(int argc,char**argv){
  int S=atoi(argv[1]); FILE*f=fopen(argv[2],"wb");
  mpz_t **c=malloc((S+1)*sizeof(mpz_t*));
  for(int n=0;n<=S;n++){ c[n]=malloc((n+2)*sizeof(mpz_t)); for(int j=0;j<=n+1;j++) mpz_init(c[n][j]); }
  mpz_set_ui(c[0][0],1);
  for(int k=1;k<=S;k++){
    for(int n=k;n<=S;n++){
      mpz_t *a=c[n-k], *r=c[n]; int jm=n-k;
      for(int j=0;j<=jm;j++){ mpz_add(r[j],r[j],a[j]); mpz_addmul_ui(r[j+1],a[j],k); }
    }
  }
  double *row=malloc((S+1)*sizeof(double));
  for(int n=0;n<=S;n++){
    for(int j=0;j<=n;j++){ long e; double d=mpz_get_d_2exp(&e,c[n][j]); row[j]=log(d)+e*log(2.0); }
    fwrite(row,sizeof(double),n+1,f);
  }
  fclose(f);
  mpz_t t; mpz_init(t);
  int probes[]={1,2,3,4,5,10,100,S};
  for(int q=0;q<8;q++){ int n=probes[q]; if(n>S) continue; mpz_set_ui(t,0);
    for(int j=0;j<=n;j++) mpz_add(t,t,c[n][j]);
    unsigned long m=mpz_fdiv_ui(t,1000000007UL);
    printf("s=%d sum_i e_ip(s) mod 1e9+7 = %lu ; e_0p(s) mod 1e9+7 = %lu\n",n,m,mpz_fdiv_ui(c[n][0],1000000007UL)); }
  return 0;
}
