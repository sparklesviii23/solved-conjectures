// cc -O3 -ffp-model=strict columns.c -o /tmp/bc_columns -lm && /tmp/bc_columns
#include <stdio.h>
#include <fenv.h>
#include <float.h>
#include <assert.h>
#include <math.h>
#pragma STDC FENV_ACCESS ON
#ifdef NDEBUG
#error Assertions required
#endif
enum {N=25600,J=15};
typedef struct {double hi,neglo;} Pair;
static Pair f[N+2][J+1];
int main(void){
    assert(DBL_MANT_DIG==53 && FLT_RADIX==2 && DBL_MIN_EXP==-1021);
    assert(fesetround(FE_UPWARD)==0);
    volatile double neg=-1.0,pos=1.0,inc=0x1p-55;
    assert(pos+inc>1.0 && neg-inc==-1.0);
    f[0][0]=(Pair){1,-1};
    for(int k=1;k<=N+1;k++) {
        for(int n=k;n<=N+1;n++) {
            Pair *r=f[n], *s=f[n-k];
            r[0].hi+=s[0].hi; r[0].neglo+=s[0].neglo;
            for(int j=1;j<=J;j++){
                r[j].hi+=s[j].hi+k*s[j-1].hi;
                r[j].neglo+=s[j].neglo+k*s[j-1].neglo;
            }
        }
    }
    long hits=0; double worst=0; int wn=0,wj=0;
    for(int n=8000;n<=N;n++)for(int j=2;j<=J;j++){
        Pair *r=f[n], *a=f[n-1], *b=f[n+1];
        assert(-r[j].neglo>0 && -a[0].neglo>0 && -b[0].neglo>0);
        double x=(a[j].hi/(-r[j].neglo))*(b[j].hi/(-r[j].neglo));
        double z=x*(r[0].hi/(-a[0].neglo))*(r[0].hi/(-b[0].neglo));
        z*=((double)n*n)/(n*n-1);
        assert(x<1 && z<1);
        if(z>worst) {worst=z;wn=n;wj=j;}
        hits++;
    }
    printf("passed %ld, worst ratio <= %a at n=%d j=%d\n",hits,worst,wn,wj);
}
