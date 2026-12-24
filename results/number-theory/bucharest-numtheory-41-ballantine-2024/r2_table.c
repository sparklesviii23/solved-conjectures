/* r2_table.c -- exact check of Conjecture 5 (Ballantine-Beck-Merca) for all j <= n <= N-1.
   e_jp(n) = [y^j q^n] prod_k 1/(1-(1+ky)q^k), computed exactly with GMP.
   Checks (ii): e(n)^2 (n-1)(n+1) p(n-1) p(n+1) >= e(n-1) e(n+1) n^2 p(n)^2, for 2 <= n <= N-1, 1 <= j,
   and (i):  e(n)^2 p(n-1) p(n+1) >= e(n-1) e(n+1) p(n)^2, for 1 <= n <= N-1.
   Optional: writes log-margin of (ii) as doubles to a binary file (row n, j=0..n).
   Build: cc -O2 -o r2_table r2_table.c -I/opt/homebrew/include -L/opt/homebrew/lib -lgmp
   Run:   ./r2_table N [marginfile]                                                     */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <gmp.h>

static double lg(const mpz_t x){ long e; double d=mpz_get_d_2exp(&e,x); return log(d)+e*log(2.0); }

int main(int argc,char**argv){
  int N=atoi(argv[1]); FILE*mf= argc>2? fopen(argv[2],"wb"):NULL;
  mpz_t **c=malloc((N+1)*sizeof(mpz_t*));
  for(int n=0;n<=N;n++){ c[n]=malloc((n+2)*sizeof(mpz_t)); for(int j=0;j<=n+1;j++) mpz_init(c[n][j]); }
  mpz_set_ui(c[0][0],1);
  for(int k=1;k<=N;k++){
    for(int n=k;n<=N;n++){
      mpz_t *a=c[n-k], *r=c[n]; int jm=n-k; /* a[j]=0 for j>n-k */
      for(int j=0;j<=jm;j++){ if(!mpz_sgn(a[j])) continue; mpz_add(r[j],r[j],a[j]); mpz_addmul_ui(r[j+1],a[j],k); }
    }
    if(k%200==0){fprintf(stderr,"k=%d\n",k);}
  }
  mpz_t L,R,t; mpz_inits(L,R,t,NULL);
  long viol2=0,viol1=0; double gmin2=1e9; int gj=0,gn=0; double nmin=1e9; int nj=0,nn=0;
  double *minj=malloc((N+1)*sizeof(double)); int *argn=malloc((N+1)*sizeof(int));
  for(int j=0;j<=N;j++){minj[j]=1e9;argn[j]=-1;}
  for(int n=1;n<=N-1;n++){
    double *row= mf? calloc(n+1,sizeof(double)):NULL;
    for(int j=1;j<=n;j++){
      mpz_t *e0=&c[n-1][j<=n-1? j:0], *e1=&c[n][j], *e2=&c[n+1][j];
      if(j>n-1){ continue; } /* e(n-1)=0: trivially true */
      /* (i) */
      mpz_mul(L,*e1,*e1); mpz_mul(L,L,c[n-1][0]); mpz_mul(L,L,c[n+1][0]);
      mpz_mul(R,*e0,*e2); mpz_mul(t,c[n][0],c[n][0]); mpz_mul(R,R,t);
      if(mpz_cmp(L,R)<0){ viol1++; if(viol1<10) printf("VIOL (i) j=%d n=%d\n",j,n);}
      if(n>=2){
        mpz_mul_ui(L,L,(unsigned long)(n-1)*(n+1)); mpz_mul_ui(R,R,(unsigned long)n*n);
        int s=mpz_cmp(L,R);
        if(s<0){ viol2++; if(viol2<10) printf("VIOL (ii) j=%d n=%d\n",j,n);}
        if(j>=2){ double m=lg(L)-lg(R); if(row) row[j]=m;
          if(m<minj[j]){minj[j]=m;argn[j]=n;} if(m<gmin2){gmin2=m;gj=j;gn=n;}
          if(n>=100){ double v=m*(double)n*n/(j-1); if(v<nmin){nmin=v;nj=j;nn=n;} } }
        else if(s!=0) printf("j=1 not equality at n=%d\n",n);
      }
    }
    if(mf){ fwrite(row,sizeof(double),n+1,mf); free(row);}
  }
  printf("N=%d violations (i)=%ld (ii)=%ld ; min log-margin (ii) over j>=2: %.6e at j=%d n=%d\n",N,viol1,viol2,gmin2,gj,gn);
  printf("min normalized margin n^2*logmargin/(j-1) over n>=100: %.5f at j=%d n=%d\n",nmin,nj,nn);
  for(int j=2;j<=N-2;j++) if(j<=5 || j%250==0) printf(" j=%d min log-margin %.4e at n=%d\n",j,minj[j],argn[j]);
  if(mf) fclose(mf);
  return 0;
}
