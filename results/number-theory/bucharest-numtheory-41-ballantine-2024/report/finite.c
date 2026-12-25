// cc -O3 -ffp-model=strict finite.c -lm -o /tmp/bc_finite && /tmp/bc_finite
// IEEE 754 binary64, gradual underflow and directed rounding. Never compile with NDEBUG.
#include <stdio.h>
#include <stdlib.h>
#include <fenv.h>
#include <float.h>
#include <assert.h>
#include <math.h>
#pragma STDC FENV_ACCESS ON
#ifdef NDEBUG
#error Assertions required
#endif
typedef struct {double hi,neglo;} Pair;
enum {N=8000};
static Pair partitions[N+2];
static void band(int low, int high, int a, int b, long *count){
    // low*n <= 100*j < high*n. Allow a 1-row halo in the difference n-j.
    int J=(high*N-1)/100, D=N+1-low*N/100, W=J+1;
    Pair *f=calloc((N+2)*(size_t)W,sizeof(Pair));
    double *factor=calloc(W,sizeof(double)),*g=calloc(2*W,sizeof(double));
    assert(f && factor && g);
    for(int j=1;j<=J;++j) {
        int z=b*(j-1)/128-b*j/128;
        assert(-8<=z && z<=8);
        factor[j]=ldexp(1.0,z);
    }
    f[0]=(Pair){1,-1};
    for(int k=1;k<=N+1 && k<=D+1;k++) {
        int q=k*a/128;
        // Beyond the threshold replace 2^(-q-i) from above by 2^(-1000-i),
        // and from below by zero. No unaccounted terms.
        int small=q>1000;
        double h[2];
        for(int i=0;i<2;++i){
            h[i]=ldexp(1.0,-((small?1000:q)+i));
            for(int j=1;j<=J;++j)g[i*W+j]=(k*factor[j])*h[i];
        }
        for(int n=k;n<=N+1 && n<=D+J;n++) {
            Pair *r=f+n*W, *s=f+(n-k)*W;
            int idx=n*a/128-(n-k)*a/128-q;
            assert(idx==0 || idx==1);
            double m=h[idx], *coef=g+idx*W;
            if(n<=D) {
                r[0].hi+=m*s[0].hi;
                if(!small)r[0].neglo+=m*s[0].neglo;
            }
            int lim=n-k+1<J?n-k+1:J, j0=n>D?n-D:1;
            if(small){
                for(int j=j0;j<=lim;j++)
                    r[j].hi += m*s[j].hi+coef[j]*s[j-1].hi;
            }else{
                for(int j=j0;j<=lim;j++){
                    r[j].hi += m*s[j].hi+coef[j]*s[j-1].hi;
                    r[j].neglo += m*s[j].neglo+coef[j]*s[j-1].neglo;
                }
            }
        }
        if(k%2000==0) {printf("band %d..%d parts through %d\n",low,high,k);fflush(stdout);}
    }
    long hits=0; double worst=0; int wn=0,wj=0;
    for(int n=3;n<=N;n++)for(int j=2;j<n;j++){
        if(j*100<low*n || j*100>=high*n)continue;
        assert(j<=J && n+1-j<=D);
        Pair *r=f+n*W, *u=r-W, *v=r+W;
        int adjust=(n-1)*a/128+(n+1)*a/128-2*(n*a/128);
        assert(-r[j].neglo>0 && isfinite(r[j].neglo) && u[j].hi>0 && v[j].hi>0);
        double x=(u[j].hi/(-r[j].neglo))*(v[j].hi/(-r[j].neglo));
        x=ldexp(x,adjust);
        double z=x*(partitions[n].hi/(-partitions[n-1].neglo))*(partitions[n].hi/(-partitions[n+1].neglo));
        z*=((double)n*n)/(n*n-1);
        if(!((x<1 || (j==2 && n<18)) && z<1)) {
            printf("inconclusive %d %d %a %a %a %a %a %a\n",n,j,x,z,r[j].hi,-r[j].neglo,u[j].hi,v[j].hi);
            exit(1);
        }
        if(z>worst) {worst=z;wn=n;wj=j;}
        hits++;
    }
    printf("[%d,%d) passed %ld, worst ratio <= %a at n=%d j=%d\n",low,high,hits,worst,wn,wj);
    fflush(stdout); *count+=hits;
    free(f); free(factor); free(g);
}
int main(void){
    assert(DBL_MANT_DIG==53 && FLT_RADIX==2 && DBL_MIN_EXP==-1021);
    assert(fesetround(FE_UPWARD)==0);
    volatile double neg=-1.0,pos=1.0,inc=0x1p-55,tiny=0x1p-1022;
    assert(pos+inc>1.0 && neg-inc==-1.0 && tiny*0.5>0.0);
    partitions[0]=(Pair){1,-1};
    for(int k=1;k<=N+1;k++)for(int n=k;n<=N+1;n++){
        partitions[n].hi+=partitions[n-k].hi;
        partitions[n].neglo+=partitions[n-k].neglo;
    }
    for(int n=0;n<=N+1;n++)assert(-partitions[n].neglo>0 && isfinite(partitions[n].hi));
    for(int n=24;n<=N;n++){
        double x=(partitions[n-1].hi/(-partitions[n].neglo))*(partitions[n+1].hi/(-partitions[n].neglo));
        assert((x*((double)n*n-1))/((double)n*n)<1);
        if(n>=26)assert(x<1);
    }
    long hits=0;
    band(0,12,8,587,&hits);
    band(12,40,51,213,&hits);
    band(40,72,152,-45,&hits);
    band(72,93,338,-306,&hits);
    band(93,100,722,-719,&hits);
    assert(hits==(long)(N-1)*(N-2)/2);
    printf("all %ld interior pairs passed, also j=1 at n=24..%d\n",hits,N);
}
